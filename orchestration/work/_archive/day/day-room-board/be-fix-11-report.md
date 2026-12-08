# day-room-board backend fix-11 결과 보고 — 코드 검수 r7(W1 시험 · W2 · L1 ~ L6)

## 상태: done

| ID | 고친 곳 | 무엇 | 시험 |
|---|---|---|---|
| W1(결정 ⑨ — 규칙 그대로 · 시험 고정) ⓐ | 코드 무변경 | 카드 방 = 시술실 · 「방 배정」 = 룸(열린 채) → 점유 띠 · [복귀하기] · 회차 3번 돌아도 완료 없음 | `tests/day/board/test_board_room_rule_2.py::test_방배정_룸_시술_시술실이면_열린_채_점유로_보이고_자동_완료_안_함` |
| W1 ⓑ | 〃 | 「방 배정」 열린 채 KOS 가 시술만 r2 로 옮김(실제 `run_schedules` 두 회차 · 카드 방 r2) → 자동 완료 없음 · `holdRoom` = 원래 방 | `…::test_방배정이_열린_채_KOS_가_시술만_옮기면_점유로_보이고_자동_완료_안_함` |
| W2 | `tests/day/board/test_board_room_view.py:228` | docstring · 주석을 「완료 · 취소된 뒤 KOS 에서 시술만 옮긴 경우」로 좁히고 열린 채 경우(⑨)는 위 시험으로 가리킴 | — |
| L1 | `day/policies/board_room_rules.py:61` `room_takers` docstring | 「살아 있는」 → 「열린」(결정 ① ⑥) | — |
| L2 | `day/services/board_room_assign.py:59` `ROOM_KIND` · `:313` | 지원 질의 완료 · 방 넣기 따로 — 완료 미지원이면 방 넣기만 · 방 넣기 미지원이면 완료만 · 둘 다 미지원이면 그대로 안내 한 번 후 0 | `…::test_완료를_지원하지_않으면_방_넣기만_방_넣기를_지원하지_않으면_완료만` |
| L3 | `board_room_assign.py:90` `_warn_no_room_ref` · `:434` | 카드 방 외부 id 없음 = 같은 병원 1시간에 warning 한 줄 · 그 사이 debug(N3 꼴) · 완료는 그대로 나감 | `…::test_카드_방_외부_id_가_없으면_방_넣기를_빼고_경고는_1시간에_한_번` |
| L4 | `test_board_room_rule_2.py:65` · `test_board_room_assign_auto.py` `schedules_round(rooms=, card=)` | 시연고객06 시험을 실제 일정 회차로 — KOS 응답 「방 배정」 · 시술 방 없음 → 방 넣기만 → 다음 회차 KOS 응답에 방이 들어오면 담당자 → 완료(DB 직접 갱신 흉내 없앰) | `…::test_방_없는_방배정은_건너뛰고_방이_카드_방과_같아지는_회차에_완료와_시술_방` |
| L5 | `board_room_assign.py:127` `_candidates` | 후보 쿼리가 (방문 · sequence · 「방 배정」 여부)를 읽고 그 방문의 오늘 실패를 한 번 조회 → 남은 작업이 전부 오늘 실패 sequence 뿐인 방문은 잠그기 전 뺌(`FailedToday` 를 같이 돌려줌 · 루프는 그대로 다시 거름) | `…::test_오늘_실패만_남은_방문은_후보에서_빼고_요약은_완료_방_실패를_따로` |
| L6 | `board_room_assign.py:352` · 요약 로그 | `failed_today` → `failed_complete` · `failed_room` | 위 시험(요약 `failed_complete=0 failed_room=3`) |

시험 도우미: `test_board_room_view_api.py` `add_room_task` 가 만든 작업 id 를 돌려줌(기존 호출 무영향).

## 검증

- `./scripts/test.sh -q backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications backend/tests/architecture backend/tests/devtools` — **1435 passed**.
- `ruff` · `mypy`(669 files) 통과 · `./scripts/check.sh --static` **exit 0**. migration 없음 · 새 KOS 명령 없음.

## 주의

- L2 로 완료 미지원 · 방 넣기 지원 업체가 생기면 그 병원은 방 넣기만 돈다(지금 KOS 는 둘 다 지원 · Vegas 는 계획기 없음 → 그대로 0).
- S1(스펙 폴백 문장)은 planner 몫 — 손대지 않음.
