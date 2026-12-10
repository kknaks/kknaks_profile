# 리뷰 리포트 — day-kos-socket / code 3 (2026-12-08)

대상: 워크트리 `day-kos-socket`의 `bca8fdd1` 뒤 미커밋 변경 전체(수정 21 · 새 파일 14). 내용은 WP0 계측, WP1 옛 스냅샷 가드, WP2 바뀐 방문만, WP3 순서 키 병렬, 지시 9 소켓 확인과 다시 읽기 간격, 지시 10 연쇄.
기준: SPEC-000 개정 ⑭ · ⑮, SPEC-012 고침 3~6, `research-latency-1s.md`, `measure-after-3/summary.md`, be-report-2 추가 지시 3~10, 레포 `AGENTS.md`.
검증: `./scripts/test.sh --pure backend/tests/day/emr backend/tests/day/board backend/tests/architecture` → **973 passed · 691 deselected(infra) · 63s · exit 0**. Docker 시험은 브리프대로 돌리지 않았다.

## 판정: **FAIL** (2건 · 둘 다 고치기 작음)

데이터가 틀어지는 길이 하나 있다(F1 — KOS 담당자를 시스템 계정으로 덮어씀). SPEC과 코드가 다른 곳도 하나 있다(F2 — 다시 읽기 간격). 나머지 잠금 · 가드 · 소켓 확인 구조는 맞다. 데드락 경로는 찾지 못했다.

---

## FAIL

### F1. WP2 「바뀐 방문만」이 code-r4 W1 ⓐ를 다시 연다 — 안 바뀐 방문의 「방 배정」 자동 완료가 KOS 담당자를 시스템 계정으로 덮어쓴다
- 위치: `backend/day/services/emr_sync.py:398`(`board_room_assign.kos_assignees(visits)`) → `emr_schedule_hospital.py:77-84` → `board_room_assign.py:479-482`.
- 원인: 병원 단계의 자동 완료(규칙 41)는 **병원 전체 후보**를 본다. 그런데 「담당자 있음」 판정에 쓰는 `kos_assigned`는 이번 회차가 **반영한 방문**(바뀐 방문과 열린 쓰기 있는 방문)만으로 만든다. 지문이 같아 빠진 후보 방문은 `vid not in kos_assigned`로 떨어진다. 그러면 `unassigned(session, …)`(DAY 사본)로 판정하는데, DAY 사본에는 DAY에 연결된 직원만 있다. 그래서 KOS에만 있는 담당자가 「없음」이 되어 `completion_intents`가 시스템 계정 담당자 쓰기를 쌓는다. code-r4 W1 ⓐ(e2e-1 B1)가 막았던 바로 그 쓰기다.
- 흔히 생기는 순서: 방 넣기 · 방 옮기기 쓰기의 소켓 이벤트로 회차가 돈다. 그 회차는 KOS 새 값을 읽었지만 쓰기 행이 아직 `sent`라서 「반영 대기」로 자동 완료를 건너뛴다. 이 회차가 지문을 적는다. 이어서 소켓 확인이나 다시 읽기로 행이 `confirmed`가 된다. 다음 회차는 KOS 값이 같아 그 방문을 빼고, 자동 완료는 DAY 사본으로 판정한다. 즉 KOS 「방 배정」에 DAY에 없는 담당자(데스크 계정 등)가 있으면 덮어써진다.
- 시험이 못 잡는 까닭: `test_board_room_assign_kos_assignee.py`는 회차를 한 번만 돈다. 첫 회차라 방문이 언제나 「바뀜」이다.
- 고칠 것: 병원 단계에 넘기는 `kos_assigned`를 **스냅샷 전체**(`schedules.visits`)로 만든다. 병원 단계에서 `Refs.lookup(VISIT, …)`로 DAY id를 찾고, 기존처럼 `with_card_room`을 적용한 뒤 `kos_assignees`에 넘긴다(쿼리 1개 · 잠금 없음). 시험도 하나 넣는다: 같은 스냅샷으로 두 번 돈다. 첫 회차는 반영 대기로 건너뛰게 하고, 둘째 회차에서 담당자 쓰기가 없고 완료만 있어야 한다(infra).

