# backend — hb-fix-5 ③(고객 카드 3줄 방 글자 = 도면 방과 같은 원천) 결과 보고

- 워크트리 `day-room-settings` · HEAD `6db3e4c8` 위 미커밋 · 스택 안 건드림 · 화면 파일 안 만짐(워크트리의 라우터 · 템플릿 · day.js 는 frontend 작업분)

## 상태: done (서버)

## 1. 수행
- 새 순수 판정 `policies/room_seating.py` — `seats(visits, rooms) -> {방문: 그려지는 방}`(+ `layout_rooms(layout)` 설정 도면 → 방 목록) · 값 `dtos/room_seating.py`(`SeatRoomData` · `SeatVisitData`). 규칙은 원내 현황 도면 그대로:
  - 혼합 · 타입 없음(지운 타입 포함) 방에 앉은 고객 = 카드 방 ∧ `ROOM_TAKEN_STEPS` · 그 방이 비활성이면 어디에도 없음.
  - 그 밖(방 없음 · 귀가 대기 · 직원 / 고객 타입 방 · 목록 밖 방) = 그 단계를 받는 **놓인** 고객 방 중 구역 순서 → 방 순서 첫 방(N4) · 없으면 없음.
- 원내 현황(`policies/hospital_board.py`): 도면 방 칸 · 포커스 · 카드 글자가 모두 이 판정 하나. 옛 `_customer_rooms` · 혼합 칸 판정을 걷어 내고 `seats` 를 씀. 고객 탭 카드(`_focus`)가 `room_title` · `room_id` · `room_zone_id` 셋을 그려진 방으로 채움(없으면 셋 다 None).
- 예약 현황 「원내 현황」 탭(같은 조각): `services/reservations.board_view` 가 새 `queries.reservation_inhouse.seat_rooms`(쿼리 1 · 원내 방문 있을 때만)로 방 목록을 읽어 `inhouse(..., seat_rooms=)` 에 넘김 → 같은 판정으로 방 글자 · id · 구역. 재료로 방문 카드 방 `visit.room_id` 칸을 `ReservationVisitRowData` · `InhouseVisitRowData` 에 다시 더함(조회 두 곳 · 칸만 · 쿼리 수 그대로).
- `inhouse()` 의 `seat_rooms` 는 키워드 · 기본 None = 지금처럼(카드 방 이름 · id 없음).

결과(QA 사례):
| 고객 | 방 글자 · 포커스 |
|---|---|
| 귀가 대기(옛 혼합 방 A-룸6) | 「접수대기」(그 단계를 받는 첫 고객 방) |
| 방 없는 접수 | 「접수대기」 → 화면 「예약 시각 / 접수대기」 |
| 방 있는 접수(혼합 방) | 그 방 → 「예약 시각 / 방」 |
| 비활성 방 · 받는 고객 방 없음 | 빈칸(None) · 포커스 반응 없음 |

## 2. 검증
| 명령 | 결과 |
|---|---|
| `PYTHONPATH=backend:. uv run pytest -m "not infra" backend/tests/day backend/tests/architecture` | **2282 passed** |
| `./scripts/test.sh`(격리 인프라) 1차 `test_reservation_inhouse_queries` · `test_hospital_board_db` · `test_agency_day_summary` · `board/test_reservation_app_displays` · `board/test_reservation_chain_fix10` | 32 passed · 1 failed(W2-4 쿼리 수 — 아래) → 고친 뒤 `test_reservation_inhouse_queries` · `test_reservation_queries` · `test_hospital_board_db` **15 passed** |
| `ruff check backend scripts`(전체 · 제외 없음) · `ruff format --check` · `mypy`(940) · `taut audit` 완전 · `taut check` 완전 · 진단 0 | 통과 |

새 · 고친 시험:
- 새 `tests/day/test_room_seating_rules.py`(순수 2) — 앉히기 판정(혼합 · 귀가 대기 · 방 없는 접수 · 비활성 · 직원 방 · 받는 방 없음) · 예약 현황 조각 dict 방 글자 · id · 구역(옛 호출 = 지금처럼).
- `test_hospital_board_rules.py` W2 시험에 카드 방 글자 단언 더함.
- `test_reservation_inhouse_queries.py`(infra) 새 `test_hb_fix_5_카드_방_글자는_도면에_그려진_방` — 실제 DB 로 귀가 대기 · 방 없는 접수 · 방 있는 접수 · 비활성 방.
- 같은 파일 W2-4 쿼리 수 23 → **24** · 18 → **19**(앉히기 방 1 · 원내 방문 있을 때 · 방문 수와 무관 — 주석에 이유).

## 3. frontend 계약
- 고객 카드 dict(원내 현황 · 예약 현황 같은 조각) `room_title` = 도면에 그려진 방 이름 · 없으면 None. `room_id` · `room_zone_id` 도 같은 방.
- 3줄: 접수 = 「{예약 시각} / {room_title}」(room_title 있을 때) · 그 밖 = `room_title`. 「접수대기」라는 글자를 화면이 지어내지 않음 — 그 이름의 고객 방이 앉힌 방일 때 값으로 옴.
- 방 상세 `card` 도 같은 값(방 줄은 지금처럼 안 그림).

## 4. 스펙과 다르게 · 빈칸을 정한 곳
| 곳 | 한 것 | 이유 |
|---|---|---|
| 직원 · 고객 타입 방 · 지운 방에 카드 방이 있는 손님 | 그 방 이름 대신 앉힌 고객 방 · 없으면 빈칸 | 도면과 같은 원천(지시) — 전엔 `visit.room_id` 이름이 찍힘 |
| 예약 현황 쿼리 | 앉히기 방 쿼리 1 더함(원내 방문 있을 때만) | 설정 도면 전체(`room_settings.load` · 쿼리 여러 개) 대신 칸만 읽는 한 쿼리 |
