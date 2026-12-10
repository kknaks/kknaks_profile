# day-bug-fix code 1 — backend 결과 보고

## 상태: done (커밋 · push · PR 없음 · 워크트리 변경만)

## 수행

### P0 dev DB SELECT (day_dev · `default_transaction_read_only=on` · 쓰기 없음 · 내가 연 터널은 닫음)
- **OQ-R53**: 라라필 `product_option` = `price_amount` 99,000 · `supplied_amount` 99,000 · `vat_amount` 9,900 · `tax_free` 0 / 구매 항목 `base_price_amount` · `option_price_amount` 108,900.
  옵션 전체 335건 중 세 칸이 있는 17건: `price = supplied + vat (+ tax_free)` **0/17** · `price = supplied (+ tax_free)` ∧ vat > 0 **17/17**. `vat_amount` null 318건(옵션 `taxation = taxable` 0건 — 과세 판정은 진료항목 쪽).
  → **`price_amount` = 공급가(VAT 별도)**. 지금 코드 `price + VAT` = 108,900 이 KOS 화면 가격과 같음 → **VAT 이중 가산 아님 · 한 회 값 셈 그대로 둠**(SPEC 「99,000 이면 지금 계산 그대로」 가지). `vat_amount` null 가지도 그대로.
- **OQ-R58**: `count > 1` 항목 + 같은 방문 · 같은 옵션 수납필요 줄 = **0행**(열린 채 · 새 정책 없음 · 지금 셈 = ⓑ 0).
- (참고 · OQ-R54) `purchase_item.count` null = 132/1070(`option_type = group` 99 · 빈 옵션 33) — 그중 같은 방문 같은 옵션 수납필요 줄 있는 것 5건.

### A 수납 (#358)
| 파일 | 바꾼 것 |
|---|---|
| `day/dtos/reservation_inhouse.py` | 항목 `count`(기본 1) · 작업 줄 `payment_required`(기본 True) |
| `day/policies/reservation_amounts.py` | ⓑ = 옵션마다 C(산 `count` 합) · L(줄 회차) · F(수납필요 회차) → C ≥ L 이면 0 · 아니면 min(F, L − C) × (가격 + VAT 한 번) · `due_tasks_amount` 같은 셈 · 새 `prepaid_amount`(살아 있는 수납 건 · 선불카드 · 승인/취소/spent · 부호 그대로) |
| `day/queries/reservation_inhouse.py` | 항목 `count` 읽음 · 새 `due_task_scope()` — 살아 있고 **취소 아닌** 줄 중 수납필요 줄 + 같은 방문 수납필요 줄과 같은 옵션 줄(L) |
| `day/queries/reservation_treatments.py` | `payment_rows` 같은 원천(`count` · `due_task_scope`) |
| `day/policies/reservation_treatments.py` | `WARN_STAGES` 없앰 → `warn = payment_required ∧ stage ∉ {canceled, no_show}` · `button = paying / pay(미수 > 0 ∨ 수납필요) / None` · 새 `prepaid` |
| `day/policies/reservation_detail.py` | `editable(payment_required=)` · `payment_button = 오늘 ∧ stage ∉ CUT_STAGES ∧ (PAY_STAGES ∨ 수납필요)` · 오더 메모 `PAY_STAGES` 그대로 |
| `day/services/reservation_detail.py` | `payment_required` 를 `editable` 로 · 재무 권한 없으면 `prepaid` 도 None |
| `day/schemas/reservation_detail.py` | 앱 `payment.prepaid` 추가만(기본 None) |
| `services/customer_collection.py` | **안 고침** — 시그니처 그대로 · `due_tasks_amount((), 수납필요 줄)` 은 새 셈에서도 F 회차 그대로(뜻 그대로) |

### B 카드 (#359) + 코디 추가
| 파일 | 바꾼 것 |
|---|---|
| `day/dtos/reservation.py` | 카드 `is_new: bool \| None` · 새 `english_name: str \| None` |
| `day/policies/reservations.py` | `is_new = visit.is_new`(null 안 접음) · `english_name = visit.name`(원료 행에 이미 있음 · 새 조회 없음) |
| `day/presentation/reservations.py` | 웹 카드 dict `english_name` |
| `day/schemas/reservations.py` | 앱 `isNew = is_new is True`(뜻 · 값 그대로) · `englishName` 추가 · `visitType` 없음 |
| `day/services/reservation_detail.py` | (코디 추가) `detail.customer.customer_id = str(customer.id)` · 앱 스키마 불변 |

