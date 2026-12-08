# day-room-board backend fix-10 결과 보고 — 점유 · 자동 완료 · 방 넣기 규칙 개정(room-rule-2 1 ~ 8)

## 상태: done

전수 grep(`room_assigns` · `hold_room` · `room_takers` · `move_plan` · 자동 완료 · 관리실 「사용 중」)으로 쓰는 곳을 다 봤다.

| 결정 | 고친 곳 | 무엇 |
|---|---|---|
| ① 점유 = 열린 「방 배정」 | `day/policies/board_room_rules.py:37` `open_room_assigns`(완료 · 취소 아님) · `:41` `hold_room`(열린 것 중 방 있고 카드 방과 다른 첫 행) · `board_rule_context.py` | 점유 띠 · [복귀하기] · 이동 막음 · 「배정됨」(`room_takers`) · 방별 순 ④(`presentation/board_room_view.py` — `hold_room` 그대로 씀) 모두 이 한 판정을 따름 |
| ② 자동 완료 = 카드 방 같은 방의 열린 「방 배정」만 | `day/services/board_room_assign.py:316` | 다른 방(점유 — DAY 점유 이동이 만든 것 포함) · 방 없는 「방 배정」은 열어 둠 → 방이 들어와 카드 방과 같아지는 회차에 완료 · 카드 방 없으면 없음 |
| ③ 방 넣기 = 회차마다 | `board_room_assign.py:99` `_candidates`(열린 「방 배정」 또는 방 없는 안 끝난 시술 · 카드 방 있음) · `:125` `FailedToday`(완료 · 방 따로 — 우리 형식 확인 조건 `status=done` · `room_external_id`) · `:336` | 방 없고 끝나지 · 취소되지 않은 시술 → `change-tasks-room` **카드 방**(앞 판 「방 배정」 방 폴백 없앰) · 완료 없는 회차도 · 같은 거름(반영 대기 · 그 sequence 오늘 실패 · 방문 잠금) · 같은 회차면 한 조작(담당자 → 방 → 완료) · 방만이면 조작 종류 **`task.auto_room`**(새 · `dtos/emr_writes.py` `TASK_AUTO_ROOM_EVENT`) |
| 시스템 출처 | `dtos/emr_writes.py` `SYSTEM_ORIGIN_EVENTS` · `emr/outbox_delivery.py:90` `system_origin` · `services/board_events.py:215` | `task.auto_room` 도 시스템 계정 토큰 · 실패 토스트 없음(막힌 직원 조작만 알림 — F2 그대로) |
| ④ [귀가 대기] | 무변경 | 남은 「방 배정」 전부 완료(점유 풀림) |
| ⑤ [복귀하기] | `day/services/board_rooms.py:214` | 지울 것 = 점유인 **열린** 「방 배정」 |
| ⑥ 관리실 「사용 중」 | `day/queries/reservation_treatments.py:132` | 「방 배정」 쪽 = 열린 것만(완료 · 취소 아님) — `room_takers` 와 같은 원천 · 예약 상세 「방 배정 있음」(`LIVE_ROOM_ASSIGN` 취소 아님)은 그대로 |
| ⑦ KOS 이동 추측 안 함 | ① 로 | 열린 「방 배정」이 없으면 점유 없음 |
| ⑧ 점유 이동 남길 것 | `board_room_rules.py:143` `move_plan` | 지금 방의 **열린** 「방 배정」만 · 없으면(완료뿐) None → 새로 만들어 원래 방에(add-flow-tasks 연쇄 · X3) · 완료된 것은 나머지와 같이 새 방으로 · complete=false 다시 열기 안 씀 |

## 시험

| 무엇 | 시험 |
|---|---|
| ① ⑦ 열린 = 점유 · 완료 · 취소 · 방 없음 = 아님(KOS 시술만 옮김 → 점유 없음 · 실물 E2E 3-3) | `board/test_board_room_view.py::test_점유는_열린_방배정만_완료된_방배정은_점유가_아니다` |
| ⑧ | `…::test_점유_이동은_열린_방배정만_남기고_완료뿐이면_새로_만든다` |
| ① ⑥ 「배정됨」 · ④ 같은 기준 | `…::test_배정됨_방별_순_4_는_열린_점유만` · 귀가 대기 취소 `…::test_귀가_대기_취소로_돌아온_카드는_열린_방배정이면_점유가_다시_보인다` |
| ② 점유 이동 직후 「방 배정」 열린 채(실물 E2E 3-4 · 박선호 A-룸6) — 실제 `run_schedules` 두 회차 | `board/test_board_room_assign_auto.py::test_점유_이동이_만든_방배정은_연쇄_회차에도_다음_회차에도_열어_둔다` |
| ② ⑤ 열어 둔 점유 → [복귀하기] 삭제 순서 | `…::test_복귀하기는_열어_둔_점유_방배정을_완료_풀기_삭제_순서로_지운다` |
| ② 카드 방 것만 완료 · 다른 방 열린 채 | 새 `board/test_board_room_rule_2.py::test_카드_방_방배정만_완료_다른_방_방배정은_열어_둔다` |
| ② ③ 방 없는 「방 배정」 → 방 넣기만 · 방 들어온 회차에 완료(실물 E2E 3-2 · 시연고객06) | `…::test_방_없는_방배정은_건너뛰고_방이_카드_방과_같아지는_회차에_완료와_시술_방` |
| ③ 방 넣기만 회차 · 시스템 토큰 · 반영 대기 · 오늘 실패 건너뜀 | `…::test_방_넣기만_회차는_시스템_토큰_반영_대기와_오늘_실패는_건너뜀` |
| ③ 카드 방 없으면 둘 다 없음 | `board/test_board_kos_assignee.py::test_카드_방이_없으면_방_넣기도_완료도_없다` |
| ⑥ 관리실 「사용 중」 = 열린 것만 | `board/test_board_room_view_api.py::test_관리실_사용_중은_room_takers_와_같은_원천_열린_방배정만` |
| 고친 기대값 | 위 이름 바뀐 시험들 · `test_칸_안은_…`(④ = 열린 「방 배정」) |

## 검증

- `./scripts/test.sh -q backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications` — 894 passed + 1 고친 뒤 통과 · `backend/tests/architecture backend/tests/devtools backend/tests/day/web` + `test_board_room_view.py` — **812 passed**.
- `ruff` · `mypy`(669 files) 통과 · `./scripts/check.sh --static` **exit 0**. migration 없음 · 새 KOS 명령 없음.

## 주의

- 새 조작 종류 `task.auto_room`(이름은 구현 · planner 스펙에 올릴 것).
- 방 넣기는 이제 「방 배정」이 완료돼 있어도 방 없는 시술이 생기면 회차마다 돈다(시술 대기 이후 · 카드 방 있음) — 방 이동 등 반영 대기 중엔 건너뜀.
