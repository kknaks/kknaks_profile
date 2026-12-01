import json
BASE = "f62c58abd42db8f0d65763af8128329c34770245"
COMMON = ("2026-12-01 v2 — SPEC PR mediness#974 main 머지(f62c58ab) 뒤 재결속 · baseline = 머지된 main · 「[계약 원천] 미머지 PR」 줄 뗌 · spec-baseline:pending 아님. "
          "코드 검수 · QA · 2루프로 바뀐 계약(SPEC 에 반영됨 — spec-sync 1 · 2): F2 표 카드도 먼저 넘김(카드 보기 값 `pending_action` · 앱 `pendingAction` · `보내는 중…`) · W1 겹침 409 = 공용 처리(토스트 없음 · `X-Day-Error` · `HX-Reswap none`) · W2 · N2 [시술 대기] 다시 누름 판정(앞 조작 확인된 만들기 · 작업 · 「방 배정」 다시 안 만듦) · W5 등록 창 국가번호 → 국적 짝 = 서버 `dial_nations` · 2루프 L2 우클릭 [동행 추가] = 하위 메뉴 후보 체크(`GET /reservations/visits/{visit_id}/companions` · 같은 `PUT /reservations/companions/group` · 모달 동행 줄 그대로) · 2루프 L3 원내 현황 카드 누르기 = 표 그 카드로 이동(R47 「동작 없음」 뒤집음) · 핫픽스 유입 `funnel.category = \"FUNNEL\"`. "
          "구현 = CENTURION_DAY#311(dev 머지 712eecd2 · #306 ~ #309 본체) · #312(dev 머지 eeca5301 · 2루프 L2 · L3) · #310(핫픽스 48f224c3).")
EXTRA = {
 "a-board": "[v2] 2루프(#312 · 사용자 결정): L2 우클릭 [동행 추가] = 메뉴 안 하위 메뉴 후보 체크(같은 열 ∧ 같은 시작 ∧ 안 닫힘 · 묶인 사람 체크 · 글자 = 모달 동행 줄 그대로) · 저장 = 같은 `PUT /reservations/companions/group` → 표 다시 받기 · 후보 조각 `GET /reservations/visits/{visit_id}/companions`(`reservation.companion` edit) · 모달 동행 줄 그대로(D45) — DAY-SPEC-007 U-11 · L3 「원내 현황」 카드 누르기 = 표 그 카드로(오늘로 바꾼 뒤 · 가운데 스크롤 + 1.6초 선택 테두리 · 상세 안 엶 · 필터로 흐린 카드면 안 움직임 · R47 뒤집음) — DAY-SPEC-006 U-8.",
 "b-writes": "[v2] 코드 검수 · QA 결정(#311): F2 표 카드도 먼저 넘김 — 카드 보기 값 `pending_action`(앱 `pendingAction` · 앱은 안 씀) · 카드 = 다음 단계 모양 + `보내는 중…` · 확인 · 실패 뒤 표 다시 받기 · W1 `reservation_overlap` 409 = 공용 처리(토스트 없음) · W2 · N2 다시 누름 판정 · W3 체인 자동 완료 못 쌓음 = 경고 로그 · W4 겹침 판정 = UX 가드 · W5 등록 창 `dial_nations[{nation, dial}]` · 핫픽스 #310 유입 `funnel.category = \"FUNNEL\"`(W3 · W4 본문) — DAY-SPEC-007 spec-sync 1 절.",
 "c-detail": "[v2] QA 결정(#311): [시술 대기] 보내는 중 모달 = 바닥 줄 `보내는 중…` · 시술 목록 = 고른 「오늘」 ✓(꺼진 칸) · 파란 이번 회차 유지 → 확인 뒤 스냅샷 · 「신분증 확인」 뒤 화면에 담은 값 유지 — DAY-SPEC-007 spec-sync 1 절.",
 "d-questionnaire": "[v2] 변화 없음(#311 그대로 · 코드 검수 · QA 에서 계약 바뀜 없음).",
}
for n, extra in EXTRA.items():
    d = json.load(open(f"{n}-request-v1.json"))
    assert d["target_delta"][0].startswith("[계약 원천]") and d["review_surface"][0].startswith("[계약 원천]")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d["target_delta"].append(extra)
    d["contract_version"] = 2; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = COMMON + " 이 묶음: " + extra
    json.dump(d, open(f"{n}-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