## 검증
- `scripts/test.sh -q`(소유 격리 인프라) 바꾼 테스트 8파일 1회: **147 passed**
  - `test_reservation_amounts.py`(+R54 조합 표 10줄: C0L1F1 · C0L2F2 · C1L1F1 · **C1L2F1 = 108,900** · C2L2F1 · C1L3F2 · C0L2F1 · C5L2F1(OQ-R58 지금 셈 0) · count null · F 0 / 구성 여러 줄 / 2차 원문 버그 방문(미수 108,900 · 수납 0 · 선불 273,900) / 선불 차감 부호 · 상태)
  - `test_reservation_care_rules.py`(경고 8단계 × 수납필요 · 취소 · 노쇼 없음 · 미수 0 ∧ 수납필요 = `pay` · `prepaid`)
  - `test_reservation_detail_rules.py`(버튼 자리 8단계 × 수납필요 / 없음 · 취소 · 노쇼 · 지난 날 · 앞날)
  - `test_reservation_rules.py`(카드 `is_new` 세 값 · `english_name` · 앱 `isNew` T/F/F · `englishName` · `visitType` 없음)
  - `test_display_rules.py`(앱 `payment.prepaid`) · `board/test_reservation_pronunciation_flow.py`(infra · `customer_id` 한 줄)
  - `test_reservation_inhouse_queries.py`(infra · 새 1건: count 1 · 같은 옵션 줄 2 + 취소된 수납필요 줄 → 미수 108,900 · 수납 0) · `test_reservation_inhouse_rules.py`(안 바꿈 · 회귀)
- 안 고친 이웃(회귀 확인만): web inhouse · detail · stages screen 36 passed.
- `ruff check` · `ruff format --check` 바꾼 파일 전부 통과 · `mypy`(바꾼 소스 12) 통과.
- 실행 안 함: 전체 스위트(지시 — 바꾼 것만) · 로컬 KOS DEMO 실물 e2e(A4 · QA 몫).

## 계약 대조
| 항목 | 결과 |
|---|---|
| `payment.{product_total, prepaid, discount, total, received, unpaid, warn, payment_required, settled, button}` | 같음 — `prepaid` 새 칸 · `button` 값 `paying`/`pay`/None(미수 0 ∧ 수납필요 = `pay` → 화면 글자 「수납하기」는 웹이 `unpaid == 0` 으로 가름) |
| warn = 수납필요 ∧ 취소 · 노쇼 아님(단계 무관) | 같음 |
| 버튼 자리 = 오늘 ∧ 취소 · 노쇼 아님 ∧ (시술 대기 ~ 귀가 대기 ∨ 수납필요) | 같음(`editable.payment_button`) |
| ⓑ C · L · F · 셀 회차 · 한 회 값 VAT 한 번 | 같음 — OQ-R53 실측으로 지금 VAT 셈이 「한 번」임을 확인 |
| 취소 줄 L · F 제외 / 플래그 표면은 취소 줄도 봄 | 같음 — 금액 원천만 `status != canceled` · `payment_required` 플래그 조회(`reservation_detail_care`) · 카드 배지는 그대로 |
| 앱 `payment.prepaid` · 카드 `isNew` 그대로 + `englishName` · `visitType` 없음 | 같음 |
| 카드 `is_new: bool \| null` · `english_name: str \| null` | 같음 |

## 사용자가 실물에서 만날 자리
- 예약 상세 · 원내 현황 탭 · 원내 현황 화면 · 고객 차트 미수납: 이미 산 옵션을 「추가 수납하기」로 한 줄 더 둔 방문의 미수가 0 → 한 회 값(예 108,900).
- 예약 · 접수 · 상담 · 시술 대기/진행 · 귀가 단계도 수납필요면 경고 + 수납 버튼(오늘) · 취소 · 노쇼는 없음.
- 예약 상세 「선불 차감」(웹 템플릿이 `pay.prepaid` 를 그릴 때).

## 이슈 · 코디가 확인할 것
1. **OQ-R54 `count` 빈 값 처리(내 선택 · 확인 요청)**: 산 항목 중 `count` null 이 하나라도 있는 옵션은 **R54 원래대로 「산 적 있으면 뺌」(ⓑ 0)** — 회차를 지어내지 않으려고. dev 에 null 132건(group 99)이 실제로 있어 영향 있음. 「null = 1」로 바꿀지 SPEC 결정 필요.
2. OQ-R53 결과 = 「VAT 별도 → 지금 계산 그대로」 — Issue #358 · spec-sync 에 기록 필요(코드 수정 없음).
3. OQ-R58 실물 0행 → 열린 채.
4. 오래된 테스트 factory(`test_reservation_inhouse_queries.Clinic.item`)는 `count` 를 안 넣어 null — 기존 R52 · R54 사례는 위 1번 가지(null = 뺌)로 값이 그대로 통과.
5. 웹 템플릿이 `editable.payment_button` 과 `pay.button` 을 그대로 쓰면 되도록 서버 값을 맞춤(템플릿의 단계 필터 · `due > 0` 은 frontend 몫).
