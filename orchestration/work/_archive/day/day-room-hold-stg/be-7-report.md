# be-7 보고 — 검수 3차 WARN 고침(틈은 코드로) · 미커밋

대상: 6차 미커밋 위에 이어서. 커밋하지 않음.

## 고친 것

| 검수 | 고침 | 코드 |
|---|---|---|
| **W3 (a)** | `follow_room_assign` 이 점유 유지 만들기(`room_assign_added.hold`)에 잇는 카드 방 넣기 행에 표시를 단다: `expect.hold_follow = {room, etcTaskId, schedule, roomId, sequence, taskIds}`. 이 행은 **어느 길로 쌓였든**(바로 연쇄 · unknown 마무리 · 일정 회차 확인) `_send_one` 의 보내기 직전 KOS 상세 확인(읽기 A)을 탄다. `held` 판정의 `ignore` = 그 sequence. 연쇄 안의 따로 읽기(읽기 B · 6차 `hold_stopped`)는 없앴다. 방 넣기도 읽기 A 를 타서 KOS 호출 수는 그대로다(7). 지운 방 넣기는 그 조작 stage 에서 새 「방 배정」의 방 바꾸기를 빼는 훅(`room_hold.on_drop` → `board_room_hold.forget_room` → `write_stage.drop_changes`)을 둔다. 그래서 보내지 않은 방 넣기가 DAY 사본에 방을 두지 않는다(원칙 ④). | `services/board_rooms.py` `follow_room_assign` · `emr/room_hold.py` `hold_of` · `on_drop` · `drop` · `services/board_room_hold.py` `forget_room` · `services/write_stage.py` `drop_changes` · `services/emr_sync.py`(훅 등록 · 읽기 B 제거) · `emr/outbox_persistence.py` `HOLD_FOLLOW` · `emr/outbox_rules.py`(`expect_met` · `touched` 가 `hold_follow` 를 확인 조건으로 보지 않음) |
| **참고 3** | `hold_blocked` 까닭에 `open_task` 를 더했다. 「방 배정」 · KOS 취소를 뺀 작업 중 `done` 아닌 것이 있으면 보내지 않는다(KOS 시술 추가). 까닭 순서 = `visit_missing` → `step` → `open_task` → `room_moved` → `held`. | `emr/room_hold.py` |
| **W2** | 상세 읽기 실패 → `recheck` 가 `recheck_failed` 를 돌려준다. `_send_one` 이 출처로 가른다: ⓐ(시스템 출처 아님 = `task.finish` 이어 쓰기)는 **보냄**, ⓑ(`room_assign.auto_hold` · 시스템 출처)는 `drop(…, "recheck_failed")`(실패 아님 · 다음 회차가 다시 판정). | `emr/outbox_delivery.py` · `emr/room_hold.py` |
| **참고 4** | `OPEN_TASK` → `CLOSED_TASK` · 시험 `HOLD_STEPS == ROOM_HOLD_STEPS`. | `emr/room_hold.py` · 시험 |
| ⑤ 순수 | `follow_blocked` 의 판정을 순수 `policies.board_rule_values.hold_follow_reason(step, room_now, card, held)`(`step` · `room_moved` · `held`)로 뺐다. `follow_blocked` 는 DB 읽기 + 이 함수. | `policies/board_rule_values.py` · `services/board_room_hold.py` |

## W1 시험(새 9건 · `test_board_room_hold_finish.py` 25건)

