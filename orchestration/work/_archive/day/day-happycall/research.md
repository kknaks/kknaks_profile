# 해피콜 조사 — 귀가 생성 · 진료항목 연결 · 동기화 행 수명

- 코드 기준: CENTURION_DAY `origin/dev` `1a3741e8` (모든 `파일:줄` 은 이 ref · `git show 1a3741e8:<경로>`)
- DB: dev(`day_dev` 스키마 · alembic `0049_staff_roster_charty_merge` = 코드 head 와 같음 · DEMO 병원 1곳) · **SELECT 만**(`default_transaction_read_only=on`) · 2026-12-11 조회
- 설계(브리프 §2 · `_RESUME.md` §2)는 바꾸지 않는다. 설계에 걸리는 것은 맨 끝 「정할 것」에 모았다.

## 0. 결론 표

| # | 질문 | 답 한 줄 | 설계에 주는 영향 | 근거 |
|---|---|---|---|---|
| Q1 | 동기화가 행을 갱신하나 · 지우고 새로 만드나 | **작업(`visit_task`) · 진료항목 · 시술 · 약물 · 기기 · 구매 항목은 같은 DAY id 로 upsert**(외부 id → `external_ref` → 같은 `entity_id`). 사라지면 `deleted_at` 만 · 다시 나타나면 같은 id 로 되살린다. **새 id 로 다시 만드는 것은 KOS id 가 없는 하위 행**(`product_option_composition` · `purchase_item_composition`) 뿐 | 해피콜 → 작업 FK 는 선다. 끊김이 아니라 **「가리킨 작업이 지워짐(soft)」 · 「같은 id 가 다른 작업이 됨(sequence 재사용 — 확인 안 됨)」** 두 경우를 다뤄야 한다. 구성 행(composition)은 FK 대상이 되면 안 된다 | `emr/sync_tasks.py:91-93 · 305-310 · 372-401 · 499-516` · `emr/sync_references.py:244-349 · 351-381` · `emr/sync_sale_writes.py:121-153` · `emr/sync_kos_keys.py:395-470` |
| Q2 | 귀가 입구 전수 | 방문 단계를 바꾸는 코드는 **세 곳뿐**: ① KOS 사본 반영 `apply_schedules`(호출자 6곳) ② 현황판 조작의 `_flow_as`(연결 병원은 쓰기 확인 뒤 `write_stage.apply` 로 재생) ③ ext 차티(상담만 — 귀가 아님). 셋 다 같은 transaction 에서 **`visit_flow_log` 한 줄**을 쓴다 | 「모든 입구가 지나는 한 함수」는 없다. 공통 관찰점은 **`visit.flow_step` 변화 + `visit_flow_log` 행**. 같은 방문이 귀가(대기)에 **두 번 이상** 들어온다(dev 실측) → 멱등 필요 | `emr/sync_schedules.py:322-380` · `services/board_transactions.py:471-489` · `services/write_stage.py:1-15 · 40-51` · `services/ext_charty.py:132-174` |
| Q3 | 방문 → 그날 한 시술 → 진료항목 | **`visit_task.treatment_item_id` 가 작업 행에 직접 있다**(KOS `procedureConfiguration.medicalServiceConfiguration.id`). 코스(group) 옵션도 작업이 구성마다 하나씩이라 작업마다 자기 진료항목 1개. 「했다」 = `status='done'` · 기타 작업 = `kind='etc'`(진료항목 비어 있음) | 판정 = `kind='procedure' ∧ status='done' ∧ treatment_item_id IS NOT NULL` 로 충분. 옵션 · 구성 · 구매를 거칠 필요 없음 | `models/task.py:85-158` · `emr/kos/mapper.py:454-510` · `emr/kos/mapper_purchase.py:82-93` · `emr/sync_schedule_sales.py:297-328` · dev 실측 §3 |
| Q4 | 검색 다섯 칸 원천 | 다섯 칸 모두 동기화로 채워짐(dev 226건: 이름 · 코드 · 시술 100% · 약물 159 · 기기 63 · 용량 150 · 게시 상태 전부 `published`). **단 DAY 진료항목은 「살아 있는 상품 옵션 · 구성에 쓰인 것」만 받는다** | KOS 진료항목 화면 전체와 DAY 목록이 다를 수 있다(사용자가 말한 324 vs dev 226 — KOS 쪽 수는 확인 안 됨). 상품에 안 걸린 진료항목은 설정에서 고를 수 없다 | `emr/kos/sale_reads.py:3-6 · 88-101` · `emr/sync_menu.py:8-11 · 206-288` |
| Q5 | 목록 시안 칸 원천 | 이름 `customer.name` / 영문 `passport_surname · passport_given_names` · 방문일 `visit.reserved_start_at`(병원 날짜) · 상담실장 = 고객 목록과 같은 규칙(`consultation.counselor_id` → 없으면 `visit.consultation_info_counselor_id`) · 유입 `visit.funnel_id`(방문) 또는 `customer.funnel_id`(고객) · 시술명 = `visit_task.product_title` + `option_title` | 「상담실장 = 실장 · 총괄」은 직무 **이름**(상담실장 · 상담총괄실장)이고 태그 `counselor` 는 코디 · 관리자에도 붙어 있다 → 거르는 기준 정할 것. 유입 경로 원천 둘 중 하나 정할 것 | `queries/customers.py:234-305 · 354-357 · 547-549 · 658-661` · `models/customer.py:78-111` · dev 실측 §5 |
| Q6 | 설정 화면 자리 | 레일 「설정」 → `/settings/staff` · 헤더 탭 셋(직원 · 직무 권한 · 시술실 관리) = `menu.py header_tabs`. 라우터 `routers/staff_settings.py` · `routers/room_settings.py` | 해피콜은 **헤더 탭 넷째** 자리가 후보. 「KOS 에서 받음 · 읽기 전용」 표시 패턴은 코드에서 **못 찾음** | `day/menu.py:20-27 · 56-63 · 66-80` |
| Q7 | 정해진 시각에 도는 일 | **없음.** taskiq scheduler 가 **간격(interval)** 태스크만 발행(10초 · 60초 · 3600초). cron(시각) 태스크 0 | 「적용일」 · 「끄면 앞날 줄 지움」은 시각 작업 없이 설정 저장 · 귀가 때 처리해야 한다 | `runtime/scheduler.py` · `day/tasks/emr.py:1-35 · 285-310` · `runtime/tasks.py:19` |

