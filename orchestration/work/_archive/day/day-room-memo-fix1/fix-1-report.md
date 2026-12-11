# fix-1 — KOS 고객 「특이사항」이 DAY 예약 모달에 안 뜬다 (dev · 고객 차트 744)

- 조사: 2026-12-10 17:30~17:55 KST · dev 만(prod 는 브리프에 따라 안 봄) · 코드 = `7d00fdd5`(읽기만)
- 원천: dev DB(`day_dev` SELECT) · Log Analytics `DayContainerLogs_CL`(AppEnv=dev) · KOS 내부 API 조회 3종(읽기 · 브라우저 UA)
- KOS 조회는 **DAY 시스템 계정이 아닌 테스트 계정**(`~/.config/day/kos-test-account.env` · 시스템 계정과 다른 계정인 것 확인함)으로 했다. 로그인 자리 5개를 DAY 서버와 나눠 쓰지 않으려는 것. 쓰기 호출 없음
- 고객 이름 · 메모 값은 적지 않는다. id 는 앞 8자. 고객 = DAY `d6bb3500` / 차트 744 / 병원 `828d2a81`(데모 지점)

## 요약 — 원인 한 줄 (확인됨)

**DAY 는 `customer_notes` 를 일정 응답의 `visitor.memo` 에서만 채우는데, 이 값은 일정마다 따로 든 사본이라 KOS 고객 상세에서 특이사항을 고쳐도 기존 일정의 사본은 바뀌지 않는다.** 이 고객은 KOS `get-visitor.memo` 에 16자가 들어 있지만, 오늘 일정의 `visitor.memo` 는 `""` 이다. 그래서 동기화가 매분 돌아도 `customer_notes` 는 NULL 이고, 템플릿 `{% if cu.notes %}` 가 줄을 숨긴다. 고객 상세의 실제 값을 담은 `get-visitors` 응답은 1시간 회차(KOS 키 보충)가 이미 받고 있지만, 그 매퍼가 `memo` 를 옮기지 않는다.

## 타임라인 (KST · 괄호 안은 UTC)

| 시각 KST | 일 | 근거 |
|---|---|---|
| 12:55:10 (03:55:10Z) | KOS 고객 생성 · 같은 시각에 일정 생성. DAY 고객 행 생성 | KOS `get-visitor.createdDateTimeUtc` · 일정 `createdDateTimeUtc` · DB `customer.created_at` |
| 13:04:42 (04:04:42Z) | 일정 마지막 수정(귀가 완료). **이 뒤로 일정은 바뀌지 않았다** | 일정 `updatedDateTimeUtc` · DB `external_ref(visit).external_updated_at` |
| 13:25:08 (04:25:08Z) | DAY 고객 행이 마지막으로 값 변경 | DB `customer.updated_at` |
| **17:42:54 (08:42:54Z)** | **KOS 고객 상세에서 특이사항 저장**(고객 `updatedDateTimeUtc`) | KOS `get-visitor.updatedDateTimeUtc` = DB `external_ref(customer).external_updated_at` |
| 17:44:15 · 17:45:15 | 일정 동기화(safety net 매분)가 오늘 16건 · 고객 14명을 반영. 이 고객도 들어 있다. `customer_notes` 는 바뀌지 않음 | 앱 로그 `emr schedules ... upserted customer 14` · DB 오늘 방문 16 · 고객 14 · 이 고객 포함 |
| 17:44:26 | KOS 키 보충(1시간 회차)이 이 고객을 읽고 `external_ref.external_updated_at` 만 올림 | 앱 로그 `emr kos keys master {'written': {'external_ref': 1}}` · DB `external_ref.updated_at 08:44:29Z` |
| 17:47 (08:47Z) 조회 시점 | DB `customer_notes` NULL · `legacy_notes` NULL · `updated_at` 은 13:25 그대로 | DB SELECT |

같은 창 listener 요약: `events=updated:0` — 고객 상세 수정에는 일정 소켓 신호가 오지 않는다. safety net 이 매분 돌았으므로 이번 증상과는 관계없다.

## 질문별 답

### 1. dev DB 의 이 고객 행 (확인됨)

고객 행은 1개다(이름 일치 · 지점 `828d2a81`).

| 칸 | 값 |
|---|---|
| `customer_notes` | NULL |
| `legacy_notes` | NULL |
| `custom_attributes` · `unni_information` | `[]` · `[]` |
| `updated_at` | 2026-12-10 13:25:08 KST (04:25:08Z) |
| `created_at` | 2026-12-10 12:55:10 KST |
| 이 고객의 `external_outbox`(파트너 가드 `customer:<id>`) | 0행. 동기화를 막는 가드는 없다 |

### 2. KOS 원문의 칸 (확인됨 · 테스트 계정으로 내부 API 조회)