| # | 시험 | 확인 |
|---|---|---|
| ① | `test_만들기_뒤_방넣기_전에_KOS_가_바뀌면_방넣기를_보내지_않는다[home/moved]` — `HoldKos.after["add-flow-tasks"]` 훅 | `change-tasks-room` 안 보냄 · 지운 행 `hold_not_needed:step`/`room_moved` · [종료] 200 confirmed · KOS 방 없는 열린 「방 배정」 · **DAY 사본도 방 없음(stage 뺌)** · 다음 회차 ⓑ = 귀가 0 · 방 이동 1 |
| ② | `test_만들기_unknown_뒤_마무리_길에서도_방넣기는_보내기_직전_확인` — 만들기 503(KOS 엔 들어감) | 응답 unknown → KOS 귀가 대기 → worker 마무리(`settle_unknown` → `follow_room_assign` 이 `hold_follow` 행 쌓음) → 보내기 직전 `step` 으로 지움 · 남은 행 전부 confirmed |
| ③ | `test_상세를_못_읽으면_종료_이어_쓰기는_보낸다` · `test_상세를_못_읽으면_동기화_만들기는_지운다` | ⓐ 보냄(완료 · 만들기 · 방 넣기) · ⓑ `hold_not_needed:recheck_failed` · 다음 회차 다시 쌓음(1) |
| ④ | `test_종료_직후_KOS_에서_시술이_추가되면_만들기를_보내지_않는다` | `open_task` · [종료] 200 |
| ⑤ | `test_방넣기_전_DAY_사본_까닭` | 순수 3까닭 + None |
| 참고 3 · 4 | `test_열린_카드_시술이_있으면_open_task` · `test_emr_의_만들기_단계는_정책_값과_같다` | 순수 |

`HoldKos` 에 더한 것: `after`(KOS 반영 뒤 훅) · `fail_after`(반영됐는데 응답 5xx) · `detail_fail`(몇 번째 상세 읽기 실패).

## 전수 grep(코드 이름 + 화면 글자)

| 이름 | 쓰는 곳 | 판정 |
|---|---|---|
| `HOLD_FOLLOW` / `"hold_follow"`(새 · 처음 이름 `hold_room` 은 기존 정책 함수 `hold_room` 과 헷갈려 바꿈) | outbox_persistence · outbox(재노출) · outbox_rules(`expect_met` · `touched` 건너뜀) · room_hold · board_rooms · board_room_hold | expect 키를 도는 곳 = `outbox_rules.expect_met` · `touched`(둘 다 건너뜀) · `sync_tasks.guard_of`(부르는 곳 0 · 죽은 코드 · 영향 없음) |
| `hold_stopped` | 0 — 없앰 | 6차 연쇄 결과 이름 · 시험 · 코드에 남은 것 없음 |
| `OPEN_TASK` | `reservation_care_writes.py`(다른 상수 · 무관) · room_hold 에서는 없앰 | — |
| `CLOSED_TASK` · `RECHECK_FAILED` · `on_drop` · `forget_room` · `drop_changes` · `hold_follow_reason` · `hold_of` | 새 이름 — 정의 · 부르는 곳 · 새 시험만 | — |
| `open_task` 글자 | room_hold(까닭) · 다른 모듈의 지역 변수 `open_tasks`(무관) | — |
| `follow_blocked` | board_rooms(부름) · board_room_hold(정의) | 반환 모양 그대로(bool) |
| `room_hold.recheck` | outbox_delivery 하나(연쇄 쪽 부름 없앰) | 시그니처 = `(adapter, op, now)` · `ignore` 는 표시의 `sequence` |
| 화면 글자(templates · presentation · static · app) | `hold_not_needed` · `open_task` · `recheck_failed` 0건 | 화면 · 문구 · API 모양 그대로 |

## 검증
- **mypy 저장소 전체**(pyproject 설정) 861 파일 0 · `ruff check backend scripts` 통과 · `ruff format --check backend scripts` 904 그대로.
- board + web + emr + notifications + architecture **1924 passed**(이름 바꾸기 전 실행). 이름 바꾼 뒤 hold_finish · hold · room_chain · emr room_move_chain · outbox **71 passed**.
- 전체 check.sh 안 돌림.

## 남는 틈(코드로 못 닫는 것)
- 읽기 A 와 실제 보내기 사이(1초 안)의 KOS 조작 — 스펙 X38 이 받아들인 틈. 방 넣기도 이제 같은 틈 하나뿐이다(마무리 길 포함).
- 6차 보고의 e2e 항목 그대로: 실측 시간 · OQ-122.
