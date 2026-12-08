# research-1 — DAY DB 잠금 · 데드락 · 반복 UPDATE · 스키마 오류 (CENTURION_DAY #333)

- 코드 기준: CENTURION_DAY `origin/dev` `6536b08f`(워크트리 `CENTURION_DAY/day-db-lock-survey` · 읽기만). 아래 `파일:줄` 은 모두 `backend/day/` 기준.
- 실측: Log Analytics `log-centurion-prod`(`PGSQLServerLogs` · `DayContainerLogs_CL`) · DB `day`(`pg_stat_*` · 2026-12-07 10:17 UTC 조회) · `azure_sys` Query Store. SELECT 만 실행했고 터널은 닫았다.
- 시각은 UTC로 적고 KST(+9)를 괄호에 붙인다. id는 앞 8자만 적는다. prod 병원은 `aee75011`(명동점) 하나다.

---

## Q1 데드락 — 12-07 04:55:43 UTC (13:55:43 KST) · prod

### 답

짝은 **일정 「KOS 키 보충」 트랜잭션**과 **구매(sales) 동기화의 처방 반영 트랜잭션**이다. 두 쪽이 같은 날 방문(`visit`) 행 여러 개를 **서로 다른 순서로** 갱신했다.

- **이긴 쪽**은 `services/emr_kos_keys.py:115` `apply_isolated`(name=`schedules`)이다. → `emr/sync_kos_keys.py:689` `apply_kos_keys` → `:285` `update_rows` → `:310` 방문 행을 하나씩 `UPDATE visit SET <바뀐 칸> WHERE id=…`. 데드락 문장 `UPDATE day_prod.visit SET consultation_info_note=$1, updated_at=now() WHERE id=$2` 이 바로 이 문장이다. 바뀐 칸이 `consultation_info_note` 하나뿐인 방문이었다. 잡는 잠금은 병원 advisory(`day:ext-write:`)뿐이고 **`lock_visits`(순서 키 → 방문)는 잡지 않는다.**
- **진 쪽(데드락으로 실패)**은 `services/emr_sale_sync.py:431~442` → `emr/sync_schedule_sales.py:55` `apply_prescriptions`이다. `:69` 에서 `lock_visits`(오늘 방문 전부)를 잡지만 병원 advisory는 잡지 않는다. `:107~115` 에서 `UPDATE visit … WHERE id IN (오늘 방문 전부)` 를 한 문장으로 실행한다(행 잠금 순서 = 물리 순서).
- **교착의 꼴**: 두 쪽이 잡는 advisory가 서로 다르다(보충은 병원 하나, 구매는 방문들). 그래서 advisory로는 줄이 서지 않고 행 잠금에서 바로 만났다. 보충은 방문 A를 갱신한 뒤 방문 B를 기다렸고, 구매의 여러 행 UPDATE는 B를 먼저 잡은 뒤 A를 기다렸다.
- `apply_isolated` 의 docstring(`emr_kos_keys.py:124~126`)은 「같은 회차 잠금이라 같은 방문 · 작업 행을 두 쪽이 동시에 쓰지 않는다(deadlock 없음)」라고 적혀 있다. 이 말은 **같은 `schedules` 회차끼리만** 맞는다. `sales` 회차는 다른 Redis 잠금을 써서 같은 시각에 돈다.

### 근거 (확인됨)

- **DB 로그**(04:55:43 UTC)
  - `6b15f89b.28126b`(pid 2626155): `detected deadlock while waiting for ShareLock on transaction 7023142 after 1000.583 ms` → `ERROR: deadlock detected`
  - `6b15f89b.28126a`(pid 2626154): `still waiting … transaction 7023141` → `acquired … after 1003.846 ms` → `duration: 1004.596 ms execute …: UPDATE day_prod.visit SET consultation_info_note=$1::VARCHAR, updated_at=now() WHERE day_prod.visit.id = $2::UUID`
  - 그러니 **로그에 찍힌 consultation_info_note 문장은 이긴 쪽(2626154)의 것**이다. 진 쪽 문장은 로그에 없다(STATEMENT 줄 없음). 이슈 본문의 「이 문장에서 데드락으로 실패」는 바로잡아야 한다.
- **앱 로그 prod**(같은 1초)
  - `04:55:42.049` `Executing task day.emr.sync_sales_hospital`(일정 회차 `04:55:42.047 done` 직후 발행)
  - `04:55:43.109` WARNING `day.tasks.emr` `emr sales hospital=aee75011… failed: DBAPIError` → **진 쪽**
  - `04:55:43.166` INFO `day.services.emr_kos_keys` `emr kos keys schedules hospital=aee75011… {'written': {'visit': 2, 'consultation': 1, 'external_ref': 2}}` → **이긴 쪽**(방문 2행을 씀 = A · B 두 행 꼴과 맞음)
  - 같은 1초에 `emr outbox … done {}`(보낸 것 없음)이었다. `external_outbox` 의 04:50~05:00 UTC 생성분은 `call` 5행뿐이고 `consultation_memo` 는 0행이다 → `check_consultation_memo` 는 이 데드락과 무관하다.
