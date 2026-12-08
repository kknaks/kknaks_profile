# 리뷰 리포트 — 비활성 방 · 가장자리 끌기 · 설정 CAD 캔버스 · 관리실 바꾸기 = 이동 / code (2026-12-08)

- 대상: 워크트리 `CENTURION_DAY/day-room-settings`(PR #336 · HEAD `ba719b31` + 미커밋)
- 기준:
  - 스펙 PR #980 `39ac38ea` — 010 개정 ② ~ ④ · 011 고침 3 · 000 ⑫ · 002 · 007 고침 15 · 17 · 008
  - `_RESUME.md` §2 12-08 행
  - 시안 `settings-rooms-v4.html` #S13 ~ #S16b
  - `be-hb-2-report.md` · `be-hb-4-report.md` · `fe-hb-4-report.md`
- 방식: 읽기만(수정 없음 · 스택 손대지 않음) · 관련 시험만 돌림

## 판정: PASS (FAIL 0 · WARN 0)

브리프의 볼 것 아홉 항목이 모두 스펙 · 시안과 같다. 앞 검수 hb-1 의 W1(방 상세가 열리면 판 세계를 두 번 읽음)도 `page_with_detail` 로 고쳐져 있다(`routers/hospital_board.py:116`). 아래 「참고」는 스펙 문장 정리나 아주 드문 경우라, 판정에 넣지 않았다.

### 돌린 시험

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh`(일회용 격리 인프라) — `test_room_settings_rules` · `test_room_layout_db` · `test_room_settings_db` · `test_hospital_board_rules` · `test_hospital_board_db` · `web/test_room_settings_screen` · `web/test_hospital_board_screen` · `web/test_reservation_detail_stages_screen` · `web/test_reservations_screen` · `web/test_board_page_rendering` · `tests/day/board`(전부 · `test_first_room_move` 포함) · `emr/test_room_move_card_room_rules` · `test_ext_reads` · `tests/migrations` · `tests/architecture` | **1265 passed** |
| node 시험 | 안 돌림(fe 보고 199 pass) |

## 항목별 대조

| 볼 것 | 코드 | 판정 |
|---|---|---|
| **board_hidden 흔적 0** | `backend` · `scripts` · `app` 에서 `board_hidden` 0건. migration 은 `0040 · 0041 · 0042` 뿐(0043 없음) · head = 0042(`test_alembic` 통과) | 같음 |
| **비활성 = `grid_x` NULL 조건이 모든 목록에** | 공용 식 `queries/room_assignable.py:12-28` = `grid_x` · `grid_y` NOT NULL ∧ 비혼합 타입 아님. 이 식을 쓰는 곳: 접수 관리실 `reservation_treatments.rooms` · 저장 검사 `_room_ext` · 시술 현황 이동 · 점유 이동 · 「방별 순」 `queries/board` → `assignable` · 서버 400 `board_rooms.py:108` · ext `/rooms` `ext_catalog`. 원내 현황은 도면 = 놓인 방만(`cell`) · 고객 방 앉히기 후보에서도 뺌(`policies/hospital_board.py` `room.placed`) · 비활성 혼합 방에 앉은 방문 = 고객 탭에만(OQ-RS-23). 시험: `test_room_settings_db` A4 · `test_room_layout_db` · `test_hospital_board_rules` | 같음 |
| **가장자리 끌기 transaction · 좌표 이동** | `services/room_settings.py:486-519` — `lock_hospital` → 순수 판정 `edge_resize` → 1 ~ 30 검사 → 걸림 400 → 반영 대기 409 가드 → `zone` 갱신 + (왼쪽 · 위면) 그 구역 놓인 방 `grid_x` / `grid_y` += delta 를 UPDATE 한 번 → 한 커밋 → `board_changed`. 오른쪽 · 아래 = 칸 수만 | 같음(010 D2 · S10d) |
| **걸림** | `policies/room_settings.edge_resize` — 옮긴 뒤 새 도면 밖으로 나가는 방 = `blocked`(줄이는 쪽 끝 줄 · 열). 비활성 방은 `_placed` 가 `rect_of` 로 빼서 보지 않는다. 화면도 같은 규칙(`room-settings.test.mjs`) | 같음 |
| **상한** | `GRID_MAX = 30` · `grid_value_ok` = 1 ~ 30. `create_zone` · `update_zone` · 가장자리 끌기가 같은 검사를 쓴다(OQ-RS-25) | 같음 |
| **토글 끄기 = 첫 빈 자리** | `_activation` `services/room_settings.py:388-404` — 방 크기 그대로 → 안 맞으면 1 × 1(`first_fit`) · 빈 칸 없으면 400 `grid` · 상태가 같으면 아무것도 안 함. 켜기 = `grid_x` · `grid_y` 를 비움(크기는 남김) | 같음(OQ-RS-22) |
| **저장 방식** | 끌기(옮기기 · 크기 · 칩 → 도면 · 도면 → 패널 · 가장자리)는 **놓는 순간 저장**이고, 상세 초안이 있으면 버리기 확인을 거친다(`day.js:11771 · 11787 · 11802` `guard(...)` — 앞 판 W1 규칙). 「비활성」 스위치는 숨은 칸 `inactive` + **[저장]** 으로 저장한다(`room_settings_side.html:97` · 라우터 `_inactive`). 이름도 바꿨으면 R2 섞인 저장(`expect.day` 에 `grid_*` 를 실어 KOS 확인 때 한 번에) | 같음 |
| **관리실 바꾸기 · 첫 배정 = 이동** | 커밋 `ba719b31`: 공용 `services/room_moves.py` 의 `every_task`(KOS 취소 뺌 · 완료 포함) · `apply_move`(작업 방 + 방문 방 · 쓰기 단계 savepoint = 확인 때 반영). 시술 현황 [이동]도 같은 `apply_move` 를 쓴다(`board_rooms.py`). `set_room` = 작업 전부 `change-tasks-room` 한 건 → 「방 배정」이 없으면 만들기. `consultation_waiting` = 시술 줄에 방이 있으면 전부 옮기기를 「방 배정」 만들기 **앞에**. 같은 큐 · 같은 확인 · 같은 409 가드. 시험: `test_board_room_view_api`(sequences [1,2,3,4] · 취소 9 뺌) · `test_first_room_move` · `test_room_move_card_room_rules`(동기화 `card_room_of` 가 새 방 유지) | 같음(007 고침 15 W11 · 002 규칙 28 ②) — 「열린 줄」 문구는 참고 ① |
| **화면 글자 = 시안** | 새 글자 「비활성 방」 · 「비활성」 · 접근성 이름 「축소」 · 「확대」 · 「맞춤」이 모두 시안 v4 에 있다(`room_settings_copy.py` · 아키 시험 통과). 줌 · 배율 단계 상수(`ZMIN 0.25` · `LOD_H 56` · 휠 `exp(-deltaY·0.0015)` · 버튼 ×1.25 / 0.8)는 시안 `settings-rooms-v4.html:181 · 345 · 725` 와 같은 값 | 같음 |
| **회귀(예약 현황 · 시술 현황 · 원내 현황)** | 위 시험 묶음 1265 통과 — 예약 상세 관리실 · 예약 현황 화면 · 시술 현황 판 · 방 옮기기 · 원내 현황 규칙 / 화면 · ext 읽기. 시험 고정값의 방에 자리를 준 것(`board/conftest.py` 등 · `tests/verification` 시나리오)은 비활성 규칙에 맞춘 것이고, 단언을 약하게 바꾼 곳은 없다 | 회귀 없음 |

## be · fe 「다르게 한 곳」

| 곳 | 판단 |
|---|---|
| be-hb-4: 비활성으로 바꿀 때 크기 남김 · 비활성 고객 방은 앉히기 후보에서 뺌 · `grid_x` · `grid_y` 둘 다 있어야 활성 · `inactive` 키워드 기본 None | 정당 — OQ-RS-22 「크기 그대로」 · 개정 ② 「DAY 어디에도 안 씀」 · 안전한 쪽 · 기존 호출 무변화 |
| be-hb-2 §2: 관리실 바꾸기가 완료 줄까지 옮김 | 정당 — 스펙 007 고침 15 괄호 정의(「방 배정」 + 시술 줄 · **KOS 취소 작업만 뺌**) · W11 「완료 포함」 · 규칙 28 `move_plan("all")` 과 같다. 코디 처분(§5 「완료 포함 그대로」)과도 같다 |
| be-hb-4 1-4: `room_settings_base.py` · `room_type_settings.py` 로 나눔 | 정당 — 700줄 상한 · 동작 무변화 · 라우터 호출 그대로 |
| fe-hb-4: `day-switch` 공용 이름 · 새 방엔 「비활성」 줄 없음 · 가장자리 · 패널 끌기도 버리기 확인 · 저장 뒤 보는 자리 유지 | 정당 |

## 참고 (판정 밖)

1. **「열린 줄」 문구** — 007 고침 15 · W11 · 커밋 `ba719b31` 메시지 · 이번 브리프가 「열린 줄 전부」라고 쓰지만, 코드는 완료 줄도 옮긴다(be §2 · 코디 처분). 스펙 괄호 정의와 코드는 맞는다. 다만 「열린」이 「완료 아님」으로 읽힐 수 있으니, 스펙 문장을 「KOS 취소 아닌 줄 전부(완료 포함)」로 다듬어 두는 것을 권한다(planner 몫).
2. **OQ-RS-27 문장 ↔ 시안** — 스펙 기본값은 「휠 한 번 = 10% · 칸 높이에 들어가는 줄까지(이름 → 타입 → 정원) · 이름도 안 들어가면 글자 없음」이다. 코드는 통과한 시안을 따라 「휠 = 연속 배율 · 칸 화면 높이 56 미만 = 이름만」이다. 화면 정본은 시안이므로 코드는 맞고, 스펙 OQ 문장을 시안 값으로 고치면 된다.
3. **방 칸 고객 블록 「수납 필요」 배지**(`hospital_board_plan.html` · 라우터 `payment_due`) — 결정 표 12-08 행에는 있지만 SPEC-011 본문 「고객 블록」에는 아직 없다. 스펙 보충만 하면 된다.
4. **상한 30 이전에 만든 30 초과 구역** — 1판(상한 없음) 때 30을 넘게 만든 구역이 있으면, 가장자리 끌기 · 구역 수정이 「30 이하가 되는 저장」 말고는 모두 400 이다. dev 데이터에만 해당할 가능성이 높아 QA 때 확인만 하면 된다.
5. `presentation/room_settings.py:19` 의 `UNPLACED = "도면에 놓지 않은 방"` 은 이제 아무도 쓰지 않는다(죽은 상수 · 지워도 됨).

## 직원이 실물에서 만날 자리

- **배포 직후 모든 방이 비활성** — 관리실 목록 · 방 옮기기 · 방별 순 · ext `/rooms` · 원내 현황 도면이 비어 있다. 스펙 개정 ② · 배포 메모 의도대로다. QA · 배포 전에 설정에서 방을 도면에 놓아야 한다(be-hb-4 이슈 1).
- 비활성으로 돌린 방에 앉아 있던 오늘 고객은 원내 현황 고객 탭에만 보인다(OQ-RS-23).