---

## Q1. 동기화 행 수명

### 1-1. 공통 장치 — `external_ref` 와 `Refs.link` · `mark_absent`

- `Refs.link`(`emr/sync_references.py:244-349`): 외부 id 마다 `external_ref` 를 `INSERT … ON CONFLICT (hospital_id, vendor, entity_type, external_id) WHERE deleted_at IS NULL DO UPDATE` — **이미 있으면 그 `entity_id`(DAY id)를 돌려준다**. 새 DAY id 는 처음 볼 때만 만든다(`:280` `uuid.uuid4()`). 같은 외부 id 는 늘 같은 DAY id.
- `Refs.mark_absent`(`:351-381`): 이번 응답에 없던 연결 → `external_ref.is_present_in_source=false` + DAY 행 `deleted_at=now`. **행을 지우지 않는다**(물리 DELETE 없음 — `emr/sync_sale_writes.py:3`).
- 되살림: 다시 나타나면 `link` 가 같은 `entity_id` 를 돌려주고(`is_present_in_source=true`), 각 반영이 행을 `deleted_at: None` 으로 upsert(`emr/sync_tasks.py:400` · `emr/sync_menu.py:165 · 237` 등).
- `external_ref` 자체를 지우는 길은 `services/image_writes.py:153-166 unlink`(사진 연결 해제)뿐 — `visit_task` 에 대해서는 못 찾음.

### 1-2. 작업 테이블 = `visit_task`

- 외부 id = **일정 id + `:` + KOS `sequence`**(`emr/sync_tasks.py:91-93` — 「KOS 작업은 id 가 없다」). DAY id 는 `link(TASK, …)` 로(`:305-310`).
- 쓰기 = `tables.VISITTASK.write` → `SyncTable` upsert `ON CONFLICT (id) DO UPDATE`(`emr/sync_tables.py` `VISITTASK` · `emr/sync_persistence.py:27-46`). 매 회차 `deleted_at: None` 으로 쓴다(`:400`).
- 사라짐: 반영한 방문들 안에서 이번에 없던 작업 → `mark_absent(..., within=그 방문들의 작업)`(`:499-516`). 필수 칸이 빠져 매핑에서 뺀 작업(`skipped_task_sequences`)은 사라짐으로 보지 않는다(`:500-504`).
- 진료항목 칸(`treatment_item_id`) · 시술권(`ticket_id`) · 기기(`machines`)는 **판 반영과 따로** `apply_task_refs` 가 같은 행을 UPDATE(`emr/sync_schedule_sales.py:297-328`) — 행을 새로 만들지 않는다(`:229-231` 「판 반영이 아직 만들지 않은 작업」은 건너뜀). 호출: `services/emr_sale_sync.py:351`(오늘 구매 태스크) · `emr_date_sync.py:300` · `emr_backfill.py:575`.
- DAY 조작이 작업을 바꿀 때도 같은 행을 UPDATE(예: `services/board_tasks.py:225-229`).

dev 실측: `visit_task` 살아 있음 1,558 · 지움 표시 86 · `external_ref(entity_type='visit_task')` 1,644 중 `is_present_in_source=false` 86. 같은 (방문, sequence) 살아 있는 행 중복 0.

### 1-3. 메뉴 (`sync_menu.py` — 기준 정보 1시간)