- **두 연결 모두 `6b15f89b`(00:06:51 UTC에 열림)인 오래 사는 풀 연결**이다. 새 세션 하나짜리가 아니다.
- `pg_stat_statements` 에서 `UPDATE day_prod.visit SET consultation_info_note=$1, updated_at=now() WHERE id=$2` 는 calls 89, max 1005 ms이다. 1005 ms 한 번이 이 데드락 건이다.

### `consultation_info_note` 를 쓰는 경로 — 전수

`grep consultation_info_note`(tests · migrations 제외) 결과에 ORM · Core · 동기화 일반 칸 반영까지 더했다.

| # | 파일:줄 | 어떻게 쓰나 | 트랜잭션 경계 | 같은 tx에서 먼저 잡는 잠금 | 다른 행 갱신 · 순서 | prod에서 타나 |
|---|---|---|---|---|---|---|
| ① | `emr/sync_kos_keys.py:310`(`update_rows`) ← `emr/kos/mapper_kos_keys.py:300` `extra.put("consultation_info_note", …)` | Core `update(Visit).values(**diff)` — 바뀐 칸만 · 행마다 한 문장 | 부르는 쪽 tx: `emr_kos_keys.apply_isolated`(별도 tx · `:152~154`) · `emr_date_sync`(날짜 반영 tx 하나 · `:302`) · `ext_sync._save_scoped_schedules`(`:401`) · `emr_purchase_history:70` · `visit_payment_sync:117` · `catalog_handoff:282` · `emr_kos_keys_backfill:71` · `emr_kos_keys:208` | `lock_hospital`(`sync_kos_keys.py:689` — visit · customer 행이 있을 때) · **`lock_visits` 없음**(부른 쪽이 잡았으면 그것) | entity_type 마다(데이터 순서) `update_rows` → `external_updated`(external_ref). 행 순서 = KOS 응답 순서(**정렬 없음**) | **예 — 이번 이긴 쪽**(`apply_isolated` schedules) |
| ② | `services/memo_writes.py:218~224` `check_consultation_memo` | Core `update(Visit).values(consultation_info_note=got)` | **새 세션이 아니다.** 부르는 곳이 `write_confirm._check_kind_and_settle`(`:357~366`)이고 `sessions` = `_shared_factory(shared, …)`(`:272~289`) — `_NoCommit` 이라 `commit()` = flush. 앞 `save_visit_snapshot`(`:217`) · 뒤 `_settle_in` 과 **한 tx** | 첫 `sessions()` 진입 때 `lock_hospital` → `lock_visits`(순서 키 → 방문 · `write_confirm.py:284~285`). KOS 읽기(`:212` · `:215`)는 그 전, tx 밖 | `save_visit_snapshot` → `apply_schedules`(방문 · 작업 · 점유 …) + `apply_kos_keys` 뒤 이 UPDATE, 그다음 `_settle_in` | 예(연결 병원 상담 메모 확인) — 이번엔 해당 큐 행 0 |
| ③ | `services/ext_writes.py:300` `_set_memo` ← `:253` | ORM 속성 대입 → flush 때 `UPDATE … SET consultation_info_note, updated_at` | 요청 tx · `:255` commit | `lock_hospital`(`:245`) | event_log insert | **아니오** — `connection is None`(연결 없는 병원) 갈래만(`:252`) |
| ④ | `services/customer_visit_memos.py:150` | ORM 속성 대입 | 요청 tx · `:154` commit | `require_active_staff(lock=True)` → `lock_hospital`(`:116`) | event_log insert | **아니오** — `connection is None` 갈래만(`:144`) |
| (읽기만) | `queries/customers.py:137` · `services/ext_detail.py:153 · :326` | 읽기 | — | — | — | — |

- prod 병원은 `aee75011` 하나이고 `crm_connection`(kos)이 살아 있다(DB 확인) → ③ · ④ 는 prod에서 탈 수 없다. **확인됨.**
- 다른 꼴의 consultation_info_note UPDATE도 있다(`pg_stat_statements`): `SET reservation_group_id, reservation_zone_id, consultation_info_note …` 7회, `SET consultation_info_note, consultation_info_doctor_id …` 2회. 둘 다 ①의 `update_rows` 가 바뀐 칸 묶음에 따라 만드는 문장 꼴이다(추정 — 같은 함수 말고는 칸을 이렇게 묶어 쓰는 곳이 grep에 없음).

### 코디 메모 검증

- 「`check_consultation_memo` 의 UPDATE는 새 세션 한 문장이라 실패 쪽이 될 수 없다」는 **전제가 틀렸다.** 운영 경로(`_check_kind_and_settle`)에서는 `save_visit_snapshot` 과 같은 tx다(`write_confirm.py:258~289`). 다만 이 tx는 `lock_hospital` 과 `lock_visits` 를 둘 다 먼저 잡는다. 그래서 ①(병원 잠금) · `apply_prescriptions`(방문 잠금)와는 advisory에서 먼저 줄을 선다. 이 둘과 행 데드락이 날 길은 코드상 없다(추정 — advisory를 둘 다 잡는 것을 코드로 확인함).
  - 덧붙여: 정말 「새 세션 한 문장」이었다면 결론은 맞았을 것이다. 데드락에서 상대가 `ShareLock on transaction <내 xid>` 를 기다리려면 내 tx가 **이미 어떤 행을 바꿔 둔 상태**여야 한다. 첫 문장이 한 행 UPDATE면 그럴 수 없다(PostgreSQL 잠금 동작 · 추정).
