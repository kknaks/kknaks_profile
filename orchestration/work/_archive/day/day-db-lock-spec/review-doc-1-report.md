# 리뷰 리포트 — day-db-lock-spec / doc (2026-12-08)

대상: 워크트리 `day-db-lock-spec-spec` 미커밋 변경 4파일(`20-spec.md` · `spec-000-data-model.md` · `spec-002-procedure-board.md` · `log.md`).
코드 원천: CENTURION_DAY `origin/dev`(`c7fbba19`). `d855df18` 이후 dev 커밋은 이번 범위 파일을 바꾸지 않았다 — `emr/sync_{schedule_sales,tasks,references,persistence,schedule_customers,kos_keys}.py` 는 `d855df18` 과 diff 0, `services/customers.py` `_prescriptions` 함수도 diff 0. 그래서 아래 근거 줄 번호는 `origin/dev` 기준이다.

## 판정: WARN

FAIL 0 · WARN 7. 칸 3개, 처방 3상태 판정, 같은 값 안 쓰기와 그 예외, 고객 유형 가드, 300 생략과 셈은 코드와 같다. WARN 은 모두 문장을 조금 고치면 풀리는 것이다(뜻을 넓게 잡았거나 b45ff96a 를 덜 옮긴 곳). 새 정책은 없고, 화면 문구는 코드와 글자까지 같으며, F4 · F6 는 OQ 로만 적혔다.

