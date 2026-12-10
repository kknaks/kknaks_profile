"""마감 review-delivery 요청(merged). 근거 = CENTURION_DAY 62ae72a5 시험 file:line · QA 1 ~ 3 로컬 실물 · backend 실물."""
import json
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/"
HEAD, MERGE = "e9f469089f6bca5115d82d6dd36aa27e8310b30c", "62ae72a5947100416638b510495031d89c1c9470"
BASE = "e6f7191ab65fc2e1788e9c6288c67f5cf0431023"
T = "backend/tests/day/"; W = T + "web/"; JS = "scripts/frontend/tests/"; AT = "app/test/"; M = "backend/tests/migrations/"
ALL = "로컬 ./scripts/check.sh 전체 exit 0 · 4304 passed(PR CI 는 프론트 300초 시간 초과 — 코디 기록)"
Q1, Q2, Q3 = "qa-1/qa-1-report.md", "qa-2/qa-2-report.md", "qa-3/qa-3-report.md"
I = {
352: ("a-customer-info", 2, {
 "A1": [T+"test_reservation_pronunciation_rules.py:20", T+"test_reservation_pronunciation_rules.py:35", T+"test_reservation_pronunciation_rules.py:46", T+"test_reservation_pronunciation_rules.py:52", T+"board/test_reservation_pronunciation_flow.py:27", T+"board/test_reservation_pronunciation_flow.py:62", T+"board/test_reservation_pronunciation_flow.py:78", T+"board/test_reservation_pronunciation_flow.py:95"],
 "A2": [W+"test_day_status_fix1_screen.py:76", W+"test_day_status_fix1_screen.py:88", W+"test_day_status_fix1_screen.py:105", W+"test_day_status_fix1_screen.py:142", W+"test_day_status_fix1_screen.py:163", W+"test_day_status_fix1_screen.py:192", W+"test_reservation_fix3_screen.py:506", Q1+" #1 · #3 · #5 PASS(① ② ③ 반반 · 오른쪽 시작선 하나 · 생년월일 자리 글) · 들여쓰기 2px WARN → 고침 2 · "+Q2+" #8 회귀 PASS"],
 "A3": [W+"test_day_status_fix1_screen.py:126", T+"board/test_reservation_pronunciation_flow.py:27", Q1+" #4 PASS(6 단계 `2026.12.09 HH:MM`)"],
 "A4": [AT+"ui/reservation_ui_test.dart:229", AT+"ui/reservation_ui_test.dart:242", AT+"model/reservation_model_test.dart:80"],
 "A5": [W+"test_day_status_fix1_screen.py:192", Q1+" #2 PASS — 공용 콤보 28 목록 한 줄 · 폭 ≥ 트리거 · 화면 안 · 가로 스크롤 0(캡처 `2-*.png`)"],
 "A6": ["code-1-be-report.md:35 「실물(KOS DEMO · 완료 조건 A6)」 2026-12-09 — ① 발음 쓰기 2xx · `get-visitor` `phoneticName` 일치 ② 지우기 `\"\"` 2xx · 다시 읽기 빔(code-1-be-report.md:43 · OQ-D96 닫음)", Q1+" #7 = 로컬 저장 실물은 데이터 없음으로 건너뜀(backend 실물로 대신)"],
}),
353: ("b-hospital-board", 2, {
 "A1": [T+"test_hospital_board_rules.py:373", T+"test_hospital_board_rules.py:389", W+"test_day_status_fix1_screen.py:232", W+"test_day_status_fix1_screen.py:265", Q1+" #6 PASS(방 칸 배지 13/13 = DB 직무)"],
 "A2": [T+"test_hospital_board_rules.py:405"],
 "A3": [JS+"day-status-fix1.test.mjs:68", JS+"day-status-fix1.test.mjs:94", JS+"day-status-fix1.test.mjs:114", JS+"day-status-fix1.test.mjs:125", JS+"day-status-fix1.test.mjs:146", W+"test_day_status_fix1_screen.py:279", W+"test_day_status_fix1_screen.py:302", W+"test_day_status_fix1_screen.py:338", Q1+" #8 PASS — 실물 6분 20초 신호 1(연결 직후) = 요청 취소 · 교체 0 · 한 방 변경 = 모사로 그 칸만 · 50ms 캡처 번쩍임 0 · "+Q2+" #8 1분 관찰 교체 0"],
 "A4": [JS+"day-status-fix1.test.mjs:256", JS+"day-status-fix1.test.mjs:285", JS+"day-status-fix1.test.mjs:293", JS+"day-status-fix1.test.mjs:306", Q1+" #9 PASS(plan · world 노드 `===` · 줌 같음 · 목록 스크롤 유지 · 구역 탭 번쩍임 없음)"],
 "A5": [ALL],
}),
355: ("c-staff-roster", 3, {
 "A1": [M+"test_staff_work_day_migration.py:67", M+"test_alembic.py:107", T+"test_column_snapshot.py:227", T+"test_constraints.py:629", T+"test_models.py:114", T+"test_enum_labels.py:28", Q2+" #1 PASS(0047 · 기본 행 9 · enum 3)"],
 "A2": [T+"test_staff_roster_rules.py:54", T+"test_staff_roster_rules.py:64", T+"test_staff_roster_rules.py:101", T+"test_staff_roster_rules.py:136", T+"test_staff_roster_rules.py:147", T+"test_staff_roster_rules.py:167", T+"test_staff_roster_db.py:114", T+"test_staff_roster_db.py:127", T+"test_staff_roster_db.py:157", T+"test_staff_roster_db.py:189", T+"test_staff_roster_db.py:204", T+"test_staff_roster_db.py:236"],
 "A3": [T+"test_hospital_board_rules.py:427", T+"test_hospital_board_rules.py:437", T+"test_hospital_board_rules.py:448", T+"test_hospital_board_rules.py:454", T+"test_hospital_board_db.py:125", T+"test_hospital_board_db.py:208"],
 "A4": [Q2+" #1 ~ #7 PASS — 데모 근무표 537칸 · dry-run 수만 · 실행 직원 탭 60 → 19 · 다시 돌리기 같은 해시 · manual 보존 · 못 찾은 직원 · 변환 밖 note 종료 2 · DB 변화 0 · 근무표 없는 날 = 전원(캡처 `0-넣기전-*` · `1-넣은뒤-*` · `2-근무표없는날-*`)", "backend/tests/scripts/test_seed_demo_roster.py:30"],
 "A5": [ALL],
}),
357: ("d-questionnaire", 4, {
 "A1": [W+"test_questionnaire_v2_screen.py:31", T+"test_questionnaire_dial_rules.py:8", T+"test_questionnaire_dial_rules.py:17", T+"board/test_public_questionnaire.py:104", "backend/tests/architecture/test_screen_copy.py:508"],
 "A2": [JS+"questionnaire-v2.test.mjs:197", JS+"questionnaire-v2.test.mjs:247", JS+"questionnaire-v2.test.mjs:293", JS+"questionnaire-v2.test.mjs:343", JS+"questionnaire-v2.test.mjs:385", JS+"questionnaire-v2.test.mjs:423", JS+"questionnaire-v2.test.mjs:492", JS+"questionnaire-v2.test.mjs:514", JS+"questionnaire-v2.test.mjs:548", Q3+" #1 ~ #4 PASS — 로컬 스택 + KOS DEMO 제출 1회 · `questionnaire_history` `crm_status=sent` · 이메일 = 질문 「이메일」 답 · 예약 상세 제출됨(390 · 820 캡처 · 시안 대조)"],
 "A2b": [JS+"questionnaire-v2.test.mjs:257", Q3+" #5 PASS — 응답만 prod 꼴 2개 · 필수 배지 1 · 개인정보만 켜면 [시작] · 제출 본문 `agreements[1].agreed=false` · POST 0 · KOS 쓰기 0"],
 "A3": [JS+"questionnaire-v2.test.mjs:474", W+"test_questionnaire_v2_screen.py:65", Q3+" #6 · #7 PASS(en · zh-Hans 전 쪽 · CSP 위반 0)"],
 "A4": [W+"test_questionnaire_v2_screen.py:47", ALL],
}),
}
for issue, (n, v, acc) in I.items():
    ap = json.load(open(OUT + f"delivery/{n}-apply-v{v}-approved.json"))
    req = json.load(open(OUT + f"delivery/{n}-request-v{v}.json"))
    full = {a.split(":", 1)[0].strip().split("(")[0]: a.split(":", 1)[0].strip() for a in req["acceptance"]}
    assert sorted(full) == sorted(acc), (n, list(full), list(acc))
    body = {"delivery_issue": issue, "contract_digest": ap["contract_digest"], "contract_version": v,
            "spec_baseline_revision": BASE, "code_pr": 354, "code_pr_head_sha": HEAD, "code_merge_sha": MERGE,
            "acceptance": [{"id": full[k], "result": "pass", "evidence": e} for k, e in acc.items()],
            "per_spec": [{"spec": s, "result": "none"} for s in req["target_specs"]],
            "implementation": "conformant", "merged": True}
    json.dump(body, open(OUT + f"delivery/review-close-merged-{issue}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