### F2. 다시 읽기 간격이 SPEC-000 ⑮와 다르다
- SPEC-000 §2.2.1 ③ · §2.2.3 표(개정 ⑮)는 「**0.2 · 0.4 · 0.8초 간격(늘림 · 0.8초부터는 0.8초) · 6초 상한**」이다. 지시 9 §2도 「0.2 · 0.4 · 0.8초」다.
- 코드 `backend/day/services/outbox_keys.py:191`은 `REREAD_STEPS = (0.2, 0.4, 0.8, 1.6)`이다. 실제 간격은 0.2 → 0.4 → 0.8 → 1.6 → 1.6 → 1.4라서 7번 읽는다. SPEC대로면 0.2 · 0.4 · 0.8 · 0.8 …로 약 9번이다. 이 함수를 `confirm_sent`(`outbox_keys.py:270`)와 연쇄(`emr_sync.py:630`)가 같이 쓴다. 1.6은 지시 10(연쇄)의 말인데 확인 전체로 퍼졌다.
- 영향: 소켓이 확인을 못 잡았을 때만 늦어진다. 3번째 읽기 뒤 최악이면 약 0.8초 더 걸린다. 데이터는 틀어지지 않는다.
- 고칠 것(둘 중 하나 · 코디 결정): ⓐ 코드를 `REREAD_STEPS = (0.2, 0.4, 0.8)`로 바꾸고 `test_stage_timings.py`의 간격 기대값을 고친다. ⓑ SPEC-000 ⑮를 「… 0.8 · 1.6초」로 개정한다(planner 몫). 지금은 문서와 코드가 다르니 둘 중 하나는 해야 한다.

---

## WARN

### W1. 순서 키 병렬과 시스템 토큰 「한 회차 한 번 새로 받기」가 어긋난다 — 같은 순간 401 두 건이면 sign-in이 두 번 될 수 있다
- `outbox_delivery.py:113` `adapter.system_write_token(force=not renewed)`. `renewed`는 `_send_keys`가 키 전체에 하나로 나눠 준다(`emr_sync.py` `_send_keys`). 같은 순간 두 키가 401을 받으면 둘 다 아직 빈 `renewed`를 보고 `force=True`로 들어간다.
- `client.internal_token`(`client.py:386-403`)은 `rejected`를 받아야 「이미 바뀌었으면 그 토큰」으로 끝낸다(고침 9). 그런데 `system_write_token`은 `rejected` 없이 부른다. 그래서 뒤 호출은 방금 새로 받은 토큰을 `gone`으로 보고 또 sign-in한다. 전에는 병원 발송이 한 줄이라 이 일이 없었다. 시스템 계정 동시 로그인 5자리(SPEC-012 R2) 근처에서 「로그인 해제 연쇄」가 다시 날 수 있다.
- 고칠 것: `_deliver`가 401을 받은 `token`을 `system_write_token(force=…, rejected=token)` → `internal_token(force, rejected)`까지 넘긴다. `renewed`에만 기대지 않는다.

### W2. 병원 단계가 실패하거나 시간을 넘기면 방문 단계의 「commit 뒤」 알림이 사라진다
- `emr_sync.py:412-413` `write_settle.after_commit(applied)` · `kos_calls.after_commit(kos_called)`(원장 호출 알림 · 푸시), 그리고 그 뒤 `_signal`이 **병원 단계 transaction 뒤에** 있다. 방문 단계는 이미 commit됐는데 병원 단계가 DB 오류나 회차 시간 초과(병원 잠금 대기 포함)로 끝나면 이 셋이 안 돈다.
- 다음 회차는 지문이 같아 그 방문을 다시 반영하지 않는다. 그래서 그 호출의 푸시는 다시 오지 않는다(데이터는 맞음).
- 고칠 것: 방문 단계 commit 바로 뒤로 `after_commit` 둘을 옮기거나, 병원 단계를 `try/finally`로 감싼다. `_signal`도 같게 한다.