lint: `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning · exit 0**. products/day/ 범위는 ERROR 0 · WARN 0. 263 WARN 은 모두 타 제품(selly 등 frontmatter · doc_no)이고 **무관(기존)**이다.

## 항목별 대조

| # | 항목 | 판정 | 스펙 | 코드 근거 |
|---|---|---|---|---|
| 1a | `hospital.prescriptions_checked_at` 타입 · NULL | PASS | spec-000:491 | `migrations/versions/20261208_0044_prescriptions_checked.py:24` `DateTime(timezone=True)` nullable · `models/hospital.py:55` |
| 1b | 쓰는 때 = 오늘 구매 회차만 · 더 새 시각만 · `updated_at` 그대로 | PASS(문구 W1) | spec-000:491 | `emr/sync_schedule_sales.py:172-183` · 호출 `services/emr_sale_sync.py:449`(`hospital_checked=True` 는 `run_sales` 한 곳) |
| 1c | `visit.prescriptions_observed_at` · `prescriptions_read_ok` 타입 | PASS | spec-000:794-795 | `models/visit.py:114-115` |
| 1d | read_ok true/false 정의 | PASS | spec-000:795 | `emr/kos/mapper_purchase.py:96-114`(`isinstance(list)` · 모든 id 가 비어 있지 않은 str) |
| 1e | 오늘 회차 = 처음 볼 때 · read_ok 바뀔 때만 / 날짜 최신화 · 백필 = 방문마다 | PASS | spec-000:794 | `sync_schedule_sales.py:151-170`(`not hospital_checked or observed None or read_ok 다름`) |
| 1f | 회차에서 빠진 방문 → read_ok NULL(이미 NULL 이면 안 씀 · 시각은 그대로) | PASS(문구 W2) | spec-000:795 | `sync_schedule_sales.py:100-106` |
| 2a | `last_checked` = 늦은 것 · 방문 시각 NULL 이면 NULL · 병원 NULL 이면 방문 | PASS | spec-000:2355 | `sync_schedule_sales.py:56-65` |
| 2b | 대상 · 오늘 아닌 방문 · known(2×10+60) · recorded · empty · unavailable | PASS | spec-000:2352-2359 | `services/customers.py:430-483` · `common/config.py:124,140`(기본 10 · 60) · `policies/board_rule_values.py:51` |
| 2c | 화면 문구 3개 | PASS | spec-000:2348-2350 | `templates/partials/customer_history.html:107` 글자 그대로 |
| 2d | 빠진 방문 → unavailable | PASS | spec-000:2360 | read_ok NULL → `known` False(`customers.py:471-475`) · 방문 시각이 있으니 checked ≠ None → recorded 안 됨 → unavailable |
| 3a | 같은 값 안 쓰기 · DO NOTHING · `updated_at` = 마지막 실제 변경 | PASS(범위 W5) | spec-002:1196 · spec-000:229 | `emr/sync_persistence.py:31-47` · `emr/sync_sale_writes.py:50-61` |
| 3b | external_ref 조건 · `SNAPSHOT_STAMPED` 5종 · 순서 가드 건 호출 = 매번 | PASS | spec-002:1196-1197 | `emr/sync_references.py:174-184`(5종) · `:314-323`(`stamped = bool(guards) or …`) |
| 3c | 고객 유형 = 다를 때만 · 쓸 때만 관측 시각 · 한 문장 · 이름도 | PASS | spec-002:1198 | `emr/sync_schedule_customers.py:117-151`(`write_customer_type`) · `:92-110`(이름 가드) |
| 3d | §2 공통 규칙과의 관계 | PASS(OQ 로 열어 둠 · W3) | spec-000:229 · :3044 OQ-00-5 | 코드에 DAY 표의 동기화 상태 칸 있음(`hospital.menu_synced_at` 등) |
| 4a | 병원 → 순서 키 → 방문 → 행 | PASS(표현 W6 · 전 경로 W7) | spec-002:1199 | `emr/sync_tasks.py:120-138`(`lock_visits` = 순서 키 → 방문) · `emr/sync_kos_keys.py:691-692`(병원) · `Applier.apply` 의 `lock_row_visits` 뒤 `sorted(changes)` UPDATE |
| 4b | KOS 키 보충 = 행 쓰기 전 방문 잠금 · 작업 · 상담 부모 방문 | PASS | spec-002:1200 | `sync_tasks.py:147-172` · `sync_kos_keys.py`(d855df18 hunk `@@ -643`) |
| 4c | 300 초과 = 생략 + `visit_lock_skipped` + WARNING | PASS | spec-002:1201 | `sync_tasks.py:144,163-170` · `KosKeysCounts._add(…"visit_lock_skipped"…)` |
| 6 | 지어낸 정책 · 문구 없음 · F4 · F6 = OQ 로만 | PASS | spec-000:3045-3046 | — |

## FAIL

(없음)

## WARN

- **W1 · spec-000:491 「처방 읽기 결과(있음 · 없음)」는 뜻이 다르게 읽힌다.** 코드는 받아들인 방문 가운데 `prescriptions_read_ok` 가 **true 또는 false**(= 목록을 온전히 읽었는지 · 못 읽었는지)인 것이 하나라도 있으면 병원 시각을 올린다(`sync_schedule_sales.py:172` `any(sale.prescriptions_read_ok is not None …)`). 「있음 · 없음」이라고 쓰면 처방 있음/없음(recorded/empty)으로 읽힌다. 읽기를 못 한 회차(read_ok=false)도 병원 시각을 올린다는 사실이 가려진다. → 「읽기 결과(`read_ok` true · false)」로 고친다.
- **W2 · spec-000:795 「(일정 매핑 실패 · 그 회차 응답에서 빠짐)」은 코드와 다르다.** `unread` 는 **구매 · 처방 참조 매핑**(`mapper_purchase.schedule_sale`)이 예외를 낸 일정이다(`emr/kos/__init__.py:359-366` `sales_unread`). 일정(방문) 매핑 실패는 따로 `skipped`(`:353-357`)이다. 같은 칸의 §4 11 문장(spec-000:2360 「처방 참조를 뽑지 못함」)은 맞다. 출처는 planner 브리프 §2 의 「일정 매핑에 실패해」 표현이다. → 「일정 응답에 있었지만 구매 · 처방 참조를 뽑지 못한 방문」으로 맞춘다.
- **W3 · `40-architecture/system.md:154` 에 옛 문장이 그대로 있다**(planner 표 밖). 「동기화 칸은 `external_ref` 에만. DAY 테이블에는 `created_at` · `updated_at` · `deleted_at` 만.」 SPEC-000 §2(:229)는 이번에 「`updated_at` = 마지막 실제 변경」을 보태고 DAY 표 동기화 칸과의 충돌을 OQ-00-5 로 열었다. 그런데 architecture 는 닫힌 규칙처럼 남아 있다. 지금은 spec-000 안에서도 §2 의 「DAY 표엔 세 시각만」과 §3 의 칸 표(:491 · :794-795)가 어긋난다. 다만 OQ-00-5 로 열린 것으로 표시돼 있어서 SPEC 쪽은 WARN 에 그친다. → system.md:154 에 OQ-00-5 를 가리키는 한 줄을 붙인다(규칙은 정하지 않는다).
- **W4 · spec-002:1212 처방 「사라짐」 행에 b45ff96a 사실이 빠졌다**(planner 표 밖 · 브리프가 「b45ff96a 같이 적는다」고 했다). 지금 문장은 「그 일정의 `prescriptionIds` 에서 빠진 처방 → `deleted_at`(범위 = 그 방문)」이다. 코드는 **read_ok = true 인 방문만** 사라짐을 표시하고(`sync_schedule_sales.py:144` `scope = … read_ok is True`), read_ok = false 면 처방 연결도 사라짐 표시도 하지 않는다(`:136` · b45ff96a hunk `scope` 줄). 목록을 믿지 못한 응답이 있는 처방을 지우지 않는다는 규칙이 스펙에 없다. → 그 행에 「응답이 처방 목록을 온전히 준 방문(`prescriptions_read_ok` = true)만」을 보탠다.
- **W5 · spec-002:1196 「동기화 upsert 는 … 다를 때만 고친다」가 모든 경로를 말하는 것처럼 읽힌다.** 코드 근거로 든 `SyncTable.write` · `Refs.link` (그리고 그 전부터 있던 `sync_sale_writes.upsert`)는 맞다. 하지만 비교 없이 쓰는 동기화 upsert 가 남아 있다. `emr/sync_kos_keys_hospital.py:148` 병원 운영 시간표(`on_conflict_do_update(…, set_=values)` · where 없음)와 `emr/sync_kos_keys.py:504-507` 복합 PK 되살리기(`set_={"deleted_at": None}` · where 없음)다. 두 곳 다 `updated_at` 은 올리지 않으므로 「`updated_at` = 마지막 실제 변경」은 깨지지 않는다. 깨지는 것은 「값이 같으면 쓰지 않는다」뿐이다. → 「`SyncTable` · `Refs.link` · 구매 `upsert` 경로는」처럼 범위를 좁히거나, 예외 목록에 두 곳을 더한다(정책을 새로 정하지는 않는다).
- **W6 · 「방문(id 순)」 표현이 코드와 다르다.** spec-002:65 개정 ㊵ ④와 20-spec.md:42 요약은 「방문(id 순) → 행(id 순)」이다. 코드의 방문 · 순서 키 advisory 는 **잠금 이름의 해시값 순서**로 잡는다(`sync_tasks.py:130-138` `hashtextextended(...) ORDER BY k`). id 순서가 아니다. 모든 경로가 같은 함수를 쓰니 엇갈리지는 않는다. 본문(spec-002:1199 「정렬」)은 맞다. → 머리말 · 요약의 「(id 순)」은 행에만 붙이고, 방문은 「정한 순서(`lock_visits`)」로 적는다.
- **W7 · spec-002:1199 「동기화 반영이 잡는 잠금은 늘 이 순서다」에는 잠재 반례가 있다**(planner §3-4 「코드 미확인」이었던 것을 확인함). `services/visit_payment_sync.py:97` 은 `lock_visits`(순서 키 → 방문)를 먼저 잡는다. 그 뒤 `apply_kos_keys` 를 부르는데(`:117`), 이 함수는 행에 `visit` · `customer` 종류가 있으면 `lock_hospital` 을 잡는다(`sync_kos_keys.py:691-692`). 그러면 방문 → 병원 순서, 곧 역순이 된다. 지금은 넘기는 키가 구매 KOS 키(`purchase` · `purchase_item` · 거래 — `emr/kos/mapper_kos_keys_sale.py:143-165`)뿐이라 병원 잠금을 잡지 않는다. 그래서 **실제로 역순이 일어나지는 않는다.** 스펙 문장은 「늘」이라 그 조건을 숨긴다. → 스펙에 「방문 수납 새로고침은 방문 잠금 뒤 구매 키만 보충(병원 잠금 없음)」을 적는다. 또는 코드 쪽 후속 이슈로 넘긴다(정책 아님 · 코디 판단).

## 참고 — 확인만 함(지적 아님)

- 순서 가드의 「지금 확인 시각(§4 11 `last_checked`)」(spec-000:794): 날짜 최신화 · 백필(`hospital_checked=False`)은 병원 시각을 읽지 않는다(`sync_schedule_sales.py:115-121` → `last_checked(방문, None)` = 방문 시각). `last_checked` 정의(병원 NULL 이면 방문 시각)로 그대로 설명되므로 어긋남이 아니다. 다만 「오늘 방문을 날짜 최신화가 다룰 때 병원 시각은 가드에 안 들어간다」는 문장으로는 드러나 있지 않다.
- 3상태 계산은 결제만 보기(`pay_only`)이거나 스킨케어 직무(관리자 아님)이면 아예 하지 않는다(`services/customers.py:150-154`). 화면 권한이라 데이터 모델 판정 절에 없어도 된다. 화면 스펙을 만들 때 넣을 자리다.
- 개정 번호 ⑬ · ㊵ 와 OQ-00-5 ~ 7 은 기존 것과 겹치지 않는다. frontmatter `sources` 와 log.md 형식은 기존 것과 같다.
- spec-006:554 · :574 의 「병원 잠금」은 Redis 회차 잠금(`lock_key(job, hospital)`)이고 `lock_hospital`(advisory)이 아니다. 새 문장과 어긋나지 않는다.

## 직원이 실물에서 만날 자리

- 오늘 방문인데 일정의 구매 · 처방 참조가 깨져 온 경우(W2 · W-1): 고객 이력에 「처방 여부를 불러오지 못했어요」가 나오고, 다음 회차에 참조가 정상으로 오면 원래대로 돌아온다.
- 오늘 회차가 10 + 60초 넘게 돌지 않으면(구매 회차 막힘): 오늘 방문의 「처방 없음」이 「불러오지 못했어요」로 바뀐다(known 창 = 80초). 처방이 있는 방문은 창이 지나도 「처방 있음」이 남는 경우가 있다(확인 시각이 NULL 이면 recorded).
- 고객 이력 화면 스펙이 없다(planner §4와 같은 의견). 문구 · 단추(「KOS에서 보기」 · 「처방 작성」 · 「다시 확인」)를 QA 가 대조할 스펙이 없다.

## 참고(기존 부채)

- SPEC-000 §2 「DAY 표엔 세 시각만」과 코드의 DAY 표 동기화 칸(`menu_synced_at` · `customer_type_observed_at` · `name_observed_at` — 칸 표에 없음)은 이번 이전부터 어긋나 있었다. OQ-00-5 로 열린 것으로 처리돼 있다.
- planner 보고 §3-3: be-1 이 적은 migration 번호 `0041` ↔ 머지된 코드 `0044`. 스펙은 0044 로 맞다.