| 경로 | 특이사항 값(16자, 스크린샷과 같은 문자열)의 위치 |
|---|---|
| `visitor/v2/queries/get-visitor` (고객 상세) | **`data.memo`** 에 있다(str 16자). `migratedMemo` = "" · `customAttributes` = [] |
| `schedule/v2/queries/get-schedules-grouped-by-zone` (DAY 일정 동기화 경로 · 오늘 0~24시 KST · 16건) | 이 일정 `visitor.memo` = **""**. 응답 어디에도 그 문자열이 없다 |
| `schedule/v1/queries/get-schedule-detail` (이 일정) | `visitor.memo` = "". 그 문자열이 없다 |
| `visitor/v2/queries/get-visitors` (1시간 회차 경로) | HAR(`고객상세.har`)로 보면 목록 항목에도 `memo` 칸이 있다. 이 고객 값의 실측은 하지 않았다. 아래 「확인 안 됨」 참조 |

일정 `visitor.memo` 가 일정마다 따로 든 사본인지 검증했다(12-01~12-10 KST 일정 233건 · 고객 144명에 대해 `get-visitor.memo` 와 일정 `visitor.memo` 를 비교).

| 경우 | 건수 |
|---|---|
| 둘 다 빈 값 | 230 |
| 같음(값 있음) | 1 |
| **고객 상세엔 값이 있고 일정 사본은 빈 값** | **2** (이 고객 1 · 12-08 다른 고객 1) |
| 일정에만 값이 있음 · 둘이 다름 | 0 |

12-08 고객 하나가 일정 둘에서 서로 다른 값을 보인다.

- 고객 `updatedDateTimeUtc` 15:23:13.011 KST와 **같은 순간(15:23:13.242)에 `updatedDateTimeUtc` 가 찍힌 일정**은 사본에 값이 있다.
- **그 뒤(16:40:44)에 수정된 다른 일정**은 사본이 여전히 빈 값이다.

결론: 일정 사본은 그 일정 화면에서 메모를 고칠 때만 따라간다. 고객 상세에서 고치거나 일정의 다른 수정이 일어나도 갱신되지 않는다. 이번 고객은 고객 상세에서 고쳤고(17:42), 일정은 13:04 이후 수정이 없어서 사본이 빈 값이다.

### 3. DAY 가 `customer_notes` 를 언제 쓰나 (코드 · `7d00fdd5`)

| 경로 | 쓰나 | 파일:줄 |
|---|---|---|
| 일정 동기화(10초 회차 · 지금은 소켓 + safety net 매분) → `apply_customers` | **매번 씀**(만들 때 · 갱신 때 모두). 값이 다를 때만 UPDATE한다. `""` 는 `text()` 가 None 으로 바꾸므로 NULL 로 덮는다 | `emr/kos/mapper.py:338` `customer_notes=text(row.get("memo"))` → `emr/sync_schedule_customers.py:58` → `emr/sync_tables.py:291`(CUSTOMER 칸 목록) → `emr/sync_persistence.py:32-44`(on_conflict_do_update · is_distinct_from) · `mapper_values.py:10` `text("")→None` |
| 예외: 파트너 가드 | DAY 에서 고객 프로필을 고친 확정 outbox 가 있으면 그 칸만 뺀다(이 고객은 0행) | `emr/sync_schedule_customers.py:176-197` · `emr/sync_partner_guards.py:25` |
| 백필(`emr_backfill` → `apply_schedules`) | 같은 일정 경로라 같은 사본을 쓴다 | `services/emr_backfill.py:43` |
| KOS 키 보충 1시간 회차(`get-visitors` 목록 → `customer_kos_keys` → `customer_row`) | **안 씀.** `migratedMemo → legacy_notes` 만 옮기고 `memo` 는 버린다 | `emr/kos/mapper_kos_keys.py:441-476`(`extra.put("legacy_notes", "migratedMemo", text)` · `memo` 줄 없음) · 호출 `emr/kos/sale_reads.py:349-370` |
| ext 고객 단건(`ext_reads._normalized_customer`) | `mapper.customer(row, phone_key="phoneNumber")` 로 `get-visitor` 행의 `memo` 를 받는다. 이 경로에서 DB 에 쓰는지는 따라가지 않았다(확인 안 됨) | `emr/kos/ext_reads.py:57-60` |

귀가 완료 방문과 오늘 날짜 방문도 이 경로를 탄다(확인됨). 오늘 일정 16건 전부가 매분 동기화되고, 이 방문(`f870fa32`, completed)도 들어 있다. 경로는 타지만 **원천 값이 빈 사본**이라 쓸 것이 없다.

### 4. 다른 고객도 같은가 (확인됨)

