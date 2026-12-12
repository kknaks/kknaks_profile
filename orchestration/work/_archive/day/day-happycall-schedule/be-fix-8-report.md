# day-happycall-schedule — backend 고침 8 결과 보고 (해피콜 생성 = 귀가 completed 때만)

## 상태: done — 코드 · 주석 · 시험 반영 · 로컬 DB 쓰기 없음 · 스택 손 안 댐

## 구현
- `backend/day/emr/sync_happycall.py` — `DISCHARGE_STEPS = {COMPLETED}`(귀가 대기 `procedure_done` 뺌). `flow_change`: `completed` 로 처음 = 생성 · `completed` 에서 벗어남 = 되돌림(체크 안 된 줄 지움). 모듈 머리글 · `flow_change` · `on_discharge` 독스트링 고침.
- 입구 ② (`backend/day/services/board_tasks.py` `home()` · `backend/day/services/board_home.py` `undo_home()`): 무조건 `on_discharge` / `drop_unsent` 를 부르던 것을 같은 판정 `on_flow(앞 단계, 뒤 단계)` 로 바꿈. 이제 판정 기준은 `flow_change` 한 곳 → [귀가 대기] 는 줄 안 만듦 · [귀가 대기 취소] 는 줄 안 지움(귀가 대기 ↔ 앞 단계 = 귀가 바뀜 없음). `board_home.py` 의 쓰지 않게 된 `HappycallKind` import 뺌.
- 입구 ① (`sync_schedules._happycall` → `on_flow`) · ③ (`happycall_settle` → `replay` → `on_flow`) 는 코드 변경 없이 새 기준을 따름. `happycall_settle.py` 머리글의 「[귀가 대기] 줄」·`procedure_done` 문구를 귀가(`completed`)로 고치고 줄 맞춤.
- 판정 원천(그날 `done` 시술)은 그대로.
- 정형 검증 영수증 묶인 파일(`write_stage.py` · `write_settle` · `write_confirm` · `outbox_delivery` · `board_transactions.py` 등) 안 고침. `board_tasks.py` · `board_home.py` · `sync_happycall.py` · `happycall_settle.py` 는 source-map 밖(확인).

## 시험
- `test_happycall_rules.py` — 귀가 단계 판정 표: 귀가 대기로 = None · 귀가 대기→귀가 완료 = discharge · 귀가 대기 취소 = None · 귀가 완료→귀가 대기 = undo 등.
- `test_happycall_db.py` — 귀가 대기 = 줄 0 확인 뒤 completed 로 생성 · 멱등 · completed 에서 벗어남 = 체크 안 된 줄만 지움 / 입구 ③ 재생 completed · 벗어남 / **새 `test_강제_귀가_시술_취소는_줄_0_고침_8`**(시술 취소 → completed = 줄 0).
- `test_happycall_sync_wiring.py` — 입구 ① KOS 사본 단계를 `COMPLETED` 로.
- `test_happycall_board_wiring.py` — R1: 연결 없는 병원 [귀가 대기] = 줄 0 · 있던 줄은 [귀가 대기 취소] 뒤에도 남음. R2: 실제 worker 확인 길(KOS 귀가 대기로 확인) = confirmed · 줄 0. (KOS 다시 읽기가 `completed` 면 DAY 가 쓴 `procedure_done` 과 달라 확인이 unknown 이 됨 — 그래서 귀가 완료 생성은 ① 동기화 길 시험이 지킨다.)

## 검증(직렬 · `scripts/test.sh --workers 1`)
- test_happycall_rules **23 passed** · test_happycall_db **13 passed** · test_happycall_sync_wiring **3 passed** · test_happycall_board_wiring **2 passed**
- home · undo_home 을 지나는 판 시험(test_board_feedback_service · test_board_api_transitions · test_board_room_assign_auto) **54 passed**
- ruff format · ruff check · mypy(바꾼 8 파일) 통과

## 주의
- 이제 DAY 화면 조작으로는 해피콜이 생기지 않는다 — 줄은 KOS 의 귀가 완료(`completed`)가 동기화(입구 ①)로 들어올 때 생긴다. 연결 없는 병원은 귀가 완료 단계로 가는 DAY 조작이 없어 해피콜 줄이 생기지 않음(스펙 쪽 확인 필요할 수 있음).
- 귀가 대기 취소는 이제 해피콜 줄을 지우지 않는다(귀가 완료에서 벗어날 때만).
