# 리뷰 리포트 — 12-08 피드백 묶음(hb-fix-1 · 2 · 3) / code (2026-12-08)

- 대상: 워크트리 `CENTURION_DAY/day-room-settings`(PR #336 · HEAD `6db3e4c8` + 미커밋 45 파일 · 새 3)
- 기준:
  - 스펙 PR #980 `e539eaa7` — 011 고침 4 · 006 개정 ⑳ · 002 개정 ㊴(OQ-125 기본값) · 007 고침 18
  - `hb-fix-1/2/3-instructions.md`
  - 리포트 `hb-fix-1-report-{be,fe}` · `hb-fix-2-report-fe` · `hb-fix-3-report-{be,fe}`
- 방식: 읽기만(수정 · 커밋 없음 · 스택 손대지 않음) · 관련 시험만 돌림

## 판정: WARN (FAIL 0 · WARN 3)

서버 규칙(칩 순서 · 정렬 · 직원 위치 · 방별 순 구역 순서 · 구역 칩 거름 · 팝오버 정렬)은 스펙과 같다. 같은 규칙이 두 벌인 곳도 없다.
- 팝오버 정렬: `room_picker.ordered` 한 함수
- 고객 카드: `inhouse_card` 한 조각이고, 다른 것은 `room_line` 하나
- 부분 순서 저장: `merge_order` 는 보낸 카드가 차지하던 자리만 다시 채운다. 숨은 카드 자리는 그대로라 OQ-125 ⓒ 와 같고 안전하다.

WARN 3건은 모두 화면 동작이다. 데이터가 망가지지는 않는다.
- W1 · W3: 이번에 「일부만 다시 그리기」로 바꾸면서 생긴 구멍이다.
- W2: 포커스 대상 방을 스펙과 다르게 골랐다.

### 돌린 시험

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh`(일회용 격리 인프라) — `tests/day/board`(전부 · 새 `test_board_zone_chips` 포함) · `test_hospital_board_rules` · `test_hospital_board_db` · `test_reservation_inhouse_rules` · `test_reservation_inhouse_queries` · `test_room_settings_rules` · `web/test_hospital_board_screen` · `web/test_board_zone_chips_screen` · `web/test_board_page_rendering` · `web/test_reservation_detail_stages_screen` · `web/test_reservation_page` · `web/test_reservations_inhouse_screen` · `web/test_reservations_screen` · `emr/test_room_move_card_room_rules` · `tests/architecture` | **1180 passed** |
| node 시험 | **안 돌림** — 이 워크트리에 `scripts/frontend/node_modules` 가 없다(`jsdom` 등 패키지 없음 · 26 파일 import 실패). 읽기만이라 설치하지 않았다. fe 보고는 200 pass |

## 지적

### W1. 시술 현황: 구역을 고른 「시술대기 순」에서 다른 구역 방으로 [이동]해도 카드가 그 구역에 남는다

- 곳:
  - `templates/partials/board_action.html:12-14`: 조작 응답이 `#card-{id}` 안쪽만 OOB 로 바꾼다.
  - `static/day.js:1458-1476`: 판 전체를 다시 받는 조건은 `[data-day-room-view]`(방별 순)뿐이다.
  - `templates/partials/board_main.html:68`: 시술대기 순 form 에는 그 표시가 없다.
- 증상:
  1. 「구역 A」 칩 + 시술대기 순에서 카드를 구역 B 방으로 [이동]한다.
  2. 카드 안쪽만 새 방 이름으로 바뀌고, 카드는 구역 A 판에 그대로 남는다.
  3. 자기 조작이 낸 SSE 신호는 `rememberOwnVersion` 으로 건너뛰므로, 다른 사람의 변경 신호가 올 때까지 남는다.
- 스펙: 002 ㊴ ①(시술대기 순 = 카드 방의 구역이 고른 구역인 카드만) · OQ-125 ⓑ(조작 응답 뒤에도 유지).
- 고칠 방향: 구역을 골랐을 때(`zb.zone_id`)는 시술대기 순 grid 에도 「조작 뒤 판 다시 받기」 표시를 단다. 예를 들어 `data-day-room-view` 와 같은 뜻의 속성을 달고, day.js 조건에 넣는다. 아니면 `board_action.html` 이 `zb` 를 받아, 고른 구역 밖으로 나간 카드는 `hx-swap-oob="delete"` 로 지운다. 방별 순과 같은 앞의 방식이 간단하다.

### W2. 원내 현황: 고객 카드 → 방 포커스가 「도면에 그려진 방」이 아니라 `visit.room_id` 를 쓴다

- 곳:
  - `queries/reservations.py` · `queries/reservation_inhouse.py`: `Room.id` · `Room.zone_id` 를 그대로 싣는다.
  - `templates/partials/reservations_parts.html:244`: `data-day-hb-focus="{{ c.room_id }}"` 를 단다.
  - 정작 도면 앉히기는 `policies/hospital_board.py:313` `_customer_rooms` 가 한다(고객 방 = `customer_scope` · N4, 혼합 = `visit.room_id` ∧ `ROOM_TAKEN_STEPS`).
- 스펙: 011 S7 「카드 → 방 포커스」 — 고객 카드 = **그 고객이 도면에 그려진 방**(혼합 방 = `visit.room_id` · 고객 방 = 「방 칸 안」 고객 방 판정). 도면에 없는 방(비활성 방 · 방 없는 방문)은 **반응 없음**.
- 증상:
  1. **고객 방에 그려진 고객**: 방 없는 상담 대기 손님이 「대기실」 같은 고객 방에 앉아 있으면, 카드를 눌러도 반응이 없다(`room_id` None). 방이 있으면 다른 방(혼합 방)이 강조된다.
  2. **귀가 대기 고객**: 혼합 방에서 빠지고(N3) 고객 방에 그려지는데, 카드는 옛 `visit.room_id` 방을 강조한다.
  3. **비활성 방에 앉은 고객**: 그 방이 다른 구역이면 구역 탭만 바뀌고 강조는 없다(`hbOnFocusClick` 이 구역 탭을 누른 뒤 칸을 못 찾음). 스펙은 「반응 없음」이다.
- 고칠 방향: 원내 현황 정책이 방문 → 「그려진 방」(그 방 id · 구역 id)을 내준다. 혼합은 `room_customers`, 고객 방은 `_customer_rooms`, 놓인 방만 넣는다. 원내 현황 라우터가 고객 탭 카드의 focus 값으로 이것을 쓴다(예: `HospitalBoardData.customer_rooms: Mapping[VisitId, (RoomId, ZoneId)]` → 매크로 인자). 예약 현황 쿼리 칸(`room_id` · `room_zone_id`)은 그 뒤 필요 없으면 걷어 낸다. 시험은 고객 방 손님 · 귀가 대기 · 비활성 방 손님의 focus 속성을 각각 단언한다.

### W3. 원내 현황: 사이드 탭만 바꾼 뒤 도면 쪽 링크가 옛 `tab` 을 들고 있다(사이드가 「직원」으로 되돌아감)

- 곳: `routers/hospital_board.py:135 · 137`.
  - `zone_url` · `room_url` 이 그 판을 그린 때의 `state.tab` 을 굳혀 넣는다.
  - 사이드 탭 전환(`side()` · hx-select 사이드만)은 도면 · 머리(구역 탭)를 다시 그리지 않는다. 그래서 그 링크들이 옛 탭 그대로다.
  - `day.js` 에 주소를 고쳐 쓰는 `configRequest` 도 없다.
- 증상(처음 = 직원 탭 → 사이드 「고객」 탭으로 바꾼 뒤):
  1. 방 칸을 눌러 상세를 열고 [닫기]를 누르면 **직원 탭**으로 돌아간다. room_url 이 `tab=staff` 라서 `close_url` 도 staff 가 된다.
  2. 구역 탭을 누르면 사이드가 **직원 탭**으로 바뀐다.
  3. **다른 구역 방의 고객 카드를 눌러 포커스**하면, 구역 탭 클릭을 거치므로 고객 목록이 직원 탭으로 바뀐다. fe 보고 「사이드 탭은 그대로」와 다르다.
- 스펙: 011 「열기 · 닫기 · 탭 바꾸기 = 사이드만」 · 「주소의 고른 방 갱신」. 상태는 주소가 정한다.
- 고칠 방향(하나):
  - ⓐ 사이드(`#hospital-board-side`)에 지금 주소(`current_url`)를 `data-` 로 싣는다. `htmx:configRequest` 에서 `[data-day-hb-go]` 요청 주소의 `tab=` 을 그 값으로 맞춘다.
  - ⓑ 사이드 응답에 도면 머리 구역 탭을 OOB 로 함께 보낸다(방 칸 room_url 은 남음).
  - ⓒ 도면 · 구역 탭 URL 에서 `tab` 을 빼고, 서버가 `HX-Current-URL` 에서 탭을 읽는다.
  - ⓐ 가 가장 작다. 시험은 고객 탭 → 방 → 닫기, 고객 탭 → 구역 탭 주소에 `tab=cust` 를 단언한다.

## 항목별 대조

| 볼 것 | 코드 | 판정 |
|---|---|---|
| 직원 방 줄 `[직무] 이름` · 호출 받은 원장 남음 | `hospital_board_plan.html` + `staff_job_names` · `staff_in_room` 에서 `calling` 뺌 · 011 표 「직원」 | 같음 |
| 방 칸 어디를 눌러도 상세 | 요청 속성을 칸 `div`(openable 만)로 · 이름 단추는 꺼짐 표시만 | 같음 |
| 전체 호출 안 보임 | 「호출 중」 = `target_staff_id` 있는 열린 호출만 · 템플릿 호출 글자 0 | 같음 |
| 직원 탭 2줄 · 위치 · 「근무 중」 없음 | `HospitalBoardPolicy.location` = 자리 비움 None → 응대 방 → 직무 배치 직원 방(놓인 방 · 구역 → 방 순) → None · 2줄 배지만 · `working` 없앰(템플릿도 거름) | 같음(011 「위치」) |
| 방 칸 고객 블록 순서 · 「수납 필요」 | 이름 \| 국적 / 영문 / [수납 필요] 한 줄 / [상태] n분 / [직무] 직원 · `payment_due` = 판 카드 판정 `payment_required`(라우터 맞춤 값 걷어 냄) | 같음 |
| 카드 3벌 · 한 조각 | `inhouse_card(..., room_line)` 하나 · 방 상세 = `room_line=false` · 고객 탭 / 예약 현황 = 3줄 방(접수 = 예약 일시 / 방) · 국적 1줄 | 같음(복사 없음) |
| 고객 탭 칩 · 정렬 | `CHIPS` 순서 · 숫자 안 그림(`count` 값은 계약 유지) · `SORT_ORDER` = STAGES 역순 · 같은 단계 = 예약 시각 → 만든 때 → id · 수납 필요 순서 없음 · `order_all` = `order_cat` | 같음(006 ⑳) |
| 사이드만 교체 | `side()` = `hx-target/hx-select #hospital-board-side` · SSE 다시 받기 자리를 사이드 안으로 옮김(늘 지금 주소 · 열린 방 유지) · 고른 칸 테두리 = `htmx:beforeRequest` · `HX-Replace-Url` 그대로 | 도면 유지 · SSE · 선택 유지는 맞음 · **W3**(옛 tab) |
| 카드 → 방 포커스 | 직원 = `location_room_id` · 고객 = `room_id` · id 로 맞춤 · 다른 구역 = 구역 탭 클릭 후 `htmx:load` 에서 강조 | 직원 맞음 · **W2**(고객 대상 방) |
| 시술 현황 구역 칩 | 칩 = 배정 대상 방이 있는 구역 · 1개 이하 없음 · `chosen_zone` 모르는 값 = 전체 · `zone_board` 가 방 카드 · 방 칸만 거름(스냅샷 · 인박스 · 수락 대기 · 시술 완료 · 앱 계약 = 전체) · 정렬 탭 · 칩 · SSE 주소에 `sort` · `zone` · `room_rank` = 구역 → sort_order(「전체」도) | 같음(002 ㊴ · OQ-125 ⓐ ⓑ ⓒ ⓓ) · 조작 응답 뒤 **W1** |
| 부분 순서 저장 | 보이는 카드만 PUT → `order_ids` → `merge_order`(보낸 카드 자리만 재배치 · 숨은 카드 자리 그대로) · 판 lock 그대로 | 안전 |
| 팝오버 정렬 · 위치 | `ordered` = 구역 → 사용 가능 먼저 → sort_order · 관리실 · 이동 · 점유 이동 한 함수 · 두 화면 줄 꼴 `day-opt` 하나 · `placePop` 위로 열림 = `is-up` 뒤 높이 다시 재고 아래 끝을 단추 6px 위에 | 같음(011 고침 4 · 002 ㊴ ③) |
| be 「`available` 은 옮기는 카드 자신도 셈」 | 카드 지금 방은 목록에서 빠지므로(`rejectattr here`) 다른 방의 `takenBy` 에는 그 카드가 없다 → 실제로 어긋나지 않음 | 문제 없음 |
| 계층 · 쿼리 수 | 정책 = 순수 · 쿼리 = 칸 두 개만 더함(쿼리 수 그대로) · 라우터 DB 직접 접근 없음 · 아키 시험 통과 | 같음 |

## 참고 (판정 밖)

1. `templates/partials/room_picker.html:3` 머리 주석이 아직 「사용 가능 / 불가로 다시 묶지 않음」이다. 같은 주석 아래 줄과 서로 다르므로 지우면 된다.
2. 포커스 풀림: `day.js:12253-12254` 는 단추 · 링크(방 이름 단추 · 탭 등)를 누르면 강조를 풀지 않는다. 스펙 「다른 곳을 누르면 풀림」에 비춰, 카드 밖 단추 누름도 풀지 정하면 된다.
3. `hbOnBeforeRequest`(`day.js:12227`)는 요청 전에 칸 선택을 바꾼다. 요청이 실패하면(방이 지워짐 등) 선택만 바뀐 채 남는다. 실패 때 되돌리기는 선택 사항이다.
4. 예약 현황 고객 카드에도 `data-day-hb-focus` 가 달린다(원내 현황 밖에서는 JS 가 무시). W2 를 고치면서 원내 현황에서만 달면 깔끔하다.
5. node 시험을 돌리려면 이 워크트리에서 `scripts/frontend` 에 `npm ci` 가 필요하다. 커밋 전 `check.sh` 때 확인한다.
