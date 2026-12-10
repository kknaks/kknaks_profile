"""v2 review-delivery 요청(merged). 근거 = CENTURION_DAY#360 merge 7d00fdd5 의 시험 file:line · qa-1 · code-1-be 리포트."""
import json
HEAD, MERGE = "699283869a64aa2079f0585387fd093af6e01b55", "7d00fdd5f59c16d9ed93b9bd1d34256a47399bdd"
BASE = "e8feca229236e073a0ea092be5aaaf556fc5ea1d"
T = "backend/tests/day/"; W = T + "web/test_reservation_bugfix_screen.py:"
QA = "orchestration day-bug-fix/qa-1-report.md(로컬 스택 --kos-demo · 데모 지점 · headless Chromium · 쓰기 0 · FAIL 0)"
I = {
358: ("a-payment", {
 "A1": ("pass", [T+"test_reservation_amounts.py:303", T+"test_reservation_amounts.py:314", T+"test_reservation_amounts.py:321", T+"test_reservation_amounts.py:233", T+"test_reservation_inhouse_queries.py:376", T+"test_reservation_inhouse_queries.py:244", T+"board/test_customer_chart_collection.py:255"]),
 "A2": ("pass", [T+"test_reservation_detail_rules.py:140", T+"test_reservation_detail_rules.py:148", T+"test_reservation_detail_rules.py:153", T+"test_reservation_care_rules.py:425", W+"84", W+"102", W+"119", W+"133", W+"147", T+"board/test_reservation_pronunciation_flow.py:114"]),
 "A3": ("pass", [W+"47", W+"63", T+"test_reservation_amounts.py:332"]),
 "A4": ("pass", [QA + " 1 · 2 — 홍길삼 12-10 `e320ab91`: 경고 · 상품 합계 382,800 → 선불 차감 273,900 → 할인 0 · 수납 필요 108,900(VAT 한 번) · [108,900원 수납] · 원내 현황 탭 · /hospital-board · 고객 차트 수납 요약 같은 값(screenshots qa-1/01-hong-detail-pay.png · 02a · 02b · 02c)"]),
 "A5": ("pass", ["orchestration day-bug-fix/code-1-be-report.md:8-12 — OQ-R53 라라필 price 99,000 · supplied 99,000 · vat 9,900 · 세 칸 옵션 17/17 = price = supplied(VAT 별도) → 지금 셈 VAT 한 번(SPEC mediness#988 e8feca22 에 닫음 반영) · OQ-R58 실물 0행(열린 채)"]),
}),
359: ("b-card-bounce-chart", {
 "B1": ("pass", [T+"test_reservation_rules.py:221", T+"test_reservation_rules.py:384", T+"test_reservation_rules.py:338", T+"test_reservation_inhouse_queries.py:434"]),
 "B2": ("pass", [W+"190", W+"209", W+"221", W+"242", QA + " 5 · 6 — 카드 단계별 캡처(qa-1/05-card-*.png · 06a 유령 · 06b · 06c 미리보기) · 모름(null) · 15분 카드 실물 데이터 없음 → 시험 대신"]),
 "B3": ("pass", ["사용자 맥 실기 확인 2026-12-10 dev(7d00fdd5) · 바운스 없음 — 맥 트랙패드로 dev 직접 확인 「고쳐졌다」(바운스 · 흰 배경 안 보임 · 코디 전달)", W+"259", QA + " 8 — 셸 화면 8쪽 `html`/`body` overscroll-behavior-y none · 바탕 = --day-secondary · 셸 없는 화면(login · privacy · support · /q · agency) 그대로(계산 스타일 · qa-1/08-*.png)"]),
 "B4": ("pass", [W+"160", QA + " 7 — 이름 클릭 → GET /customers/{id}/chart → dialog#customer-chart 가 예약 상세 위 · 닫으면 상세 그대로 · 「준비중입니다」 없음(qa-1/07-name-opens-chart.png · 07-after-close.png)"]),
}),
}
for issue, (n, acc) in I.items():
    c = json.load(open(f"{n}-apply-approved-v2.json"))["contract"]
    req = json.load(open(f"{n}-request-v2.json"))
    full = {a.split(":", 1)[0].strip().split("(")[0]: a.split(":", 1)[0].strip() for a in req["acceptance"]}
    assert sorted(full) == sorted(acc), (n, list(full))
    body = {"delivery_issue": issue, "contract_digest": c["digest"], "contract_version": 2,
            "spec_baseline_revision": BASE, "code_pr": 360, "code_pr_head_sha": HEAD, "code_merge_sha": MERGE,
            "acceptance": [{"id": full[k], "result": v[0], "evidence": v[1]} for k, v in acc.items()],
            "per_spec": [{"spec": s, "result": "none"} for s in req["target_specs"]],
            "implementation": "conformant", "merged": True}
    json.dump(body, open(f"review-v2-merged-{issue}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
