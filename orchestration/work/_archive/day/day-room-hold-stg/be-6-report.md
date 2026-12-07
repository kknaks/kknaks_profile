# [backend] 6차 — [종료] 조작에서 바로 「방 배정」(개정 ㊱ 고침 1) · 미커밋

## 먼저 확인한 것 — 바로 확인 길은 이미 있다
- 화면 조작은 커밋 → `outbox_kick.send_now` → worker `emr_sync.run_outbox` → 요청은 `write_results.wait`(6초 · event 단위 종합).
- `send_pending` 은 **같은 조작(event)의 행을 확인을 기다리지 않고 이어 보낸다**. `add-flow-tasks` 2xx → `report.room_assign_sent` → **`_chain_room_assign`**(상세 1초 × 7 · 새 sequence → `confirm_room_assign_added` → `follow_room_assign` 이 같은 event 로 `change-tasks-room` 쌓고 바로 보냄) → `confirm_sent` 가 완료 · 방 넣기를 바로 다시 읽기. 점유 이동이 쓰는 길 그대로 — 다음 일정 회차의 `outbox.confirm` 을 기다리지 않는다.
- 그래서 ⓐ = [종료] 조작에 만들기 intent 를 하나 더 얹으면 끝(새 전송 길 없음).

## 바꾼 것
| 파일 | 내용 |
|---|---|
| `services/board_tasks.py` `finish` | `_queue_simple` → `_queue` 직접. `finish_holds` 참이면 `board_room_hold.finish_intent` 를 같은 조작에 덧붙임(같은 event · 같은 순서 키 · 누른 직원 sender/토큰). event 종류 = `TASK_FINISH_EVENT`("task.finish" 그대로) |
| `policies/board_rule_values.py` | 순수 `finish_holds(step, card_room, tasks, finishing)` — 시술 대기·진행 ∧ 카드 방 ∧ 이 종료로 카드 시술 전부 완료 ∧ 카드 방 열린 「방 배정」 없음 |
| `services/board_room_hold.py` | `finish_intent`(업체 지원 · 설정 id · 카드 방 외부 id · 이름 없으면 None = 완료만) · `follow_blocked`(방 넣기 전 DAY 사본 확인) · `failed_holds`(오늘 만들기 실패 — 출처 무관) · `hold_intent` 에 `hold=True` |
| `dtos/emr_writes.py` · `emr/kos/writes.py` | `AddRoomAssignWriteData.hold` · 확인 조건 `room_assign_added.hold = true` · `TASK_FINISH_EVENT` |
| `emr/room_hold.py`(새) | 순수 `hold_blocked(want, visit, ignore)` — 까닭 `step`(시술 대기·진행 아님) · `room_moved`(카드 방 ≠ 만들 방) · `held`(카드 방 열린 「방 배정」) · `visit_missing` / `recheck`(KOS `get-schedule-detail`) / `drop` |
| `emr/outbox_delivery.py` `_send_one` | hold 행은 **보내기 직전 KOS 상세 다시 읽기** → 까닭 있으면 보내지 않음(ⓐ · ⓑ 공통) |
| `services/emr_sync.py` `_chain_room_assign` | 만들기 확인 뒤 방 넣기 전 같은 KOS 확인(`ignore` = 방금 만든 sequence) → `hold_stopped`(만들기만 확인 · 방 넣기 안 쌓음) |
| `services/board_rooms.py` `follow_room_assign` | hold 행이면 `follow_blocked`(일정 회차 · unknown 마무리 길 — 방금 KOS 값으로 맞춘 사본) |
| `services/board_room_assign.py` `_failed_today` | `hold` = `failed_holds`(auto_hold 실패 전부 + task.finish 의 만들기 · 잇는 방 넣기 실패 · `blocked` · 완료 실패 제외) |

## 구현 시 정함(스펙 「구현 시 정함」)
- **보내지 않은 만들기 큐 행 = soft delete**(`deleted_at` · `last_error = hold_not_needed:<까닭>` · status 는 pending 그대로). 실패 아님 → `wait` · `apply_stages` 는 지운 행을 안 보므로 [종료]는 완료만으로 `confirmed` · 오늘 만들기 실패로 안 셈 → 다음 회차 ⓑ 가 지금 상태로 판정(X39).
- ⓐ 「앞 쓰기 확인 다시 읽기에서 판정」 → **만들기 보내기 직전 별도 상세 읽기**로 구현(완료 2xx 뒤 · 틈 = 읽기와 보내기 사이).
- 상세를 못 읽으면(EmrError) 그대로 보냄(근거 없음 · info 로그).
- ⓑ 거름 「오늘 만들기 실패」에서 `blocked`(앞 완료 4xx 로 막힌 만들기)는 뺌 — 보낸 적 없는 행.
- 방 넣기 4xx 경우: 응답 409 `kos_rejected`(조작 실패) · 단 연쇄가 이미 KOS 상세(완료 들어감)를 사본에 넣어 DAY 작업은 done 으로 보임 = 「외부가 이김」. 만들기 4xx 면 DAY 값 그대로.

