# 코드 검수 3 — 레드팀 2 이후 추가 커밋(고침 6 · 7 · 8 · 9 · 10 · frontend 고침 2)

범위 `git diff 1561f183 f3c69c13`(`9eb5e5a0` · `94adccfd` · `cf2eba05` · `ff479d55` · `f3c69c13` · 33 파일 +1172/−109). read-only — 워크트리 변경 없음.

## 판정: **PASS — FAIL 0 · WARN 2 · 참고 3**

## 실행한 검증

| 무엇 | 결과 |
|---|---|
| 마지막 `scripts/check.sh` 증거 `.local/checks/20261202-134222-53281/result.json` | `passed: true` · mode full · 테스트 3646 passed |
| 정형 검증 묶음 `verification_binding.binding(ROOT)` 직접 실행 | 예외 없음(해시 일치). `source-map.json` 의 함수 · 저장 범위 파일 중 이번 diff 에 든 것 **0** — `.agents` · `scripts/devtools` 변경 없음. 고침 10 이 처음 건드린 `sync_references.py`(저장 범위)는 되돌림 확인 |
| `node --test res-detail-refused.test.mjs` | 4/4 |
| `pytest test_call_overtaken · test_kos_shared_token · test_kos_system_token`(DB 없는 것) | 18 passed · 1 skip(인프라 필요 — check.sh 에서 돎) |
| 기존 테스트 수정 3곳(`test_kos_board_contract` · `test_board_api_calls` · `photo_support`) | 약화 없음 — 기대값에 `doctors_from: []` 를 **정확히** 더함 · 가짜 주입 지점을 새 함수로 옮김 |

## ① 각 고침이 지시대로 · 결함이 닫혔나

| 고침 | 확인 | 판정 |
|---|---|---|
| 6 P3 키 = 병원 + 키 | `_replay` 조건에서 `visit_id` 뺌 · 다른 예약 또는 다른 본문 → `RequestKeyConflict(IDEMPOTENCY_CONFLICT)`(기존 코드). 조회 조건(`hospital_id` · `type = ext_signed_agreement` · `requestKey` · `deleted_at IS NULL`)이 유일 인덱스 0040 의 부분 조건과 같음 → `IntegrityError` 뒤 `_replay` 가 반드시 그 행을 찾음 → 500 길 없음. 예외 길에서 파일 지움 · rollback 순서 맞음 | OK |
| 7 B1 귀가 500 | `counselor_of` 를 `settle_queued` 앞으로. 같은 꼴 전수 재확인(`settle_queued(` · `commit_and_kick(` · `_finish(` 호출 34곳): 뒤에 ORM 속성을 읽는 곳은 고친 3곳(discharge · request `press` · `board_calls.call/recall row.id`)뿐. `reservation_writes` 3곳 · `reservation_write_base.settle_queued` 는 이미 미리 꺼냄 · `queued(event…)` 의 `event.id` 는 savepoint 밖 행 + `expire_on_commit=False` · `cancel_call` 의 `call` 은 DTO(`rules.effective_call`) | OK |
| 7 B2 방 배정 이름 | `crm_connections.room_assign_title` 하나로 — `etc_task_type`(병원 · `external_ref etc_task_type` = 연결 설정 id · 삭제 제외) 먼저 → 과거 `visit_task`. 예약 상세(`_room_assign`) · 현황판(`board_rooms`) 둘 다 이 함수 · 옛 `_room_assign_title` 삭제 | OK |
| 8 2xx 뒤 다시 읽기가 읽을 일정을 앎 | 아래 「쓰기 종류 전수」 · `reserve` 는 `_bind_created` 가 묶은 행(`bound_expect` = DB 저장값과 같은 함수)을 `sent` 로 넘김 · 못 묶으면 기존 unknown 길 그대로 | OK |
| 9 시스템 계정 공유 토큰 | 사진 가져오기 · `reservation_book._adapter` → `shared_adapter_for` · 사진 쪽은 공유 어댑터를 닫지 않음. `internal_token/open_token(rejected=)` — 401 받은 그 토큰과 지금 토큰이 다르면(그 사이 다른 호출이 바꿈) 새로 받지 않음 · 같으면 `_shared(gone=rejected)` 그대로(규칙 9 ⓑ). 아키텍처 테스트가 `day/` 안 `factory.build_adapter/adapter_for` 직접 사용을 막음 | OK |
| 10 원장 호출 C | `call_overtaken`: 모든 sequence 에 `doctors_from` 있을 때만(옛 행은 그대로 `waiting`) · sequence 마다 「원래 조건 맞음」 또는 「READY/DONE + 호출 전에 없던 집도의」 · 전부여야 True. `_task_met` 이 `doctors_from` 키를 무시하므로(`TASK_KEYS` 에 넣음 · 비교 분기 없음) 원래 확인이 깨지지 않음. 2xx 직후(`write_confirm`) · 동기화/마무리(`decide_on_poll`) · 이벤트 연쇄(`confirm_visit_tasks`) 세 곳 모두 적용. `TASK_KEY_FIELDS doctors_from → status` 라 뒤 쓰기 덮음 판정 칸이 전과 같음. 동기화 보호(`sync_tasks._guard`)는 `doctors_from` 을 이름 그대로 넣어 어느 칸도 지키지 않음 — 동작 변화 없음 | OK |

### 쓰기 종류 전수 — 2xx 뒤 다시 읽기가 읽을 일정(`schedule_of` = `bound` · `body.scheduleId` · `body.id`)

