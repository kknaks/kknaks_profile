# 리뷰 리포트 — day-room-hold-stg / code 3차 · [종료] 조작에서 바로 「방 배정」(개정 ㊱ 고침 1) (2026-12-06)

대상: 커밋 `b7a6fb1f` 위 미커밋 변경 — 수정 9 + 새 파일 2(`emr/room_hold.py` · `tests/day/board/test_board_room_hold_finish.py`). 정본 = spec-002 개정 ㊱ 고침 1 · 케이스 표 [종료] 5행 · X29 · X35 · X38 ~ X40 · spec-000 §2.2.1. 결정 = `_RESUME.md` §2 2026-12-06 행. 보고 = `be-6-report.md`.

## 판정: WARN (FAIL 0 · WARN 3 · 참고 6)

쓰기 원칙(§2.2.1)은 지킨다: 누른 직원 토큰 · 같은 event · 같은 순서 키 · 응답은 확인 뒤 · 4xx 면 조작 전체 실패 · 재전송 없음. 지운 큐 행(soft delete)은 반영 대기 · 「만드는 중」 · 결과 기다리기 · 반영 · 보내기 · 오래된 행 정리 어디에도 잡히지 않는다. 남은 것은 **틈을 막는 세 길 중 둘이 시험되지 않음**(W1) · **상세를 못 읽으면 그대로 보냄이 스펙에 적히지 않음**(W2) · **unknown 마무리 길은 방 넣기 전에 KOS 를 다시 읽지 않음**(W3).

## 직접 돌린 것

| 무엇 | 결과 |
|---|---|
| `uv run mypy`(pyproject `files` = 저장소 전체 설정 범위) | **861 파일 0** |
| `uv run mypy .`(설정 밖까지) | 33건 — `app/android/play_upload.py` · `backend/migrations/env.py` 뿐 · 이번 diff 와 무관(설정 범위 밖 · 원래 있던 것) |
| `ruff check backend scripts` · `ruff format --check backend scripts` | 통과 · 904 파일 그대로 |
| `pytest -m "not infra"` board · emr · architecture · deploy · display_rules | **993 passed** · 633 deselected(infra — 로컬 DB 금지라 안 돌림) |
| 새 시험 파일 순수 3건(판정 · 까닭 · 실패 거름) | 파일이 `pytestmark = infra` 라 pytest 는 건너뜀 → scratch 스크립트로 직접 불러 3건 통과 |
| 줄 수 | `board_room_assign.py` 691 · `outbox_delivery.py` 683 · `emr_sync.py` 652 — 700 아래 |
| **안 돌린 것** | 새 시험 13건(infra) · 기존 infra 시험 전체 — backend 보고 「2028 passed」를 그대로 믿을 수밖에 없다 |

## 1. 쓰기 원칙(§2.2.1) — PASS

| 항목 | 코드 근거 | 판정 |
|---|---|---|
| 누른 직원 토큰 | `board_tasks.py:158-189` — `finish` 의 `_queue` 가 만들기 intent 를 같은 `current` 로 쌓음(`sender_staff_id` = 누른 직원) · event 종류 `task.finish` 는 `SYSTEM_ORIGIN_EVENTS` 에 없음 → `_send_one` 의 `system_origin` 거짓 → `staff_token` · 방 넣기도 `follow_room_assign` 이 같은 op(같은 event · sender)로 쌓음 | PASS |
| 같은 event · 같은 순서 키 | `_queue(…, intents, result)` 한 번 · 시험 `:197` 이 event 1 · order_key 1 · sender 1 확인 | PASS |
| [종료] 응답 = 「방 배정」 확인 뒤 | 기존 `_finish` → `write_results.wait`(event 단위 · 6초). 연쇄(`_chain_room_assign`)가 뒤에 더한 방 넣기 행도 같은 event 라 기다림에 들어감 · 시험 `:184-196` | PASS |
| 4xx = 조작 전체 실패 · 재전송 없음 | 만들기 4xx → event failed → 409 `kos_rejected` · stage 반영 안 함(시험 `:240`) · 보낸 수 1(시험 `:243`) · `failed_holds` 에 잡혀 ⓑ 안 보냄 | PASS |
| 5xx · 시간 초과 = unknown | 시험 `:251` · 뒤 행은 순서 키 대기(`send_pending` 의 UNKNOWN break) | PASS |
| [종료] 경로 전부 | `complete=True` 를 쓰는 DAY 조작은 `board_tasks.finish` 하나(나머지는 ⓑ 회차 `board_room_assign.py:289`) · 웹 `routers/board.py:571` · 앱 API 도 같은 서비스 | PASS |