- 「`customer_visit_memos.py:150` 은 연결 없는 병원 길이라 prod 명동점과 무관」은 **맞다**(위 표 ④ · 확인됨). `ext_writes.py:300` 도 같다.

### 확신

- 짝(보충 × 구매)은 **확인됨**(앱 로그의 실패 · 성공 시각과 DB pid 둘이 같은 1초에 맞음).
- 「겹친 행이 방문 두 개(A · B)」는 **추정(강함)**이다. 보충이 visit 2행을 썼고, 구매가 오늘 방문 전부를 한 문장으로 갱신한다. 진 쪽 문장은 로그에 없다.

---

## Q2 advisory lock `[24764,2596242778,1875018041,1]` 1초 대기

### 답

- 잠금 이름은 **`day:ext-write:aee75011-…`** = prod 명동점 **병원 잠금**(`emr/sync_partner_guards.py:19~22` `lock_hospital`)이다. **확인됨**: DB에서 후보 이름 전부의 `hashtextextended(name,0)` 를 계산했고, `(2596242778<<32)|1875018041 = -7295966247848345287` 과 맞는 것은 이 하나뿐이다. 후보는 prod · dev의 `outbox:visit:{방문}` · `board:{방문}` · `outbox:customer:{고객}` · `day:ext-write:{병원}` · `board-order:{병원}` 이었다.
- 대기는 12-07 UTC 기준 브리프의 5건이 아니라 **7건**이다(10:30 UTC까지): 05:09:02 · 06:46:32 · 07:16:12 · 07:20:22 · 07:23:12 · **07:40:42(1.37 s)** · **09:52:22**.
- **쥔 쪽 = 10초 일정 회차의 반영 tx**(추정 · 강함): `services/emr_sync.py:298~364`. `apply_schedules` 첫 줄 `emr/sync_schedules.py:97` 에서 `lock_hospital` 을 잡고 commit(`emr_sync.py:364`)까지 쥔다. 이 tx 안에는 일정 반영(방문 30여 개 · 고객 · 작업 · 점유) · `kos_calls.apply` · 공지 · 동행 정리 · `outbox.confirm` · 「방 배정」 잇기 · `write_settle` 이 모두 들어 있어 **DB 작업만으로 약 1초**다.
- **기다린 쪽 = 같은 10초에 돈 쓰기 큐 발송 회차의 2xx 뒤 다시 읽기**(추정 · 강함): `write_confirm._read_visit` → `ext_sync.save_visit_snapshot`(`ext_sync.py:557` → `:369` `lock_hospital`), 또는 종류별 확인 `_shared_factory`(`write_confirm.py:284`).
- **잠금을 쥔 채 KOS 같은 외부 HTTP를 부르는 경로는 찾지 못했다**(아래 전수). 1초를 넘긴 원인은 외부 호출이 아니라 **10초 일정 반영 tx 자체의 길이**다. 다만 그 tx가 병원 잠금을 처음부터 끝까지 쥐는 범위는 넓다.

### 근거

- **DB 로그**: 7건 모두 `still waiting for ExclusiveLock on advisory lock [24764,2596242778,1875018041,1]` → `acquired after 1007~1374 ms` 이다. 문장은 `SELECT pg_advisory_xact_lock(hashtextextended($1, $2))` 이고 사용자는 `day_prod_app`(06:46 이후 접두사로 확인)이다.
- **시각 꼴**: 7건 모두 10초 스케줄 틱(`…:01` · `…:11` …)에서 약 1.2초 뒤다. 같은 틱에 `day.emr.sync_schedules_hospital` 와 `day.emr.send_outbox_hospital` 이 함께 시작했다.
- **7건 모두 그 틱의 발송 회차가 실제로 보냈다**(`emr outbox … done {'sent': 1~2, 'confirmed_now': 1~2}`). 12-07 00:00~10:30 UTC에 보낸 회차는 32번이고, 그중 7번에서 1초 넘게 기다렸다.
- **쥔 쪽이 일정 회차인 이유**: 대기가 풀린(acquired) 뒤 **60~240 ms 안에** `emr schedules … done` 이 찍혔다(05:09:02.199 → 02.274 · 06:46:32.333 → 32.357 · 07:16:12.190 → 12.279 · 07:20:22.386 → 22.623 · 07:23:12.273 → 12.338 · 07:40:42.522 → 42.584 · 09:52:22.259 → 22.318). 일정 회차가 기다린 쪽이었다면 잠금을 얻은 뒤 반영 전체(약 0.8 s)가 남아 이렇게 빨리 끝날 수 없다. commit으로 놓은 쪽이 일정 회차라고 봐야 맞다. 발송 회차의 `done` 은 풀린 뒤 0.5~2.1 s 뒤였다(확인 · 반영이 이어짐).
- 일정 회차 전체 시간: 대기 없는 틱은 약 1.03 s(예: 04:55:41.014 → 42.047), 대기가 난 틱은 1.26~1.6 s였다.

### 병원 잠금(`lock_hospital`)을 잡는 곳 — 전수와 외부 호출 여부