| 표 | 방식 | 사라짐 | 근거 |
|---|---|---|---|
| `treatment`(시술) | `link` + upsert(같은 id) | 응답에 없으면 `deleted_at` | `emr/sync_menu.py:155-171` |
| `machine` · `medicine` | `link` + upsert(같은 id) | **표시 안 함**(옵션에서 빠졌다고 KOS 삭제가 아님) | `:8-11 · 173-204` |
| `treatment_item`(진료항목) | `link` + upsert(같은 id) · 가격 · 시간 · 간격은 덮지 않음(`keep_existing`) | **KOS 가 `deleted:true` 를 줬을 때만** `deleted_at` | `:206-252 · 279-288` |
| `treatment_item_machine` · `_medicine` | 복합 PK upsert · 없으면 `deleted_at` · 다시 오면 **같은 키 행을 되살림** | 부모(진료항목)마다 | `:255-276` · `emr/sync_sale_writes.py:84-118` |
| `product_option` | `link` + upsert(같은 id) | 응답에 없으면 `deleted_at` | `:357-408` |
| `product_option_composition` | **KOS id 없음** — `(option_id, sort_order)` 로 **살아 있는 행만** 맞춰 id 재사용 · 남는 옛 행 `deleted_at` · 맞는 살아 있는 행이 없으면 **새 uuid** | 순서가 바뀌면 같은 id 가 다른 구성을 가리킴 | `:437-479` · `emr/sync_sale_writes.py:121-153` |
| `medicine_machine_ref`(약물 · 기기 참조 행) | (owner, kind, sort_order) 마다 · 빠지면 `deleted_at` · 없으면 새 uuid | | `emr/sync_kos_keys.py:543-600` |

### 1-4. 구매

| 표 | 방식 | 근거 |
|---|---|---|
| `purchase` · `purchase_item` · `purchase_transaction` | `link`(KOS `purchaseId` · `purchaseItemId` · 거래 id) + upsert · 사라짐 = 그 구매 안에서 `mark_absent` | `emr/sync_purchases.py:128 · 223-292 · 330-387` |
| `purchase_item_composition` | KOS id 없음 — KOS 키 보충의 `ChildRule(PurchaseItemComposition, "purchase_item_id")` · 열쇠 = `sort_order` · **살아 있는 행만** 맞추고 없으면 새 uuid · 빠지면 `deleted_at` | `emr/sync_kos_keys.py:131-138 · 395-470` |
| `purchase_price_adjustment` · `purchase_assignee` | `replace_keyed`(살아 있는 행만 재사용) | `emr/sync_purchases.py:390-440` |

### 1-5. 「동기화가 부모 아래 행을 고른다(DAY-SPEC-002 ㉔ · 0010)」 주석의 실제 뜻

`models/purchase.py:99 · 201 · 213 · 248` · `models/menu.py:169` 의 이 주석은 **인덱스 설명**이다 — `Index("ix_<표>_<부모>_id", 부모_id)`. 동기화가 「부모 id 로 그 아래 살아 있는 자식들을 한 번에 읽어(`select … where parent IN (…) and deleted_at IS NULL`) 이번 응답과 맞추고 남는 것을 `deleted_at`」하는 조회(`replace_keyed` · `replace_links` · `_absent_within` · `_soft_delete_missing` — `emr/sync_sale_writes.py:84-153` · `emr/sync_references.py:384-405`)를 빠르게 하려고 0010 에서 걸었다. 행을 다시 만든다는 뜻이 아니다. 다만 **KOS id 가 없는 자식**(`*_composition` · 가격 조정 · 담당)은 그 맞추기가 「살아 있는 행 + 열쇠」뿐이라 한 번 `deleted_at` 된 뒤 같은 열쇠로 돌아오면 새 id 가 된다.

### 1-6. 해피콜이 작업 FK 를 들 때 — 깨질 수 있는 경우 전부

| # | 무엇이 | 언제 | 해피콜 FK 가 어떻게 되나 | 근거 · 실측 |
|---|---|---|---|---|
| F1 | KOS 에서 작업이 지워지거나 일정에서 빠짐 | 다음 일정 회차(10초 · 소켓 신호) | FK 는 그대로 · **가리킨 `visit_task` 가 `deleted_at`** | `sync_tasks.py:499-516` · dev: 귀가 완료 방문 아래 지워진 작업 8 |
| F2 | 지운 작업이 다시 나타남 | 다음 회차 | 같은 id 로 되살아남 — FK 그대로 유효 | `sync_references.py:244-349` |
| F3 | KOS 가 **같은 sequence 를 다른 작업에 다시 씀** | KOS 동작에 달림 | 같은 DAY id 의 이름 · 진료항목 · 상태가 **다른 작업 값으로 덮인다**(FK 는 살아 있으나 뜻이 바뀜) | 외부 id = `일정:sequence`(`sync_tasks.py:91-93`) · **KOS 가 sequence 를 재사용하는지 확인 안 됨** |
| F4 | 방문 자체가 사라짐(KOS 삭제 · 다른 날로 옮김) | 날짜 창 반영 · `reconcile_absent_visits` | `visit.deleted_at` · **작업 행은 이 경로로 지워지지 않는다**(방문 사라짐은 `Visit` 만 표시) · 다른 날로 옮긴 예약은 그날 다시 보이면 되살아남 | `sync_schedules.py:400-424 · 643-669` · dev: 귀가 완료 + 지워진 방문 0 |
| F5 | 작업 상태가 귀가 뒤 바뀜(done → canceled 등) | 다음 회차 | 같은 행 UPDATE — FK 그대로 · 「했다」 판정이 뒤집힐 수 있음 | `sync_tasks.py:372-401` |
| F6 | 작업의 진료항목이 KOS 에서 바뀜 | 오늘 구매 태스크 | `visit_task.treatment_item_id` UPDATE — 해피콜이 따로 잡은 대상과 어긋날 수 있음 | `sync_schedule_sales.py:313-326` |
| F7 | 진료항목이 KOS 에서 명시 삭제 | 기준 정보 1시간 | `treatment_item.deleted_at` · id 유지 → 해피콜 설정의 진료항목 FK · 작업 FK 모두 유지 | `sync_menu.py:279-288` |
| F8 | 해피콜이 `product_option_composition` · `purchase_item_composition` 를 가리킬 경우 | 메뉴 · 구매 회차 | 순서 변경이면 **다른 구성**을 가리키고, 지웠다 돌아오면 **새 id**(옛 FK 는 지워진 행) | `sync_sale_writes.py:121-153` · `sync_kos_keys.py:395-470` |