## 2. 틈 — 끼어드는 조작마다 결과

ⓐ 순서: 완료 2xx → **[읽기 A]** 보내기 직전 KOS 상세(`outbox_delivery.py:393`) → 만들기 2xx → 연쇄 상세(새 sequence) → **[읽기 B]** 방 넣기 전 KOS 상세(`emr_sync.py:584`) → 방 넣기 2xx → 확인.

| 끼는 조작 · 자리 | 결과 | 판정 |
|---|---|---|
| KOS [귀가 대기] — 완료 2xx 와 읽기 A 사이 | 읽기 A `step` → 만들기 행 soft delete · [종료] 200(완료만) · 시험 X38 `:279` | 스펙대로 |
| KOS [귀가 대기] — 읽기 A 와 실제 보내기 사이(1초 안) | 귀가 대기 방문에 「방 배정」 만들어짐 → 읽기 B 가 `step` → 방 넣기 안 함 → **방 없는 열린 「방 배정」**(KOS 방은 점유 안 함). 스펙 X38 이 받아들인 남는 틈 | 스펙대로 · **시험 없음(W1)** |
| KOS [귀가 대기] — 읽기 B 와 방 넣기 사이(1초 안) | 귀가 대기 방문의 카드 방에 열린 「방 배정」 → 규칙 41 ① 이 다음 회차에 완료(OQ-123) — **귀가 대기 방에 「방 배정」이 열린 채 남는 유일한 길 · 다음 회차(10초)까지** | 스펙이 받아들인 틈 |
| KOS 방 이동 — 읽기 A 전 | `room_moved` → 안 보냄 → 다음 회차 ⓑ 가 새 방에(시험 X39 `:295`) | 스펙대로 |
| KOS 방 이동 — 만들기 뒤 · 읽기 B 전 | `hold_stopped` → 방 없는 「방 배정」 · 새 카드 방엔 다음 회차 ⓑ | 스펙 X39 둘째 갈래 · **시험 없음(W1)** |
| KOS 시술 추가 — 완료 2xx 뒤 · 보내기 전 | `hold_blocked` 는 「카드 시술 전부 완료」를 다시 보지 않음 → 「방 배정」 만들고 카드 방에 둠 → 다음 회차 규칙 41 ⓐ 가 그 「방 배정」을 완료하고 새 시술에 방을 둠. 결과는 맞음 · 쓰기 2건 헛수고 | 참고 3 |
| DAY [귀가 대기] · 방 옮기기(다른 기기) — [종료] 반영 대기 중 | 같은 순서 키 반영 대기 → 409 `conflict`(`queries/board.py:219` · 지운 행 빼고) · 방 옮기기는 `room_assign_creating` → 409 `room_held`(`board_room_rules.py:98`) · 시험 `:263` | 스펙대로(X29 · X40) |
| DAY [귀가 대기] — `hold_stopped` · 지운 행 뒤 | 반영 대기 없음 → 바로 됨 · 규칙 17 이 열린 「방 배정」(방 없는 것 포함)까지 완료 | OK |
| 만들기 5xx → unknown → 마무리(일정 회차) | `follow_room_assign` → `follow_blocked`(방금 KOS 로 맞춘 DAY 사본) 뒤 방 넣기를 쌓고 **outbox 회차가 나중에 보냄 — 보내기 직전 KOS 다시 읽기 없음** | **W3** |

## 3. ⓑ 판정 · 큐 행 처리 · 「만드는 중」 · 마무리 — 어긋남 없음