`grep "lock_hospital("` 의 21곳이다.

| 파일:줄 | 경로 | tx 안 외부 HTTP |
|---|---|---|
| `emr/sync_schedules.py:97` | 10초 일정 반영(`emr_sync.run_schedules`) | 없음 — `fetch_schedules` · `fetch_notices_isolated` 는 tx 전(`emr_sync.py:292~293`). tx 안 함수(`kos_calls.apply` · `outbox.confirm` · `board_room_assign.complete_isolated` · `write_settle`)는 adapter를 받지 않음 |
| `emr/sync_kos_keys.py:689` | `apply_kos_keys`(보충 · 날짜 · 구매 이력 · 수납 · 카탈로그 · 백필 · ext 사본) | 없음 — 데이터를 받아 반영만. 부르는 쪽 tx의 길이를 따름(날짜 최신화는 KOS 읽기를 모두 tx 밖에서 끝냄 · `emr_date_sync.py` 머리말 C1) |
| `services/emr_sync.py:261` | 기준 정보 회차 | 확인 안 됨(이번 대기 시각에 기준 정보 회차 로그 없음) |
| `services/write_confirm.py:284` | 종류별 확인 `_shared_factory` | 없음 — 종류별 확인 8개(`write_kinds.CHECKS` · `memo_writes.kinds`)가 모두 KOS 읽기를 **첫 `sessions()` 전에** 끝냄(`reservation_notice.check_notice` · `image_writes.check_register` / `check_delete` · `customer_personal.check` · `catalog_handoff.check` · `checkout_delivery.check` · `staff_role_management.check_create` / `check_assign` · `memo_writes.check_consultation_memo` / `check_record_memo` 을 줄 단위로 확인) |
| `services/ext_sync.py:164`(`_save_customer`) · `:369`(`_save_scoped_schedules`) | ext · 확인 사본 저장 | 없음 — KOS 읽기는 부르는 쪽이 먼저(`write_confirm.py:115` · `:124`) |
| `services/ext_sync.py:350`(`refresh_visit` 404 갈래) | ext 새로고침 | `fetch_ext_visit`(`:344`)는 **잠금 전**. 다만 같은 `session` 이 `external_ids` SELECT로 tx를 연 채 KOS를 부른다(잠금 없음 · 연결만 잡음) |
| `services/ext_writes.py:200 · :245` · `services/customer_visit_memos.py:116` · `services/checkout_submission.py:94` · `services/consultation_checkout.py:626` · `services/ext_charty.py:59` · `services/reservation_request_ext.py:408 · :450 · :526 · :552` · `services/pen_charts.py:302 · :501` · `services/staff_role_management.py:92` · `services/auth.py:541` | 화면 · ext 쓰기 요청 | 본 것(`ext_writes.memo` · `customer_visit_memos.save`)은 적재 + commit 뒤 `outbox_kick.send_now` · `write_results.wait`(`customer_visit_memos.py:213~215`) — 기다림은 commit 뒤. **나머지 12곳은 줄 단위로 확인 안 함** |
| `emr/outbox_delivery.py` 발송(`_send_one` `:289~`) | 쓰기 큐 발송 | 병원 잠금을 잡지 않음. `_deliver`(KOS 쓰기)는 tx 밖(`:428` 주석 「transaction 밖」 · 세션 블록 사이) |

- 개념 기준(`para/areas/concept/back/external-write-queue.md` · SPEC-000 §2.2.5 「요청이 결과를 기다리는 동안 DB transaction · 행 잠금을 쥐지 않는다」)에 비춰 본 것: **본 경로들은 원칙을 지킨다.** 위반은 찾지 못했다. 1초 대기는 「잠금을 쥔 채 외부 호출」이 아니라 「병원 잠금을 쥔 DB tx가 넓고 길다」의 문제다.

### 확신

- 잠금 이름은 **확인됨**이다.
- 쥔 쪽 = 일정 회차, 기다린 쪽 = 발송 확인은 **추정(강함)**이다(시각 꼴 7/7 · 발송 7/7). pid와 작업을 직접 잇는 자료는 없다. 앱 로그에 pid가 없고, `DayContainerLogs_CL` 에 trace_id 칸이 없다.
- 「tx 안 외부 HTTP 없음」은 위 표의 「없음」 행만 **확인됨**이다. 화면 · ext 쓰기 12곳은 **확인 안 됨**이다.

---

## Q3 값이 같아도 반복되는 UPDATE

### 답 — 경로별

