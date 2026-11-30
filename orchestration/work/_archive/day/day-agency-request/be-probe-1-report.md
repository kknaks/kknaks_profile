# be-probe-1 결과 보고 — WP-0 ① 착수 전 실물 확인 (OQ-Q38 · OQ-Q35)

## 상태: done (DB · KOS 를 새로 부르지 않음 — 저장된 HAR 리포트 · 코드 근거)

- 로컬 DB 사본: 이 워크트리 · 머신에 떠 있는 DAY DB 없음(`docker ps` 0개) → 쓰지 않음.
- KOS 데모 지점 새 조회: 하지 않음 — 이미 녹화된 KOS HAR 리포트에 같은 물음의 답이 있어서.

## OQ-Q38 — 전액 환불(`purchase.status = refunded`) 수납 건 항목 `adjusted_amount`

| 근거 | 내용 |
|---|---|
| `_archive/day/customer-erd/har-check-report-3.md:20 · :60 · :87` | 데모 지점 HAR `환불1.har` · `환불2.har` — 구매 C 전액 환불 → 구매 `REFUNDED` · 환불 항목 조정 금액 `amount` = **0**(부분 환불 구매 H 65,780 · 구매 F 440,000 = 남는 금액) |
| 같은 리포트 `:109` | 완료 뒤 항목에 `adjustedPrice` · `adjustPriceV2`(환불 뒤 남는 금액)가 붙는다 · `priceV2` 는 그대로 |
| 코드 `emr/kos/mapper_purchase.py:155-156` | `adjusted_amount = adjustPriceV2.amount`(환불 때만 · 없으면 null) |

**결론**: 전액 환불 항목은 `adjusted_amount = 0` 으로 들어온다(HAR 실물). 단, 한 구매에 항목이 여럿일 때
전액 환불이 모든 항목에 0 을 채우는지는 HAR 에 없다 → **SPEC Rule 12 그대로** `adjusted_amount = 0` ∨
`purchase.status = refunded` ∨ 수납 건 · 항목 `deleted_at` = 취소(둘 중 하나만 맞아도 취소선 · 합에서 뺌).

## OQ-Q35 — 「방문 전」 구분 칸

| 근거 | 내용 |
|---|---|
| `models/visit.py:87 · :101 · :103` | `visit.reservation_status`(`reserved` · `received`(KOS IN_PROGRESS · 접수됨) · `completed` · `no_show` · `canceled`) · `flow_step`(KOS 8단계) · `reception_at` |

**결론**: 방문(접수)을 가를 칸이 있다 — `reservation_status`. 구현 = 품목 없음 ∧ 예약 있음 ∧
**`reservation_status = reserved`(아직 접수 전)** 일 때만 `beforeVisit = true`. 접수 · 완료 · 노쇼인데 품목이
없으면 「—」(`beforeVisit = false` · `amount = null`). SPEC 기본값(「예약 있음 ∧ 취소 아님」)보다 좁힌 것 —
접수 뒤 수납 0 이 「방문 전」으로 보이는 OQ-Q35 의 문제를 이 칸으로 막는다. 코디 확인 필요(SPEC 문장 고침).
