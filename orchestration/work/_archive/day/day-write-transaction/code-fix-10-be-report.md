# code 고침 10 — backend 리포트 (원장 호출 확인 「KOS 가 이미 넘어감」도 confirmed · prod 조사 후보 C)

근거 `prod-call-1-report.md`(결론 · §1 · §7 C).

## 결론

처음 호출(`call-tasks-doctors`) 확인 조건에 **호출 전 KOS 집도의**(`doctors_from`)를 함께 싣고, 확인 판정에
**`call_overtaken`**(「밀려남」 · `memo_overtaken` 과 같은 자리 · 같은 꼴)을 더했다.

- sequence 마다: 확인 조건과 맞음(처음 = WAITING · 다시 호출 = WAITING · READY) **또는** KOS 작업이 `ready` ·
  `done` 이고 **호출 전에 없던 집도의**가 있음 → 그 작업은 맞음. **전부 맞아야** confirmed(일부만 넘어가고
  나머지가 WAITING 이어도 됨).
- 「호출 전부터 이미 원장이 붙어 있던 작업」 — 호출 전 집도의와 같으면 맞지 않는다 → 호출 없이 통과하지 않음
  (보내기 전 상태와 비교 · 아래 §1 ③).
- 결과: prod 12-02 두 건 꼴(2xx 직후 KOS READY + 원장)은 **첫 다시 읽기(≈ 0.1초)에 confirmed** → `unknown`
  180초 · 그동안 그 방문 판 조작 409(원장의 DAY 수락 막힘)가 없다.

## 1. 고친 곳

| 파일 | 내용 |
|---|---|
| `backend/day/emr/outbox_rules.py` | `call_overtaken(expect, visit)` 새 규칙 · `CALL_PASSED = {READY, DONE}` · `decide_on_poll`(동기화 · 마무리 회차)에 `or call_overtaken` |
| `backend/day/services/write_confirm.py` | 2xx 직후 다시 읽기(`_read_visit`)에 `or call_overtaken` |
| `backend/day/emr/outbox_confirmation.py` | 이벤트 연쇄 확인(`confirm_visit_tasks` · 작업 칸만 보는 쓰기)에도 같은 판정 |
| `backend/day/emr/kos/call_writes.py`(새) | `call_expect` — 처음 `{status: waiting, doctors_from}` · 다시 호출 `{status_in: [waiting, ready], doctors_from}`(`writes.py` 700줄 상한이라 따로) |
| `backend/day/emr/kos/writes.py` | 호출 분기가 `call_expect` 를 씀 |
| `backend/day/dtos/emr_writes.py` | `CallDoctorsWriteData.doctors_before`(sequence → 호출 전 KOS 집도의 id · kw_only · 기본 빈) |
| `backend/day/services/board_calls.py` | `_doctors_before` — 판의 DAY 사본(`visit_task_staff` doctor = KOS `tasks[].doctors` 동기화) → `external_ref` staff → KOS id · 호출 · 다시 호출 둘 다 |
| `backend/day/emr/outbox_persistence.py` | `doctors_from` 을 작업 키로 · 바꾸는 칸(`touched` · `_superseded`)은 **`status` 하나**(호출이 원래 바꾸던 칸 그대로) |

- 동기화 보호(`sync_references.EXPECT_TASK_FIELDS`)는 손대지 않았다 — 정형 검증 저장 범위(해시 묶음) 파일이고,
  모르는 키는 이름 그대로(`doctors_from`) 들어가 어느 칸도 지키지 않는다(`sync_tasks` 는 `status` · `room` ·
  `doctors` … 이름으로만 본다). 호출 반영 대기 중 지키는 칸은 전처럼 `status` 하나 · 집도의는 조회가 그대로 받는다.

① **다시 호출과 맞춤**: 다시 호출 `status_in [waiting, ready]` 는 그대로(READY 는 원래 맞음). 같은 `doctors_from`
을 실어 `done` + 새 원장도 밀려남. 처음 호출은 `waiting` 그대로 + 같은 밀려남 — 두 호출의 「넘어감」 판정이 같다.