`kos/writes.py` 의 `PlannedWrite` 전부를 봤다.

| 쓰기 | 일정 근거 | 고침 8 전 | 뒤 |
|---|---|---|---|
| `change-consultation-counselors` | 본문 `consultationId` 만 | **없음(헛읽기)** | `_linked_schedule`(방문 1개일 때 `external_ref visit`) |
| `reserve` | `bound`(2xx 뒤 묶음) | **메모리 행엔 없음** | 묶은 행으로 넘김 |
| `create-visitor`(새 고객) | 일정 아님 — `visitor.bound` 로 고객을 읽음 | 원래 됨 | 같음 |
| `create-consultation` | `create_consultation_body` 에 `scheduleId` | 됨 | 같음 |
| 예약 바꾸기 · 메모 · 상담사(`update-reservation`) · 예약 취소 · 접수 · 오더 메모 · `add-tasks`(방 배정) · 작업 쓰기(방 · 담당자 · 호출 · 수락 · 원장 · 완료 · 취소 · 삭제 · 차트 글) | `scheduleId` | 됨 | 같음 |
| 단계(`change-flow-step`) | `body.id` | 됨 | 같음 |

같은 구멍은 이 둘뿐 — 둘 다 닫힘. 큐 종류(`KIND_CHECKS` · 공지 · 사진 등록 등)는 이 길을 타지 않는다.

## ② 새 결함 · 잠금 순서 · transaction · 테스트 약화

- 잠금 · transaction: 새 잠금 없음. `_linked_schedule` 은 짧은 읽기 세션 하나(외부 호출과 겹치지 않음) · KOS 읽기는 기존처럼 transaction 밖. `_doctors_before` 는 판 조작 transaction(방문 잠금 안)에서 `external_ref` 만 읽음.
- 공유 어댑터 동시 사용: `KosClient._token_lock` 아래에서만 토큰 교체 — 사진 · 동기화 · 쓰기가 같은 클라이언트를 함께 써도 안전.
- 테스트 약화 없음(위 표).

## ③ frontend `day.js`

- **무한 다시 읽기 없음** — `resWaitElsewhere` 는 SSE `reservation` 때만 돌고, 다시 받기(GET)는 SSE 를 만들지 않는다. `resRefreshDetail` 이 열림 · 연결 · `resDetailWant` 로 겹친 요청을 하나로 묶는다.
- **깜빡임** — 다른 곳의 쓰기가 아직 대기 중이면 `reservation` 신호마다 같은 잠금으로 다시 그린다. B16 으로 화면 값은 되살리고 신호가 있을 때만 일어나 받아들일 만하다(참고 1).
- **다른 탭** — `resWaits` 는 화면마다 있어 자기 쓰기는 `write_settled` 로, 남의 쓰기는 이 길로 푼다. 의도대로다.
- `resLock(on)` 이 `hx-put` 고르기 버튼도 끈다. 푸는 길은 상세 다시 받기(결과 · 409 · 500)다.
- `resWriteRefused` 는 `#modal-root` 형제 확인 창에서도 상세를 찾는다. 두 번째 선택자에 `[open]` 이 없지만 `resRefreshDetail` 이 `!dialog.open` 이면 돌아가므로 해는 없다.

## ④ 정형 검증 묶음

바뀐 파일 중 묶음 범위는 0이고 해시도 일치한다. 고침 10 이 처음 건드린 `sync_references.py` 는 되돌려졌다. 절차 위반은 없다.

## WARN

- **W1(고침 10 · 남은 틈)** — 호출 **전부터** 붙어 있던 원장(`doctors_from` 에 있음)이 KOS 에서 먼저 수락하면 「새 집도의」가 없어 밀려남이 아니다. 그러면 전처럼 `unknown` 180초가 되고, 그동안 그 방문은 409 를 받는다. 지시(「호출 없이 통과 금지」)를 따른 선택이고 `test_board_call_doctors_from` 이 그런 작업도 호출 가능함을 보인다. 이 꼴(담당 원장이 미리 붙은 작업을 호출)이 prod 에서 흔한지 확인이 필요하다. 흔하면 후보 B(`doctorCallDateTime ≥ 보낸 시각`)를 덧대야 한다 — 코디 판단.
- **W2(고침 10 · 근거의 신선도)** — `doctors_from` 은 DAY 사본(≤10초)이다. 그 사이 KOS 에서 붙은 원장은 「새 집도의」로 보여 호출이 READY 를 받아들인다. 증거 수준은 다시 호출(READY 허용)과 같고 리포트 §1 ③ · 미결 1 에 적혀 있다. 받아들일 만하지만 SPEC-000 §2.2 의 「밀려남」 목록에 이 규칙이 문서로 올라 있는지 문서 쪽에서 확인해야 한다.

## 참고

1. 다른 곳의 반영 대기가 길면(unknown 180초) 그 사이 `reservation` 신호마다 열린 상세를 다시 받는다. 깜빡임은 신호 수만큼이다.
2. 호출이 밀려남으로 confirmed 되면 확인 반영이 DAY 를 「호출됨(WAITING)」으로 놓고, 다음 일정 동기화(≤10초)가 READY · 원장으로 옮긴다. 잠깐 한 단계 뒤처져 보일 수 있다(`memo_overtaken` 과 같은 성격).
3. 500 토스트 틀이 예약 화면에 없는 문제(frontend 고침 2 리포트 미결)는 글자 결정이 필요해 그대로다. 상세는 다시 읽히므로 「멈춤」은 없다.
