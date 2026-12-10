# day-bug-fix code 고침 1 — backend 결과 보고

## 상태: done (커밋 · push · PR 없음)

## 수행
| WARN | 파일 | 바꾼 것 |
|---|---|---|
| 1 (가 · 범위 안) | `day/queries/customer_collection.py` | `~covered`(같은 옵션 항목 하나라도) 없앰 → `.where(visit in …, *due_task_scope())`(수납필요 줄 + 같은 옵션 줄 · 취소 제외 · 줄마다 `payment_required`) · 새 `bought_items(session, visits)` = 방문마다 살아 있는 수납 건 항목(`count` 포함) |
| 1 | `day/services/customer_collection.py` | `collection_visits(..., bought=)` · 옵션 묶음 금액 = `due_tasks_amount(그 방문 항목, 줄)` — 원내 현황 · 예약 상세와 같은 `_due_tasks_unpaid` 하나 · 가격/통화 없는 묶음은 그 방문에서 산 옵션이면 뺌(지어내지 않음 · 옛 R54) · 아니면 「금액 미확인」 그대로 |
| 1 | `day/services/customers.py` | `bought=await bought_items(...)` 넘김(쿼리 1개 더 · 방문 수 무관) |
| 2 | — | 코드 그대로(`count` null = 옛 R54) · 코디가 Issue · spec 기록 |
| 3 | `day/policies/reservation_treatments.py` | 새 `CLOSED_STAGES` 없앰 → `reservation_detail.CUT_STAGES` import(순환 없음 확인) |
| 5 | `tests/day/board/test_reservation_pronunciation_flow.py` | infra 새 시험: 예약 단계 · 오늘 · 수납필요 없음 → `payment_button False` · 줄 하나 수납필요 → `editable.payment_button is True` · `payment.warn is True`(실제 `detail_view` 경로) |
| 1 시험 | `tests/day/board/test_customer_chart_collection.py` | infra 새 시험: 라라필(99,000 + 9,900) · count 1 · 같은 옵션 줄 2(하나 수납필요) → 고객 차트 미수납 **108,900원** / 같은 옵션 줄 1(C1 L1 F1) → 미수납 없음 / count null(L2 F1) → 미수납 없음(옛 R54) |

## 검증 (1회)
- `scripts/test.sh -q` 바꾼 테스트 3파일(`board/test_customer_chart_collection.py` · `board/test_reservation_pronunciation_flow.py` · `test_reservation_care_rules.py` — WARN-3 경고 표 회귀) → **35 passed**
  - 기존 고객 차트 시험(`count` 안 넣은 항목 = null → 옛 R54)도 그대로 통과
- 새 queries → queries import 때문에 `scripts/test.sh --pure backend/tests/architecture -k "import or boundar or layer or size"` → 41 passed
- `ruff check` · `ruff format` 통과 · `mypy`(바꾼 6파일) 통과 — 남은 1건은 `day/policies/interpret/chinese.py` `opencc` stub(무관 · 기존)

## 이슈
- 고객 차트 미수납 묶음 제목은 묶음 첫 줄 기준(같은 옵션 줄 이라 같은 옵션 제목) — 그대로.
- 고객 차트 원천 줄에 이제 수납필요 아닌 같은 옵션 줄도 들어오지만, 금액 0 인 묶음은 지금처럼 줄을 그리지 않는다.