② **「진행」(`doing`)**: KOS 작업 상태 enum 은 `NOT_STARTED · WAITING · READY · DONE · CANCELED` 다. 진행은
작업 상태가 아니라 방문 단계(`PROCEDURE`)라 KOS 작업은 READY 그대로 → `READY` 로 포함된다. `CANCELED` 는 넘어감이 아니다.

③ **호출 없이 통과 막기 — 근거**: `doctors_from` = 호출을 계획하는 그 판 조작 트랜잭션(방문 잠금 안)의
DAY 사본. 한계: DAY 사본은 마지막 일정 조회(10초 주기) 값이라, **그 사이 KOS 에서 붙은 원장**은 호출 뒤
「새 집도의」로 보인다. 그 경우도 호출 2xx 는 받은 것이라 증거 수준은 다시 호출(이미 READY 를 받아들임)과
같다. 옛 행(배포 전에 쌓인 · `doctors_from` 없는 호출)에는 새 규칙이 닿지 않는다(그대로 `waiting` 만).

## 2. 같은 꼴 전수 — 다른 작업 쓰기 중 「KOS 사람 조작이 먼저 다음 단계로 넘어가 확인을 영영 못 맞추는」 것

| 쓰기 | 확인 조건 | KOS 에서 다음 단계 | 판정 · 근거 |
|---|---|---|---|
| 호출(`call-tasks-doctors`) · 다시 호출 | `status = waiting` · `status_in [waiting, ready]` | 원장 수락 → READY + 집도의 · 완료 DONE | **있음 → 이번 고침.** 호출 알림을 받은 원장이 바로 누르는 설계라 수 초(prod +9초 4건) |
| 수락(`change-tasks-doctors`) | `doctors_contain X` · `status = ready` | 완료 → DONE | 없음 — 수락 → 완료 사이는 시술 시간(분). 2xx 직후 다시 읽기(≈ 1초) · 마무리 회차(10초)가 먼저 본다 |
| 담당 원장 바꾸기 | `doctors_equal [X]` | — | 없음 — 진행이 집도의를 바꾸지 않는다. KOS 에서 다른 원장으로 바꾸면 **다음 단계가 아니라 충돌**(밀려남으로 닫으면 DAY 값이 틀림) |
| 방(`change-tasks-room`) · 방 이동 · 복귀 | `room_external_id` | — | 없음 — 상태가 넘어가도 방은 그대로. 다른 방은 충돌 |
| 담당자(`change-tasks-assignees`) | `assignees_contain` | — | 없음 — KOS 수락은 담당자를 지우지 않는다(prod 두 건 모두 같은 회차 confirmed · prod 보고 §2-1) |
| 첫 [시작](`change-flow-step PROCEDURE`) | `flow_step = procedure` | 귀가 대기 · 귀가 | 없음 — 모든 작업 완료 뒤라 분 단위. 상담 시작은 이미 `consultation_overtaken` |
| 「시작 취소」 · [귀가 대기] 2 | `flow_step = procedure_waiting · procedure_done` | 수납 → 귀가(`COMPLETED`) | 없음 — 수납은 사람 손 · 분 단위. KOS 자동 단계 전이 여부는 확인 안 됨(미결 2) |
| [종료](`complete = true`) | `status = done` | — | 없음 — DONE 다음 단계 없음 |
| 「완료 취소」 | `status_not = done` | — | 없음 — DONE 아닌 모든 값이 맞음 |
| 귀가 대기 취소 · 상담 중 귀가 | `status = canceled` | 삭제(사라짐) | 없음 — KOS 사람 삭제는 다음 단계가 아님 · 빈도 0(관측 없음) |
| 「방 배정」 삭제 · 만들기 | `absent` · `room_assign_added` | — | 없음 |
| 차트 글 | `assignee_memo` · `doctor_memo` | KOS 쪽 글 수정 | 이미 `memo_overtaken` |

정리: KOS 사람 조작이 **수 초 안에** 다음 단계로 넘어가는 쓰기는 호출 하나다. 나머지는 다음 단계가 분 단위라
#318 의 2xx 직후 다시 읽기(1초 간격 · 6초)가 먼저 맞추거나, KOS 쪽 변경이 「다음 단계」가 아니라 충돌이다.
충돌을 밀려남으로 닫으면 DAY 값이 틀리므로 같은 방식을 넓히지 않았다.

