# 리뷰 리포트 — day-db-lock-spec / doc 2차 (2026-12-08)

대상: planner 2차(`spec-2-report.md`)가 고친 곳. 범위는 review-doc-1 의 W1 ~ W7, 그리고 고친 문장이 코드와 새로 어긋나는지다. 1차에서 PASS 한 곳은 다시 보지 않았다. 코드는 CENTURION_DAY `origin/dev` 기준이다.

## 판정: PASS

W1 ~ W7 은 7건 모두 닫혔다. 고친 문장에서 코드와 새로 어긋난 곳은 없고, 새 정책도 없다. OQ-00-8 번호는 겹치지 않고, 머리말 · log 연동도 맞다.
lint: `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning**. products/day 범위는 ERROR 0 · WARN 0이다. 263건은 모두 타 제품의 기존 경고(무관)다.

## W 별 확인

| W | 고친 곳 | 판정 | 코드 근거 |
|---|---|---|---|
| W1 | spec-000:491 「처방 읽기 결과(`prescriptions_read_ok` true · false — 온전히 읽음 · 못 읽음)」 | 닫힘 | `emr/sync_schedule_sales.py:172` `any(read_ok is not None …)` |
| W2 | spec-000:795 「구매 · 처방 참조를 뽑지 못한 방문 — 일정(방문) 매핑 실패와는 다름」 | 닫힘 | `emr/kos/__init__.py:353-366`(`skipped` 와 `sales_unread` 가 따로) |
| W3 | 40-architecture/system.md:155 OQ-00-5 를 가리키는 한 줄(규칙은 정하지 않음) | 닫힘 | — (링크 `../20-spec/spec-000-data-model.md` 대상 있음) |
| W4 | spec-002:1214 처방 사라짐 = read_ok true 인 방문만 · false 면 연결 · 사라짐 표시 둘 다 안 함 | 닫힘 | `sync_schedule_sales.py:136`(`is not False` → 연결 안 함) · `:144`(`scope` = true 만) |
| W5 | spec-002:1196 범위를 `SyncTable` · `Refs.link` · 구매 `upsert` 로 좁힘 + :1198 「비교 없이 쓰는 곳」 ⓐ ⓑ · `updated_at` 안 올림 | 닫힘 | `sync_persistence.py:31-47` · `sync_sale_writes.py:50-61` · `sync_kos_keys_hospital.py:148`(set_ 에 `updated_at` 없음) · `sync_kos_keys.py:492` `_insert` → `:504-507`(`deleted_at` 만) |
| W6 | spec-002:65 · 20-spec.md:42 「방문(정한 순서 · `lock_visits`) → 행(id 순)」 | 닫힘 | `sync_tasks.py:129-138`(이름 해시 순) |
| W7 | spec-002:1200 「이 순서(… 조건)」 + :1202 방문 수납 새로고침 줄 + spec-000:3047 OQ-00-8 | 닫힘 | `services/visit_payment_sync.py:97`(lock_visits) → `:117` `apply_kos_keys(applied.kos_keys)` · 키는 `emr/sync_purchases.py:174` `bind_purchase_keys` ← `mapper_kos_keys_sale.py:143-165`(PURCHASE · PURCHASE_ITEM · PURCHASE_TRANSACTION 만) · `sync_kos_keys.py:691-692`(병원 잠금은 visit · customer 종류일 때만) |

## 연동

- OQ-00-8 은 products/day(90-archive 제외)에 정의가 한 곳(spec-000:3047)이고, 참조는 spec-002:65 · :1202 두 곳이다. 번호가 겹치지 않는다.
- 머리말 spec-000:67 「OQ-00-5 ~ OQ-00-8」 · spec-002:65 끝 「OQ-00-8」 · log.md:17 「OQ-00-5 ~ 8(… 방문 수납 새로고침 잠금 순서)」가 서로 맞다.
- 개정 번호(⑬ · ㊵)는 그대로이고, 새 개정 줄은 만들지 않았다(같은 날 같은 개정 안에서 고침).

## FAIL

(없음)

## WARN

(없음)

## 참고

- log.md:17 의 002 요약 「잠금 순서 병원 → 순서 키 → 방문 → 행」에는 방문 · 행의 순서 표기가 없다. 요약이라 문제 삼지 않는다(본문 · 머리말 · 20-spec.md 는 맞다).
- system.md:154 의 원래 문장(「DAY 테이블에는 세 시각만」)은 그대로 두고 그 밑에 열린 것을 표시했다. SPEC-000 §2 를 다루는 방식(OQ-00-5)과 같다.