정리: `visit_task` · `treatment_item` 은 「지우고 새로 만들기」가 없다. 남는 위험은 **soft delete 된 행을 가리킴(F1 · F4)** 과 **sequence 재사용(F3, 확인 안 됨)**.

---

## Q2. 귀가 입구 전수

### 2-1. grep 명령 · 히트 수 (ref `1a3741e8`)

| # | 명령 | 히트 | 귀가 관련으로 남은 것 |
|---|---|---|---|
| A | `git grep -n "FlowStep.COMPLETED" 1a3741e8 -- backend/day backend/runtime scripts` | 9 | 쓰기 0 — 전부 읽기 · 표시 · 비교 |
| B | `git grep -n "ReservationStatus.COMPLETED" 1a3741e8 -- backend/day scripts` | 8 | 쓰기 0 — 매퍼 값 대응(`emr/kos/mapper.py:114`)과 읽기 |
| C | `git grep -nE "flow_step\s*=\|\"flow_step\"\s*:\|flow_step=\|values\(.*flow_step\|\.flow_step = " … \| grep -v "=="` | 33 | DB 에 단계를 쓰는 곳 3: `emr/sync_schedules.py:352` · `services/board_transactions.py:479` · `services/ext_charty.py:137 · 167`(상담). 나머지 = KOS 쓰기 의도(`FlowStepWriteData` 13) · 표시 · 매퍼 |
| D | `git grep -niE "discharge\|귀가" 1a3741e8 -- backend/day/services backend/day/routers backend/day/emr backend/day/tasks` | 80(전체 `backend/day` 283) | 귀가 조작 진입점: `routers/board.py:619`(귀가 대기) · `routers/api/board.py:432`(앱) · `routers/board.py:671-686`(귀가 대기 취소) · `routers/reservation_detail.py:627-639`([귀가 처리]) — 나머지는 귀가희망시각(`desired_discharge_at`) · 주석 |
| E | `git grep -nE "VisitFlowLog\(\|VISITFLOWLOG\.write\|insert\(VisitFlowLog\|FlowLogSource\.(DAY\|EXTERNAL)" …` | 8 | 단계 이력 쓰는 곳 3: `sync_schedules.py:368-380` · `board_transactions.py:481-489` · `ext_charty.py:134 · 170` |
| F | `git grep -n "hospital_lock=False" …` | 4 | 쓰기 확인 사본 반영 2(`emr_sync.py:373` · `ext_sync.py:617 · 642`) |
| G | `git grep -n "apply_schedules(" … \| grep -v tests` | 6 | 호출자 6(아래 2-2 ①) |
| H | `git grep -nE "flow_step\|PROCEDURE_DONE\|COMPLETED\|completed\"" 1a3741e8 -- backend/day/emr/kos/demo scripts backend/day/bootstrap` | 13 | 데모 · 스크립트의 단계 쓰기 **0**(데모는 KOS 데모 테넌트에 쓰고 동기화로 들어옴) |
| I | `git grep -nE "home\|discharge\|귀가" 1a3741e8 -- app/lib \| grep -iE "api\|post\|귀가\|/home"` | 15 | 앱 귀가 조작 1: `app/lib/state/board_controller.dart:243`(`/api/visits/$visitId/home` = 귀가 대기) |

「귀가」가 두 단계다: `procedure_done` = **귀가 대기**(시술 끝 · 화면 「시술 완료」) · `completed` = **귀가 완료**(`enums/visit.py` `FlowStep` · `presentation/room_settings.py:35`). 아래는 둘 다 센다.

### 2-2. 경로별

