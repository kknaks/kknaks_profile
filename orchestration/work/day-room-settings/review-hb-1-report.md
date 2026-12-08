# 리뷰 리포트 — day-room-board 원내 현황 / code (2026-12-08)

- 대상: 워크트리 `CENTURION_DAY/day-room-settings`(PR #336 · HEAD `1d527c15` + 미커밋 = 원내 현황 backend + frontend)
- 기준: DAY-SPEC-011(고침 1) · 000 ⑩ · 002 ㊳ · 006 ⑲ · 007 고침 14 · `_RESUME.md` §2 원내 현황 행 · `be-hb-1-report.md`(§4 12건) · `fe-hb-1-report.md` · 시안 `design/hospital-board-v2.html` · `hb-journey.js`
- 방식: 읽기만(파일 수정 없음 · 스택 11240 손대지 않음). 관련 시험만 돌렸다.

## 판정: WARN (FAIL 0 · WARN 1)

스펙과 코드가 맞는 범위:

- 방 칸(종류별) · 붙은 직원 · 한 사람 한 곳 · 자리 비움(쓰기 · 지난 행 닫기 · 유일 인덱스 · 막힘)
- 고객 탭 금액 단계 · 방 고르기 팝오버(구역 · 순서 · n/m) · 권한 `board` · SSE
- migration 0042 up/down

데이터가 깨지는 경로 · 권한 구멍 · 예약 현황 회귀는 찾지 못했다. 남은 것은 방 상세가 열려 있을 때 화면 한 번에 판 세계를 두 번 읽는 비용 하나다.

### 돌린 시험

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh`(일회용 격리 인프라) — `test_hospital_board_rules` · `test_hospital_board_db` · `tests/migrations`(0041 · 0042 포함) · `web/test_hospital_board_screen` · `test_reservations_inhouse_screen` · `test_reservations_screen` · `test_reservation_detail_stages_screen` · `test_board_page_rendering` · `test_reservation_inhouse_rules` · `test_reservation_inhouse_queries` · `tests/day/board` · `test_constraints` · `test_models` · `test_column_snapshot` · `test_room_settings_db` | **1026 passed** |
| node 시험(`hospital-board.test.mjs` 등) | 안 돌림(fe 보고 197 pass) |

## FAIL

없음.

## WARN

### W1 — 방 상세가 열린 화면은 판 세계 · 고객 탭 · 도면을 두 번 읽음

- 곳: `backend/day/routers/hospital_board.py:115-118`(`_render`) · `backend/day/services/hospital_board.py:69-83`
- 근거:
  - `_render` 가 `service.page(...)` 와 `service.room_detail(...)` 를 따로 부른다. 둘 다 `_policy(...)` 를 새로 만들므로, 그때마다 `load_world` · `inhouse_rows` · 원장 판정 · `room_settings.load` · `extras` 를 다 읽는다.
  - 그래서 `?room=` 이 붙은 화면은 다시 받을 때마다 쿼리가 두 배다. 다시 받는 때는 방 이름 누르기 · 자리 비움 · 복귀, 그리고 **병원 채널 `board` · `reservation` 신호가 올 때마다 열려 있는 모든 화면**이다.
  - 자리 비움 · 복귀 POST 는 `set_away` 안에서 `_policy` 를 한 번 더 부르므로 세 번 읽는다.
  - 스펙 §4 규칙 1 「쿼리 수는 고정 시험으로 묶는다」는 지켜진다(방문 수와 무관 · `test_hospital_board_db` 는 extras 4 쿼리만 센다). 다만 기존 판 세계 한 장 분량이 그대로 곱해지고, 신호마다 모든 클라이언트가 이 비용을 낸다.
- 고칠 방향:
  - 서비스에 `page_with_detail(session, current, zone_id, room_id, now)` 같은 함수 하나를 둔다. 정책을 한 번 만들어 `policy.page(zone)` · `policy.room_detail(room)` 를 같이 돌려주고, 라우터는 그것만 부른다.
  - 화면 · 방 상세 렌더 경로의 쿼리 수를 세는 infra 시험 하나(상세 열림 = 닫힘과 같은 수)로 묶는다.
  - `set_away` 의 막힘 판정용 `_policy(with_customers=False, with_layout=False)` 는 쓰기 검사라 그대로 둬도 된다.

## 항목별 대조 (같음)

| 스펙 | 코드 | 판정 |
|---|---|---|
| 도면 = 고른 구역의 놓인 방만 · 처음 = 첫 구역 · 구역 탭 숫자 없음 | `policies/hospital_board.py:355-373`(`page` · `cell` 이 `grid_x` 없으면 None) | 같음 |
| 직원 방 = 배치 직무 활성 직원 − 자리 비움 − 상담 · 시술 · 호출 중 · 출근 = 전원 | `:322-336` · `listed_staff` `:202-211`(활성 · 시스템 아님 · 살아 있는 직무) | 같음 |
| 고객 방 = `customer_scope` · 겹치면 구역 순서 → 방 순서 첫 방(N4) · n분 긴 순 | `_customer_rooms` `:262-282` · `_room_order` `:250-260` · `_longest_first` | 같음(be §4 ①은 아래 표) |
| 혼합 · 타입 없음 = `visit.room_id` ∧ `ROOM_TAKEN_STEPS`(귀가 대기 뺌) · 점유 「점유 중 · {이름}」 · 「빈 관리실」 · 이름 단추 = 고객 있을 때 | `room_customers` `:300-310` · `holds` `:312-320` · `dtos/hospital_board.py:90-101` · `hospital_board_plan.html` | 같음 |
| 트윈 좌우(`grid_w ≥ 2 ∧ 정원 > 1`) · 빈 점선 자리 | `hospital_board_plan.html`(`day-hb-room__body--2` · `count and cap > 1`) — 점유도 자리를 차지하는 것이 시안 `roomBody` 와 같음 | 같음 |
| 고객 블록 4줄(한국어 이름 + 국적 · 영문 · 상태 배지 + n분 · 붙은 직원) | `block` `:284-294` · 템플릿 | 같음(영문 = 한국어와 같으면 숨김 — 아래 참고 ①) |
| 붙은 직원: 상담 대기 = 실장 · 상담 진행 = 실장 + `consultation.doctor_id` 원장 · 시술 대기 없음 · 시술 진행 = 진행 줄 원장 + DAY 시작 actor 중 `nurse` · `skincare` 만(H2) | `_attach` `:132-159` · 시작 기록 = `queries/hospital_board.py:61-83`(`task.start` 의 `taskId` · `task.quick_start` 의 `taskIds` — 실제 쓰는 payload 와 맞는 것을 확인: `board_tasks.py` · `board_quick_start.py:117`) | 같음 |
| 직원 탭: 직무 묶음 · 태그 순(첫 태그) · 태그 밖 = 뒤 이름 순 · 0명 직무 · 직무 없는 직원 안 보임 · 배지 넷 + 근무 중 · [자리 비움] 꺼짐 = 상담 · 시술 중 | `staff_groups` `:213-243` · `badges` `:187-200` · `calling` `:173-185` | 같음 |
| 자리 비움: 같은 병원 · 활성 · 시스템 아님(아니면 404) · 상담 · 시술 중 400 · 지난 열린 행을 그 날 다음 0시로 닫고 같은 transaction 에 INSERT + `event_log` → 커밋 → `board_changed` | `services/hospital_board.py:131-168` — 직원 행 `FOR UPDATE` 로 같은 직원 누름을 줄 세움 · 유일 인덱스 충돌은 롤백 · False | 같음 |
| 복귀 = 오늘 열린 행만 닫음 · 아니면 바꾼 것 없이 성공(OQ-HB-2) | `:171-189` | 같음 |
| 그날만 = 오늘 0시 뒤 시작한 열린 행만 읽음 | `queries/hospital_board.py:84-96` | 같음 |
| 동시 누름 = 부분 유일 인덱스 | migration `0042` `uq_staff_away_staff_id_open`(`ended_at IS NULL AND deleted_at IS NULL`) = 모델 `StaffAway.__table_args__` · `test_constraints` · `test_staff_away_migration` | 같음 |
| 고객 탭 = 006 U-8 하나(같은 매크로 · 같은 값) · 금액 = 상담 대기부터 · 「수납 완료」 배지 뺌 · 정렬 그대로(N9) | `policies/reservation_inhouse.py`(`AMOUNT_STAGES` · 정렬 코드 무변화) · `services/reservations.inhouse_doctors` · 원내 현황은 `inhouse(...)` + 같은 `doctor_names` · 템플릿 `inhouse_panel` 공유 | 같음 |
| 방 상세: 「사용 중」 = 고객 있음 · 섹션 넷 · 시술 = 오늘 줄(방 배정 · KOS 취소 뺌) · 남은 것 먼저 · 「상품명 – 진료항목」 · 회차 · 시술 전/중/종료(`task_state` 와 같은 판정) · 점유 끝 | `room_detail` `:398-425` · `procedure_line` `:376-396` · `board_rules.tasks` | 같음 |
| 방 고르기 팝오버: 혼합 · 타입 없음 · 구역 순서 → 구역 안 순서 · n/m(정원 NULL = 1) · 사용 가능 / 불가 · 막지 않음 · 구역 탭 2개 이상일 때 · 처음 탭 = 방문 구역 | `policies/room_picker.py` · `presentation/board.rooms_view` · `queries/reservation_treatments.rooms`(모든 구역 · `(방, 방문)` 쌍으로 셈 — 같은 방문을 두 번 세지 않음) · `reservation_detail_care.room_zone` · `templates/partials/room_picker.html` · 관리실 쓰기 400 = 모든 구역 목록 밖(007 고침 14 ⑤) | 같음 |
| 권한 = `board` view(보기 · 자리 비움 · SSE) | 라우터 `_viewer`(`require_permission(BOARD_KEY, VIEW)`) · POST = `writable_session`(CSRF) · SSE `stream_guard(BOARD_KEY)` · 서비스가 병원 id 로 직원 · 방을 거름(다른 병원 = 404) | 같음 |
| SSE = 병원 채널 `board` · `reservation` 그대로(새 채널 없음) · 자리 비움 · 복귀 · 설정 저장이 신호 | `reservation_stream_events(app=True)` 재사용 · `services/room_settings.py` 저장 경로마다 `board_changed` · 늦게 확인되는 KOS 쓰기는 기존 `write_confirm.publish` 가 신호 | 같음 |
| 화면 글자 = 시안 | `tests/architecture/hospital_board_copy.py` — 「관리실 상세」 · 「원내 현황 사이드」 · 「빈 관리실」 · 「점유 중」 등 시안에 있는 글자 · 「사용 가능 / 불가」 = 사용자 확정 문장 · 아키 시험 통과 | 같음 · 스펙 밖 글자 0 |

## migration 0042

- up = `staff_away` 표(FK hospital · staff ×3 · 시각 3) + 부분 유일 인덱스. down = 인덱스 → 표를 정확히 역순으로 지운다.
- 데이터는 넣지 않고 `sync_contracts` 밖이다. head = 0042(`test_alembic`)이고 up · 유일 · 닫힌 행 옆 새 행 · down · up 시험이 통과했다.
- 인덱스는 부분 유일 하나뿐이다. 읽기(`hospital_id` · `ended_at IS NULL` · `started_at ≥`)는 행이 적어 문제없다 — 참고.

## 경합 · N+1 · 예약 현황 회귀

- **경합**: 자리 비움 = 직원 행 잠금 + 부분 유일 인덱스(사전 조회만으로 막지 않음 — AGENTS 기준 충족) · 복귀 = `ended_at IS NULL` 조건 갱신. 막힘 판정(상담 · 시술 중)은 같은 transaction 의 판 세계로 한다.
- **N+1**: 판 밖 재료는 고정 4 쿼리다. 예약 현황은 원장 판정용 작은 판 세계 +4(방문 수와 무관 · `test_reservation_inhouse_queries` 6→7 · 18→23 · 13→18 갱신). 방문 · 방 · 직원 수로 늘어나는 쿼리는 없다. 비용 곱은 W1.
- **회귀**:
  - 시술 현황 방 옮기기는 「빈 방 먼저」를 「구역 → 구역 안 순서」로, 예약 상세 관리실은 「방문 구역만 · 빈 방 먼저」를 「모든 구역 · 탭」으로 바꿨다. 둘 다 스펙(002 ㊳ · 007 고침 14)이 바꾼 동작이고 시험도 고쳤다.
  - 「방별 순」 칸 순서는 판 방 목록 `order_by(Room.sort_order, Room.title, Room.id)` 가 그대로라 무변화다(OQ-RS-15).
  - `load_world` 의 방 목록이 `Zone` 과 inner join 한다. 방은 늘 구역이 있어(`zone_id` NOT NULL FK) 빠지는 행이 없다.
  - 앱 JSON 은 칸만 더했다(`zoneId` · `used` · `capacity` · `available` · `englishName` 등). 앱 코드는 무변화(OQ-HB-14).

## be §4 「스펙과 다르게 · 빈칸 정한 곳」 12건

| 곳 | 판단 |
|---|---|
| 혼합 방에 앉은 고객은 고객 방 범위에 걸려도 혼합 방에만 | 정당 — 한 고객 = 한 칸(N4 정신). 스펙은 고객 방끼리 겹침만 정했다 |
| 고객 방 후보에 놓이지 않은 방 포함(첫 방이 안 놓였으면 도면에 안 보임) | N4 · N5 문장 그대로라 정당. 실물에서 만날 자리 ②로 적어 둠 |
| 원내 카드 원장 = 시술 줄 담당 원장 → 없으면 상담 원장 · 접수 없음 | 정당 — 006 ⑲ 가 둘을 나열만 했다. 뒤 단계 우선은 자연스럽다 |
| 시술 진행 붙은 원장 = `task_doctor` + KOS 집도의 중 원장 목록 직원 | 정당 — 스펙이 「`doctor_status` 와 같은 판정」을 지시했다 |
| 「호출 중」 = 대상 원장 지정 열린 · 미수락 호출 · n = 가장 이른 것 · 전체 호출은 아무에게도 안 붙음 | 정당 — 스펙 조건(`target_staff_id`) 그대로 |
| 호출 중 원장도 직원 방에서 뺌 | 정당 — 스펙 표 · 규칙 5 그대로 |
| 동시 누름 = 롤백 · False | 정당 — OQ-HB-2 기본값 |
| 어제 행만 열려 있을 때 복귀 = False | 정당 — 오늘은 이미 근무 중 · 다음 away 가 닫음(H1) |
| 「점유 중」 = 혼합 · 타입 없는 방만 · 귀가 대기 카드 제외 | 정당 — 스펙 혼합 칸 표 · `is_home` 제외는 판 점유 판정과 같다 |
| 시술 현황 `used` = `takenBy` 수(자기 포함) · 화면이 자기를 뺌 | 정당 — 지금 「배정됨」 규칙 그대로(템플릿 `reject("equalto", card.visitId)`) |
| 예약 현황 원장 판정용 작은 판 세계(+4 쿼리) | 정당 — 같은 판정 재사용 · 고정 수 |
| `AvailableRoomView` 를 `schemas/board_room_view.py` 로 옮김 | 정당 — 700줄 상한 · 생성물 갱신 · 계약 모양 무변화 |

fe 「시안과 다르게」(주소 상태로 조각 다시 받기 · 방 상세 경로 둘 · 팝오버 세그먼트 · 꺼짐 없음)도 정당하다. 영문 성명 숨김만 아래 참고 ①.

## 직원이 실물에서 만날 자리

1. **영문 성명이 한국어 이름과 같으면 블록 · 카드 둘째 줄이 없다**(fe 결정 · `hospital_board_plan.html` `c.english_name != c.name`). 스펙 고객 블록 2줄째 = 「{영문 성명}」(늘)이다. 발음이 없는 고객은 같은 글자가 두 번 나오기 때문인데, 코디 · 사용자 확인이 필요하다(fe 이슈 2).
2. **같은 단계를 받는 고객 방이 여럿이고, 순서상 첫 방이 도면에 놓이지 않았으면**(또는 「미사용」 구역이면) 그 단계 고객은 다른 고객 방이 놓여 있어도 도면 어디에도 없고 고객 탭에만 보인다(N4 · N5 문장 그대로). 설정에서 고객 방을 「미사용」 구역 앞자리에 남겨 두면 대기실이 비어 보일 수 있다.
3. **방 상세를 연 채로 두면** 신호마다 화면이 무겁게 다시 받는다(W1).
4. **KOS 에서 시작한 시술**은 붙은 간호 · 관리가 없다. 다만 시술 줄 상태는 `visit_task.started_at` 이 있으면 「시술 중」이다(판 `task_state` 와 같음). KOS 동기화가 `started_at` 을 채우는 줄은 스펙 케이스 표 「시술 상태 「시술 전」(N2)」과 다르게 「시술 중」으로 보일 수 있다. 코드는 「예약 상세와 같은 판정」을 따랐으므로 실물 e2e 때 KOS 시작 줄 하나로 확인하면 된다.

## 참고

- fe 보고 이슈 1(11240 `curl` 무응답)은 코디가 스택 상태를 확인할 몫이다 — 이 검수에서는 스택을 건드리지 않았다.
- 실렌더 · SSE 실동작 · 자리 비움 실저장 · 장면 S1 ~ S6 캡처는 QA 몫이다.