| 테이블 | 경로(파일:줄) | 값이 같아도 쓰나 | 매번 바뀌는 칸 | 그 칸을 읽는 곳 |
|---|---|---|---|---|
| `customer` | ① `emr/sync_schedule_customers.py:90` upsert(`ON CONFLICT (id) DO UPDATE SET chart_number … customer_notes, updated_at=now()` — **WHERE 없음**) | **예**(10초마다 오늘 고객 전부) | `updated_at` | `Customer.updated_at` 을 읽는 앱 코드 없음(grep `Customer.updated_at` 0) |
| `customer` | ② `:108~126` `write_customer_type` ← `:169`(고객마다 한 문장) | **예** — 조건이 `customer_type_observed_at <= observed_at` 뿐이라 매 회차 맞음 | `customer_type_observed_at` · `updated_at` | `customer_type_observed_at` 은 **자기 WHERE 가드에서만** 읽힘(`:121~122`) — 옛 응답이 새 값을 덮지 않게 하는 순서 가드 |
| `visit` | ① `emr/sync_schedules.py:334` `tables.VISIT.write` → `emr/sync_persistence.py:27` upsert(SET 전 칸 + `updated_at=now()` · WHERE 없음) | **예**(10초마다 오늘 방문 전부) | `updated_at` | `Visit.updated_at` 을 읽는 앱 코드 없음(grep 0) |
| `visit` | ② `emr/sync_schedule_sales.py:107~115`(구매 회차 · 10초) `UPDATE visit SET prescriptions_observed_at, prescriptions_read_ok, updated_at=updated_at WHERE id IN (…)` | **예** | `prescriptions_observed_at`(updated_at은 그대로 둠) | **읽힘** — `services/customers.py:428~443` 이 「처방을 최근에 확인했나」를 `now - max_age <= prescriptions_observed_at` 로 판정(max_age = 2 × 일정 주기 + sales 잠금 TTL). 그래서 하트비트로 쓰이고 있다 |
| `visit` | ③ `emr/sync_kos_keys.py:310` `update_rows` | 아니오 — `_same` 으로 비교해 다른 칸만(`:308`) | — | — |
| `visit_occupied_resource` | `emr/sync_schedules.py:495` `tables.VISITOCCUPIEDRESOURCE.write` → `sync_persistence.py:27` | **예** | `updated_at` | `VisitOccupiedResource.updated_at` 읽는 앱 코드 없음(grep 0) |
| `external_ref` | `emr/sync_references.py:293~313` `Refs.link`(모든 동기화의 외부 id 잇기) | **예** — `reject_older*` 가드가 없으면 WHERE 없음 | `synced_at`(=now) · `updated_at` | `synced_at` 은 **시술권 · 카드 · 구매 쪽만** 읽음(`sync_tickets.py:98 · 133 · 162 · 244` `reject_older_snapshot` · `sync_holdings_keys.py:47` · `sync_purchase_keys.py:45`). 방문 · 고객 · 직원 · 상담 연결의 `synced_at` 을 읽는 곳은 못 찾음. `ExternalRef.updated_at` 읽는 곳 grep 0 |
| `external_ref` | `emr/sync_kos_keys.py:312~340` `external_updated` | 아니오 — 같으면 문장 없음(`:334`) | — | — |
| (참고) `visit_task` · `visit_task_staff` | `emr/sync_tasks.py:430 · :436` → `sync_persistence.py:27` | **예** | `updated_at` | `VisitTask.updated_at` 은 **읽힘** — `services/crm_connections.py:340`(정렬) · `services/visit_payment_sync.py:131`(`<= started`) |

- 공통 원인은 `SyncTable.write`(`emr/sync_persistence.py:22~35`)와 `Refs.link` 이다. 둘 다 `ON CONFLICT DO UPDATE` 에 **`WHERE (칸들) IS DISTINCT FROM excluded.(칸들)` 이 없다.** 그래서 10초마다 오늘 행 전부를 다시 쓴다(HOT 갱신이라 n_tup_hot_upd ≈ n_tup_upd).

### 현재값 — 고친 뒤 비교 기준 (2026-12-07 10:17 UTC)

`pg_stat_user_tables`(통계 초기화 시각 = `pg_stat_database.stats_reset` NULL — 모름):

| 테이블 | n_live_tup | n_tup_upd | n_tup_hot_upd | autoanalyze_count | autovacuum_count |
|---|---|---|---|---|---|
| day_prod.external_ref | 11,199 | 28,090,294 | 27,955,972 | 30,275 | 1,726 |
| day_dev.external_ref | 12,543 | 15,787,321 | 15,702,504 | 16,189 | 1,233 |
| day_prod.visit_task_staff | 4,060 | 10,745,269 | 10,743,992 | 16,364 | 1,779 |
| day_prod.visit_task | 1,821 | 6,198,829 | 6,184,566 | 17,246 | 1,357 |
| day_prod.customer | 524 | 5,233,536 | 5,232,493 | 33,204 | 91 |
| day_prod.visit | 560 | 4,857,953 | 4,850,520 | 32,803 | 375 |
| day_prod.visit_occupied_resource | 564 | 4,103,792 | 4,103,506 | 32,403 | 2,174 |
| day_dev.visit_task | 1,352 | 3,545,781 | 3,539,342 | 13,061 | 1,285 |
| day_dev.visit | 1,602 | 2,129,278 | 2,127,630 | 12,460 | 225 |
| day_prod.consultation | 437 | 1,571,329 | 1,569,983 | 14,797 | 143 |
| day_prod.customer_type | 1 | 218,099 | 218,099 | 4,036 | 4,036 |

`pg_stat_statements` prod 상위(12-07 확장 생성 뒤 누적 · 같은 시각):