- **ⓑ = 지금 상태 하나**: `finished_visits`(시술 대기 · 진행 ∧ 카드 방 ∧ 카드 시술 전부 완료 ∧ 카드 방에 열린 것 없음) · `_reflecting` · `failed.hold` = `failed_holds`(출처 무관) · 잠근 뒤 `finished` 다시 봄. ⓐ `finish_holds` 의 카드 시술 정의(「방 배정」 · KOS 취소 뺌)와 ⓑ `_card_task` 정의가 같다(scratch 확인).
- **출처 무관 실패 거름** `_hold_failure`(`board_room_hold.py:213`): ⓑ 조작 실패 전부 · `task.finish` 는 만들기(`hold`) · 방 넣기(`room_external_id`) 행만 · `blocked` 와 완료 실패는 뺌 → 완료 4xx(조작 전체 실패 · KOS 도 그대로)를 만들기 실패로 세지 않음. 맞다.
- **soft delete 한 행**(`room_hold.drop` · status `pending` 그대로 · `deleted_at`): 이 행을 찾을 수 있는 조회가 모두 `deleted_at IS NULL` 을 건다 — `write_results.py:56`(결과 기다리기) · `write_settle.py:42,52`(반영) · `queries/board.py:219`(반영 대기 · 「만드는 중」) · `outbox_persistence.py:289`(`has_open`) · `outbox_delivery.py:187,241`(오래된 행 · 보내기) · `write_confirm.py:236,481`(마무리). `failed_holds` 는 FAILED 만 보므로 지운 행(pending)은 실패로 안 셈 → X39 다음 회차 ⓑ 가 판정. 행이 막혀 남는 길 없음.
- **보내기 경쟁**: `drop` 은 지웠는지 결과를 버리고 `_move`(잡기)는 `deleted_at` 을 보지 않는다. 그러나 보내기(`send_pending`)는 병원마다 `outbox` 잠금 한 곳에서만 돈다(`emr_sync.py:200` · `:423` · 연쇄 `:602` 도 그 안) → 같은 행을 둘이 동시에 잡을 수 없음. 문제 없음.
- **「만드는 중」**: 지운 행이 빠지므로 `room_held` 가 남지 않음. 반영 대기 중에만 409.
- **마무리(unknown)**: 만들기 확인은 일정 회차 `confirm` → `follow_room_assign` → `follow_blocked`(`board_rooms.py:282`). DAY 사본이 막 KOS 값으로 맞춰진 상태라 판정 근거는 있다. 남는 틈은 W3.

## 4. 상세를 못 읽으면 그대로 보냄(EmrError) — 근거: ⓐ 는 있음 · ⓑ 는 약함 · 스펙에 없음(W2)

`room_hold.recheck` 는 `EmrError` 면 None(보냄)이다. 코드 주석은 「확인할 근거가 없다」라고만 적는다. KOS client 는 `httpx.HTTPError`(시간 초과 포함)를 EmrError 로 감싼다(`kos/client.py:208,252`). 그래서 예외가 새어 회차가 깨지지는 않는다.
- **ⓐ 보냄은 근거 있음**: 안 보내면 빈 방 틈(고침 1 이 없애려던 그 21초)으로 돌아간다. 보냈을 때 최악은 X38 · X39 모양이다. 둘 다 스펙이 받아들였고 규칙 41 ① · [귀가 대기]가 정리한다. 또 상세 읽기가 실패할 정도면 만들기도 5xx 로 unknown → 마무리될 가능성이 크다.
- **ⓑ 는 반대가 더 싸다**: 지운 행은 실패가 아니라 다음 회차(10초)가 다시 판정한다. 그래서 ⓑ 에서 못 읽으면 지우는 쪽이 「확인 못 한 상태로 보내지 않음」(스펙 문장)에 더 가깝고, 비용은 10초다.
- 어느 쪽이든 스펙 「구현 시 정함」에 한 줄 남기고 시험을 하나 둔다(지금 EmrError 시험 없음).

## WARN

### W1. 틈을 막는 세 길 중 둘이 시험되지 않음
- `emr_sync.py:583-599` `hold_stopped`(만들기 확인 뒤 · 방 넣기 전 KOS 확인 → 방 넣기 안 쌓음) — grep 0(시험 파일에 `hold_stopped` 없음). X38 둘째 갈래 · X39 둘째 갈래가 이 길이다.
- `board_room_hold.follow_blocked`(`board_rooms.py:282` · 일정 회차 · unknown 마무리 길) — 시험 0.
- `room_hold.recheck` 의 EmrError → 보냄 — 시험 0.
- 근거: AGENTS.md 「도메인 규칙과 상태 전이는 단위 테스트를 기본」. 브리프가 「틈」을 1순위로 꼽았는데, 시험된 것은 읽기 A 뿐이다.
- 고칠 방향(infra 시험 3건 · 기존 `HoldKos` 로 됨): ① `last.before["change-tasks-room"]` 은 읽기 B 뒤라 못 쓴다. `HoldKos` 에 「add-flow-tasks 뒤」 훅(또는 detail 몇 번째 호출 훅)을 두고 그 안에서 `last.step = PROCEDURE_DONE` / 방 이동 → `change-tasks-room` 안 보냄 · 방 없는 열린 「방 배정」 · [종료] 200 · 다음 회차 ⓑ(방 이동이면 1 · 귀가면 0). ② 만들기 503 → unknown → `last` 를 귀가 대기로 → `auto_round`(마무리) → 방 넣기 행 안 쌓임. ③ detail 이 EmrError → 만들기 보냄(지금 결정이면). 순수로는 `follow_blocked` 판정 3까닭.