### W3. 회차의 손님 칸 반영이 병원 잠금 없이 돈다 — 손님 쓰기 확인과의 옛 스냅샷 가드에 틈이 생긴다
- 손님 칸 가드(`sync_schedule_customers.py:176` `partner_guards.fields` — `confirmed` 행 `updated_at ≥ snapshot_started_at`)는 병원 잠금(`day:ext-write`)으로 확인 transaction과 줄을 세운다는 전제다. 확인 쪽은 `write_confirm._shared_factory`(`write_confirm.py:287`)에서 병원 잠금을 쥔다.
- 이번 변경으로 회차 방문 단계는 `hospital_lock=False`(`emr_sync.py:353`)다. 게다가 `apply_customers`는 방문 잠금보다 **앞**에 돈다. 회차가 가드를 읽은 뒤 손님 확인이 commit하면, 회차의 UPDATE가 그 행 잠금을 기다렸다가 옛 KOS 값으로 덮는다.
- 다음 회차가 KOS 새 값으로 되돌린다(지문이 다름). 다만 손님 칸만 바뀐 경우 일정 `updated` 이벤트가 오는지 확인되지 않았다. 소켓이 붙어 있으면 최악은 안전망 60초다. 틈은 ms 단위로 좁다.
- 고칠 것(하나): ⓐ 방문 단계에서 손님 반영만 병원 잠금 아래로 옮긴다(짧음). ⓑ 손님 가드를 방문 가드처럼 **손님 행 잠금 뒤**에 읽는다. ⓒ 남는 위험으로 SPEC에 적는다.

### W4. WP1 가드 틈 — 다시 읽기 확인은 사본 저장과 `confirmed` 전이를 서로 다른 transaction에서 한다
- `write_confirm._read_visit`(`:125-127` `save_visit_snapshot` commit) → `_settle`(`:305` `confirmed` commit). 그 사이에 회차가 방문 잠금을 잡고 `confirmed_since`(`sync_schedules.py:192`)를 보면 아직 `confirmed`가 아니다. 그래서 옛 스냅샷으로 방금 저장한 새 사본을 덮는다.
- 전에는 가드가 아예 없었으니 회귀는 아니고 좁아졌다. 그 쓰기의 소켓 이벤트가 「한 번 더」 회차를 부르므로 약 1초 안에 고쳐진다(지문 다름). 화면에서 잠깐 옛 값으로 깜빡일 수 있다.
- 권고: 가드 조건에 「스냅샷 시작 뒤 쓰기 확인 경로가 사본을 저장함」을 더하거나(예: 그 방문 열린 쓰기 + 행 `checks` 변화), 남는 위험으로 둔다.

### W5. 「방문 없는 쓰기」 패스가 실제로는 병원의 모든 방문 행을 보낸다
- `outbox_keys.py:138` `passes(..., None, ...)` → `send_pending(visit_id=None)`인데, `outbox_delivery.py:207`에서 `visit_id is None`이면 **거르지 않는다**. 그래서 병원 전체 행을 방문별 Redis 잠금 없이 본다. docstring(`outbox_keys.py:12` · `emr_sync.py` `run_outbox`)의 「방문 없는 쓰기만」과 다르다.
- 이중 발송과 순서는 `_move` CAS(`pending → sent` 잡은 쪽만)와 CAS 실패 시 `break`로 지켜진다. 그래서 데이터 FAIL은 아니다. 다만 키 경로와 같은 방문의 `confirm_sent` 다시 읽기가 겹쳐 KOS 읽기가 늘 수 있다(방문 없는 pending 행이 있을 때만).
- 고칠 것: `send_pending`에 「`visit_id IS NULL`만」 선택지를 두고, 병원 패스가 그것을 쓴다.

