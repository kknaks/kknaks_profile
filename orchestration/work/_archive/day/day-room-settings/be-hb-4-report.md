# backend — 비활성 방 · 가장자리 끌기(서버) · board_hidden 걷어 내기(#335 v6) 결과 보고

- 워크트리 `day-room-settings` · HEAD `ba719b31` 위 미커밋 · 스택 안 건드림 · 화면 파일 안 만짐(워크트리의 `routers/hospital_board.py` · static · styles · templates · 화면 시험 변경은 frontend 작업분 — 손대지 않음)
- 정본: spec-010 개정 ② · ③ · ④(PR #980 `39ac38ea`) · 011 · 000 ⑫ · 002 · 007 고침 17 · 008

## 상태: done (서버)

## 1. 수행

### 1-1. board_hidden 걷어 냄
- 미커밋이던 migration `20261208_0043_room_board_hidden.py` 삭제 · `models/room.py` · `queries/room_assignable.py` · `tests/day/test_column_snapshot.py` · `tests/migrations/test_alembic.py` 를 HEAD 로 되돌림. `board_hidden` 문자열 레포 0건 · alembic head = 0042 그대로 · 새 migration 없음.

### 1-2. 비활성 = `grid_x` NULL
- `queries/room_assignable.assignable_room()` = **도면에 놓임(`grid_x` · `grid_y` 있음)** ∧ 혼합 / 타입 없음(지운 타입 포함). 한 식이라 접수 관리실 · 시술 현황 이동 · 점유 이동 · 「방별 순」 칸 · ext `/rooms` · 방 옮기기 목록 밖 400 이 한 번에 바뀜. 배포 직후(모든 방 비활성)엔 목록이 빔(스펙 개정 ② · 배포 메모).
- 원내 현황(`policies/hospital_board.py`): 도면 = 놓인 방만(지금 그대로) · **고객 방 앉히기 후보에서도 비활성 방 뺌** · 비활성 방에 앉은 방문 = 도면에 없음 → 고객 탭에만(OQ-RS-23).
- `dtos/room_settings.RoomSettingsRoomData.placed` = 활성(설명만 더함).

### 1-3. 설정 쓰기(모두 DAY 전용 · 반영 대기 409 가드 · 커밋 뒤 `board_changed`)
- `services/room_settings.deactivate_room(session, current, room_id)` — 도면 칸 → 「비활성 방」 패널 끌어 놓기 = 자리 비움(`grid_x` · `grid_y` NULL · 크기는 남김).
- 활성 = 기존 `place_room(session, current, room_id, rect)`(패널 칩 → 도면 · 지금 동작).
- `update_room(..., *, inactive: bool | None = None)` — 방 상세 「비활성」 토글 + [저장]: True = 자리 비움 · False(비활성 방일 때) = 그 구역 **첫 빈 자리**(위 줄 → 왼쪽 · 방 크기 그대로 · 안 맞으면 1 × 1 · OQ-RS-22) · 빈 칸 없으면 400 `invalid_request`(field `grid`) · None = 그대로. 이름 같음 = D3 바로 · 이름도 바뀌면 R2 — 도면 칸도 큐 `expect.day` 로 KOS 확인 때 한 번에(섞인 저장).
- `resize_zone_edge(session, current, zone_id, edge, delta)` — `edge` ∈ left · right · top · bottom · `delta` = 늘린(+) / 줄인(−) 칸 수(여러 칸 한 번에 · OQ-RS-24). 오른쪽 · 아래 = 칸 수만 · 왼쪽 · 위 = 칸 수 + 그 구역 놓인 방 `grid_x` / `grid_y` 전부 `delta` 만큼(UPDATE 한 번 · 한 transaction). 새 크기 1 ~ 30 밖 · 줄이는 쪽 줄 / 열에 방이 걸침 = 400 `invalid_request`(field `grid`).
- 구역 가로 · 세로 상한 30(`policies.room_settings.GRID_MAX` · `grid_value_ok` — `create_zone` · `update_zone` · 가장자리 끌기 같은 검사 · OQ-RS-25).
- 순수 규칙 새로: `policies.room_settings.first_fit(cols, rows, taken, w, h)` · `edge_resize(cols, rows, rooms, edge, delta) -> EdgeResize(cols, rows, shift_x, shift_y, blocked)` · `EDGES`.

### 1-4. 정리(700줄 · 책임 나눔 — 동작 무변화)
- `services/room_settings.py` 에서 공용 도우미를 `services/room_settings_base.py`(결과 · 이름 · 크기 · 대상 행 · 놓인 자리 · 반영 대기 가드)로, 룸 타입 저장을 `services/room_type_settings.py`(`save_room_type` · `delete_room_type`)로 뺌. `room_settings` 가 두 함수를 다시 내보내므로 화면 라우터 호출(`service.save_room_type` · `service.delete_room_type`)은 그대로.

### 1-5. 시험 고정값(활성 방)
- 방을 만드는 시험 고정값에 도면 자리를 줌(이제 놓이지 않은 방 = 비활성이라 목록에서 빠짐): `tests/day/board/conftest.py`(판 방) · `board/test_board_room_api.second_room` · `board/test_board_queries` · `board/test_board_room_rule_2` · `board/test_board_room_view_api` · `test_ext_reads` · `tests/verification/scenario.py` · `branch_scenario.py`(QA 실물 시나리오가 만드는 방도 활성으로).

## 2. 검증
| 명령 | 결과 |
|---|---|
| `./scripts/test.sh backend/tests/day backend/tests/architecture backend/tests/migrations`(격리 인프라 · infra 포함) | **3392 passed · 2 failed** → ① 새 DB 시험이 rollback 뒤 만료된 ORM 값을 읽음(시험 버그) ② 구조 시험 700줄(`test_room_settings_db.py` 751 · `test_ext_reads.py` 703) → 새 시험을 `test_room_layout_db.py` 로 나누고 `test_ext_reads` 를 원래 줄 수로 · 그 파일들 + 구조 시험 다시 돌림 **53 passed** |
| `check_structure()`(935) · `taut audit` 완전 · `taut check` diagnostics **0** · `uv run mypy`(934) · `ruff check backend scripts` · `ruff format --check` | 통과 |

새 · 고친 시험:
- `test_room_settings_rules.py` +2(순수 — 가장자리 끌기 늘림 · 왼쪽 / 오른쪽 / 위 / 아래 줄임 막힘 · 첫 빈 자리 크기 그대로 → 1 × 1 → 없음 · 상한 30).
- `test_hospital_board_rules.py` +1(순수 — 비활성 고객 방에 앉히지 않고 다음 고객 방으로 · 도면에 없음).
- `test_room_settings_db.py`(infra): A4 에 비활성 방 줄 더함(목록 · ext 에서 빠짐). 새 `test_room_layout_db.py`(infra 2) — 「비활성」 끄기 = 첫 빈 칸 · 빈 칸 없음 400 · 패널로 끌기 = 자리 비움(크기 남김) · 관리실 목록에서 빠짐 / 가장자리 끌기 왼쪽 +2 → 방 x +2 · 아래 +1 · 위 −1 → 방 y −1 · 방 걸침 · 상한 30 · 1 미만 400(값 그대로).

## 3. frontend 계약

`day.services.room_settings`(권한 · 웹 세션 판정은 라우터 — 지금 설정 라우터와 같음):

| 함수 | 인자 | 동작 |
|---|---|---|
| `deactivate_room(session, current, room_id: RoomId)` | 도면 칸 → 「비활성 방」 패널 놓음 | 자리 비움 · `RoomSettingsWriteData(kind="room_deactivate")` · 반영 대기 409 |
| `place_room(session, current, room_id, rect: GridRect)` | 패널 칩 → 도면(활성) · 옮기기 · 크기 | 지금 그대로 |
| `update_room(session, current, room_id, title, room_type_id, capacity, *, inactive: bool \| None = None)` | 방 상세 [저장] — 「비활성」 토글 값을 `inactive` 로 | 위 1-3 · 빈 칸 없음 400 field `grid` |
| `resize_zone_edge(session, current, zone_id: ZoneId, edge: str, delta: int)` | 가장자리 끌기 놓음 | `kind="zone_edge"` · 1 ~ 30 · 걸림 400 field `grid` · 반영 대기 409 |
| `create_zone` · `update_zone` | 지금 그대로 | 가로 · 세로 31 이상 = 400 field `grid`(상한 30) |

- 조회 `page()` → `RoomSettingsData.rooms[]` 의 `placed` = 활성 · 아니면 「비활성 방」 패널(구역별 = `zone_rooms(zone_id)` 중 `not placed`) · 개수 = 그 수 · 패널은 0개여도 늘 보임(화면).
- 끌기 미리보기 막힘(빨간 테)은 화면이 `policies.room_settings.edge_resize(...).blocked` 와 같은 규칙으로 — 서버도 같은 판정.
- 원내 현황 · 방 고르기 팝오버 · 예약 상세 관리실 · 방별 순 · ext `/rooms` = 서버가 이미 비활성 방을 뺀 값(화면 변경 없음).

## 4. 스펙과 다르게 · 빈칸을 정한 곳
| 곳 | 한 것 | 이유 |
|---|---|---|
| 비활성으로 바꿀 때 방 크기 | `grid_w` · `grid_h` 남김(자리만 비움) | 「비활성」 끄기 = 「방 크기 그대로」 첫 빈 자리(OQ-RS-22) |
| 비활성 고객 방 | 고객 방 앉히기 후보에서 뺌(다음 순서 고객 방으로) | 「비활성 방은 DAY 어디에도 안 씀」(개정 ②) |
| 비활성 판정 | `grid_x` · `grid_y` 둘 다 있어야 활성 | 자리 칸은 늘 둘이 같이 쓰이지만 한쪽만 NULL 인 행도 비활성으로 안전하게 |
| `inactive` 인자 | 키워드 · 기본 None(그대로) | 지금 라우터 호출이 깨지지 않게 |

## 5. 이슈 · 코디가 확인할 것
1. **배포 직후 모든 방 비활성** → 관리실 목록 · 방 옮기기 · 방별 순 · ext `/rooms` · 원내 현황 도면이 빈다(스펙 개정 ② 의도 · 배포 메모). dev · QA 데이터도 같은 상태라 QA 전 설정에서 방을 도면에 놓아야 함.
2. 시험 고정값의 방에 자리를 줌(1-5) — QA `tests/verification` 시나리오가 만드는 방도 활성으로 만들어짐.