| # | 경로 | 들어가는 단계 | 파일:줄 | transaction 경계 | 같은 방문 두 번? |
|---|---|---|---|---|---|
| ① | **KOS 사본 반영** `apply_schedules` — 방문 행 upsert + 단계가 바뀌면 `visit_flow_log(source=external)` 한 줄 | KOS 의 모든 단계(KOS 화면 귀가 · DAY 쓰기 뒤 다시 읽기) | `emr/sync_schedules.py:84-130 · 322-380` | 부르는 쪽 transaction 하나에 방문 · 단계 이력 · 작업(`_apply_tasks` `:386`) · 상담까지 같이 | 예 — 단계가 바뀐 것을 볼 때마다 한 줄(`:368`) |
| ①-a | 정기 일정 회차(10초 · 소켓 붙은 병원은 60초 안전망 + 리스너 신호) | | `services/emr_sync.py:358-406`(`hospital_lock=False · only=changed`) ← `tasks/emr.py:126 · 293` | 방문 단계 transaction 하나(`:358` 열고 `:406` commit) — 그 안에 쓰기 확인 · `apply_stages` 까지 | |
| ①-b | 예약 현황 다른 날짜 최신화 | | `services/emr_date_sync.py:207` ← `tasks/emr.py:246-260` | 날짜 잠금 transaction | |
| ①-c | 달 단위 백필 | | `services/emr_backfill.py:353` ← `public.py:59 run_kos_backfill` | 창마다 | |
| ①-d | ext · 화면 다시 읽기(날짜) | | `services/ext_sync.py:98-108` ← `routers/api/ext.py:473` · `tasks/ext_refresh.py:48` | | |
| ①-e | ext · 화면 다시 읽기(고객 이력 · 방문) | | `services/ext_sync.py:383-435` ← `refresh_history`(`api/ext.py:490 · 507 · 605` · `tasks/ext_refresh.py:54`) · `refresh_visit`(`api/ext.py:586` · `customer_visit_memos.py:137` · `today_procedures.py:230` · `tasks/ext_refresh.py:57`) | | |
| ①-f | 쓰기 확인 사본 반영 | | `ext_sync.save_visit_snapshot` ← `services/write_confirm.py:127` · `services/memo_writes.py:221` · `ext_sync.stage_visit_snapshot` ← `services/schedule_signal_confirm.py:281` | 확인 transaction(병원 잠금 없이 방문 잠금) | |
| ② | **현황판 [귀가 대기]** `board_tasks.home` → `_flow(PROCEDURE_DONE)` + `visit_flow_log(source=day)` + KOS `change-flow-step` | `procedure_done` | `services/board_tasks.py:246-290` · `services/board_transactions.py:461-489` ← 웹 `routers/board.py:619` · 앱 `routers/api/board.py:432` | **연결 병원**: 조작을 savepoint 에서 돌리고 차이를 `event_log.payload.stage` 로 옮긴 뒤 되돌림(`board_transactions.py:395-436` · `write_stage.py:1-15`). DAY 단계는 **KOS 확인 때** `write_settle.apply_stages` → `write_stage.apply` 가 같은 행을 다시 씀(호출: `emr_sync.py:64 · 402` · `write_confirm.py:344 · 498` · `schedule_signal_confirm.py:293`). **연결 없는 병원**: 바로 commit(`board_transactions.py:404-409`) | 예 — 확인 재생이 `day` 한 줄, 동기화가 먼저 보면 `external` 한 줄 더 |
| ③ | **현황판 [귀가 대기 취소]** `board_home.undo_home` | `procedure_done` → 그 앞 단계(보통 `procedure`) | `services/board_home.py:30-88` ← `routers/board.py:671-686` | ②와 같음 | — (되돌리기) |
| ④ | **예약 상세 [귀가 처리]** `reservation_care_writes.discharge` — 열린 작업 취소 + KOS `COMPLETED` 쓰기만 큐에 넣음. **DAY 단계를 직접 쓰지 않음** → 확인 뒤 ①-f 가 `completed` 를 반영 | `completed` | `services/reservation_care_writes.py:602-669` ← `routers/reservation_detail.py:627-639` | 큐 · `event_log` commit(`reservation_write_base.py:393-402`) → 반영은 ① | 예(①) |
| ④' | ④는 연결 없는 병원에서 **안 된다** — `vendor_of` 가 `KosUnavailable`(`reservation_write_base.py:87-91`) | | | | |
| ⑤ | KOS 쪽 되돌리기 — KOS 화면에서 귀가를 풀면 ① 이 새 단계를 반영 | `completed`/`procedure_done` → 앞 단계 | ① 과 같음 | ① | dev 실측(아래) |
| ⑥ | ext 차티 | `consultation` 만(귀가 아님) | `services/ext_charty.py:132-174` | | |

dev 실측(`visit_flow_log` 다음 단계 짝): `procedure_done → procedure` 31 · `→ completed` 24 · `→ procedure_done` 19(같은 단계 연속 = ①과 ② 확인 재생이 둘 다 쓴 것으로 보임) · `→ procedure_waiting` 3 · `→ consultation_waiting` 2 · `→ reception` 1 · **`completed → procedure_waiting` 1 · `completed → reception` 1**(귀가 완료도 되돌려진다). 단계 이력 출처: `procedure_done` external 105 · day 50 · `completed` external 157(DAY 출처 `completed` 0 — ④ 가 ① 로 들어오기 때문).

### 2-3. 생성 함수를 꽂을 한 자리