| 문장(요약) | calls | rows | total ms | 출처 |
|---|---|---|---|---|
| `UPDATE customer SET customer_type_id, customer_type_observed_at, updated_at` | 71,471 | 71,470 | 8,796 | Q3 customer ② |
| `INSERT INTO customer … ON CONFLICT (id) DO UPDATE …`(WHERE 없음) | 73,747 | 73,747 | 5,442 | customer ① |
| `INSERT INTO external_ref … ON CONFLICT … DO UPDATE SET … synced_at=excluded.synced_at …`(1행 꼴) | 73,773 | 73,773 | 5,132 | `Refs.link`(고객 하나씩) |
| 같은 문장 여러 행 꼴(상위 4개) | 1,611 · 911 · 1,559 · 304 | 54,774 · 53,749 · 49,888 · 26,448 | — | `Refs.link` |
| `INSERT INTO visit … ON CONFLICT (id) DO UPDATE …` | 796 · 757 | 27,064 · 24,224 | 614 · 526 | visit ① |
| `UPDATE visit SET prescriptions_observed_at …` | 796 · 757 | 27,064 · 24,224 | 1,095 · 2,329 | visit ② |
| `INSERT INTO visit_occupied_resource … ON CONFLICT …` | 796 · 757 | 27,064 · 24,224 | 311 · 285 | VOR |
| `INSERT INTO visit_task_staff … ON CONFLICT (…) DO UPDATE SET updated_at, deleted_at` | 641 | 99,996 | 816 | task staff |
| `UPDATE visit_task SET machines, treatment_item_id, ticket_id …`(조건 있음) | 62,629 · 51,464 · 44,052 | 27 · 15 · 0 | 1,163 · 846 · 727 | 작업 참조 — 행은 거의 안 바뀌지만 **문장이 행마다 하나**(calls 많음) |

- 이슈 본문(14:45 KST 조회)의 「customer UPDATE 약 1만 회」는 10:17 UTC(19:17 KST)에 **71,471회**가 됐다(rows = calls → 매번 실제로 씀).
- 읽는 곳이 확인된 칸은 둘(`prescriptions_observed_at` · `VisitTask.updated_at`)과 가드용 하나(`customer_type_observed_at`)뿐이다. 나머지 `updated_at` · `synced_at`(방문 · 고객 연결)은 앱 코드가 읽지 않는다(grep 기준 · 운영 도구 · 사람 SQL은 모름).

### 확신

- 「값이 같아도 쓴다」는 **확인됨**(문장 본문에 WHERE 없음 · rows = calls).
- 「안 읽힌다」는 **grep 기준 확인됨**이다. `day/` 밖(스크립트 · 대시보드)은 보지 않았다.

---

## Q4 스키마 불일치 오류 — 04:50:58 · 04:51:55 UTC (13:50:58 · 13:51:55 KST)

### 답 — 앱이 아니다. 우리 쪽 조사 워커가 손으로 친 SQL이다.

- 출처는 같은 시각에 돌던 **day-room-board researcher 워커**의 Claude 세션이다(로컬 기록 `~/.claude/projects/-Users-kknaks-orca-workspaces-kknaks-profile-day-----/905c9d33-….jsonl` · cwd `kknaks_profile/day-원내현황` · task `task_f63ab71b4b1d`). 그 워커가 `for s in day-dev day-prod; do PGOPTIONS='-c default_transaction_read_only=on' psql "service=$s" -Atc "…"; done` 로 **읽기 전용 SQL을 dev · prod에 한 번씩** 날렸다. 그래서 같은 초에 2건씩(연결 둘 = dev 하나 · prod 하나) 찍혔다.
  - **04:50:58.118Z** 실행: `select current_database(), inet_server_port(), (select count(*) from room), (select string_agg(title, ',') from hospital)` → `hospital` 에 `title` 칸이 없음 → `column "title" does not exist`(위치 96 = `title`)
  - **04:51:54.694Z** 실행: 방문 · 상담 · 작업을 세는 긴 SQL(`… and t.status='in_progress' …` · LINE 7) → `task_status` enum에 `in_progress` 없음. 도구 결과에 `== day-dev | ERROR: invalid input value for enum task_status: "in_progress"` 와 `== day-prod | …` 가 그대로 남아 있다.
- **마이그레이션 문제 아님**: 두 스키마 모두 `task_status` = `not_started,waiting,ready,done,canceled` 로 같다. 두 스키마 모두 `hospital.title` 이 없다(`title` 칸은 `visit_task` · `room` · `zone` 등 22표에만 있고, dev · prod가 같다).
- **앱 코드에는 없다**: `git grep in_progress` 를 `origin/*` 전 브랜치에서 `*.py *.sql *.ts`(tests 제외)로 돌렸다. `archive` 의 옛 문서 · 코드와 `scripts/devtools/workflow_progress.py`(워크플로 상태 · DB 무관)뿐이다.
- 그 시각 `DayContainerLogs_CL`(dev · prod)에 WARNING · ERROR가 없다. GitHub Actions에도 그 시각 배포 · 실행이 없다(04:30~06:00 UTC에는 05:41 `DAY checks` PR 하나뿐).

### 근거 · 확신

