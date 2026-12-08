# backend — hb-fix-3 로직 묶음(서버 몫 1 · 4 · 5 + ③ 방 id · 구역 id) 결과 보고

- 워크트리 `day-room-settings` · HEAD `6db3e4c8` 위 미커밋(hb-fix-1 · 2 위에 얹음) · 스택 안 건드림 · 화면 파일(templates · static · styles · 화면 라우터) 안 만짐
- 워크트리의 `routers/hospital_board.py` · 템플릿 · 스타일 · `web/test_board_page_rendering.py` · `web/test_reservation_detail_stages_screen.py` 등은 frontend 작업분 — 손대지 않음

## 상태: done (서버)

## 1. 수행

### ① 고객 탭 칩 · 정렬(`policies/reservation_inhouse.py` — 원내 현황 고객 탭 · 예약 현황 원내 현황 탭 같은 값)
- 칩 순서 `전체 · 귀가 대기 · 시술 · 상담 · 접수`. `count` 값은 계약대로 남김(화면이 숫자를 안 그림).
- 순번 = 귀가 대기 → 시술 진행 → 시술 대기 → 상담 진행 → 상담 대기 → 접수 · 같은 단계 = 예약 시각 → 만든 때 → id. 「수납 필요 먼저」 없앰(배지 `payment_due` 만). `order_all` = `order_cat` = 같은 순번(칸 둘은 계약대로 둘 다 실음 — 화면 줄 세우기 코드 변경 불필요).

### ③ 카드 → 방 포커스용 id(코디 추가 · frontend 요청)
- 직원 탭 `StaffRowData.location_room_id` · `location_zone_id` — `location` 과 같은 방(응대 중인 방 → 직무 배치 직원 방 → 없음 · 자리 비움 = 없음) · 없으면 None. 응대 중 방의 구역 = 설정 도면 방 → 판 방 목록 순으로 찾음.
- 고객 탭 카드 `InhouseItemData.room_id` · `room_zone_id` + `presentation.reservation_inhouse.inhouse_view` dict `"room_id"` · `"room_zone_id"`(글자 · 없으면 None) — `room_title` 과 같은 방(`visit.room_id` → 그 방 · 그 방 `zone_id`). 조회 두 곳(`queries/reservations.day_rows` · `queries/reservation_inhouse._visits`)에 `Room.id` · `Room.zone_id` 칸만 더함(쿼리 수 그대로).

### ④ 시술 현황 구역 칩
- 방별 순 순서(「전체」 포함) = **구역 순서 → 구역 안 `sort_order`** → 이름 → id(`board_room_rules.room_rank`) — 병원 전체 sort_order 로 섞이던 것 고침. 방별 순 카드 순서 · `roomView` 칸 순서 둘 다.
- `BoardRules(world, sort=, zone=)` · `services.board.board(session, current, now, *, sort=, zone=)` — `zone` 새 키워드(기본 None = 전체).
- 칩 = 고객 배정 대상 방(방별 순 칸과 같은 방)이 있는 구역 · 구역 순서 · **1개 이하면 칩 없음**(`zone_chips()` 빈 목록 · 고른 값도 전체로). 칩에 없는 구역 · 잘못된 값 = 전체.
- 거름 = **방 카드만**: `presentation.board_room_view.zone_board(rules, snapshot) -> BoardZoneViewData`(새 `dtos/board_zone.py`). 카드 · 칸의 구역 = 그 **방**의 구역(지운 방 · 방 목록 밖은 「전체」에만). 스냅샷(`snapshot`) 자체는 그대로 — 왼쪽 확인 필요(`inbox`) · 수락 대기(`calls`) · 시술 완료(`doneTab`) · 앱 `GET /api/board` 계약은 늘 전체.
- 쿼리 값 읽기 `policies.board_rule_values.board_zone(str | None) -> ZoneId | None`(UUID 아니면 None).

### ⑤ 방 고르기 팝오버 정렬(`policies/room_picker.ordered` — 관리실 선택 · 이동 · 점유 이동 공통 한 곳)
- 구역 순서 → 구역 안 **사용 가능 먼저 → 사용 불가** → 묶음 안 `sort_order` → 이름 → id. `zones()` 도 이 순서로 묶음. 예약 상세 관리실(`queries/reservation_treatments`) · 시술 현황 `rooms_view` 가 같은 함수라 한 번에 바뀜.