### W2. 상세를 못 읽으면 그대로 보냄이 스펙에 없음
- `emr/room_hold.py:84-86`. 위 §4. 스펙은 「보내기 직전 KOS 상세를 다시 읽어 … 이면 보내지 않는다」뿐이고 못 읽은 경우는 정하지 않았다. backend 보고도 「근거 없음 · info 로그」라고만 적었다.
- 고칠 방향: planner 가 스펙 「구현 시 정함」에 ⓐ = 보냄(빈 방 틈 회피) · ⓑ = 보냄 또는 지움(다음 회차 다시) 중 하나를 적는다. 코드는 그대로 두거나 ⓑ(`room_assign.auto_hold`)만 `drop(…, "recheck_failed")` 으로 바꾼다. 시험 W1-③.

### W3. unknown 마무리 길은 방 넣기 직전 KOS 를 다시 읽지 않음
- 바로 길(연쇄)은 방 넣기 전에 KOS 를 읽는다(읽기 B). 마무리 길은 `follow_blocked` 가 DAY 사본만 보고 방 넣기 행을 쌓는다. 그 행은 `hold` 표시가 없는 `change-tasks-room` 이라 `_send_one` 의 읽기 A 도 타지 않는다. 그래서 마무리 회차 commit 과 outbox 보내기 사이에 KOS [귀가 대기]가 끼면 귀가 대기 방문의 카드 방에 「방 배정」이 들어간다. 결과는 X38 셋째 줄과 같다(규칙 41 ① 이 다음 회차 완료). 틈의 크기는 회차 commit → 보내기 kick(보통 1초 안 · 보내기가 밀리면 더 길다).
- 스펙 X38 은 「다시 읽기와 보내기 사이(1초 안)」만 남는 틈으로 적었다. 마무리 길은 적지 않았다.
- 고칠 방향(둘 중 하나): (a) `follow_room_assign` 이 hold 행에서 쌓는 방 넣기 행의 확인 조건에도 `hold` 표시를 달아 `_send_one` 읽기 A(`held` 판정은 `ignore` = 그 sequence)를 타게 한다. (b) 스펙 X38 에 「unknown 마무리 길 = 회차 commit 과 보내기 사이」를 남는 틈으로 더한다. 드문 길(만들기 5xx · 6초 넘김)이라 (b)로 충분하다.

## 참고(판정 무관)

