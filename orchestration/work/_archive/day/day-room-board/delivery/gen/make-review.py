import json, os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 사용: make-review.py [accept]  — accept 면 #289 A9 · #290 A4 를 사람 수용 문장으로 pass(코디 ⓑ 2026-11-26) · #291 A4(iPad)는 늘 undetermined — review 보류
ACCEPT = sys.argv[1:] == ["accept"]
MAIN = "ae8cec61b459692fc074100386cb33a45b0665d9"
HEAD, MERGE = "52efe8e3a762d74aad4865c42ca163a73aa6c010", "d03baacb26b5ebd8755dd4c7a1f066859add0879"
B = "backend/tests/day/board/"; E = "backend/tests/day/emr/"
AU, R2, SE, KA, KO, RV, RA, CH, RR = (B+"test_board_room_assign_auto.py:", B+"test_board_room_rule_2.py:", B+"test_board_room_assign_send.py:",
  B+"test_board_kos_assignee.py:", B+"test_board_room_assign_kos_assignee.py:", B+"test_board_room_view.py:", B+"test_board_room_view_api.py:",
  B+"test_customer_history_staff.py:", B+"test_board_rules_rooms.py:")
ST = E+"test_outbox_system_token.py:"; WEB = "backend/tests/day/web/test_board_room_view_page.py:"
JS = "scripts/frontend/tests/board-room-view.test.mjs:"; APP = "app/test/ui/room_view_test.dart:"
ALL = "./scripts/test.sh -q backend/tests 3024 passed · ./scripts/check.sh --static exit 0(PR #292 「검증」 · merge d03baacb) · 코드 검수 r1 ~ r7 FAIL 0"
APPALL = "flutter analyze 0 · flutter test 통과(기존 board_messages_contract_test 1건 실패는 base 부터 · 범위 밖 — fix-1-decisions.md) · build ios 통과(PR #292 「검증」)"
E2E1 = "e2e-1(로컬 11240 + KOS DEMO · 2026-11-26): 점유 이동 → 연쇄 → 자동 완료 순서 O · 복귀하기 O · 「배정됨」 O · roomView(① 35 · ② 2 · ③ 2 · ④ 2 · 스트림 == GET) O · 관리실 「사용 중」 O · OQ-110 ⓑⓒⓓ 실측"
E2E2 = "사용자 E2E 2차 E1(오소율 · 2026-11-26): KOS 시술 대기 → 자동 완료 assignees · complete 둘 다 confirmed(약 26초 · 시스템 토큰) · 사용자 「오 됫다」 → OQ-110 ⓐ · ⓔ 닫힘"
def gap(text, hold=False):
    if ACCEPT and not hold:
        return ("pass", [text + " → 사람 수용(사용자 E2E 스크린샷 · E2E 2차 E1 · PR #292 본문 · 코디 명시 2026-11-26 ⓑ)"])
    return ("undetermined", [text])