## 2. 검증
| 명령 | 결과 |
|---|---|
| `PYTHONPATH=backend:. uv run pytest -m "not infra" backend/tests/day backend/tests/architecture` | **2277 passed**(frontend 화면 시험 포함 · 지금 워크트리 기준) |
| `./scripts/test.sh backend/tests/day/board` + `test_reservation_inhouse_queries` · `test_hospital_board_db` · `test_agency_day_summary` · `web/test_reservation*`(격리 인프라 · infra 포함) | **647 passed** |
| `ruff check backend scripts` · `ruff format --check` · `uv run mypy`(936) · `taut audit` 완전 · `taut check` 완전 · diagnostics **0** | 통과 |

새 · 고친 시험:
- 새 `tests/day/board/test_board_zone_chips.py`(순수 5) — 칩 = 구역 순서 · 1개면 없음 · 고른 구역 = 방 카드만(스냅샷 전체 그대로) · 방별 순 구역 → sort_order(「전체」도) · 모르는 구역 = 전체.
- `test_reservation_inhouse_rules.py` — 칩 순서 · 정렬 새 규칙(수납 필요 순서 안 씀 · 다른 칩 같은 순서) · 카드 방 id · 구역 id +1.
- `test_hospital_board_rules.py` — 직원 위치 방 id · 구역 id · 팝오버 사용 가능 먼저.
- 순서 기대값만 바뀐 것: `board/test_board_rules_rooms.py`(방 옮기기 목록) · `board/test_board_room_view_api.py`(관리실 목록 · infra) · `web/test_reservation_page.py`(칩 순서).

## 3. frontend 계약
| 쓰는 곳 | 값 |
|---|---|
| 고객 탭 칩 | `inhouse.chips` 순서 그대로 그리기 · 숫자(`count`) 안 그림 |
| 고객 탭 카드 | dict `room_id` · `room_zone_id`(str \| None) |
| 직원 탭 줄 | `StaffRowData.location_room_id` · `location_zone_id`(RoomId/ZoneId \| None) |
| 시술 현황 라우터 | `zone = board_zone(query)` → `board.board(..., sort=sort, zone=zone)` → `zb = zone_board(rules, snapshot)` |
| 판 가운데 | 시술대기 순 = `zb.cards` · 방별 순 = `zb.room_view`(None = 방별 순 아님) · 칩 = `zb.zones`(빈 튜플 = 칩 없음) · 고른 칩 = `zb.zone_id`(None = 전체) |
| 왼쪽 · 수락 대기 · 시술 완료 · 앱 | 지금처럼 `snapshot` · `inbox`(늘 전체) |
| 방 고르기 팝오버 | 서버 순서 그대로(정렬 다시 안 함) |

SSE · 조작 응답이 판을 다시 그릴 때도 `zone` 쿼리를 같이 넘겨야 고른 칩이 유지됨(라우터 · 화면 몫).

## 4. 스펙과 다르게 · 빈칸을 정한 곳
| 곳 | 한 것 | 이유 |
|---|---|---|
| 카드 구역 | 카드 `zoneId`(방문 구역) 대신 **방**의 구역으로 거름 | 「방 카드만 거름」 · 방이 그 구역에 있어야 그 칩에 보임 |
| 지운 방 카드 · 칸 | 「전체」에만 | 구역을 모름 |
| 칩 구역 | 고객 배정 대상 방(혼합 · 타입 없음 · 활성)이 있는 구역만 | 방별 순 칸에 오는 방과 같은 기준 — 빈 칩 안 생김 |
| 칩 `count` | 값은 남김 | 계약 · 앱 ext 칸 유지 · 화면만 안 그림 |
| `rooms_view.available` | 옮기는 카드 자신도 센 값으로 정렬 | 카드별 값이 아님(지금처럼 화면이 자신을 빼고 셈) — 그 카드 지금 방이 「사용 불가」 쪽에 놓일 수 있음 |

## 5. 이슈 · 코디가 확인할 것
1. ⑤ 정렬이 서버 한 곳(`room_picker.ordered`)이라 예약 상세 관리실 · 시술 현황 이동 · 점유 이동이 같이 바뀜(지시대로). 이전 「사용 가능 · 불가로 다시 묶지 않음」(개정 ㊳ · 고침 14) 문구는 이번 지시로 뒤집힘 — 스펙 갱신 필요.
2. ④ 「시술 완료」 탭 묶음 순서는 건드리지 않음(`room_rank` 는 방별 순 카드 · 칸만 씀).
