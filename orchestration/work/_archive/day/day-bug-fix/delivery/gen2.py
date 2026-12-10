"""v1 request → v2 (SPEC PR mediness#988 main 머지 뒤 재결속). 인자 = 머지된 origin/main full SHA."""
import json, sys
BASE = sys.argv[1]
assert len(BASE) == 40
COMMON = ("2026-12-10 v2 — SPEC PR mediness#988 main 스쿼시 머지(" + BASE[:8] + ") 뒤 재결속 · baseline = 머지된 main · 「[계약 원천] 미머지 PR」 줄 뗌 · 번호 = DAY-SPEC-007 고침 23 · OQ-D101 ~ D103 · 006 개정 ㉒ · 002 개정 ㊸(main 과 겹침 없음). "
          "구현 = CENTURION_DAY#360(dev 스쿼시 머지 7d00fdd5 · #358 · #359 본체 + 고침 1). migration 없음.")
EXTRA = {
 "a-payment": "[v2] 고침 1(코드 검수 review-code-1 WARN · 코디 결정): 고객 차트 미수납(`queries/customer_collection.py` · `services/customer_collection.py:68`)도 같은 셈(`due_task_scope` + 산 회차 C · `_due_tasks_unpaid` 하나) — 예약 상세 이름 → 고객 차트로 이어져 값이 갈리지 않게(006 ㉒ 「원내 현황 영향」 범위 그대로) · 취소 · 노쇼 판정 = `reservation_detail.CUT_STAGES` 하나 · 흐름 시험에 예약 단계 수납 버튼 단언 · `count` null = 옛 R54(코드 그대로 · OQ-R54 열린 채) / A5 결과(SPEC #988 반영): OQ-R53 닫음 — `price_amount` = 공급가(세 칸 있는 옵션 17/17) → 「옵션가 + VAT」 = VAT 한 번 · 코드 그대로 · OQ-R58 실물 0행(열린 채). 고침 2 ~ 4(edge caddy · dev api · worker 메모리 · 배포 문서 · 계약 시험)는 Delivery 범위 밖 운영 고침 — Issue 코멘트에만.",
 "b-card-bounce-chart": "[v2] 고침 1: 화면 글자 시험에서 「수납하기」 · 「선불 차감」 을 보이는 글자로 옮김(A 몫 글자 · 근거 글 그대로) — B 계약 변화 없음.",
}
for n, extra in EXTRA.items():
    d = json.load(open(f"{n}-request-v1.json"))
    assert d["target_delta"][0].startswith("[계약 원천") and d["review_surface"][0].startswith("[계약 원천")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d["non_goals"] = [x.replace("dev → prod 배포 · SPEC PR #988 머지 — 이 Delivery 밖(사람 gate).", "dev → prod 배포 — 이 Delivery 밖(사람 gate · SPEC PR #988 은 main 머지 " + BASE[:8] + ").") for x in d["non_goals"]]
    ex = d["execution"]
    ex["dependencies"] = [x.replace("SPEC PR mediness#988 머지 뒤 baseline 재결속(사람)", "SPEC PR mediness#988 main 머지 " + BASE[:8] + " · 이 v2 가 재결속") for x in ex["dependencies"]]
    if n == "a-payment":
        ex["open_questions"] = ["DAY-SPEC-006 ~~OQ-R53~~(닫음 — VAT 한 번 · 코드 그대로) · OQ-R58(실물 0행 · 열린 채) · OQ-R54 · R55(열린 채) · DAY-SPEC-007 OQ-D103(앱)"]
    d["target_delta"].append(extra)
    d["contract_version"] = 2; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = COMMON + " 이 묶음: " + extra
    json.dump(d, open(f"{n}-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