- dev 데모 지점 고객 731명 중 `customer_notes` 가 채워진 고객은 **4명**이고, 4명 모두 `updated_at` 이 2026-11-20 17:56 KST(백필 시각대)다. 그 뒤로 새로 채워진 고객은 0명이다.
- KOS 쪽 최근 10일 고객 144명 중 고객 상세 `memo` 에 값이 있는 고객 2명은 둘 다 일정 사본이 비어 있다(위 표). 같은 증상이 구조적으로 생긴다.
- 덧: 한 고객이 일정을 여러 개 가지고 사본 값이 서로 다르면, 지금 코드는 `{external_id: customer}` 에서 **마지막 일정의 사본**으로 덮는다(`sync_schedule_customers.py:164`). 같은 날 일정 순서에 따라 값이 바뀔 수 있다(추정. 12-08 고객의 DAY 값은 조회하지 않았다).

## 고칠 후보

| # | 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|---|
| A | 고객 상세의 실제 값(`get-visitors`/`get-visitor` 의 `memo`)을 `customer_notes` 원천으로 삼는다. KOS 키 보충 `customer_row` 에 `extra.put("customer_notes", "memo", text)` 한 줄 | `emr/kos/mapper_kos_keys.py:476` 근처 | 1시간 회차(최근 방문 순 앞 장)에서 고객 상세 값이 들어온다. 수동 백필 `--stage kos_keys` 로 지난 고객도 채워진다 | **B 없이 하면** 일정 동기화가 매분 빈 사본(NULL)으로 되돌린다. 반영도 최대 1시간 늦다 |
| B | 일정 동기화에서 `customer_notes` 를 빼거나, 적어도 빈 값으로 덮지 않게 한다. 일정 사본은 원천이 아니다 | `emr/kos/mapper.py:338` · `emr/sync_schedule_customers.py:58` · `emr/sync_tables.py:291`(생성 파일이라 `scripts.devtools.sync_contracts` 로 다시 생성하거나 `_customer_values`/`protected` 쪽에서 칸을 뺀다) | A 와 짝을 이뤄 값이 뒤집히지 않는다 | B 만 하면 일정 사본이 맞는 경우(일정 화면에서 고친 경우)의 반영 경로도 사라진다. 그래서 A 와 같이 해야 한다 |
| C | 모달·고객 화면을 열 때 `get-visitor` 단건으로 바로 다시 읽기(ext_reads 류) | `services/reservation_detail.py:147/280` 쪽 | 1시간 지연이 없어진다 | 화면마다 KOS 호출이 생긴다. 「읽기 = 주기 동기화」 원칙과 맞는지 정해야 한다 |

## 정할 것

1. `customer_notes` 의 원천을 **고객 상세(`get-visitors`·`get-visitor` `memo`)로 바꾸는지**(A+B). 바꾸면 반영 지연은 최대 1시간 회차 주기다. 지연이 1시간이어도 되는지, C 처럼 화면에서 바로 다시 읽을지 정해야 한다.
2. 템플릿의 `customer_notes`(특이사항)와 `legacy_notes`(옛 메모) 표시 규칙은 그대로 둔다. 원인과 무관하다.

## 확인 안 됨

- `get-visitors` 목록 응답에 **이 고객의 `memo` 값이 실제로 실리는지**는 실측하지 않았다. HAR 에서는 목록 항목에 `memo` 칸이 있다. 고치기 전에 목록 1장을 한 번 조회해 보면 된다.
- `ext_reads` 단건 경로가 `customer_notes` 를 DB 에 쓰는지.
- 12-08 고객(사본 둘이 다름)의 현재 DAY `customer_notes` 값.
- prod: 브리프 범위 밖이라 보지 않았다. 같은 코드라 같은 구조일 것으로 추정한다.

## 무관

- 17:36~17:37 KST `emr purchase_history timed out after 55s` · `kos keys schedules failed: TimeoutError` 각 1건. 메모 수정(17:42) 이전의 일이고 이 증상과 관계없다.

## 다시 볼 쿼리

```sql
-- dev: 이 고객
select customer_notes is not null, legacy_notes is not null, updated_at from day_dev.customer
 where chart_number='744' and hospital_id::text like '828d2a81%';
-- dev: 채워진 고객 수
select count(*) filter (where customer_notes is not null), count(*) from day_dev.customer where deleted_at is null;
```

```kql
DayContainerLogs_CL | where AppEnv=='dev' and TimeGenerated between (datetime(2026-12-10T08:35Z)..datetime(2026-12-10T08:50Z))
| where Message startswith 'emr schedules' or Message startswith 'emr kos keys' or Logger=='day.services.schedule_listener'
| project TimeGenerated, Service, Message
```

KOS 비교 스크립트는 scratchpad 에만 두었다(레포 밖): `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-hot-fix/4933f42d-c442-4730-aeb9-5554ee5d51dc/scratchpad/s/kos.py` · `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-hot-fix/4933f42d-c442-4730-aeb9-5554ee5d51dc/scratchpad/s/cmp.py`. 값은 출력하지 않고 칸 이름·길이·일치 여부만 출력한다.
