# backend — 예약 상세 「관리실 바꾸기」 = 시술 현황 [이동]과 같은 쓰기 결과 보고

- 워크트리 `day-room-settings` · HEAD `66fa09c1` 위 미커밋 · 스택(11240) 안 건드림 · 원인 = `qa-hb-1-report.md` §3-3

## 상태: done

## 1. 수행
- 새 `backend/day/services/room_moves.py` — 공용 한 벌: `every_task(session, visit_id)`(그 방문의 KOS 취소 아닌 작업 전부 · `sort_order` → sequence · 「방 배정」 표시) · `apply_move(session, visit_id, task_ids, room_id)`(작업 방 + 방문 방 · 쓰기 단계 savepoint 안이면 `confirmed` 때 반영).
- `services/board_rooms.room_move`(시술 현황 [이동] · [점유 이동]) — DAY 값 반영을 `room_moves.apply_move` 로(동작 무변화 · 옮길 줄은 지금처럼 `move_plan`).
- `services/reservation_care_writes.set_room`(PUT …/room · 상담 대기) — 옮길 줄 = `every_task` = 이동 「전부」(`move_plan("all")`)와 같은 줄(「방 배정」 + 시술 줄 · 완료 포함 · KOS 취소 뺌) → `change-tasks-room`(새 방) 한 건 · 「방 배정」이 하나도 없으면 지금처럼 `add-flow-tasks` 로 만들어 그 방에(B20) · DAY 값 = `apply_move`(확인 때). 같은 큐 종류(`call`) · 같은 확인(일정 상세) · 같은 반영 대기 가드(`writable_visit` 409). 쓰지 않게 된 상수 `LIVE_ROOM_ASSIGN` 삭제.

## 2. 지시와 다르게 한 곳
- 지시 「열린 줄(끝난 줄 제외)」 ↔ 시술 현황 [이동] 실제 코드(`move_plan("all")` · 규칙 28)는 **완료 줄까지** 옮긴다. 「[이동]과 같은 쓰기 · 같은 코드 한 벌」을 따라 **완료 포함**으로 했다(옛 `set_room` 도 완료된 「방 배정」을 옮겼음). 이유: 완료 줄만 옛 방에 남으면, 열린 시술 줄이 없는 방문에서 동기화 카드 방(`card_room_of` — 방 붙은 작업 중 가장 늦게 배정된 것)이 다시 옛 방을 고를 수 있다. 「끝난 줄 제외」가 맞다면 `every_task` 한 줄(상태 조건)만 바꾸면 된다 — 확인 부탁.

## 3. 접수 때 첫 배정(`consultation_waiting`) 확인 — 고치지 않음
- 접수 → 상담 대기 첫 관리실 = 「방 배정」 작업을 **새로 만들기만**(`add-flow-tasks`) · 시술 줄 방은 건드리지 않는다. 실제 접수 고객은 시술 줄에 방이 없어 `card_room_of` 후보가 없고 → 「방 배정」 방이 카드 방으로 유지된다(§3-3 끝 문단과 같음). 시술 줄에 이미 방이 있는 접수 방문(목데이터처럼)이면 같은 되돌림이 날 수 있다 — 바꾸려면 같은 `room_moves` 로 한 줄. 이번엔 지시 범위(관리실 바꾸기)만 고쳤다.

## 4. 검증
| 명령 | 결과 |
|---|---|
| `./scripts/test.sh` `tests/day/board` 전부 + `emr/test_room_move_*` · `test_call_overtaken*` · `test_memo_version_check` · `test_write_confirm_schedule` · `web/test_board_page_rendering` · `web/test_reservation_detail_stages_screen` + 새 시험 | 719 passed · 1 failed(새 시험이 서비스의 `IS NOT` enum SQL 버그를 잡음) → 고친 뒤 그 파일 · `test_board_room_api` · 상세 화면 시험 35 passed · 1 failed(시험의 「확인 전」 단언 — 시험 kick 가짜가 바로 확인 → `kos_hold` 로 고침) → 최종 `test_board_room_view_api.py` **5 passed** |
| `uv run mypy`(930) · `ruff check backend` · `ruff format --check` | 통과 |

시험:
- `board/test_board_room_view_api.py::test_상담_대기_관리실_바꾸기는_이동과_같이_작업_전부를_옮기고_새로_만들지_않는다`(고침 · infra) — 시술 줄 1 ~ 3 옛 방 + 완료 「방 배정」 4 + KOS 취소 9 인 상담 대기 방문 → 쓰기 한 건 `change-tasks-room` `sequences [1, 2, 3, 4]`(9 뺌) · 확인 전 방문 방 그대로 · 확인 뒤 방문 방 · 작업 1 ~ 4 방 = 새 방(9 는 옛 방).
- 새 `emr/test_room_move_card_room_rules.py`(순수 2) — 동기화 카드 방 규칙(`card_room_of`): 「방 배정」만 옮긴 KOS 상태 = 옛 방(§3-3 재현) · 작업 전부 옮긴 KOS 상태 = 새 방(동기화 한 회차 돌아도 유지).
- 「동기화 한 회차」는 실제 `apply_schedules` 대신 그 안의 카드 방 판정(`card_room_of`)을 KOS 다시 읽기 모양으로 시험했다(KOS 쓰기 · 스택 금지).

## 5. 2차 — 첫 배정도 이동(코디 처분: §2 완료 포함 그대로 · §3 고침)
- `services/reservation_care_writes.consultation_waiting`(접수 → 상담 대기 첫 관리실): **시술 줄에 방이 이미 있으면**(「방 배정」 아닌 작업 중 방 있는 것 하나라도) 그 방문의 작업 전부(KOS 취소 뺌 · 완료 포함 — `room_moves.every_task`)를 새 방으로 옮기는 `change-tasks-room` 을 **「방 배정」 만들기(`add-flow-tasks` · 그 뒤 단계 · 상담) 앞에** 쌓는다 · DAY 값 = `room_moves.apply_move`(확인 때). 시술 줄에 방이 없으면 지금 그대로(「방 배정」 만들기만 — 실제 접수 고객).
- 「방 배정」 없으면 만들고 같이 옮김 = 만들기 쓰기가 새 「방 배정」을 그 방에 둔다(전부 옮기기 + 만들기 두 건 · 같은 방문 순서 키 · 같은 이벤트 → 확인 · 실패가 한 묶음).
- `room_moves.every_task` 가 지금 방도 돌려줌(4칸) — `set_room` 쪽 풀기만 맞춤.
- 새 시험 `tests/day/board/test_first_room_move.py`(infra 1) — 시술 줄 1 ~ 3 옛 방인 접수 방문 → 쓰기 순서 `change-tasks-room`(sequences [1, 2, 3] · 새 방) → `add-flow-tasks` · 확인 전 방문 방 그대로 · 확인 뒤 방문 · 작업 방 전부 새 방. **1 passed**.
- 회귀: `tests/day/board` 전부 + 예약 상세 · 예약 현황 화면 · `emr/test_room_move_*` = 687 passed · 3 failed(`test_board_loop2` C31 · `test_board_loop3` C34 · `test_board_photo_import` — 이번 변경과 무관한 사진 · 동기화 시험) → 그 셋만 다시 돌림 **31 passed**(긴 회차에서만 흔들림 · 지난 회차(be-hb-2 1차)엔 통과). mypy(931) · ruff · format 통과.