### W6. 확인 조건 확인 중 일부는 아직 병원 잠금을 잡는다 — SPEC ⑭ ①과 다르다
- SPEC-000 §2.2.3(⑭): 「쓰기 확인 … **병원 잠금을 잡지 않는다**」. 종류별 확인(사진 · 고객 · 메모 · 수납 · 공지 — `write_confirm._check_kind_and_settle` → `_shared_factory` `:287`)은 그대로 `lock_hospital`을 잡는다(검수 N1 순서). 일정 회차 방문 단계가 병원 잠금을 놓았으니 실측 영향은 작다. 하지만 SPEC 문장과 다르다.
- 고칠 것: SPEC에 「종류별 확인(사본 저장이 병원 잠금을 잡는 것)은 예외」 한 줄을 넣거나(planner), 코드를 맞춘다.

### W7. 소켓으로 확인된 뒤에도 `confirm_sent`가 다음 다시 읽기까지 그 방문 키를 쥔다
- `write_confirm._read_rounds`는 소켓이 이미 `confirmed`로 옮긴 행도 다음 간격(최대 1.6초)에 KOS를 한 번 더 읽고 CAS no-op으로 끝낸다. 그동안 같은 방문의 다음 조작은 키 잠금에 막혀 「다시 돌 것」 표시만 남긴다. 실측의 점유 이동 · 복귀 1.0~1.17초가 대체로 이 몫이다(목표 안).
- 권고(성능): 연쇄처럼 간격마다 `confirmed_elsewhere`로 남은 행을 걸러 일찍 끝낸다.

### W8. 「다시 돌 것」 표시를 놓치는 틈
- `outbox_keys.py:157-164`: 쥔 쪽이 잠금을 놓고 `_take`(표시 없음 → 끝)한 **뒤에** 못 잡은 쪽이 `_mark`하면 아무도 이어 돌지 않는다. 그 행은 10초 주기 발송(또는 다음 kick)이 보낸다. 지연만 생기고 드물다.
- 권고: 표시를 잠금 안에서 확인하거나, 못 잡은 쪽이 표시 뒤 잠금을 한 번 더 시도한다.

---

## 항목별 판정 (브리프 §2)