- **모든 입구가 지나는 함수는 없다.** 단계를 DB 에 쓰는 곳은 ① `sync_schedules.py:322-380`, ② `board_transactions.py:471-489`(연결 병원은 `write_stage.apply` `write_stage.py:260-304` 가 재생 — 일반 행 차이 재생기라 표 이름으로만 안다), ⑥ 셋.
- 공통 관찰점: **`visit.flow_step` 이 귀가 단계로 바뀜 + 같은 transaction 의 `visit_flow_log` 행**(세 경로 모두 쓴다 — 2-1 E).
- 이미 있는 「새로 귀가한 방문」 판정: `queries/sale_rereads.py:34-79 closing_marks · newly_closed`(반영 전 · 뒤 오늘 방문의 `completed` 를 비교). 그러나 **정기 회차(①-a)에서만** 쓰고(`emr_sync.py:361 · 388`), 날짜 최신화 · 백필 · ext · 쓰기 확인 경로에는 없다. 그리고 `completed` 만 보고 `procedure_done` 은 안 본다.
- 후보(결정 아님): (가) `apply_schedules` 끝 + `write_stage.apply` 끝 + `_flow_as` 세 곳에 같은 함수 · (나) 「귀가 단계로 바뀐 방문」 을 `visit_flow_log` 로 찾아 처리하는 한 함수를 각 commit 앞에서 부름 · (다) DB 트리거. → **정할 것 D2**.

---

## Q3. 방문 → 그날 한 시술 → 진료항목

- **방문의 작업** = `visit_task.visit_id`(인덱스 `ix_visit_task_visit_id` 살아 있는 행만 · `models/task.py:88-92`). 한 방문 = 그날 한 일정(`models/visit.py:64-65` 「KOS 스케줄 1건 = 1행」).
- **상태** `TaskStatus` = `not_started · waiting · ready · done · canceled`(`enums/task.py`). 「실제로 했다」 = `done`(KOS `completedDateTimeUtc` → `completed_at` · `emr/kos/mapper.py:502`).
- **종류** `TaskKind` = `procedure` · `etc`. 기타 작업(방 배정 · 마취 · 시트팩 …)은 `kind='etc'` + `etc_task_type_id`, 방 배정은 추가로 `is_room_assign=true`(`models/task.py:112-117 · 157` · `emr/sync_tasks.py:183-194`).
- **진료항목** = `visit_task.treatment_item_id`(FK `treatment_item.id` · `models/task.py:122`) — KOS 작업의 `procedureConfiguration.medicalServiceConfiguration.id`(`emr/kos/mapper_purchase.py:82-93`)를 `external_ref` 로 바꿔 `apply_task_refs` 가 채운다(`emr/sync_schedule_sales.py:208-244 · 297-328`). 옵션(`product_option_id`) · 시술권(`ticket_id`) · 시술(`treatment_id`)도 작업에 같이 있다(`models/task.py:140-145`).
- **코스(group) 옵션**: KOS 가 구성마다 작업을 하나씩 만들고 각 작업이 자기 진료항목을 가진다.

dev 실측(살아 있는 작업):

| kind | status | 수 | 진료항목 있음 | 옵션 있음 | 기타 작업 종류 있음 |
|---|---|---|---|---|---|
| procedure | done | 508 | 508 | 508 | 0 |
| procedure | ready / waiting / canceled | 242 / 43 / 57 | 전부 | 전부 | 0 |
| procedure | not_started | 259 | 255 | 255 | 0 |
| etc | (전체) | 449 | **0** | 0 | 449(방 배정 389) |

| 옵션 type | 작업 수 | 작업 진료항목 = 옵션 진료항목 | 작업 진료항목 ∈ 그 옵션 구성 |
|---|---|---|---|
| single | 906 | 906 | — |
| group | 199 | 0 | **199** |

- 작업이 가리키는 진료항목 중 살아 있는 `treatment_item` 에 없는 것 0.
- **상담만 한 방문**: 귀가 대기 · 귀가 완료 방문 230 중 `procedure ∧ done` 작업이 없는 방문 **104**(상담 뒤 귀가 · 방 배정만 등). → 판정에서 자연히 빠진다.
- 「모든 시술」 대상 거르기: `kind='procedure'` 하나로 기타 작업이 빠진다(기타 작업은 진료항목도 비어 있음). 추가로 `treatment_item_id IS NOT NULL`.
- 주의: 진료항목 칸은 **판 반영과 다른 태스크**(오늘 구매 · `sync_sales_hospital`)가 채운다(`emr/sync_schedule_sales.py:5-7` · `tasks/emr.py:211`). 귀가 반영 commit 시점에 막 생긴 작업이면 아직 비어 있을 수 있다(dev: `not_started` 4건이 비어 있음).

---

## Q4. 진료항목 검색 다섯 칸 원천

| KOS 화면 칸 | DAY 칸 | 동기화 근거 | dev(DEMO) 채움 |
|---|---|---|---|
| 진료항목명 | `treatment_item.title`(NOT NULL) | `emr/sync_menu.py:222` · 매퍼 `emr/kos/mapper_menu.py` | 226 / 226 |
| 진료항목 코드 | `treatment_item.code` | `sync_menu.py:221` | 226 / 226 |
| 시술 | `treatment_item.treatment_id` → `treatment.name` | `sync_menu.py:155-171 · 226` | 226 / 226 (시술 표 살아 있음 804) |
| 약물 | `treatment_item_medicine` → `medicine.name` | `sync_menu.py:261-276` · `sale_reads.py:114-118` | 진료항목 159개에 연결 · 약물 44 |
| 기기 | `treatment_item_machine` → `machine.name` | `sync_menu.py:255-276` | 진료항목 63개에 연결 · 기기 19 |
| 용량 및 단위 | `treatment_item.unit_type` · `unit_value` | `sync_menu.py:227-228` | 150 / 226 (KOS 화면 「해당 없음」 과 같은 뜻으로 보이나 대조 안 함) |
| 게시 여부 | `treatment_item.status`(열린 문자열) | `sync_menu.py:225` | 226 전부 `published` — 다른 값 관찰 0 |

