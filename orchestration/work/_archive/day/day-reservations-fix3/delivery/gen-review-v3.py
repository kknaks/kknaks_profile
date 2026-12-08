"""v3 review-delivery 요청(merged). 근거 = CENTURION_DAY c7fbba19 의 시험 file:line · backend 리포트 실물."""
import json
P345 = ("93a3048a463a96fd27c20e6a90e1667fbca4332e", "3be71269bbadb534fbc9952426abc0bb7a975de6")
P346 = ("98c991666c95f1ea41fb65bb55f5fd4f95c9706a", "c7fbba1963ec2b1e065772c10c899808bc341362")
BASE = "c5c2e4788fa67b652c0b033adc358b67f6cdad86"
T = "backend/tests/day/"; AT = "app/test/"; M = "backend/tests/migrations/"; JS = "scripts/frontend/tests/"
BE = "code-1-be-report.md"
PRV = "로컬 전체 시험 4074 passed(c7fbba19 · 코디 `_RESUME.md` 「지금」) · mypy 0 · ruff · taut 통과(code-1-*-report.md)"
NOE2E = "로컬 스택 e2e(KOS 화면 · DAY DB · outbox 행 증거)는 하지 않음 — QA 로컬 e2e 를 건너뛰고 dev 서버 사용자 E2E 로 감(코디 `_RESUME.md` 할 일 줄 · 사용자 E2E 피드백 = 고침 6 · 7)"
I = {
340: ("a-book", P346, {
 "A1": ("pass", [T+"web/test_reservation_fix3_screen.py:98", "backend/tests/architecture/test_agency_screen_copy.py:54", T+"web/test_reservation_fix3_screen.py:277"]),
 "A2": ("pass", [T+"web/test_reservation_fix3_screen.py:98", T+"web/test_reservation_fix3_screen.py:123", T+"web/test_reservation_fix3_screen.py:144", T+"web/test_reservation_fix3_screen.py:164", T+"board/test_reservation_fix3_flow.py:157", JS+"res-fix3.test.mjs:7"]),
 "A3": ("pass", [T+"emr/test_reservation_writes_plan.py:213", T+"emr/test_outbox_reservation_rules.py:103", T+"board/test_reservation_fix3_flow.py:86"]),
 "A4": ("pass", [T+"board/test_reservation_fix3_flow.py:86", T+"board/test_reservation_fix3_flow.py:157", T+"board/test_reservation_fix3_flow.py:175", T+"board/test_reservation_fix3_detail.py:291"]),
 "A5": ("pass", [M+"test_interpreter_language_migration.py:26", M+"test_alembic.py:107", T+"test_column_snapshot.py:219", T+"emr/test_sync_fix3_columns.py:29"]),
 "A6": ("pass", [T+"board/test_reservation_fix3_detail.py:247", T+"board/test_reservation_fix3_detail.py:291"]),
 "A8": ("pass", [T+"board/test_reservation_fix3_schedule.py:77", T+"board/test_reservation_fix3_schedule.py:108", T+"board/test_reservation_fix3_schedule.py:123", T+"board/test_reservation_fix3_schedule.py:147", T+"board/test_reservation_fix3_schedule.py:176", T+"board/test_reservation_fix3_schedule.py:196", T+"board/test_reservation_fix3_schedule.py:220", T+"board/test_reservation_fix3_schedule.py:247", T+"emr/test_reservation_writes_plan.py:234", T+"web/test_reservation_fix3_screen.py:171", T+"web/test_reservation_fix3_screen.py:222", "(v3 고침 6 · F8 · F9) "+T+"board/test_reservation_fix3_schedule.py:307", T+"board/test_reservation_fix3_schedule.py:333", T+"board/test_reservation_fix3_schedule.py:352", T+"board/test_reservation_fix3_schedule.py:367", T+"board/test_reservation_fix3_schedule.py:385", T+"emr/test_reservation_writes_plan.py:333", T+"web/test_reservation_book_screen.py:101", T+"web/test_reservation_fix3_screen.py:208"]),
 "A7": ("undetermined", ["KOS DEMO 실물(DAY 코드 `KosWritePlanner.plan` · `write_open` · `KosAdapter.send` 그대로 · 데모 지점 · 시험 고객) = pass: "+BE+" 「실물」 A — reserve + `desiredDischargeDateTimeUtc` 2xx · 다시 읽기 일치(OQ-D85 ①) · ② KOS 가 받고 저장(「200 주고 버림」 아님) / 「고침 3」 ① W4 + 귀가 바꿈 일치 · ② 키 없이 일정만 = 유지 · ③ `null` 은 KOS 가 버림 · `\"\"` = 비움 / 「고침 6」 메모 · 유입 · 키 없음 유지 · 빈 메모 비움 5건 / 「고침 7」 F9 담당 바꿈 · 유지 · 복구", "미확인: 새 고객 + 통역 · 희망시술 붙음 실물 · "+NOE2E]),
}),
341: ("b-board", P345, {
 "A1": ("pass", [T+"test_reservation_rules.py:179", T+"test_reservation_rules.py:213", T+"test_reservation_rules.py:336"]),
 "A2": ("pass", [T+"web/test_reservation_fix3_screen.py:623", "backend/day/static/day.js:2864(지난 시간 면 = 닫힘과 같은 자리 놓기 · [+] · 빈 칸 누름)", "backend/day/static/day.js:3938(옮기기 놓을 자리 = 지난 시간 면 막음 · OQ-R52)", "review-code-1-report.md:8(B = SPEC 과 같음 · 코드 검수)"]),
 "A3": ("pass", [AT+"model/reservation_model_test.dart:53", AT+"ui/reservation_table_test.dart:268", T+"test_reservation_rules.py:213"]),
 "A4": ("pass", [T+"web/test_reservation_loop2_screen.py:35", T+"web/test_reservation_loop2_screen.py:92", JS+"res-companion.test.mjs:74", ".agents/skills/verify-day-web/features/reservations.md RV-06 갱신(code-1-fe-report.md:59)"]),
 "A6": ("pass", [T+"board/test_reservation_fix3_detail.py:390"]),
 "A5": ("undetermined", ["KOS DEMO 실물 = pass: "+BE+" 「실물」 B(OQ-R50) — 오늘 3시간 전 13:30 reserve 2xx · 다시 읽기 일치 · 즉시 취소 → **KOS 는 오늘 지난 시각 예약을 받는다**", "미확인: "+NOE2E]),
}),
342: ("c-detail", P346, {
 "A1": ("pass", [T+"web/test_reservation_fix3_screen.py:418", T+"web/test_reservation_fix3_screen.py:277", T+"web/test_reservation_fix3_screen.py:285", "(v3 F1) "+T+"web/test_reservation_detail_screen.py:373"]),
 "A2": ("pass", [T+"web/test_reservation_fix3_screen.py:306", T+"web/test_reservation_fix3_screen.py:316", T+"web/test_reservation_fix3_screen.py:337", T+"web/test_reservation_fix3_screen.py:439", T+"web/test_reservation_fix3_screen.py:496", T+"web/test_reservation_fix3_screen.py:506", T+"web/test_reservation_fix3_screen.py:533", T+"web/test_reservation_fix3_screen.py:564", T+"web/test_reservation_fix3_screen.py:597", T+"board/test_reservation_fix3_flow.py:248", T+"board/test_reservation_fix3_flow.py:294", T+"board/test_reservation_fix3_flow.py:338", T+"board/test_reservation_fix3_flow.py:423", T+"board/test_reservation_fix3_flow.py:435", T+"board/test_reservation_fix3_flow.py:446", T+"board/test_reservation_fix3_flow.py:511", "(v3 F3 · F4 · F6 · 수정 중 SSE) "+JS+"res-fix3.test.mjs:37", JS+"res-fix3.test.mjs:72", JS+"res-fix3.test.mjs:104", "(v3 F5) "+T+"board/test_reservation_fix3_detail.py:434"]),
 "A3": ("pass", [T+"board/test_reservation_fix3_detail.py:81", T+"board/test_reservation_fix3_detail.py:145", T+"board/test_reservation_fix3_detail.py:342", T+"web/test_reservation_fix3_screen.py:347", T+"web/test_reservation_fix3_screen.py:358", T+"web/test_reservation_fix3_screen.py:373", T+"web/test_reservation_fix3_screen.py:400", "(v3 F2) "+T+"board/test_reservation_fix3_detail.py:454", "(v3 고침 5) "+T+"board/test_reservation_fix3_care.py:162", T+"board/test_reservation_fix3_care.py:186", T+"board/test_reservation_fix3_care.py:197", T+"board/test_reservation_fix3_care.py:240", T+"board/test_reservation_fix3_care.py:268"]),
 "A4": ("pass", [AT+"model/reservation_model_test.dart:80", AT+"model/reservation_model_test.dart:137", AT+"ui/reservation_ui_test.dart:189", AT+"ui/reservation_ui_test.dart:221", AT+"ui/reservation_ui_test.dart:248", AT+"ui/reservation_ui_test.dart:398"]),
 "A5": ("undetermined", ["KOS DEMO 실물 = pass: "+BE+" 「실물」 C(OQ-D85 ③) — `update-visitor-personal-information` 한 행(profile + passport) 2xx · `get-visitor` 5칸 일치 · 원래 값 복구 / 「고침 3」 ④ `profile.snsInfo` 2xx · 일치 · 복구 / 「고침 5 실물」 [상담 대기] + 시술권 작업 순서 A · B 2xx · 중복 없음", "미확인: 「통역」 · 귀가희망시각 · 희망시술 줄 표시를 KOS 와 맞춘 로컬 스택 확인 · "+NOE2E]),
}),
}
for issue, (n, pr, acc) in I.items():
    ap = json.load(open(f"{n}-apply-v3-approved.json"))
    c = ap["contract"]
    req = json.load(open(f"{n}-request-v3.json"))
    full = {a.split(":", 1)[0].strip().split("(")[0]: a.split(":", 1)[0].strip() for a in req["acceptance"]}  # 하네스 ID = 첫 「:」 앞 전체
    assert sorted(full) == sorted(acc), (n, list(full), list(acc))
    body = {"delivery_issue": issue, "contract_digest": c.get("digest") or c.get("contract_digest"), "contract_version": 3,
            "spec_baseline_revision": BASE, "code_pr": 346 if pr is P346 else 345, "code_pr_head_sha": pr[0], "code_merge_sha": pr[1],
            "acceptance": [{"id": full[k], "result": v[0], "evidence": v[1]} for k, v in acc.items()],
            "per_spec": [{"spec": s, "result": "none"} for s in req["target_specs"]],
            "implementation": "conformant", "merged": True}
    json.dump(body, open(f"review-v3-merged-{issue}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