1. **방 넣기 4xx 화면**: 응답은 409 `kos_rejected`(실패 토스트)다. 그런데 연쇄가 이미 KOS 상세를 사본에 넣어 카드에는 그 시술이 완료로 보인다(시험 `:241` 주석). 「외부가 이김」을 조금 일찍 보여 줄 뿐 규칙 위반은 아니다. 다만 직원은 「실패 토스트 + 완료된 카드」를 같이 본다 → e2e 에서 화면 확인.
2. **unknown 뒤 늦은 만들기의 토큰**: 완료가 unknown 이면 만들기 행은 마무리까지 기다렸다가 나중 outbox 회차에 **누른 직원 토큰**으로 나간다. 그 사이 토큰이 만료되면 `no_token` 실패 → `failed_holds` 에 잡혀 ⓑ 도 오늘 안 만듦 → 그 방문 KOS 방은 하루 빈 방이다. 원칙(직원 토큰 · 재전송 없음 · X35)대로이지만 드물게 생긴다.
3. **KOS 시술 추가**: 보내기 전 확인 까닭(`step` · `room_moved` · `held`)에 「카드 시술 전부 완료가 아님」이 없다 → 만들고 다음 회차 규칙 41 ⓐ 가 완료(쓰기 2건 헛수고 · 결과는 맞음). 스펙 까닭 목록도 셋뿐이라 지적하지 않는다. 넣으려면 `hold_blocked` 에 `visit.tasks` 의 열린 카드 시술 확인 한 줄이면 된다.
4. **같은 값 두 군데**: `emr/room_hold.py:35` `HOLD_STEPS` 는 `policies.board_rule_values.ROOM_HOLD_STEPS` 의 복사본이다(emr → policies import 경계 때문). 둘이 같다는 시험이 없다 → 한쪽만 바뀌면 조용히 엇갈린다. `assert HOLD_STEPS == ROOM_HOLD_STEPS` 시험 한 줄. 같은 파일 `OPEN_TASK` 는 DONE · CANCELED(닫힌 상태)라 이름이 반대다 → `CLOSED_TASK`.
5. **업체 미지원 로그**: `finish_intent` 는 미지원 업체면 [종료]마다 info 한 줄을 남긴다(`board_room_hold.py:158`). ⓑ 의 「병원마다 한 번」(W2 2차)과 다르다. `UnsupportedVendorError` 는 로그 없이 None 이지만 그때는 완료 쓰기 자체도 못 만든다. 판정 무관.
6. **[종료] 응답 시간**: 가짜 KOS 0.33초 · 실물 = 쓰기 3 + 읽기 4(+ 연쇄 상세가 늦으면 1초씩). 6초 상한에 가깝게 갈 수 있다. 넘으면 직원은 「반영 확인 중」(unknown)을 자주 본다 → e2e 실측이 판정 거리.

## 기존 시험 · 화면 글자 grep

| 이름 · 글자 | 결과 |
|---|---|
| `_queue_simple`(finish 에서 뺌) | 시험에서 부르거나 바꿔치는 곳 0 |
| `"task.finish"` 문자열 | `test_outbox_system_token.py:327` · `test_outbox.py:297` · `test_board_api_transitions.py:59` — 값 그대로라 영향 없음 |
| `FailedToday(` · `.hold` | 반환 모양 그대로 |
| `hold_not_needed` · `hold_stopped` · `finish_holds` | 새 이름 — 코드 · 새 시험만 |
| 화면 글자 | 새 글자 없음 · 「종료」 버튼 · 409 `conflict` · `room_held`(토스트 글자 빈 값) 그대로 |
| 기존 infra 시험 중 마지막 시술 [종료]의 KOS 호출 목록을 단언하는 것 | 「방 배정」 설정이 있는 판 fixture 라면 호출이 늘었을 수 있다 — infra 라 직접 못 돌림 · backend 의 2028 passed 를 근거로 둠 |

## e2e 에서 볼 틈 시나리오

1. **[종료] 실측 시간**(마지막 시술): 응답 시간 · `writeStatus` confirmed 비율 · KOS 방이 「사용 중」에서 한 번도 비지 않는지(KOS 화면 새로고침 연속).
2. **종료 직후(1초 안) KOS [귀가 대기]**: 만들기 안 나감(지운 행 `hold_not_needed:step`) 또는 방 없는 「방 배정」 — 어느 쪽이든 KOS 귀가 대기 방에 「방 배정」이 남지 않는지 · 남으면 10초 안에 완료되는지.
3. **종료 직후 KOS 방 이동**: 완료만 · 다음 회차(10초)에 새 방에 「방 배정」(시스템 계정) · 옛 방이 비는지.
4. **종료 중 다른 기기 DAY [귀가 대기] · 방 옮기기**: 409 `conflict` / `room_held` → 응답 뒤 다시 누르면 성공 · 「방 배정」까지 완료되는지.
5. **종료 직후 KOS 에서 시술 추가**(참고 3): 「방 배정」이 생겼다가 다음 회차에 완료되고 새 시술에 방이 붙는지.
6. **만들기 거절 재현이 되면**(설정 「방 배정」 id 를 잘못 둠 등): [종료] 실패 토스트 · 카드 표시(참고 1) · 그날 ⓑ 가 다시 안 만드는지(X35).
7. **KOS 응답 지연**(6초 넘김): unknown 표시 → 마무리 뒤 방 넣기 → 그 사이 KOS [귀가 대기](W3 틈).
8. **KOS 에서 마지막 시술을 끝냄**(ⓑ 길): 다음 회차에 시스템 계정으로 만들기 · 보내기 직전 확인 로그.