- **범위 한계**: 내부 API 만 부르고(공개 API 0), 진료항목 · 약물 · 기기를 **살아 있는 상품의 옵션 · 구성의 `medicalService`** 에서 모은다(`emr/kos/sale_reads.py:3-6 · 88-101`). → 어느 옵션에도 안 쓰인 진료항목은 DAY 에 없다. 사용자가 말한 KOS 진료항목 수 「324」(`_RESUME.md` §2 마지막 줄)와 dev 226 의 차이가 이것일 가능성 — **KOS 화면 전체 수는 확인 안 됨**(DEMO 와 명동점도 다름).
- 진료항목 · 약물 · 기기는 「옵션에서 빠짐」을 사라짐으로 보지 않는다(`sync_menu.py:8-11`) → 한 번 받은 것은 남는다.
- 진료항목 이름은 KOS 수정을 따라간다(같은 id upsert) — 설계 「FK 참조 · 이름은 동기화를 따라감」과 맞다.

---

## Q5. 목록 시안 칸 원천

시안 칸(`reference/2026-12-03-day-design/pages/customer/happycall.html:98`): 고객 이름 · 타입 · 방문일 · 시술명 · 상담실장 · 유입 경로 · 발송 여부.

| 칸 | 원천 | 근거 | dev(귀가 대기 · 완료 방문 230) |
|---|---|---|---|
| 고객 이름(한글) | `customer.name` · 발음 `name_pronunciation` | `models/customer.py:78-79` · 고객 목록 검색 `queries/customers.py:273` | 발음 있음 26 |
| 영문 | `customer.passport_surname` · `passport_given_names` | `models/customer.py:80-81` | 있음 14 |
| 방문일 | `visit.reserved_start_at` → 병원 날짜(`_visit_day` `func.timezone(zone, …)`) | `queries/customers.py:157-158` | — |
| 상담실장 | 고객 목록 규칙: `consultation.counselor_id` → 없으면 `visit.consultation_info_counselor_id` | `queries/customers.py:354-357` | 92 / 92 |
| 상담실장 거르기(실장 · 총괄) | 직원 `staff.job_role_id` → `job_role.name` · `tags` | `enums/staff.py JobRoleTag`(7개 고정) | 직무 이름 「상담실장」 4명 `{counselor}` · 「상담총괄실장」 5명 `{counselor,admin}` · 그런데 태그 `counselor` 는 「코디」 7 · 「관리자」 13 에도 있음 |
| 유입 경로 | 방문 `visit.funnel_id` → `funnel.name`(방문 상세가 씀) / 고객 `customer.funnel_id`(또는 `legacy_funnel_id`) | `queries/customers.py:547-549` · `:658-661` | 방문 62 · 고객 118 |
| 시술명(상품 + 옵션 트리) | 작업 스냅샷 `visit_task.product_title` + `option_title`(그때 값) · 참조 `product_option_id` | `models/task.py:103 · 140-141` | — |
| 타입(해피콜 이름 칩) · 발송 여부 | 새 표(해피콜) — 지금 없음 | | |

- 고객 목록이 이미 쓰는 쿼리: `queries/customers.py:234-305 list_customers`(병원 · 고객 · 최근 방문 lateral · 상담사/원장 검색 `_staff_match` `:204-231` · 직원 이름 `staff_names` `:349-351` · 「온 방문」 판정 `_attended` `:161-170`). 방문 행 묶음 `visits_by_ids` `:369`.

---

## Q6. 설정 화면 자리

- 레일: `RAIL` 의 `("settings", "설정", "settings")`(`day/menu.py:20-27`) → `can_manage_settings` 면 `/settings/staff`(`:56-63`). prod 임시 메뉴(`PROD_HREFS` · `board_only` `:41-50`)가 아직 있다.
- 헤더 탭: `header_tabs` 가 설정 화면일 때 셋 — 직원 `/settings/staff` · 직무 권한 `/settings/roles` · 시술실 관리 `/settings/rooms`(`:66-80`, DAY-SPEC-010 §2 「셋째」).
- 라우터 · 템플릿: `routers/staff_settings.py`(GET `/staff` `:155` · `/roles` `:252` …) + `templates/staff_settings.html` · `partials/staff_settings_*.html` 11개 / `routers/room_settings.py`(GET `""` `:276` · POST 다수) + `templates/room_settings.html` · `partials/room_settings_*.html` 4개.
- 모달(등록 · 수정) 본: `partials/room_settings_dialogs.html` · `partials/staff_settings_editor.html`.
- 「KOS 에서 받음 · 읽기 전용」 상태 표시 패턴: `git grep -nE "KOS 에서 받|읽기 전용|read_only|readonly|kos_managed|is_managed"`(templates · 설정 라우터 · services) → 설정 화면에는 **없음**(차트 · 수납 · 오더 메모 읽기 전용만). 시술실 관리는 연결 있으면 KOS 쓰기로 고친다(`routers/room_settings.py:394 · 437`).
- 해피콜은 DAY 전용이라 KOS 읽기 전용 표시가 필요 없다. 진료항목 선택 목록(Q4)만 KOS 사본이다.