## 3. 회귀

| 테스트 | 무엇 | 규칙을 끄면(`call_overtaken` → False) |
|---|---|---|
| `tests/day/emr/test_call_overtaken.py`(DB 없음 · 8) | 계획 꼴 · READY + 원장 → confirmed · 여러 sequence(READY · WAITING · DONE 섞임) · 일부라도 NOT_STARTED/CANCELED/안 보임/집도의 없음 → 아니다 · **호출 전부터 있던 원장뿐 → 아니다**(다른 원장 새로 = 맞음) · 옛 행(`doctors_from` 없음) 그대로 · 다시 호출 · 지키는 칸 = status | 4 실패 |
| `tests/day/emr/test_call_overtaken_confirm.py`(PostgreSQL · Redis · 가짜 KOS 3) | 호출 보내자마자 KOS 가 원장 수락 상태 → `run_outbox` 한 번에 **confirmed · 상세 읽기 1회 · 2초 안 · 그 방문 반영 대기 없음(= 판 조작 409 없음)** — 묶음 2(prod c75e7890 꼴) · 묶음 6(dee34280 꼴) · 일부만(3 중 1) | 3 실패(6초 헛읽기 → `unknown`) |
| `tests/day/board/test_board_call_doctors_from.py`(판 API 1) | 집도의가 이미 있는 작업 + 없는 작업 호출 → 큐 행 확인 조건 `doctors_from` = `["acct-doc-a"]` · `[]` | (새 칸) |
| 기존 2곳 갱신 | `test_kos_board_contract` · `test_board_api_calls` 의 다시 호출 expect 에 `doctors_from: []` | — |

## 검증

- **`scripts/check.sh` 전체 통과**: ruff · format · mypy · contracts · Taut · 검증 바인딩 · frontend · 테스트
  **3646 통과 · 0 실패**(증거 `.local/checks/20261202-134222-53281`). 첫 실행에서 정형 검증 저장 범위 해시
  (`sync_references.py`)가 걸려 그 파일 변경을 되돌렸다(위 §1 — 동작 차이 없음).
- 커밋 `f3c69c13` — `fix(day): 원장 호출 확인 — KOS 가 이미 수락(READY · DONE + 새 집도의)이면 confirmed (prod 조사 C)`
  · 끝 `Co-Authored-By` 줄 → push · **PR #318 head = `f3c69c13`**(머지 안 함).

## 계약 준수

API · 오류 코드 · 태스크 이름 · 잠금 순서 · 재전송 없음 · 6초 · 180초 그대로. KOS 경로 · 본문 그대로(확인 조건만 ·
우리 형식). 새 KOS 호출 없음. 반영 대기 409 규칙(SPEC-000 §2.2.5 F1)은 그대로 — 호출이 제때 confirmed 되어
409 가 안 생기는 것(후보 E 는 안 함).

## 미결 · 주의점

1. `doctors_from` 은 DAY 사본(≤ 10초 묵음) — 그 사이 KOS 에서 붙은 원장은 「새 집도의」로 보인다(§1 ③).
   더 엄격히 하려면 후보 B(`doctorCallDateTime` ≥ 보낸 시각)를 덧댈 수 있다 — 새 키 · 시계 차 허용이 필요해 이번엔 안 함.
2. KOS 가 방문 단계를 자동으로 넘기는지(예: 모든 작업 완료 → 귀가 대기)는 확인 안 됨 — 있다면 단계 쓰기도 같은
   꼴이 될 수 있다(관측 없음).
3. prod 에서 확인 중 「unknown 이 된 호출에 KOS 수락 감지가 어디 붙나」(prod 보고 §6 마지막 줄)는 이번에 호출이
   바로 confirmed 되어 그 경로를 덜 타지만, 실물로는 안 봤다.
4. 데모 실물 재현 안 함 — 조건 맞는 오늘 예약(시술 작업 여럿)이 없고(prod 보고 §4), 원장 KOS 수락을 1초 안에
   손으로 재현하기 어렵다. 가짜 KOS 회귀로 갈음.
