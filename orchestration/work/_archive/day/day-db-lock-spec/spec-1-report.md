# day-db-lock-spec spec-1 결과 보고 — 처방 확인 칸 · 동기화 쓰기 규칙 spec-sync (CENTURION_DAY #333 · #337)

## 상태: done (커밋 · push · PR 없음 — 워크트리 `day-db-lock-spec-spec` 에 변경만)

## 1. 전수 표 (grep: 처방 · prescription · updated_at · synced_at · advisory · lock_visits · 잠금 — products/day/, 90-archive 제외)

| 파일:줄(수정 전) | 지금 문장 | 코드 사실(origin/dev) | 고칠 것 |
|---|---|---|---|
| spec-000 §3 01 `hospital` 표(:479~) | 칸 id · brand_id · name · is_active · deleted_at · 시각 | `hospital.prescriptions_checked_at` timestamptz null (0044 · `models/hospital.py`) | 칸 추가 |
| spec-000 §3 03 `visit` 표(:754~) | 처방 칸 없음(`prescription_ids` → `prescription.visit_id` 만) | `visit.prescriptions_observed_at` · `prescriptions_read_ok`(b45ff96a · 0036) | 칸 둘 추가 |
| spec-000 §4 11 처방(:2319~) | 최소 행 · 딥링크만 | `_prescriptions` 3상태 · `last_checked` | 판정 절 추가 |
| spec-000 §2 「생성 · 수정 · 삭제 시각」(:225) | DAY 표엔 생성 · 수정 · 삭제 시각만 · 동기화 칸은 external_ref | upsert `IS DISTINCT FROM` → `updated_at` = 마지막 실제 변경 · 처방 칸 쓰기는 `updated_at` 그대로 | 문장 보탬 + OQ-00-5 |
| spec-000 §2.2.4(:326) | 순서 키 = 순서 · 막힘 · 잠금 단위 | 잠금 순서 문장 없음(be-1 은 「SPEC-000 §2.2 잠금 순서」라 했지만 스펙 어디에도 한 줄로 없음) | 순서 정본은 spec-002 동기화 절에 둠(§2.2 는 DAY→KOS 쓰기 정본이라) |
| spec-002 「upsert · 사라짐 · 삭제」(:1190~) | upsert = 있으면 고침 · 없으면 만듦 | 같은 값 안 씀 · `SNAPSHOT_STAMPED` · 고객 유형 가드 · `lock_row_visits` | 규칙 4개 보탬 |
| spec-002 X19(:1579) | 판 조작 · 동기화 = 같은 방문 advisory · 일정 회차 = 병원 잠금 | 그대로 맞음 | 안 고침 |
| spec-006 :554 · :574(C2 · C3) | 병원 잠금 · 키 보충 `apply_isolated` 같은 병원 잠금 | 맞음(보충이 이제 방문 잠금도 잡음은 spec-002 에) | 안 고침 |
| spec-002 :942 · :1525 · 1529 | 차트 저장 · 사진 가져오기의 방문 잠금 | 무관(#337 이 안 바꿈) | 안 고침 |
| spec-007 :130 · :235 등 처방전 딥링크 | [처방전 출력] 딥링크 | 무관 | 안 고침 |
| 고객 이력 처방 3상태 화면 스펙 | **없음**(고객 차트 「고객 이력」 화면 스펙 자체가 없음) | `partials/customer_history.html:107` 문구 | 데이터 모델에 판정만 · 화면 누락은 아래 §4 |

## 2. 바꾼 곳

- `products/day/20-spec/spec-000-data-model.md`
  - frontmatter `sources` 첫 두 줄(#337 `d855df18` · `b45ff96a` · 조사 리포트 폴더)
  - 개정 ⑬ 머리말(2026-12-08 · 근거 #333 · #337 · b45ff96a)
  - §2 「생성 · 수정 · 삭제 시각」 — 동기화 행 `updated_at` = 마지막 실제 변경 · 처방 칸 쓰기는 `updated_at` 안 올림 · OQ-00-5 가리킴
  - §3 01 `hospital` += `prescriptions_checked_at`(뜻 · 누가(오늘 구매 회차만) · 언제(받아들인 읽기 결과가 있을 때 · 더 새 시각만) · NULL 뜻)
  - §3 03 `visit` += 「처방 확인」 묶음 `prescriptions_observed_at` · `prescriptions_read_ok`(뜻 · 쓰는 때 · 오늘 회차는 처음 · read_ok 바뀔 때만 · 날짜 최신화 · 백필은 방문마다 · read_ok true/false/NULL 의 코드 정의 · 회차에서 빠진 방문 NULL)
  - §4 11 「처방 확인 3상태」 절 — 대상 · 오늘 아닌 방문 · `last_checked` · known(신선도 창 = 2 × 일정 간격 + 구매 잠금 TTL) · recorded / empty / unavailable 조건 · 화면 문구 코드 그대로(「처방 있음」 · 「처방 없음」 · 「처방 여부를 불러오지 못했어요」)
  - §6 새 묶음 OQ-00-5(DAY 표 동기화 상태 칸) · OQ-00-6(F4) · OQ-00-7(F6) — 열린 것으로만
- `products/day/20-spec/spec-002-procedure-board.md`
  - `sources` 첫 줄 · 개정 ㊵ 머리말
  - 「upsert · 사라짐 · 삭제」: 같은 값 안 쓰기(`IS DISTINCT FROM` · 맡은 칸 없는 표 = DO NOTHING · external_ref 조건) · 예외(스냅숏 도장 5종 + 순서 가드 건 연결 = 매번) · 고객 유형(다를 때만 · 쓸 때만 관측 시각 · 이름 upsert 도) · **잠금 순서** 병원 advisory → 순서 키 → 방문 → 행(id 순) · KOS 키 보충 = 행 쓰기 전 방문 잠금 · 300 초과 = 생략 + `visit_lock_skipped` + WARNING
- `products/day/20-spec.md` — In Scope 에 「KOS → DAY 동기화 쓰기 규칙」 한 줄
- `products/day/log.md` — 2026-12-08 spec-change 한 줄

## 3. 코드 ↔ 스펙 다름 (고치지 않고 보고)

1. **§2 「동기화 칸은 external_ref 에만」 vs DAY 표의 동기화 상태 칸** — `visit.prescriptions_*` · `hospital.prescriptions_checked_at` · `hospital.menu_synced_at` · `customer.customer_type_observed_at` · `customer_type.name_observed_at`. 처방 셋은 코드 사실로 칸 표에 적었고, 나머지 셋은 칸 표에 여전히 없음. 규칙 예외로 둘지는 OQ-00-5(정하지 않음).
2. be-1 리포트가 말한 「SPEC-000 §2.2 잠금 순서(병원 → 순서 키 → 방문 → 행)」는 스펙에 한 줄로 없었다(§2.2.4 는 순서 키 정의만) — 이번에 spec-002 동기화 절에 정본으로 둠.
3. be-1 §0 은 migration 을 `0041` 로 적었으나 머지된 코드는 `0044`(`20261208_0044_prescriptions_checked.py`) — 스펙은 0044.
4. be-1 §6-2 의 「`visit_payment_sync` 에서 방문 잠금 뒤 `lock_hospital`」 순서 역전 후보(이번 변경 전부터)는 스펙에 적지 않음(코드 미확인 · 정책 아님) — 코디 판단.

## 4. 화면 스펙 누락

- 고객 차트 「고객 이력」(`partials/customer_history.html` · 방문별 처방전 단추 · 3상태 문구 · 「KOS에서 보기」 · 「처방 작성」 · 「다시 확인」 동작)의 **화면 스펙이 products/day 어디에도 없다**. 판정은 spec-000 §4 11 에만 두었다. 화면 스펙 자리를 어디에 둘지(새 SPEC 또는 예약 상세 SPEC-007) 결정 필요.

## 5. 검증

- `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning · exit 0**. products/day/ 범위 ERROR 0 · WARN 0. 263 WARN 은 전부 타 제품(selly 등 doc_no · version · frontmatter 누락) — **무관(기존)**.
- 근거 없는 정책 0: 모든 문장은 `d855df18` · `b45ff96a` 코드(또는 그 docstring)에서 옮김. F4 · F6 은 OQ 로만.