| # | 항목 | 판정 | 근거 |
|---|---|---|---|
| 1 | WP1 옛 스냅샷 가드 | **WARN** | 방문 칸 가드: `sync_schedules.py:189-197`. 방문 잠금 **뒤**에 `confirmed_since`를 본다. 확인 transaction(소켓 `schedule_signal_confirm.py:103` · 다시 읽기 `write_confirm.py:324`)도 같은 방문 잠금이라 순서가 맞다. 시간 기준은 둘 다 worker 프로세스 `now()`(`_move` `updated_at=now` · `snapshot_started_at=deps.now()` 를 KOS 읽기 전에 잡음)로 같은 VM 시계다. 비교가 보수적이라 더 많이 건너뛰는 쪽이고 다음 회차가 맞춘다. 가드에 걸린 방문은 돌려주는 `visits`에서 빠져(`:197` · `:380`) 지문을 적지 않는다(✓). 틈은 W4(다시 읽기 경로)와 W3(손님 칸) |
| 2 | WP2 바뀐 방문만 | **FAIL**(F1) | 지문은 commit 뒤에만 적는다(`emr_sync.py:385-386`). Redis 실패면 None → 전부(`schedule_fingerprints.py:54-56`). 60초 전체 = 처음 적을 때 `expire nx`(Redis 7.4.7 · 로컬 7 ✓). 사라짐은 스냅샷 전체로 따로 판정(`sync_schedules.reconcile_absent_visits`) → 지문과 무관(✓). 사라짐이 있으면 지문을 지운다(✓). 기준 정보 회차 뒤 지운다(✓). 열린 쓰기 방문은 늘 넣는다(`_open_write_visits` ✓). 병원 단계 실패 = 사라짐 · 동행 · 공지 · 자동 완료는 다음 회차가 다시 하고, 방문 단계 반영은 그대로(✓). 다만 commit 뒤 알림이 빠진다(W2). **자동 완료 담당자 판정이 F1** |
| 3 | WP3 순서 키 병렬 | **WARN**(W1 · W5 · W8) | 같은 방문 = 방문별 Redis 잠금 + `send_pending(visit_id)` seq 순서 + 앞 조작 `sent`면 다른 조작에서 `break`(`outbox_delivery.py:222-231`). 이중 발송 = `_move` CAS(`outbox_persistence.py:320-337`)이고 CAS 실패면 `False` → `break`(✓). 상한 = `Semaphore(4)`(✓). 「다시 돌 것」 = 키 단위 · 상한 3(✓). F1 409 = 화면 쪽 `has_open` 그대로(✓). 세션은 키마다 따로 열어 `AsyncSession` 공유 없음(✓). 토큰 갱신 공유 = **W1** |
| 4 | 소켓 확인 | **PASS** | 옛 이벤트 가드 `schedule_signal_confirm.py:101-102`(KOS `updatedDateTimeUtc` < 열린 쓰기 중 가장 이른 `updated_at` · 시각 없으면 버림). 확인 조건을 못 담으면 `_task_met` · `expect_met`가 `None` · 없는 작업을 **불일치**로 보고(`outbox_rules.py:187` · `:409`) 아무것도 안 한다 → 다시 읽기로 넘어감(✓). 전이 한 번 = 두 경로 모두 방문 잠금 뒤 `_move` CAS(✓). payload를 사본에 쓰지 않는다 — `outbox.confirm` · `follow_room_assign` · `apply_stages(only=[방문])`만 한다(✓). 큐에 실을 때는 `encrypt_value`로 봉한다(`schedule_listener.py` `publish_signal_confirm`). `repr=False`(`normalized_signal.py`)이고 로그는 상태 · 수 · ms뿐이다(✓). 참고 R1 · R2 |
| 5 | 연쇄 | **PASS**(간격은 F2) | `emr_sync.py:630-635`: 간격마다 `confirmed_elsewhere` → `taken_by_signal`로 멈춘다. 소켓 확인이 `room_assign_added` → `follow_room_assign`을 잇고 `outbox_wake`가 바로 발송한다(✓). 6초 상한 = `stepped_sleep(1.0×6)`이고 합은 6.0(✓, `test_stage_timings`). 실패 = 기존처럼 `chain_error` · `unknown` 마무리(✓) |
| 6 | 잠금 순서 · 데드락 | **PASS** | PG advisory 순서는 병원(`day:ext-write`) → 순서 키 → 방문(`board:`). 방문 단계 · 소켓 확인 · `_settle_in`은 **방문만** 잡고 그 뒤 병원 잠금을 잡지 않는다. 방문 단계의 뒤 잠금(`apply_stages` · `follow_room_assign` 적재 · `kos_calls` 적재)은 이미 잡은 방문 부분집합이라 같은 transaction에서 다시 잡아도 된다. 병원 단계는 병원 → 후보 방문(정렬) 순이다. 현황판 `_lock_visit`도 순서 키 → 방문 순이다. 역순 경로는 찾지 못했다. Redis 잠금(회차 `schedules` · 발송 병원 · 방문 키)은 기다리지 않고 건너뛰므로 PG 잠금과 고리를 만들지 않는다 |
| 7 | 계측 로그 | **PASS** | `stage_timings`(단계 이름 · ms · 수), `write result wait status= waited_ms= polls= handoff=`, `emr confirm_visit … status= confirmed=`, 리스너 요약의 `publish_lag_ms`, `runtime watch`(loop · 풀 수) 어디에도 값 · 토큰 · 고객 정보 · KOS id가 없다. 키 · 로그의 방문 id는 DAY 내부 UUID다 |
| 8 | SPEC 일치 · 범위 · 시험 | **FAIL**(F2) · WARN(W6) | 범위 밖 변경은 없다(모두 WP0~3 · 지시 9 · 10 · 계측). 칸 · 표 · migration · API 응답 변경 없음(✓). 회귀 시험은 아래 돌연변이 표에 적었다. 핵심 시험 다수가 `infra`(실 PG)라서 이번에는 돌리지 못했다 |