- DB 로그: 4건 모두 **그 초에 막 열린 세션**(`6b163b32.287b98 / .287b99` = 04:50:58 시작 · `6b163b6b.287bf7 / .287bf8` = 04:51:55 시작)에서 한 문장만 실행하고 실패했다. 앱 풀 연결(`6b15f89b` · 00:06:51부터)이 아니다.
- 워커 세션 기록의 실행 시각 · 문장 · 오류 문구가 DB 로그와 초 단위로 맞는다 → **확인됨.**
- 참고(묻지 않은 것): 05:12:11~12 UTC `relation "cron.job" does not exist` · `cron.job_run_details` 2건도 같은 꼴(새 세션 둘 · 한 문장)이다. 사람이나 도구가 pg_cron을 조회한 것으로 보이지만 출처는 **확인 안 됨**.

---

## Q5 (참고) 12-04 · 12-07 14시 메모리

### 답 — 코디 결론과 어긋나는 자료는 없다. 다만 급등 구간(14:01~14:08 KST)은 Query Store가 덮지 못한다.

- Query Store(`query_store.qs_view`)는 **05:10:12 UTC(14:10:12 KST)** 에 `pg_qs.query_capture_mode = top` 으로 켜졌고, 대기 샘플링은 05:10:53 UTC에 `all` 로 켜졌다(DB 로그 SIGHUP 줄). 그래서 메모리 급등 14:01~14:08 KST(05:01~05:08 UTC)와 12-04는 **자료가 없다.** 첫 칸(05:00:56~05:15:56)은 calls 26,902로, 온전한 칸(약 69~71k)의 약 0.38배 = 약 5.7분치다. 켠 시각과 맞는다.
- 14:10~14:15 KST에 잡힌 것:
  - 칸 전체 쿼리 시간 합 **2.8초**, 최대 65 ms, `temp_blks_written` 0, `shared_blks_read` 0(전부 캐시)
  - 상위: `SELECT external_ref …`(5,473회 · 1.0 s) · `INSERT external_ref … ON CONFLICT`(5,263회 · 0.87 s) · `UPDATE customer SET customer_type_id …`(3,844회 · 0.48 s) — 모두 Q3의 반복 동기화 문장
  - 대기 샘플링: `ClientRead`(쉬는 연결) · 백그라운드 프로세스 대기가 거의 전부다. 잠금은 `advisory` 1샘플뿐이고 IO 대기는 WALSync 15 · WALWrite 1 · DataFileFlush 1이다.
- 같은 날 다른 칸과 비교하면 쿼리 시간이 칸마다 6.7~11.5초로 오히려 늘어난다(06:45 칸 11.5 s · max 1,073 ms = 잠금 대기 포함). 14시대가 특별히 무겁지 않았다.
- DB 로그 04:58~05:10 UTC: `checkpoint` 1회(05:02:47~05:05:24 · 1,575 buffers · 쓰기 157 s로 느리게 펴서 씀)와 Q2의 05:09:02 advisory 대기 1건뿐이다. 1초 넘는 쿼리 · 임시 파일 · 자동 정리 1초 넘김은 없다.

### 확신

- 「14:10 이후 앱 쿼리는 가볍다」는 **확인됨**이다.
- 「14:01~14:08 급등 원인이 앱 쿼리가 아니다」는 **확인 안 됨**이다(자료 없음). 코디 결론(잠금 안 쓰는 prod SELECT도 같이 멈춤 · 1초 넘는 앱 쿼리 0)과 **어긋나는 자료는 없다.** 다음 평일 14시대 Query Store로 다시 봐야 한다.
- 다만 Q3의 반복 갱신은 사실이다. 10초마다 행 수백 개를 다시 쓰고 autoanalyze가 거의 매분 돈다. 이것이 2 GB 서버의 메모리 · 체크포인트 부담에 보태는 몫은 이번 자료로 **가늠 안 됨**이다.

---

## 고칠 후보

결정은 하지 않았다. 「무엇 · 어디 · 효과 · 위험」만 적는다.