## 실측(가짜 KOS · 시험 `test_마지막_시술_종료는…`)
- [종료] 요청 전체 0.33초 · KOS 호출 7번: `change-tasks-complete` → detail(보내기 전 확인) → `add-flow-tasks` → detail(연쇄 sequence) → detail(방 넣기 전 확인) → `change-tasks-room` → detail(완료 · 방 넣기 확인).
- 실물 = 쓰기 3 + 읽기 4 왕복. KOS 상세에 새 sequence 가 늦게 보이면 1초씩 더함. 6초 넘으면 `unknown` 규칙 그대로 → e2e 실측 필요.

## 전수 grep(코드 이름 + 화면 글자)
| 이름 · 글자 | 쓰는 곳 | 판정 |
|---|---|---|
| `"task.finish"` / `TASK_FINISH_EVENT` | board_tasks · board_room_hold · tests(emr/test_outbox_system_token · test_outbox · board/test_board_api_transitions) | 값 그대로 — 영향 없음 |
| `board.finish` 호출 | routers/board.py:571(웹) · api(같은 서비스) · 템플릿 `board_parts.html:108` 「종료」 | 화면 · 문구 · API 모양 그대로(응답 최대 6초 = 규칙 21) |
| `AddRoomAssignWriteData(` | board_rooms · reservation_care_writes · board_room_hold · tests(emr/test_room_move_chain · test_kos_board_contract) | `hold` 기본 False — 다른 곳 확인 조건 모양 그대로 |
| `room_assign_added` 읽는 곳 | outbox_rules(added_room_assign · expect_met — 키 단위로 읽음 · `hold` 무시) · sync_tasks · outbox_delivery · outbox_confirmation · queries/board(「만드는 중」 `room_assign_creating` → [종료] 반영 중 방 이동 409 `room_held` = X29) · queries/reservation_treatments(PROCEDURE_WAITING_EVENT 만) · board_rooms | 영향 없음 / X29 대로 |
| `FailedToday` · `_failed_today` · `.hold` | board_room_assign · test_board_room_rule_2 · test_board_room_assign_auto(monkeypatch `_failed_today`) | 반환 모양 그대로 |
| 연쇄 결과 이름(`follow_sent` …) · 새 `hold_stopped` · counts 새 키 `hold_not_needed` | tests 의 `counts["chain"] == {...}` 는 점유 이동만 | 영향 없음 |

## 시험
- 새 `backend/tests/day/board/test_board_room_hold_finish.py` 16건: ⓐ 성공(응답 전 확인 · 직원 토큰 · 같은 event/순서 키 · 같은/다음 회차 ⓑ 0) · 이미 열림 · 남은 시술 · 4xx(만들기 · 방 넣기 → 409 · 재전송 없음 · ⓑ 안 보냄 = X35) · 5xx unknown · 진행 중 [귀가 대기] 409 `conflict` 뒤 200 · X38(KOS 귀가 대기 → 안 보냄) · X39(KOS 방 이동 → 완료만 · 다음 회차 ⓑ 새 방) · ⓑ 보내기 직전 home/moved/held → 안 보냄 · ⓑ 그대로면 시스템 토큰으로 만들기+방 넣기 · 순수 3건.
- 검증: mypy 저장소 전체 861 파일 0 · ruff check backend scripts · format --check 통과 · board+web+emr+deploy+notifications+architecture 2028 passed. 전체 check.sh 안 돌림.

## 남은 것
- e2e(실물 KOS): [종료] 실측 시간 · OQ-122(KOS 가 완료 때 단계를 스스로 귀가 대기로 바꾸면 ⓐ 는 `step` 으로 안 만듦) · X29/X38/X39 틈.
- 스펙 문구와 다른 점 없음 — 「구현 시 정함」 둘(큐 행 처리 · 판정 방법)은 위 결정.