### 돌연변이 확인(작업 사본 · scratchpad 복사본에서 · 워크트리는 손대지 않음)
| 되돌린 것 | 결과 |
|---|---|
| `schedule_fingerprints.changed`가 늘 「안 바뀜」 | `test_적은_지문과_같으면_안_바뀐_것_묶음_수명은_처음_적을_때만` **실패** ✓ |
| `REREAD_STEPS = (1.0,)` | `test_다시_읽기_간격은_0_2_0_4_0_8_1_6_으로_늘고_합은_상한_안` **실패** ✓ |
| 연쇄 `confirmed_elsewhere` 끔 | 지키는 시험 `test_room_move_chain.py:411`(`taken_by_signal`)이 `infra`라서 이번에 돌리지 못함. 옛 이벤트 가드(`test_signal_confirm`)와 옛 스냅샷 가드(`test_snapshot_guard`)도 `infra`. be-report-2 지시 9의 돌연변이 기록이 있지만 이 검수에서 재현하지는 않았다 |

---

## dev 배포 뒤 직원이 만날 자리

1. **(F1) 시술실 「방 배정」 담당자가 바뀐다.** 데스크가 KOS에서 「방 배정」에 DAY에 연결되지 않은 담당자를 적어 둔 환자가 방에 들어가 시술 대기가 되면, 몇 초 뒤 KOS 화면의 그 담당자가 시스템 계정으로 바뀌어 있다. 데스크는 「누가 바꿨지?」 하게 된다.
2. **(W2) 원장 호출 알림 · 푸시가 가끔 안 온다.** KOS에서 원장을 호출했는데 앱 푸시가 오지 않는다. 그 회차의 병원 단계가 실패했거나 시간을 넘긴 경우다. 현황판에는 호출이 보인다.
3. **(W3 · W4) 방금 고친 값이 잠깐 옛 값으로 보였다가 돌아온다.** 고객 정보는 길면 1분, 방문 칸은 약 1초.
4. **(W1) 시스템 계정 토큰이 만료될 때 동시 발송이 겹치면 KOS 로그인 자리가 하나 더 쓰인다.** 사람 브라우저 세션이 밀려날 수 있다(고침 9에서 막았던 증상).
5. 소켓이 끊긴 병원은 확인이 다시 읽기로만 된다. 간격이 1.6초까지 늘어나 버튼 응답이 약 2~3초 걸릴 수 있다(F2 · 목표 1.5초 밖).
6. DAY 쪽에서만 어긋난 값(사람 손 · 버그)은 KOS가 그대로면 최대 60초 뒤에 KOS 값으로 돌아온다(SPEC ⑭가 받아들인 동작).

## 참고(기존 부채 · 이번 범위 밖)
- R1. 옛 이벤트 가드는 **KOS 시계와 DAY 시계를 비교**한다. KOS 시계가 늦으면 stale로 버리고 다시 읽기가 확인한다(안전한 쪽). KOS 시계가 앞서면 오래 늦게 온 이벤트가 가드를 지난다. 그래도 확인 조건이 맞아야 하는데, `absent`(「방 배정」 삭제) 조건은 만들기 이전 이벤트에서도 맞는다. 만들기 → 삭제 연달아 + 늦은 재전송 + KOS 시계 앞섬이 모두 겹쳐야 한다. dev 관측의 `status=stale` 수와 시계 차이를 한 번 봐 두기를 권한다.
- R2. 행은 POST **전에** `sent`가 된다(`outbox_delivery.py:419`). 그래서 소켓 확인과 회차 확인이 아직 응답 안 온 쓰기를 `confirmed`로 만들 수 있다(값이 이미 같을 때). 그 뒤 4xx가 와도 CAS로 `failed`가 안 된다. 회차 확인에도 전부터 있던 성질이다.
- R3. 확인 경로의 사본(상세 읽기 `fetch_ext_visit`)과 회차 사본(목록 읽기)의 매핑이 칸마다 다르면, 지문이 같은 동안(최대 60초) 상세 쪽 값이 남는다. 지금까지 다른 칸은 보고되지 않았다.
- R4. 핵심 회귀 시험(가드 · 바뀐 방문만 · 소켓 확인 · 연쇄 멈춤)이 대부분 `infra`다. `--pure` 관문에서는 돌지 않으니 `scripts/check.sh` 전체를 PR 전에 꼭 돌릴 것.
