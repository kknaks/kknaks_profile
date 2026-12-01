import json
BASE="f62c58abd42db8f0d65763af8128329c34770245"
P311=("139e9a8f1c2a845e13747064dc8d812c8ea24707","712eecd239754592f7fb2567b2c89d44ec5c5402")
P312=("2051ec55c07c5eef99613563575a355d90f5cc63","eeca53012b3a2e6fb57ac490a25ae1fcdb9139a9")
T="backend/tests/day/"; AT="app/test/"
PRV="Code PR CENTURION_DAY#311 본문 「확인 방법과 결과」 — pure(바꾼 파일만) 108 + 34 + 19 passed · ruff OK · architecture 395 passed · infra 9 파일 67 + 고침 쿼리 6 passed · 화면 64 ~ 87 · JS 47 · flutter test 33 · analyze 0 · build ios OK · 코드 검수 1차 FAIL → 2차 WARN → 고침 2 반영"
Q1="qa-1-report.md(로컬 스택 + KOS DEMO headless · 2026-11-30)"; Q2="qa-2-report.md(재확인 F-1 · F-2 · F-3 PASS)"
I={
306:(["DAY-SPEC-006","DAY-SPEC-003","DAY-SPEC-008"],"a-board",P312,{
 "A1":("pass",[T+"test_reservation_layout.py:64",T+"test_reservation_layout.py:212",T+"test_reservation_layout.py:232",T+"test_reservation_rules.py:147",T+"test_reservation_rules.py:153",T+"test_agency_day_rules.py:104",Q1+" #1 — 30분 행 70px · 60분 = 두 행 · 회색 30분"]),
 "A2":("pass",[T+"test_agency_day_rules.py:62",T+"test_agency_day_rules.py:69",T+"test_agency_day_rules.py:104",T+"test_agency_day_rules.py:113"]),
 "A3":("undetermined",["미확인 — 6장째(5 자리 찬 시각) 아래 줄 · 옮기기(끌기) 미리보기 실물 확인 없음 · JS 테스트 없음",Q1+" #2 = 「5장까지」 PASS(4장 칸 [+] 미리보기 = 5번째 자리 · 열 안)"]),
 "A4":("pass",[AT+"ui/reservation_table_test.dart:56",AT+"ui/reservation_table_test.dart:118",AT+"ui/reservation_table_test.dart:218",AT+"ui/reservation_table_test.dart:229",AT+"model/reservation_model_test.dart:226"]),
 "A5":("undetermined",["미확인 — 앱 태블릿 실기기(30분 표) · /agency 실물(로컬 에이전시 계정 0 — "+Q1+" #16 데이터 없음) · PR #311 「아직 확인하지 못한 것」","확인된 부분: 웹 표 30분 행 · 새 예약 미리보기 열 안 = "+Q1+" #1 · #2"]),
 "A6":("pass",[PRV]),
}),
307:(["DAY-SPEC-007","DAY-SPEC-002","DAY-SPEC-000","DAY-SPEC-008"],"b-writes",P311,{
 "A1":("pass",["backend/tests/day/board/test_reservation_writes_flow.py:392",T+"test_reservation_fix1_rules.py:37",Q1+" #4 — 같은 그룹 · 다른 그룹 부분 겹침 409 · outbox 그대로"]),
 "A2":("pass",[T+"emr/test_kos_client.py:195",T+"emr/test_kos_client.py:183"]),
 "A3":("pass",[T+"board/test_reservation_chain_fix10.py:38",T+"board/test_reservation_chain_fix10.py:141",T+"board/test_reservation_chain_fix10.py:173",T+"emr/test_outbox_rules.py:186",T+"test_reservation_fix1_rules.py:24",T+"test_reservation_fix1_rules.py:41",T+"test_reservation_fix1_rules.py:57",T+"web/test_reservation_fix2_screen.py:71",T+"web/test_reservation_fix2_screen.py:108",T+"web/test_reservation_fix2_screen.py:151"]),
 "A4":("pass",[T+"emr/test_sale_sync_runs.py:220",T+"test_sale_rereads.py:13",T+"test_sale_rereads.py:24",Q1+" #13 — cancel-flow-tasks 확인 뒤 시술권 in_use → available"]),
 "A5":("pass",[T+"web/test_reservation_fix2_screen.py:94",T+"web/test_reservation_fix2_screen.py:177",Q1+" #3(+852 → 홍콩 · 「국적 · 연락처 · SNS 남음」 · 깜빡임) · #15(같은 토스트 한 장)",Q2+" F-1"]),
 "A6":("pass",[Q1+" #4(409 · KOS 호출 없음) · #5 · #12(먼저 넘김 0.18 ~ 0.23초 · 확정 1.6 ~ 3.5초 · outbox 10건 confirmed) · #13(귀가 → 시술권 available)",Q2+" F-2(모달 · 카드 `보내는 중…`)",T+"board/test_reservation_chain_fix10.py:38(단계 2xx 뒤 그 방 방배정 자동 완료 · 시스템 출처 — 실제 PostgreSQL)"]),
 "A7":("pass",[PRV]),
}),
308:(["DAY-SPEC-007","DAY-SPEC-000","DAY-SPEC-003","DAY-SPEC-002"],"c-detail",P311,{
 "A1":("pass",[T+"test_health_badges.py:40",T+"test_health_badges.py:51",T+"test_health_badges.py:58",Q1+" #7"]),
 "A2":("pass",[T+"board/test_reservation_detail_fix10.py:90",T+"test_reservation_detail_rules.py:121",T+"test_health_badges.py:73"]),
 "A3":("pass",[T+"board/test_reservation_detail_fix10.py:142",T+"web/test_reservation_fix2_screen.py:36",AT+"model/reservation_model_test.dart:198"]),
 "A4":("pass",[T+"board/test_reservation_detail_fix10.py:211",T+"test_reservation_care_rules.py:357",T+"test_reservation_care_rules.py:376",AT+"model/reservation_model_test.dart:188",Q1+" #12 · #14"]),
 "A5":("pass",[T+"web/test_reservation_fix2_screen.py:59",Q1+" #11"]),
 "A6":("pass",[AT+"model/reservation_model_test.dart:188",AT+"model/reservation_model_test.dart:198",AT+"ui/reservation_ui_test.dart:158",PRV]),
 "A7":("pass",["요소별 확인(한 고객이 아님 — 사정 그대로 적음): 뱃지 = 홍콩 고객 "+Q1+" #7 · 신분 고객 단위(다음 방문 자동 ✓) = 고객 A(재진 KR) #7 비고 · 이전 방문 카드 = 고객 A #10 · #13 · 끝난 방문 스냅샷 회차 = #12 · #14 · 표 아래 [시술만 진행] → [시술 대기] = #11 · #12","재진 외국인 [여권 스캔] 보임 = 실물 아님 → "+T+"board/test_reservation_detail_fix10.py:90(실제 PostgreSQL) · 초진 외국인 [여권 스캔] 보임 = "+Q1+" #8",Q2+" F-2 · F-3"]),
 "A8":("pass",[PRV]),
}),
309:(["DAY-SPEC-007","DAY-SPEC-000","DAY-SPEC-002"],"d-questionnaire",P311,{
 "A1":("pass",[T+"board/test_public_questionnaire.py:234",T+"board/test_public_questionnaire.py:253"]),
 "A2":("pass",[Q1+" #6 — 국가번호 select · 자동 `-` · 왓츠앱 아이디 칸 · 「없음」 ↔ 다른 답 서로 풀림 · 쪽 제목 `>>` 없음 · 클릭 전후 scrollY 같음",T+"board/test_public_questionnaire.py:153"]),
 "A3":("pass",[T+"board/test_kos_questionnaire_sync.py:137"]),
 "A4":("pass",[Q1+" #6 — /q 제출 200 · crm_status=sent · 보낸 전화 countryCode 852 · 숫자만 · 왓츠앱 아이디(KOS 답 memo 다시 읽기는 실물 안 함 — be-probe-1 5-R2 가 저장 O 확인)","DAY 행 있는 고객 KOS 안 읽음 = "+T+"board/test_kos_questionnaire_sync.py:137(실제 PostgreSQL)"]),
 "A5":("pass",[PRV]),
}),
}
for iss,(specs,n,(head,merge),acc) in I.items():
    ap=json.load(open(f"{n}-apply-v2-approved.json"))
    r={"delivery_issue":iss,"contract_digest":ap["contract_digest"],"contract_version":2,"spec_baseline_revision":BASE,"code_pr":312 if iss==306 else 311,"code_pr_head_sha":head,"code_merge_sha":merge,
       "acceptance":[{"id":k,"result":v[0],"evidence":v[1]} for k,v in acc.items()],"per_spec":[{"spec":s,"result":"none"} for s in specs],"implementation":"conformant","merged":True}
    json.dump(r,open(f"review-v2-merged-{iss}.json","w"),ensure_ascii=False,indent=1)
print("ok")