wp1 = {
 "A1": ("pass", [AU+"164", AU+"202", AU+"242", AU+"252", AU+"267", AU+"290"]),
 "A2": ("pass", [AU+"387"]),
 "A3": ("pass", [ST+"114", ST+"128", ST+"140", ST+"172", ST+"210", ST+"221", SE+"90"]),
 "A4": ("pass", [AU+"447", AU+"468", AU+"517", AU+"527", SE+"108"]),
 "A5": ("pass", [RV+"266", RV+"189", RR+"19", RR+"131"]),
 "A6": ("pass", [RA+"203", RA+"238"]),
 "A7": ("pass", [RV+"60", RV+"65", RV+"82", RV+"122", RV+"189", RV+"303", RV+"321", RA+"117", RA+"187"]),
 "A8": ("pass", [ALL]),
 "A9": gap(E2E2 + " · " + E2E1 + " · [귀가 대기] — e2e-1 #3 ② 미리 완료 경로 O · fix-4 뒤(담당자 → 완료 → PROCEDURE_DONE) 실물은 PR #292 「로컬 KOS DEMO 실물 … [귀가 대기]」 · 시험 " + SE+"108"),
 "A10": ("pass", [AU+"211", KO+"28", KO+"51", AU+"571", AU+"488", SE+"90"]),
 "A11": ("pass", [KA+"140", KA+"170", KA+"195", R2+"65", R2+"142", R2+"164", SE+"153"]),
 "A12": ("pass", [KA+"76", KA+"90", KA+"105", KA+"119", CH+"18"]),
 "A13": ("pass", [RV+"228", RV+"248", RV+"291", RV+"329", R2+"85", R2+"101", R2+"117", R2+"65", AU+"387", AU+"645", RA+"238"]),
}
wp2 = {
 "A1": ("pass", [WEB+"157", WEB+"173", WEB+"185", WEB+"198", WEB+"251", WEB+"268", WEB+"343"]),
 "A2": ("pass", [WEB+"278", WEB+"300", JS+"148", JS+"167", JS+"179", JS+"194", JS+"207"]),
 "A3": ("pass", [WEB+"232", "backend/tests/architecture/test_screen_copy.py:484", "backend/tests/architecture/test_screen_copy.py:492"]),
 "A4": gap("웹 로컬 화면: 사용자 E2E(로컬 11240 · 2026-11-26) — U1 스크린샷(① ② ③ 칸 · 높이) · 3차 #4 박선호 스크린샷(③ A-룸9 + 점유 띠 A-룸6) · e2e-1 「스크린샷용 상태」(① 35 · ② A-룸1 · A-룸3 · ③ A-룸8 · A-룸9 · ④ A-룸4 · A-룸6) · 코디 스크린샷 체크(_RESUME 「코디 화면」)는 [ ]"),
 "A5": ("pass", [WEB+"373", JS+"272", JS+"289", JS+"306", JS+"323"]),
 "A6": ("pass", [WEB+"323", WEB+"373", "backend/day/styles/app.css:497(gap: 12px · .day-board__grid--rooms)"]),
}
wp3 = {
 "A1": ("pass", [APP+"87", APP+"113", APP+"174", APP+"235", APP+"297", APP+"345"]),
 "A2": ("pass", [APP+"106", APP+"223", APP+"369", APPALL]),
 "A3": ("pass", [APP+"154", APP+"282"]),
 "A4": gap("iPad 시뮬레이터 스크린샷 — 안 함(사용자 2026-11-26 「아이패드는 나중에」 · mobile-impl-r1 · app-fix-1 · app-fix-4 보고 pending) · 대신 위젯 시험 " + APP+"377 · " + APP+"387 · " + APP+"414(아이패드 격자 · 한 줄 높이) · iPad 실물 대기(코디 ⓑ 2026-11-26)", hold=True),
 "A5": ("pass", [APP+"387", APP+"414", APP+"369", APP+"135", APP+"311"]),
}
for n, issue, acc, specs in (("wp1-be", 289, wp1, ["DAY-SPEC-001", "DAY-SPEC-002", "DAY-SPEC-003", "DAY-SPEC-007"]),
                             ("wp2-web", 290, wp2, ["DAY-SPEC-002"]), ("wp3-app", 291, wp3, ["DAY-SPEC-003", "DAY-SPEC-002"])):
    ap = json.load(open(f"{D}/{n}-apply-approved-v2.json"))
    r = {"delivery_issue": issue, "contract_digest": ap["contract_digest"], "contract_version": 2,
         "spec_baseline_revision": MAIN, "code_pr": 292, "code_pr_head_sha": HEAD, "code_merge_sha": MERGE,
         "acceptance": [{"id": k, "result": v[0], "evidence": v[1]} for k, v in acc.items()],
         "per_spec": [{"spec": s, "result": "none"} for s in specs],
         "implementation": "conformant", "merged": True}
    json.dump(r, open(f"{D}/review-v2-merged-{issue}.json", "w"), ensure_ascii=False, indent=1)
print("ok", "accept" if ACCEPT else "strict")