| # | 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|---|
| F1 | KOS 키 보충이 방문 행을 고치기 전에 `lock_visits`(순서 키 → 방문)를 잡게 한다 — 또는 `update_rows` 의 행 순서를 id로 정렬 | `emr/sync_kos_keys.py:285~311`(`update_rows`) · `apply_kos_keys:689` | Q1 데드락 짝(보충 × 구매)이 advisory에서 줄을 선다 · 정렬만 하면 행 순서가 같아져 교착 대신 대기로 끝남 | 보충이 구매 회차를 기다리며 길어지면 `SCHEDULES_APPLY_TIMEOUT_SECONDS`(8 s) 초과 가능 · 병원 → 방문 순서를 지키는 다른 경로와 순서가 맞는지 다시 전수 필요 |
| F2 | 구매 회차의 처방 갱신을 「바뀔 때만 + 정렬된 순서」로 | `emr/sync_schedule_sales.py:107~115` | 여러 행 UPDATE가 행 잠금을 물리 순서로 잡는 일이 줄어든다 · visit 갱신이 10초마다 오늘 방문 수만큼 줄어든다 | `prescriptions_observed_at` 은 `services/customers.py:438` 의 「최근 확인」 하트비트라, 안 쓰면 「처방 확인 안 됨」으로 보인다 → 하트비트를 행 밖(병원 단위 한 줄 · Redis)으로 옮기는 설계가 함께 필요 |
| F3 | `SyncTable.write` · `Refs.link` 의 `ON CONFLICT DO UPDATE` 에 `WHERE (칸) IS DISTINCT FROM excluded.(칸)` | `emr/sync_persistence.py:27` · `emr/sync_references.py:293` · `emr/sync_schedule_customers.py:90` | Q3 반복 갱신 대부분(visit · VOR · customer · task · external_ref)이 사라진다 → n_tup_upd · autoanalyze · WAL 감소. 행 잠금을 잡는 시간도 줄어 Q1 · Q2 경합이 작아진다 | `updated_at` 이 「마지막 동기화 시각」 뜻으로 쓰이는 곳이 있으면 깨진다(`VisitTask.updated_at` 은 `crm_connections.py:340` · `visit_payment_sync.py:131` 이 읽음 — 확인 필요). `RETURNING` 으로 id를 받는 `Refs.link` 는 WHERE로 건너뛴 행이 RETURNING에서 빠져 **id 매핑이 비는 문제**가 생긴다 — 꼴을 바꿔야 함 |
| F4 | `external_ref.synced_at` 을 매 회차 쓰지 않음(방문 · 고객 · 직원 · 상담 연결) | `emr/sync_references.py:307` | external_ref 갱신(prod 2,800만) 감소 | 시술권 · 카드 · 구매는 `synced_at` 을 순서 가드로 읽음(`sync_tickets` · `sync_holdings_keys` · `sync_purchase_keys`) → 엔터티별로 나눠야 함 |
| F5 | `write_customer_type` 를 「값이 다를 때만」 + 고객마다 한 문장 → 묶음 한 문장 | `emr/sync_schedule_customers.py:108~126 · :169` | customer UPDATE 10초마다 고객 수만큼 → 바뀐 고객만 · 문장 수(71k) 감소 | `customer_type_observed_at` 순서 가드의 뜻이 바뀐다 — 값이 같을 때 관측 시각을 올리지 않으면, 그 사이에 늦게 도착한 옛 응답이 다른 값으로 덮을 수 있다(가드 기준을 응답 시작 시각으로 두는 다른 방법 필요) |
| F6 | 10초 일정 반영 tx가 병원 잠금을 쥐는 범위를 줄인다 — 또는 2xx 뒤 사본 저장이 병원 잠금 대신 방문 잠금만 쓰게 | `services/emr_sync.py:298~364` · `emr/sync_schedules.py:97` · `services/ext_sync.py:369` · `write_confirm.py:284` | Q2의 1초 대기(쓰기 확인이 일정 회차를 기다림)가 줄어 화면 쓰기의 6초 안 확인이 빨라진다 | 병원 잠금은 ext 쓰기 · 사본 저장의 동시성 보호(W3 · W6 · 검수 N1)다. 범위를 줄이면 그 보호가 다시 열린다. F3으로 tx 자체를 짧게 하는 쪽이 위험이 작다 |
| F7 | `apply_isolated` docstring 「deadlock 없음」 바로잡기 + `observability.md` 「12/7 visit 데드락」 설명 갱신 | `services/emr_kos_keys.py:122~127` · `docs/development/observability.md:107` | 문서와 코드를 맞춘다 | 없음 |
| F8 | 조사 워커 SQL 규칙: DB 조사 때 컬럼 · enum을 먼저 `\d` · `pg_enum` 으로 확인하고, dev · prod를 한 루프로 함께 치지 않는다 | `orchestration/roles/day/researcher/tools.md`(프로필 쪽) | 서버 로그의 「스키마 불일치」 오탐 · 인프라 쪽 헛조사 방지 | 없음 |

## 정할 것 (사용자 결정)

1. **Q1 데드락**: F1(보충에도 `lock_visits`)과 「행 순서 정렬만」 중 무엇으로 막을지. 막지 않고 「드묾 · 다음 회차가 다시 채움」으로 둘지. 오늘 1건이고, 진 쪽(구매 회차)은 다음 10초에 다시 돈다.
2. **Q3 반복 UPDATE**: F3 · F4 · F5를 한 작업으로 묶을지 나눌지. 「`updated_at` = 마지막 동기화 시각」 뜻을 버려도 되는지(`VisitTask.updated_at` 을 읽는 두 곳 포함).
3. **`prescriptions_observed_at` 하트비트**(F2): 방문 행에 계속 둘지, 병원 단위 한 곳으로 옮길지.
4. **Q2 병원 잠금 범위**(F6): 1초 대기를 지금 허용할지. F3으로 tx가 짧아지는지 먼저 본 뒤 정할지.
5. **이슈 #333 회신 범위**:
   - Q4는 「우리 조사 워커의 손 SQL」로 닫는다. 인프라 담당에게 「앱 · 마이그레이션 문제 아님」을 알린다.
   - 이슈 본문의 「consultation_info_note 문장이 실패 쪽」을 「이긴 쪽 · 짝 = 보충 × 구매」로 바로잡을지.
6. **Q5**: 다음 평일 14시대 Query Store를 다시 볼지, 누가 볼지(인프라 담당 · 코디).
7. 화면 · ext 쓰기 쪽 `lock_hospital` 12곳(Q2 표 「확인 안 됨」)을 이번에 줄 단위 전수까지 할지.
