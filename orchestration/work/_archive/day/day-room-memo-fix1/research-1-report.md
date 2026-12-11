# research-1 — DAY dev 픽스 조사: ① 방 배정 규칙 원래 안 되돌리기 ② 예약 모달 직원 메모

- 조사 대상: CENTURION_DAY `7d00fdd5`(= origin/dev · 워크트리 `day-room-memo-fix1` · 작업트리 변경 없음). 원래 모양 기준 = `03262824`(prod · #329 이전).
- hold 가 들어온 커밋: `639801ef`(#329 · stg) → dev 머지 `6000adbd`(#330 `b526165c`의 부모).
- 스펙: mediness `origin/main` = `6d79b2cb`. 코드 줄은 따로 적지 않으면 `7d00fdd5` 기준.
- 코드·스펙 수정 없음. 이 파일 하나만 만들었다.

---

## 결론 먼저

**①** 통째 revert 는 안 된다(#329 를 `git revert` 하면 안 되는 근거는 §1-4·§1-5에 있다). 이유는 세 가지다.
(a) #329 에 stg 배포 워크플로 변경이 같이 들어 있다(`.github/workflows/*` · `scripts/deploy/*` · `docs/development/deployment.md` · `backend/tests/deploy/*`).
(b) hold 로 바뀐 백엔드 파일 16개 중 12개를 그 뒤 dev 커밋이 다시 건드렸다(소켓 #347·#349·#350, 시술실 #336, DB 부담 #337, 고객 차트 쪽 등).
(c) 그 뒤 생긴 **원내 현황(SPEC-011 · #336)이 hold 판의 `ROOM_TAKEN_STEPS`(귀가 대기 뺌)를 전제로 지어졌다**(N3).
새 hold 파일 둘(`board_room_hold.py` · `outbox_hold.py`)과 시험 셋은 그 뒤 거의 안 바뀌어 통째로 지울 수 있다. 나머지는 함수 단위로 손으로 되돌려야 한다.

**②** 「API 가 있으니 연결 + 디자인만」은 **반만 맞다.**
- 백엔드 API(`GET/POST /customers/{customer_id}/chart/memos…`)는 **고객 단위**고 예약 모달에서도 고객 id 를 바로 알 수 있다(`detail.customer.customer_id`). 이 API 는 그대로 쓸 수 있다.
- 그러나 화면 부품(`partials/customer_memos.html`)·응답 조각(`customer_memo_reply.html`)·JS(`day.js` `cc*` 핸들러)는 **고객 차트 창(`[data-cc-chart]` · `#cc-toasts` · `chart_path` · `staff_names` · `admin` · `customer` 맥락)에 묶여 있다.** 그래서 예약 모달에 그대로 넣으면 [메모 추가]·⋮ 메뉴·수정·삭제·토스트가 동작하지 않는다.
- 필요한 것: 템플릿 맥락 공급, 예약 모달용 응답 조각 또는 대상 전환, JS 범위 일반화(또는 감싸기), 예약 상세 응답에 메모 목록 싣기. **새 DB·새 쓰기 API 는 필요 없다.** 다만 서버 렌더 맥락과 JS 는 고쳐야 한다(§2-12).

---

## ① 방 배정 규칙

### 1-1. 「방 배정」을 만들기 · 완료 · 방 옮기기 · 취소하는 코드 전부

들어온 작업: **原** = `03262824` 에 이미 있음 / **hold** = #329 / **後** = #329 뒤 dev.

| # | 위치(파일:줄) | 트리거 | 하는 일 | 들어온 작업 |
|---|---|---|---|---|
| C1 | `services/board_rooms.py:115` `room_move` → `_room_assign_create` `:166~186`(`AddRoomAssignWriteData` `:177`) | DAY [점유 이동](`mode == "hold"` · 남길 「방 배정」 없음) | `add-flow-tasks`(만들기) → 확인 뒤 `follow_room_assign` 이 원래 방에 두고 나머지를 새 방으로 | 原 |
| C2 | `services/reservation_care_writes.py:265` `_room_assign`(`AddRoomAssignWriteData` `:285`) ← `consultation_waiting` `:342` · `set_room` `:405` · `procedure_waiting` `:468` · `:534` | 예약 상세 [상담 대기](W8) · 관리실 바꾸기(B20 · 「방 배정」이 없을 때) · [시술 대기] 체인(이미 만든 게 없을 때) | 「방 배정」 만들기 → 관리실 방 | 原 |
| C3 | `services/board_room_hold.py:125` `hold_intent`(`AddRoomAssignWriteData` `:145`) ← `hold_plan` `:205` ← `board_room_assign.complete_room_assigns` `:423~461` | 동기화 10초 회차(규칙 41 ⓑ · 시스템 토큰 · `room_assign.auto_hold`) | 카드 시술이 전부 완료되고 카드 방에 열린 「방 배정」이 없으면 **만들기** | **hold** |
| C4 | `services/board_room_hold.py:253` `finish_intent` ← `services/board_tasks.py:175~188`(`finish`) | DAY [종료](마지막 카드 시술 · 누른 직원 토큰 · ⓐ 이어 쓰기) | 같은 조작 안에서 **만들기** → 카드 방 넣기 | **hold** |
| C5 | `services/board_room_hold.py:157` `reuse_intent`(`AssignRoomWriteData(... hold_follow=...)` `:169`) ← `hold_plan` | C3·C4 와 같음 | 방 없는 열린 「방 배정」이 있으면 새로 만들지 않고 카드 방 넣기 | **hold** |
| P1 | `services/board_room_assign.py:464~529`(`complete_room_assigns` ⓐ 갈래 · `completion_intents` `:264`) | 동기화 10초 회차(규칙 41 ① · 시스템 토큰 · `room_assign.auto_complete` / `task.auto_room`) | 카드 방과 같은 방의 열린 「방 배정」 **완료**(담당자 없으면 시스템 계정 먼저) + 방 없는 시술에 카드 방 넣기 | 原(`:478~483` `kos_assigned` 교집합은 後 `f9d5c029` #347) |
| P2 | `services/board_room_assign.py:581` `chain_complete` ← `board_rooms.follow_room_assign` `:369~376`(체인 표시) · `reservation_care_writes._remaining` `:566` | 예약 상세 [시술 대기] 체인(단계 2xx 뒤 · outbox 연쇄) | 그 방의 「방 배정」 **완료** | 原(`outbox_wake.note` `:661` 後) |
| P3 | `services/board_tasks.py:264` `home`(`completion_intents` `:303`) | DAY [귀가 대기](규칙 17 · 누른 직원 토큰) | 남은 열린 「방 배정」 전부 **완료** → `PROCEDURE_DONE` | 原(#329 안 건드림) |
| M1 | `services/board_rooms.py:267` `follow_room_assign`(`AssignRoomWriteData` `:303` · `:311`) ← `emr_sync.py:387~388`(회차 확인) · `emr_sync._chain_room_assign :679`(보낸 직후 연쇄) · `schedule_signal_confirm.py:292`(**소켓 확인 · 後 #347**) · `write_confirm.py:339`(後) | 만들기 확인 뒤(outbox 연쇄) | 새 「방 배정」을 원래 방 · 카드 방에 넣기 / 나머지 작업을 새 방으로 · hold 표시면 보내기 전 확인(`:280~283`) · `HOLD_FOLLOW` 표시(`:341~353`) | 原 + **hold**(`:280~283` · `:341~353` · `:362` expect 섞기) |
| M2 | `services/board_rooms.py:144`(`room_move` · 「방 배정」 있음 · `change-tasks-room`) | DAY [이동] · [점유 이동](남길 게 있음) | 옮길 작업 방 바꾸기 | 原 |
| M3 | `services/board_calls.py:88` | DAY 호출(방 필요할 때) | 방 넣기 | 原 |
| M4 | `services/reservation_care_writes.py:337` · `:401`(`set_room` · `consultation_waiting`) + `room_moves.apply_move` | 예약 상세 관리실 · [상담 대기] | 작업 전부 새 방 | 原(`room_moves` 공용화는 後 `20bf1827` #336) |
| X1 | `services/board_rooms.py:188~264` `room_return`(`CompleteWriteData(complete=False)` + `DeleteRoomTasksWriteData` `:249~250`) | DAY [복귀](규칙 29) | 점유 「방 배정」 완료 풀기 → **삭제** · 나머지 원래 방 | 原 |
| X2 | `services/reservation_care_writes.py:651` `discharge`(`CancelRoomTasksWriteData`) | 예약 상세 상담 중 귀가(W12) | 열린 「방 배정」(또는 안 끝난 작업 전부) **취소** → `completed` | 原 |
| X3 | `emr/outbox_hold.py:135` `drop`(← `emr/outbox_delivery.py:397~404`) | 쓰기 큐 발송 직전(hold 행) | 다시 읽기 결과 불필요 → 보내지 않고 행 지움(`hold_not_needed:<까닭>`) | **hold** |

- KOS 쪽 경로 계획: `emr/kos/writes.py:551`(assign_room · `:558` hold_follow 섞기 **hold**) · `:604`(complete) · `:619`(cancel_room_tasks) · `:626`(delete_room_tasks) · `:651`(add_room_assign · `:684~685` hold·finishing **hold**).
- 규칙 41 회차를 부르는 곳은 **동기화 병원 단계 하나**다(`services/emr_schedule_hospital.py:87` `complete_isolated`). 소켓 경로는 규칙 41 을 부르지 않고 `follow_room_assign` 만 부른다(`schedule_signal_confirm.py:292`).

### 1-2. 점유 판정(`ROOM_TAKEN_STEPS` 등)을 쓰는 곳 — 표면별

값: 지금 `ROOM_TAKEN_STEPS = BOARD_STEPS | PRE_BOARD_STEPS`(귀가 대기 없음 · `policies/board_rule_values.py:43`).
`03262824` 에서는 `ROOM_TAKEN_STEPS = … | {PROCEDURE_DONE}`이었고, 따로 `ROOM_ASSIGN_TAKEN_STEPS = ROOM_TAKEN_STEPS - {PROCEDURE_DONE}`가 있었다(`03262824:board_rule_values.py:38` · `:41`).

| 표면 | 코드 | 지금 쓰는 값 | `03262824` |
|---|---|---|---|
| 시술 현황 방 옮기기 목록 「배정됨」 · 정원 수(웹 · 앱 스냅샷 `rooms[].takenBy`) | `policies/board_room_rules.py:56` `room_takers`(`:67` 카드 방 단계 · `:69` + `hold_room`) → `presentation/board.py:78` `rooms_view` → 스냅샷 `:501` → 앱 `app/lib/model/board.dart:189~199` · `:469~476` | 카드 방 = `ROOM_TAKEN_STEPS` | 카드 방 = 귀가 대기 포함 |
| 점유 방(`hold_room`) — 점유 띠 · [복귀] · 점유 중 막기 | `board_room_rules.py:40~54`(`:49`) → `presentation/board.py:267`(`holdRoom`) · `board_room_view.py:117` · `board_rooms.py:207`(복귀) · `board_room_rules.py:98` · `:120` | `ROOM_TAKEN_STEPS` | **`ROOM_ASSIGN_TAKEN_STEPS`(귀가 대기 뺌 · OQ-111)** |
| 예약 상세 관리실 목록 「사용 중」 | `queries/reservation_treatments.py:97` `rooms`(`:129` 카드 방 · `:148` 열린 「방 배정」 방) ← `services/reservation_detail_care.py:123` · `reservation_care_writes.py:195`(관리실 허용 목록) | 둘 다 `ROOM_TAKEN_STEPS` | 카드 방 = `flow_step NOT IN (RESERVED, COMPLETED)`(= 귀가 대기 포함) · 「방 배정」 쪽 = `ROOM_ASSIGN_TAKEN_STEPS` |
| **원내 현황 도면 · 고객 앉히기**(SPEC-011 · 後 #336) | `policies/room_seating.py:55`(혼합 · 타입 없는 방 = `visit.room_id ∧ ROOM_TAKEN_STEPS`) ← `policies/hospital_board.py`(머리 주석 `:4` N3) · `policies/reservation_inhouse.py`(예약 현황 「원내 현황」 탭 · 같은 판정) | `ROOM_TAKEN_STEPS`(귀가 대기 → 고객 방 `customer_scope` 로) | 없음(그 뒤 생김) |
| 원내 현황 점유 칸 | `policies/hospital_board.py:371~378` `holds`(`not is_home(v) and hold_room(v) == room.id`) | `hold_room` 경유 | 없음 |
| 규칙 41 대상 단계 | `board_room_assign.py:170`(후보) · `:412` — `ROOM_ASSIGN_AUTO_COMPLETE_STEPS`(시술 대기 · 진행 · 귀가 대기) | 점유 판정과 따로 · 그대로 | 같음 |

- 앱은 점유를 다시 계산하지 않고 서버 `takenBy` · `holdRoom` 만 쓴다(`app/lib/model/board.dart:208` · `:263`). 따라서 서버 값만 바꾸면 앱 쪽 변경은 없다.

### 1-3. 목표 표와 어긋나는 곳 — 걷어낼 것 / 되돌릴 것

**걷어낼 것(hold 전용 · 통째로)**
- `backend/day/services/board_room_hold.py`(375줄 · #329 뒤 변경 0회)
- `backend/day/emr/outbox_hold.py`(157줄 · 변경 0회)
- 시험: `backend/tests/day/board/test_board_room_hold.py`(452줄 · 後 `f9d5c029` 1회 수정), `test_board_room_hold_finish.py`(597줄), `test_board_room_hold_reuse.py`(151줄)

**되돌릴 곳(함수 · 줄 단위)**

| 파일:줄 | 지금 | 목표 |
|---|---|---|
| `policies/board_rule_values.py:39~43` | `ROOM_TAKEN_STEPS` 귀가 대기 뺌 | 귀가 대기 포함(목표 표 「귀가 대기 = 점유」) — `ROOM_ASSIGN_TAKEN_STEPS` 도 되살릴지는 「정할 것」 Q-A |
| `policies/board_rule_values.py:47~50` · `:76~118` | `ROOM_HOLD_STEPS` · `card_tasks_all_done` · `finish_holds` · `hold_follow_reason` | 삭제(`import Iterable` · `TaskStatus` · `TaskId` 도 그 뒤 쓰는 곳이 남는지 확인 — `historical_chart_allowed` 등 後 함수가 같은 파일에 있음) |
| `policies/board_room_rules.py:49` | `hold_room` = `ROOM_TAKEN_STEPS` | `03262824` 은 `ROOM_ASSIGN_TAKEN_STEPS` — Q-A |
| `queries/reservation_treatments.py:108~110` · `:129` · `:148` | 둘 다 `ROOM_TAKEN_STEPS` | 카드 방 쪽 귀가 대기 포함(목표 「예약 상세 사용 중도」) · 「방 배정」 쪽은 Q-A |
| `services/board_room_assign.py:13~16`(모듈 주석) · `:32` · `:58`(`ROOM_HOLD_STEPS`) · `:60`(`board_room_hold` import) · `:86~97`(`_tell_hold_unsupported`) · `:142~149`(`FailedToday.hold`) · `:152~190`(`_candidates` 3값 · `finished_visits`) · `:192~215`(`_failed_today` 의 `EventLog.type` 칸 · `failed_holds` · `AUTO_HOLD` 거름) · `:363~368`(주석) · `:390~391`(`can_hold`) · `:406~407` · `:423~461`(ⓑ 갈래) · `:534~552`(요약 `held` · `failed_hold` · `hold_unsupported`) | ⓑ 갈래 · 만들기 | ⓑ 없이 「안 끝난 「방 배정」 있으면 완료」 하나(목표 표 「갈래 하나 · 시술 다 끝났나 판정 없음」) |
| `services/board_tasks.py:17` · `:29` · `:31` · `:162` · `:175~188` | [종료] 이어 쓰기 만들기 | `03262824:board_tasks.py` `finish` = `_queue_simple(... CompleteWriteData ..., "complete")` 하나(목표 「시술 완료 = 아무것도 안 만든다」) |
| `services/board_rooms.py:27` · `:44`(`board_room_hold`) · `:280~283` · `:319` `tasks` 리스트화 · `:341~353` · `:362`(expect 에 mark 섞기) | hold 확인 · `HOLD_FOLLOW` 표시 | `03262824:board_rooms.py` `follow_room_assign` 모양(단 `outbox_wake.note` `:366` · `:394` 는 後 · 남김) |
| `emr/outbox_delivery.py:26` · `:397~404` | 보내기 직전 hold 다시 읽기 · 지우기 | 삭제 |
| `services/emr_sync.py:28`(`outbox_hold` import · 같은 줄에 後 `stage_timings` · `sync_changes`) · `:48` · `:66`(`on_drop` 등록) | | 삭제(import 줄은 손으로) |
| `services/write_stage.py:389` `drop_changes` | hold 만 씀(`board_room_hold.py:336`) | 삭제 |
| `dtos/emr_writes.py:29~34`(`ROOM_ASSIGN_AUTO_HOLD_EVENT` · `TASK_FINISH_EVENT`) · `:43~44`(`ROOM_ASSIGN_ORIGIN_EVENTS` 에 AUTO_HOLD) · `:46~49` 주석 · `:67~69`(`AssignRoomWriteData.hold_follow`) · `:145~150`(`AddRoomAssignWriteData.hold` · `finishing`) | | AUTO_HOLD 빼기 · 칸 삭제(`ROOM_ASSIGN_ORIGIN_EVENTS` 자체는 **原** — 두 값으로 되돌림) · `TASK_FINISH_EVENT` 는 hold 만 쓰지만 값(`"task.finish"`)은 原 문자열과 같다 — 남길지 무관 |
| `emr/kos/writes.py:556~559` · `:684~685` | hold_follow · hold · finishing 섞기 | 삭제 |
| `emr/outbox.py:19` · `emr/outbox_persistence.py:85~87`(`HOLD_FOLLOW`) · `emr/outbox_rules.py:20` · `:418` · `:445`(같은 튜플에 後 `ORDER_MEMO_SENT`) | | `HOLD_FOLLOW` 만 빼기(줄 손으로) |

**시험 — 고칠 것(hold 기대값)**
- `tests/day/board/test_board_rules_rooms.py:8` · `:23` · `:160~169`(`card_tasks_all_done` · `ROOM_HOLD_STEPS` · `assert PROCEDURE_DONE not in ROOM_TAKEN_STEPS`) — 後 `420fed6e` · `20bf1827` 도 같은 파일을 건드림
- `test_board_room_view.py`(#329 가 `test_배정됨은…귀가_대기는_안_센다` 로 바꿈 · `taken[R[2]] == set()`)
- `test_board_room_view_api.py:10` · `:276~300`(`used == {0,2,3}` · `empty` 목록) — 後 `20bf1827`
- `web/test_board_page_rendering.py`(「회복실 is-free 비어 있음」 ← #329) — 後 `20bf1827`
- `test_board_room_rule_2.py`(`_candidates` 3값 · `failed.hold`) — 後 `20bf1827`
- `test_board_room_assign_auto.py`(#329 가 「전부 완료 뒤 0건」 기대로 바꿈 · **X19 시험 `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건` 을 지움** — `03262824` 판에서 되살릴 대상)
- 원내 현황 시험(後 · hold 전제): `tests/day/test_room_seating_rules.py:38` · `:77`, `tests/day/test_hospital_board_rules.py:127` · `:137` · `:260` · `:322`(「혼합에서 빠짐(N3)」) — Q-B 결과에 따라 바뀜

**목표 표와 범위가 다른 점(확인 필요)**
- 목표 표는 「「방 배정」을 만드는 곳은 [점유 이동] 하나」라고 한다. 그런데 코드에는 C2(예약 상세 [상담 대기] · 관리실 바꾸기 · [시술 대기] 체인 — 상담 단계 · 原)도 만든다. 목표 표의 행이 시술 대기 이후만 다루므로 C2 는 범위 밖일 가능성이 높지만, 단정하지 않는다 → Q-C.

### 1-4. 엉킨 지점 — 걷어낼 때 같이 고쳐야 하는 것

1. **`board_room_assign._enqueue`(`:307~333`)는 #329 가 만든 리팩터 함수다.** ⓐ(원래 갈래 `:528`)도 이 함수를 쓰고, 後 `f9d5c029`(#347 소켓)가 여기에 `outbox_wake.note(hospital_id)` `:332` 를 더했다. `03262824` 판으로 통째 되돌리면 **소켓 작업의 즉시 발송 깨우기가 빠진다.** 함수를 남기거나 note 를 원래 루프에 옮겨야 한다.
2. **`board_rooms.follow_room_assign` 은 소켓 확인(`schedule_signal_confirm.py:292` · #347~#350) · `write_confirm.py:339` · 회차 · 연쇄 네 곳이 부른다.** hold 블록(`:280~283` · `:341~353` · `:362`)과 後 `outbox_wake.note`(`:366` · `:394`)가 같은 함수에 섞여 있다. 걷어낼 때 note 는 남겨야 한다.
3. **`complete_room_assigns` 한 함수 안에 ⓐ(원래)와 ⓑ(hold)가 섞여 있다**(`:423~461` vs `:464~529`). 후보 함수 `_candidates` · `_failed_today` 도 hold 의 `finished_visits` · `failed_holds` 에 기대고 반환 꼴(3값)이 바뀌었다. 그 위에 後 `kos_assigned` 교집합(`:478~483` · #347 검수 3b N2)이 ⓐ 갈래에 들어 있으니 지우지 말아야 한다.
4. **outbox 연쇄 결과 이름 · counts 키**
   - `outbox_hold.NOT_NEEDED`(`"hold_not_needed"`)는 `outbox_delivery.py:403` 에서 `report.add(...)` 로 회차 보고 키가 된다.
   - 회차 요약 로그 키는 `held=` · `failed_hold=` · `hold_unsupported=`(`board_room_assign.py:540~552`)다. 이 키를 읽는 대시보드·시험이 있는지 grep 하면 시험 3파일 밖은 0건이다(`git grep "held=\|failed_hold\|hold_not_needed" 7d00fdd5 -- backend` → hold 파일·시험만). 운영 로그 쿼리가 이 키를 쓰는지는 **확인 안 됨**.
5. **`SYSTEM_ORIGIN_EVENTS`(`dtos/emr_writes.py:49`)는 原 개념이고 hold 가 값 하나(`room_assign.auto_hold`)를 더했다.** 쓰는 곳은 `outbox_delivery.py:84`(시스템 토큰 여부) · `board_events.py:235`(실패 토스트 끄기) · `emr/base.py:408` · `emr/kos/__init__.py:433` · `kos_calls.py:367`(주석)이다. 값을 빼면 배포 순간 큐에 남은 `auto_hold` 행이 **직원 토큰 경로로 판정된다** → Q-D.
6. **`AddRoomAssignWriteData`(原)에 hold 칸(`hold` · `finishing`)이 붙었다.** 이 DTO 를 만드는 原 두 곳(`board_rooms.py:177` · `reservation_care_writes.py:285`)은 기본값(False · ())만 쓰므로 칸을 지워도 영향이 없다.
7. **원내 현황(後 #336 · SPEC-011 N3)이 hold 판 `ROOM_TAKEN_STEPS` 에 기댄다.** `room_seating.py:55` 는 귀가 대기 고객을 혼합 방에서 빼서 「귀가 대기를 받는 고객 방」(접수/귀가 타입)으로 보낸다. `ROOM_TAKEN_STEPS` 에 귀가 대기를 되돌리면 원내 현황에서 귀가 대기 고객이 **혼합 방(카드 방)에 그대로 앉는다.** 같은 상수를 원내 현황이 계속 쓸지는 Q-B 다.
8. 소켓 쪽은 hold 를 직접 참조하지 않는다(`schedule_signal_confirm.py` · `write_confirm.py` · `emr_schedule_hospital.py` 에서 `hold` grep 0건). 소켓 경로가 hold 에 걸리는 곳은 `follow_room_assign` 하나다(2번).

### 1-5. `03262824` 대비 diff 요약 · 되돌릴 기준 함수

#329 백엔드 파일 16개에 그 뒤 dev 가 다시 손댄 횟수(`git log 6000adbd..7d00fdd5 -- <파일>`):

| 파일 | 뒤 변경 | 뒤 커밋 |
|---|---|---|
| `services/board_room_hold.py` · `emr/outbox_hold.py` · `emr/outbox.py` · `services/board_tasks.py` | 0 | — |
| `services/board_room_assign.py` | 1 | `f9d5c029`(#347 · `outbox_wake` · `kos_assigned`) |
| `services/board_rooms.py` | 2 | `f9d5c029`(#347) · `20bf1827`(#336 · `room_moves` · assignable 검사) |
| `services/emr_sync.py` | 6 | #336 · #337 · #347 · #349 · `8c4f0dbd` · `56a0a9c4` |
| `policies/board_rule_values.py` | 2 | `20bf1827` · `76b60b7c` |
| `policies/board_room_rules.py` | 1 | `20bf1827`(구역 순서) |
| `queries/reservation_treatments.py` | 3 | #336 · #345 · #360 |
| `services/write_stage.py` | 1 | `76b60b7c` |
| `dtos/emr_writes.py` | 3 | `d1daab4c` · #345 · #346 |
| `emr/kos/writes.py` | 2 | #345 · #346 |
| `emr/outbox_delivery.py` | 2 | `512c4a29` · `56a0a9c4` |
| `emr/outbox_rules.py` | 2 | #345 · `512c4a29`(`ORDER_MEMO_SENT` 같은 줄) |
| `emr/outbox_persistence.py` | 1 | `d1daab4c` |

→ `git revert 639801ef` 는 위 12개 파일에서 충돌이 나고, 배포 변경까지 되돌린다. 파일 단위 `git checkout 03262824 -- <파일>` 도 위 「뒤 변경」을 지운다.

원래 모양으로 돌릴 때 **기준 함수**(`git show 03262824:<경로>`):
- `policies/board_rule_values.py` — `ROOM_TAKEN_STEPS`(`:38`) · `ROOM_ASSIGN_TAKEN_STEPS`(`:41`) · `ROOM_ASSIGN_AUTO_COMPLETE_STEPS`(`:43`)
- `policies/board_room_rules.py` — `hold_room`(`:41~55` · `:50`) · `room_takers`(`:57~`)
- `services/board_room_assign.py` — `FailedToday` · `_candidates`(`:130~` · 2값) · `_failed_today` · `complete_room_assigns`(`:339` 단계 검사 이하 루프 · 요약 로그) · `chain_complete`(`:475`) · `complete_isolated`(`:558`)
- `services/board_tasks.py` — `finish`(`:144~` · `_queue_simple` 하나)
- `services/board_rooms.py` — `follow_room_assign`
- `queries/reservation_treatments.py` — `rooms`(`:97~` · 카드 방 `not_in(RESERVED, COMPLETED)` · 「방 배정」 쪽 `ROOM_ASSIGN_TAKEN_STEPS` `:133`)
- `dtos/emr_writes.py` — `ROOM_ASSIGN_ORIGIN_EVENTS`(두 값) · `AssignRoomWriteData` · `AddRoomAssignWriteData`
- `emr/outbox_delivery.py` `_send_one` · `emr/outbox_rules.py` `expect_met` · `touched` · `emr/kos/writes.py` assign_room · add_room_assign 계획
- 규칙 17(`board_tasks.home` `:264~307`)은 #329 가 건드리지 않았다 → 목표 「귀가 대기 = 남은 「방 배정」 완료」는 지금 코드 그대로다.

### 1-6. migration · DB 칸

- #329 에 **migration 이 없다**(`git show --stat 639801ef` 에 `backend/migrations/` 없음). 새 테이블·칸도 없다.
- 데이터 흔적만 있다. `event_log.type = 'room_assign.auto_hold'` 행과, `external_outbox` 의 hold 표시 행(`expect.room_assign_added.hold` · `expect.hold_follow` · 지운 행 `last_error = 'hold_not_needed:<까닭>'`)이 dev·prod 에 남아 있을 수 있다. 건수는 **확인 안 됨**(DB 조회 금지 범위). 처리는 Q-D.

### 1-7. 스펙에서 되돌릴 문장 위치(mediness `origin/main` `6d79b2cb`)

`products/day/20-spec/spec-002-procedure-board.md`
- `:17~19` sources(hold-stg `qa-2` · `_RESUME` §2 두 줄)
- `:83` 개정 ㊱ 고침 1 머리 · `:84` 개정 ㊱ 머리
- `:498` 귀가 대기 점유 문장(개정 ㉛ 판 — 되돌린 뒤 문구 확인)
- `:640` 5번 항목(개정 ㊱ · 고침 1 — [종료] 이어 쓰기 · 다음 회차)
- `:998` · `:1002` · `:1004` · `:1005` · `:1013` · `:1014` 오류·경계 표 행([종료] ⑦-ⓐ · KOS 4xx · 다시 읽기 · 귀가 대기와 ⑦)
- `:1278` KOS 쓰기 표 「「방 배정」 만들기 — 카드 시술 전부 완료」 행
- `:1392` 규칙 12 [종료](개정 ㊱ 고침 1 부분)
- `:1453` 규칙 41 본문(ⓐ/ⓑ 나눔 · ⑦ · ① 대상 개정 ㊱ 문구)
- `:1570` 「배정됨」 판정 표(→ 개정 ㊱ 귀가 대기 뺌) · `:1583` X6 행
- `:1618~1646` 「개정 ㊱ — 앞 판과 달라진 곳 · 충돌 검토」 절 전체(X33 · X37 · X38 · X39 포함)
- `:1707` OQ-111(→ 개정 ㊱ 꼬리) · `:1819` OQ-122 · `:1820` OQ-123 · `:1821` OQ-124

`products/day/20-spec/spec-000-data-model.md`
- `:25~26` sources(hold-stg)
- `:103` 개정 ⑧ 고침 1 · `:104` 개정 ⑧(자동 조작 목록에 「방 배정」 만들기)
- `:457` 자동 조작 행(「방 배정」 만들기 · `room_assign.auto_hold`)
- `:321` 토큰 표(`SYSTEM_ORIGIN_EVENTS` 목록 — auto_hold 가 이미 빠져 있다. 되돌림 뒤 문구가 맞는지만 확인)

`products/day/20-spec/spec-007-reservation-detail.md`
- `:23` sources(hold-stg) · `:87` 고침 12(관리실 「사용 중」 귀가 대기 뺌)

`products/day/20-spec/spec-011-hospital-board.md`(hold 를 전제로 지은 문장 · Q-B 에 따라)
- `:127`(혼합 방 = `ROOM_TAKEN_STEPS` · 귀가 대기 빠짐 N3) · `:198`(「사용 중」 배지 · 혼합 방엔 귀가 대기가 앉지 않음) · `:288` · `:326`

(위 줄은 키워드 `auto_hold|점유 유지|개정 ㊱|규칙 41 ⑦|고침 12|OQ-111|N3` 로 찾은 것이다. 문단 안에 섞인 짧은 언급은 더 있을 수 있다 — 스펙 워커가 같은 키워드로 다시 전수 확인할 것.)

---

## ② 예약 모달 직원 메모

### 2-8. 직원 메모의 지금 구현

- **단위 = 고객.** 표 `customer_memo`(`models/customer.py:225~240`): `hospital_id` · `customer_id` · `author_staff_id` · `updated_by_staff_id` · `deleted_by_staff_id` · `body`(1~100자 CHECK) · `important` · `version` · Timestamps. 방문·예약 칸은 없다. migration `20261124_0024_customer_memo.py`.
- **KOS 쓰기 없음**(`services/customer_memos.py` 에 outbox · enqueue 0건) → DAY 단독. 외부 연결과 무관하다.
- API(HTMX 조각 · JSON 아님 · `routers/customers.py`):
  - `GET /customers/{customer_id}/chart/memos`(`:560~565` `reload_memos`) → `partials/customer_memo_reply.html`
  - `POST /customers/{customer_id}/chart/memos/{operation}`(`:568~623`) · `operation ∈ create | edit | importance | delete`(`services/customer_memos.py:17`) · form = `memo_id`(create 는 클라이언트 토큰 uuid) · `version` · `body` · `important` · `csrf_token`(그 밖 칸 = 400) · 낙관적 잠금(version) · 실패 = `partials/customer_memo_error.html` + 헤더 `X-Day-Customer-Memo-Error: true` · 성공 = 토스트 문구 + `customer_memo_reply.html`
  - 권한: `writable_session` + `require_active_staff`(활성 직원) + `admin`(`sessions.grants`) — 본문 수정·삭제는 작성자나 admin 만, 중요 표시(importance)는 누구나(`customer_memos.html:53` · `:62` · `:77`). **메뉴 권한(예약 · 고객) 검사는 없다.**
- 서비스: `services/customer_memos.py:36~` `change_memo` · 읽기 `queries/customers.py:700` `customer_memos`(중요 먼저 → 최신) · 맥락 `services/customers.py:499~511` `memo_context` = `customer` · `memo_token` · `memos` · `staff_names`.
- 화면 부품: `templates/partials/customer_memos.html`(매크로 `memo_summary` `:82~` · `add` · `record` · `editor` · `metadata` · `importance`). **고객 차트 맥락에 기댄다.** `chart_path`(쓰기 경로) · `memos` · `memo_token` · `staff_names` · `admin` · `session` · `customer`(`:96~98` 「기존 고객 메모」 `customer_notes` · `legacy_notes`)를 쓰고, 고정 id `#cc-memo-summary`(`:84`) · OOB 교체(`customer_memo_reply.html:3`) · 토스트 `#cc-toasts`(`:4` · `customer_memo_error.html:3` — 이 id 는 `customer_chart.html:83` 에만 있다)에 묶여 있다.
- JS(`static/day.js`): 메모 동작 전부가 `cc(el) = el.closest("[data-cc-chart]")`(`:6015`) 범위에 있다 — 열기·닫기 `ccCloseDetails`(`:6868~`) · 클릭 위임(`:7101` `if (!root) return` 뒤 `:7117` · `:7141~7159` · `:7205`) · toggle(`:7243~7270`) · 응답 처리(`:7428~7460`) · 잠금(`:7519~7550`). CSS 는 `.cc-memo-*` · `.cc-summary`(`styles/app.css:4690~` · `:4828~` · `:6703~`)다.

### 2-9. 직원 메모 블록이 지금 쓰이는 화면 전부

| 화면 | 코드 | 모양 |
|---|---|---|
| 고객 차트(고객 관리 목록 · 시술 현황 카드 → `/board/visits/{id}/customer-chart` · 예약 상세 이름 버튼 → `/customers/{id}/chart` 고침 23) | `partials/customer_chart.html:3` · `:32` `memo_summary()` | 쓰기 전체(목록 · [메모 추가] · 별표 · ⋮ · 작성자/수정자 · 날짜 — 스크린샷 `shot-staff-memo.png` 와 같음) |
| 예약 요청 창(재진 고객) | `partials/reservations_request_window.html:43` · `services/reservation_request_reads.py:214~234` | 읽기 전용 한 줄(`cu.memo` · 중요 먼저) |
| 앱 | `app/lib` 에 직원 메모 0건 · JSON API 0건(`routers/api` · `schemas` grep) | 없음 |

- 「고객 정보 모달」(#354 day-status-fix1)에는 직원 메모가 **없다**(`memo_summary` 를 부르는 템플릿은 `customer_chart.html` · `customer_memo_reply.html` 두 곳뿐). 스크린샷 `shot-staff-memo.png` 는 고객 차트 왼쪽 사이드(「수납 요약 · 예약 정보 · 주의 사항 · 직원 메모」)다.

### 2-10. 예약 모달 — 템플릿 · 라우터 · 여는 표면

- 라우터: `GET /reservations/visits/{visit_id}`(`routers/reservation_detail.py:230~241`) → `services/reservation_detail.py:151` `detail_view` → `partials/reservations_detail.html`(`#modal-root` 에 `<dialog data-day-res-detail>`). 「건강정보」 줄 = `reservations_detail.html:226~228`(`can_view_questionnaire` 일 때) · 그 뒤 `특이사항` `:229` · 섹션 끝 `:231` · 「예약 정보」 섹션 `:232~`.
- 쓰기 응답은 대부분 `target="#modal-root"` 로 **모달 전체를 다시 그린다**(예: `:184` 고객 수정 · `:216` 신분 확인). SSE `write_settled` · `reservation` 신호도 다시 받기를 하고(`day.js:3184` `resRefreshDetail`) 블록이 통째로 다시 그려진다. 열어 둔 메모 편집 칸이 이 다시 그리기에 날아가는지는 **확인 안 됨**(실물 미실행).
- 이 모달을 여는 표면(전부 `day.js` 예약 현황 스크립트 안 · `resOpenDetail` `:3173`):
  1. 예약 현황 표 카드 클릭 `[data-day-res-card]`(`reservations_parts.html:78` · `day.js:4677~4681`)
  2. 모달 안 동행 이름 `[data-day-res-open]`(`reservations_detail.html:248` · `day.js:4683~4684`)
  3. 단계 쓰기 뒤 다시 열기(`day.js:3305`) · 예약 변경 창 닫기 뒤 되돌아오기(`:3234` · `:3256`)
- 예약 현황 「원내 현황」 탭 카드(`inhouse_card` · `reservations_parts.html:253`)와 원내 현황 화면 상세(`hospital_board_detail.html:18`)는 모달을 열지 않고 표 카드로 초점만 옮긴다(`day.js:4943~4950`). 시술 현황(판)은 예약 모달이 아니라 고객 차트를 연다.
- 앱 예약 상세(`app/lib/ui/reservation_detail.dart` · `GET /api/reservations/visits/{id}`)는 별도 화면이고 이번 범위(웹 모달)에 포함되는지는 Q-F.
- 같은 템플릿은 하나다 → 넣으면 위 진입로 전부에 같이 나온다. 표면별로 따로 고칠 곳은 없다.

### 2-11. 예약 모달에서 고객 id

- `visit.customer_id` 는 **NOT NULL** 이다(`models/visit.py:82`). 상세 모달은 방문이 있어야 열리므로 고객 행이 늘 있다.
- 상세 응답에 이미 들어 있다: `detail.customer.customer_id`(`services/reservation_detail.py:254~256` · 고침 23 이름 버튼용 · `customer_card(..., with_id=True)` `:126~131`).
- 「고객이 아직 없는」 경우는 **예약 등록 창**(`book_view` `:474~` · `"customer": None` `:504`)뿐이다. 예약 상세 모달이 아니라 다른 창(`reservations_book.html`)이다. 신규 예약도 저장된 뒤에야 상세가 열린다.
- 남는 경우: 신규 고객의 KOS 고객 만들기가 반영 대기인 동안(`customer_pending` `:109~124`)에도 DAY 고객 행은 있고 메모는 DAY 단독이라 막을 이유가 코드에 없다. 그때 블록을 보일지는 Q-G.

### 2-12. 결론 — 「API 연결 + 화면 배치만」으로 되나

**DB · 쓰기 API 는 그대로 쓸 수 있다**(고객 단위 · 고객 id 확보 · KOS 무관). 그러나 **「배치만」으로는 안 된다.** 아래가 필요하다.

1. **읽기 맥락**: `detail_view` 는 `memos` · `memo_token` · `staff_names` · `admin` 을 싣지 않는다. 예약 상세 렌더에 `memo_context` 와 같은 값을 더해야 한다(서비스 · 라우터 변경).
2. **쓰기 경로 · 응답 조각**: 매크로는 `chart_path ~ "/memos/…"` 로 쓴다 → `/customers/{customer_id}/chart` 를 넘기면 API 는 재사용된다. 하지만 응답 `customer_memo_reply.html` 은 `#cc-memo-summary` OOB + `#cc-toasts` 토스트를 낸다. 예약 모달에는 `#cc-toasts` 가 없어 토스트가 사라진다. 예약 모달용 조각 또는 대상 전환이 필요하다.
3. **JS 범위**: 메모 동작이 `[data-cc-chart]` 조상에서만 돈다(`day.js:6015` · `:7101` · `:7249`). 예약 모달 `<dialog data-day-res-detail>` 안에서는 [메모 추가] details 열기 제한, ⋮ 메뉴 → 수정·삭제, 본문 눌러 편집, 저장 중 잠금, 오류 처리가 동작하지 않는다. 범위 일반화나 감싸는 표지가 필요하다.
4. **같은 id 충돌**: 고객 차트는 예약 상세 위에 겹쳐 열릴 수 있다(고침 23 이름 버튼). 그때 `#cc-memo-summary` · `cc-memo-menu-{id}` · `cc-more-memos` id 가 화면에 둘 생긴다. OOB 교체가 어느 쪽에 붙는지는 **확인 안 됨**.
5. **다시 그리기**: 예약 모달은 쓰기·SSE 마다 `#modal-root` 를 통째로 다시 그린다 → 메모 편집 중 상태 보존은 확인이 필요하다(2-10).
6. **「기존 고객 메모」**: `memo_summary` 는 `customer.customer_notes` · `legacy_notes` 도 그린다(`customer_memos.html:96~98`). 예약 모달은 이미 `특이사항`(`cu.notes`) 줄이 있어 겹칠 수 있다 → Q-H.
7. **권한**: 메모 API 는 메뉴 권한을 보지 않는다(활성 직원이면 쓰기). 예약 모달은 `reservation` VIEW 로 열린다. 예약만 볼 수 있는 직무도 메모를 쓰게 되는데, 의도가 맞는지는 Q-I.
8. **소유**: 직원 메모 · 고객 차트 코드는 다른 개발 줄기(`release/dev-customer-chart-*` · 영어 커밋 `fed616a8` · `06a8bcf2` · `c147dfc8`)가 만들었다. 공용 부품으로 뽑을 때 그쪽 파일을 고친다 → Q-J.
9. **스펙**: 직원 메모(`customer_memo`)를 정의한 DAY SPEC 이 없다. SPEC-008 `:253` 에 읽기 전용 언급, SPEC-007 `:1629` 에 migration 번호만 있다. 예약 모달에 넣으려면 SPEC-007 에 새 행이 필요하다.

---

## 정할 것

| # | 질문 | 근거 |
|---|---|---|
| Q-A | 귀가 대기 방문의 **점유 방**(다른 방의 열린 「방 배정」 · `hold_room`)도 셀지. `03262824` 은 카드 방만 셌다(귀가 대기 포함 · `ROOM_TAKEN_STEPS`). 점유 방 · 예약 상세 「방 배정」 쪽은 `ROOM_ASSIGN_TAKEN_STEPS` 로 안 셌다(OQ-111). 목표 표 「귀가 대기 = 점유」가 카드 방만 뜻하는지(= `03262824` 그대로), 점유 방까지인지 | §1-2 · §1-5 |
| Q-B | **원내 현황(SPEC-011 N3)** 이 귀가 대기 고객을 혼합 방에서 빼는 동작을 유지할지. 유지하면 원내 현황용 상수를 따로 둬야 하고, 따르면 SPEC-011 `:127` · `:198` · `:288` · `:326` 과 시험 2파일을 고친다 | §1-4 7번 · §1-7 |
| Q-C | 목표 표 「만드는 곳은 [점유 이동] 하나」의 범위 — 예약 상세 [상담 대기] · 관리실 바꾸기 · [시술 대기] 체인의 만들기(C2 · 상담 단계 · 原)는 그대로 두는지 | §1-1 C2 |
| Q-D | 배포 때 남은 hold 데이터 처리 — 큐에 남은 `room_assign.auto_hold` 행(`SYSTEM_ORIGIN_EVENTS` 에서 빠지면 직원 토큰 판정) · `hold_not_needed` 지운 행 · 열린 「방 배정」(hold 가 만든 것)을 그대로 둘지 · 배포 전 큐를 비울지 · 값 이름을 읽기용으로 남길지 | §1-4 5번 · §1-6 |
| Q-E | `_enqueue` 리팩터 · `TASK_FINISH_EVENT` 상수처럼 hold 가 들여왔지만 규칙과 무관한 것을 남길지(소켓 `outbox_wake.note` 가 `_enqueue` 안에 있음) | §1-4 1번 |
| Q-F | ② 범위에 앱 예약 상세(Flutter)도 넣는지 — 넣으면 JSON 메모 API 가 새로 필요(지금 0건) | §2-9 · §2-10 |
| Q-G | 신규 고객이 KOS 반영 대기(`customer_pending`)일 때 메모 블록을 보일지 · 쓰게 할지 | §2-11 |
| Q-H | 예약 모달 블록에 「기존 고객 메모」(`customer_notes` · `legacy_notes`)도 그릴지 — 지금 `특이사항` 줄과 겹침 | §2-12 6번 |
| Q-I | 예약 모달에서 메모 쓰기 권한 — 지금 API 기준(활성 직원 누구나) 그대로인지, 예약 상세 편집 권한(`DETAIL_KEY` EDIT)을 걸지 | §2-12 7번 |
| Q-J | 메모 부품을 공용으로 뽑을지(고객 차트 쪽 파일 · JS 를 고침 — 다른 개발 줄기 소유) · 예약 모달 전용 조각을 따로 둘지 | §2-12 2·3·8번 |
| Q-K | 목록 길이 — 고객 차트는 「중요 수 또는 3개」 + [더 보기](`customer_memos.html:83`). 예약 모달도 같은지 · 스크린샷 시안이 정하는지 | `customer_memos.html:83~94` |

## 확인 안 됨

- 운영 로그 쿼리 · 대시보드가 `held=` · `failed_hold=` · `hold_not_needed` 키를 쓰는지
- dev · prod DB 의 hold 흔적 건수(`event_log.type='room_assign.auto_hold'` · 열린 hold 「방 배정」)
- 예약 모달이 다시 그려질 때(SSE · 쓰기) 메모 편집 상태가 유지되는지, 고객 차트가 겹쳐 열렸을 때 id 충돌 동작 — 실물 미실행
- 스펙 문단 안 짧은 언급 전수(키워드 grep 기준만)