---

## Q7. 매일 도는 일

- 스케줄러: `runtime/scheduler.py` — taskiq `LabelScheduleSource`, 태스크 데코레이터의 `schedule=[{"interval": …}]` 만. 프로세스 하나.
- 주기 태스크 전부(`git grep -n "schedule=\["`): `day.emr.sync_schedules`(10초) · `sync_master`(3600초) · `sync_purchase_history`(60초) · `send_outbox`(10초) · `runtime.tasks` ping(`tasks/emr.py:285-310` · `runtime/tasks.py:19`).
- **cron · 정해진 시각 태스크 0**(`git grep -n cron` 코드 히트 0 — `seed/glossary.json` 의 「microneedling」 문자열만).
- 「적용일」 · 「해피콜 끄면 앞날 줄 지움」에 쓸 시각 작업은 지금 없다(만들자는 제안 아님).

---

## 정할 것

| # | 무엇 | 왜 | 갈래(결정 아님) |
|---|---|---|---|
| D1 | 「귀가」 = 귀가 대기(`procedure_done`)인가 귀가 완료(`completed`)인가 | 두 단계가 따로 있고 입구가 다르다(현황판 [귀가 대기] 는 `procedure_done` · 예약 상세 [귀가 처리] 는 `completed`). 귀가 대기 뒤 시술로 되돌아가는 일이 잦다(dev 31) | 귀가 대기 / 귀가 완료 / 둘 중 먼저 온 것 |
| D2 | 생성 함수를 어디에 꽂나 | 모든 입구가 지나는 한 함수가 없다(Q2-3). 단계를 쓰는 곳 셋(① 사본 반영 · ② DAY 조작 재생 · 연결 없는 병원 즉시) | 세 곳에 같은 함수 · `visit_flow_log` 기준 한 함수 · DB 트리거 |
| D3 | 같은 방문이 귀가에 두 번 이상 들어올 때 | dev 에서 `procedure_done` 연속 19 · 되돌렸다 다시 귀가 다수. 설계의 「(방문, 해피콜-주기) 중복 막기」와 「되돌리면 체크 안 된 줄 지움」이 같이 돌 때 다시 만들지 · 되살릴지 | 유일 제약으로 막고 되살림 / 새로 만듦 |
| D4 | 해피콜 줄이 가리킨 작업이 soft delete 되면(F1) · 귀가 뒤 작업이 `done` 에서 바뀌면(F5) | 설계는 설정 변경 · 끄기 · 귀가 되돌림만 다룬다 | 그대로 둠 / 체크 안 된 줄 지움 |
| D5 | KOS sequence 재사용 확인 | 작업 외부 id = `일정:sequence` 라 재사용되면 같은 DAY id 가 다른 작업이 된다(F3) | KOS 데모에서 작업 삭제 → 추가 실측(HAR · 조회) 필요 |
| D6 | 진료항목 칸이 귀가 순간 비어 있을 수 있음 | 진료항목 참조는 다른 태스크가 채운다(Q3 주의) | 귀가 때 비면 건너뜀 / 다음 채움 때 다시 판정 |
| D7 | 설정에서 고를 수 있는 진료항목 범위 | DAY 는 상품 옵션 · 구성에 쓰인 진료항목만 받는다(Q4). KOS 화면 전체와 다를 수 있다 | 지금 범위로 감 / 진료항목 전체 읽기 경로 추가(공개 API 0 원칙과 충돌 — 사용자 결정) |
| D8 | 「상담실장 = 실장 · 총괄」 판정 기준 | 직무 이름은 병원마다 다르고 태그 `counselor` 는 코디 · 관리자에도 있다 | 상담 기록의 상담사 그대로 / 직무 이름 / 태그 |
| D9 | 유입 경로 원천 | 방문(`visit.funnel_id` 62) · 고객(`customer.funnel_id` 118) 두 곳 · 채움이 다르다 | 방문 / 고객 / 방문 없으면 고객 |
| D10 | 시술명 칸 | 작업 스냅샷(`product_title` · `option_title`)과 해피콜 → 작업 FK 로 읽으면 같은 값 — 다만 기타 작업 · 취소 작업을 시술명에 넣을지 | `procedure ∧ done` 만 / 해피콜에 걸린 작업만 |
| D11 | 「적용일」 · 「끄면 앞날 줄 지움」 실행 시점 | 시각 작업이 없다(Q7) | 설정 저장 때 처리 · 귀가 때 비교 |
| D12 | 연결 없는 병원의 [귀가 처리] | 예약 상세 [귀가 처리]는 연결 없으면 `KosUnavailable`(②는 됨) — DAY 원장 병원의 귀가 입구가 ② 하나 | 해피콜 범위 밖이면 기록만 |

## 확인 안 됨

- KOS 가 작업 `sequence` 를 재사용하는지(D5).
- KOS 진료항목 화면 전체 수(명동점 · DEMO) — DAY 226 과의 차이.
- `treatment_item.status` 의 `published` 밖 값(dev 관찰 0).
- 용량 「해당 없음」 = `unit_type IS NULL` 인지 화면 대조.
