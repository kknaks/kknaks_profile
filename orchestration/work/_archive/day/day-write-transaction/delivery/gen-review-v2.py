import json
BASE="a41bcaec8354124f37a060363d6684ddc6592058"
HEAD="3e773f945ec37e35ec0c57c4aedca1ce8e633810"; MERGE="032628247c67880438741a20bcece48f74a75e4b"
T="backend/tests/day/"; AT="app/test/"; FT="scripts/frontend/tests/"
W="코디 day-write-transaction/"
CHK="scripts/check.sh 전체 통과 — 테스트 3651 · 0 실패 · ruff · format · mypy · Taut · contracts · frontend node 178(증거 .local/checks/20261202-151535-16385 · "+W+"code-fix-3-fe-report.md) · Code PR #318 본문 「확인 방법과 결과」"
FIX1=W+"code-fix-1-be-report.md 「데모」 표(직원 테스트 계정 · KOS_CLIENT_TAG=local · 끝나면 로그인 해제)"
QA2=W+"qa-2-report.md(로컬 스택 + KOS 데모 · 2026-12-02)"
LOCAL=("pass",[FIX1,W+"code-fix-8-be-report.md 「실물 정리」 · code-fix-9-be-report.md §4(local 표시 로그인 모두 해제 · 다른 표시 손대지 않음)",QA2+" 머리(시스템 자리 = 직원 테스트 계정 · 공유 시스템 계정 안 씀)"])
TEST=("pass",[CHK])
I={
315:("a-writes",["DAY-SPEC-000","DAY-SPEC-001","DAY-SPEC-002","DAY-SPEC-003","DAY-SPEC-006","DAY-SPEC-007"],{
 "A1":("pass",[T+"emr/test_outbox.py:236",T+"emr/test_outbox.py:267",T+"emr/test_outbox.py:288",T+"emr/test_outbox.py:355",T+"test_reservation_confirm_loop.py:118",T+"test_write_transaction_rules.py:32","backend/tests/migrations/test_alembic.py:107","backend/tests/migrations/test_alembic.py:113"]),
 "A2":("pass",[T+"emr/test_outbox.py:267",T+"emr/test_outbox.py:391",T+"emr/test_outbox.py:431",T+"emr/test_outbox_system_token.py:114",T+"emr/test_outbox_system_token.py:219",T+"emr/test_kos_notices.py:106",T+"board/test_board_photo_import.py:137","backend/tests/architecture/test_kos_system_token.py:18"]),
 "A3":("pass",[T+"board/test_board_room_api.py:144",T+"board/test_board_chart_conflicts.py:309",T+"board/test_board_sse.py:117",T+"web/test_board_write_pending_screen.py:87",FT+"write-pending.test.mjs:73",QA2+" #5 · #6([복귀하기] 켜짐 2.06 ~ 2.20s · 복귀) · #7(반영 대기 중 같은 방문 다른 조작 409)"]),
 "A4":("pass",[T+"test_reservation_confirm_loop.py:109",T+"emr/test_reservation_writes_plan.py:243",T+"board/test_reservation_writes_flow.py:342",T+"board/test_reservation_writes_flow.py:474",T+"board/test_passport_scan_pending.py:51",T+"board/test_reservation_app_displays.py:420",FT+"res-detail-refused.test.mjs:32"]),
 "A5":("pass",[T+"board/test_reservation_notice.py:236",T+"board/test_reservation_notice.py:249",T+"board/test_board_photos.py:102",T+"board/test_board_photos.py:191",T+"board/test_board_photos.py:207",T+"board/test_board_photos.py:271",T+"board/test_board_photos.py:417",T+"board/test_board_photo_import.py:52"]),
 "A6":("undetermined",["범위가 바뀜 — 연결 없는 병원 이번 범위 = DAY-SPEC-000 §2.2.0(spec-sync 1 · baseline a41bcaec): 현황판 · 사진 · 공지 · 여권 · 메모 · 펜차트 = DAY 만 / 예약 상세 쓰기 · 예약 요청 [예약 생성] = 503 kos_unavailable / 데스크 수납 = awaiting_desk — Acceptance 글(「같은 조작이 큐 행 없이 DAY 만」)과 다름",T+"test_ext_writes.py:138(ext · 연결 없음 = 첫 응답 confirmed)","현황판 · 사진 · 공지 · 여권 연결 없는 병원 화면 경로를 직접 보는 테스트는 이번에 찾지 못함"]),
 "A7":("pass",[T+"test_consultation_checkout.py:200",T+"board/test_customer_visit_memos.py:96",T+"board/test_customer_visit_memos.py:131",T+"emr/test_kos_memo_writes.py:77",T+"emr/test_kos_memo_writes.py:131",FIX1+" — OQ-W-15 메모만 본문 데모 확인(다른 칸 그대로)"]),
 "A8":("pass",[AT+"ui/actions_test.dart:85",AT+"model/write_status_test.dart:17",AT+"state/chart_controller_test.dart:227",W+"code-fix-2-app-report.md(flutter analyze 0 · 73 통과 · write_watch · 여권 스캔 confirmed · failed · 404)"]),
 "A9":("undetermined",["된 것: 현황판 방 이동 → [복귀하기] · 예약 접수 · 사진 올리기 · 삭제 · 귀가 = "+QA2+" #1 ~ #10 · 오더 메모 · 고객 차트 예약 메모 · 공지 · 상담 기록 메모 · KOS 4xx 1건(취소된 예약 취소 400 → failed · DAY 그대로) = "+FIX1+" · 예약 취소 confirmed = "+W+"code-fix-8-be-report.md 「실물 정리」","안 된 것: 여권 스캔 실물 e2e 기록 없음 · 일부 데모(code-fix-1)는 DAY 를 거치지 않는 스크립트(KOS 응답 · 확인 조건만)"]),
 "테스트":TEST, "A11":LOCAL,
 "A12":("pass",["AGENTS.md:110 · docs/development/backend-reliability.md:28 — PR #318 에서 갱신("+W+"code-1-be-report.md 「문서」)"]),
}),
316:("b-ext",["DAY-SPEC-008","DAY-SPEC-000"],{
 "B1":("undetermined",[T+"test_ext_contract.py:96(OpenAPI 경로에 /reservations 없음)","안 된 것: 제거 전 prod event_log type='ext_reservation' 행 수 1회 읽기(결정 D) — PR #318 본문 「배포 전 확인」에 남음 · 결과 기록 없음"]),
 "B2":("pass",[T+"test_ext_writes.py:177",T+"test_ext_writes.py:223",T+"emr/test_kos_memo_writes.py:77",T+"test_redteam_fix4_pure.py:22",FIX1+" — ext 상담 메모 → 첫 상담 「상담 메모」 confirmed"]),
 "B3":("pass",[T+"test_ext_writes.py:162",T+"test_ext_writes.py:177",W+"review-code-2-report.md(검사 순서 코드 직접 확인)"]),
 "B4":("pass",[T+"test_ext_writes.py:138",T+"board/test_app_write_state.py:36",T+"board/test_app_write_state.py:46",T+"board/test_app_write_state.py:61"]),
 "B5":("pass",[T+"test_charty_additions.py:110",T+"emr/test_outbox_system_token.py:219",W+"code-fix-2-be-report.md F2(상담 시작 → GET /writes/{writeId})"]),
 "B6":("pass",[T+"test_ext_reads.py:634",T+"test_ext_history_budget.py:21"]),
 "B7":("pass",["backend/tests/migrations/test_alembic.py:448",T+"test_models.py:108"]),
 "B8":("pass",[W+"review-code-2-report.md 「OpenAPI(생성본 직접) — SPEC 008 · 009 표 대조」",T+"test_ext_contract.py:64"]),
 "B9":("undetermined",["된 것: ext 언어 경로 · ext 상담 메모 → KOS 상담 카드 = "+FIX1,"안 된 것: 상담 시작 · ext 상태 조회의 실물 e2e 기록 없음 · ext 오더 메모는 직원 경로로만 데모"]),
 "테스트":TEST, "A11":LOCAL,
}),
317:("c-pen-chart",["DAY-SPEC-009","DAY-SPEC-000"],{
 "C1":("pass",["backend/tests/migrations/test_alembic.py:94","backend/tests/migrations/test_alembic.py:113",T+"test_models.py:108","migration 20261201_0039_pen_chart · 20261202_0040_pen_chart_request_key(dev 적용 확인 — 코디)"]),
 "C2":("pass",[T+"emr/test_backfill.py:415","dev 펜차트 백필 끝(코디 상태 2026-12-02)"]),
 "C3":("undetermined",[T+"test_redteam_fix4_pure.py:72(이미지 경로 503 · 404 만)","P1 · P2 목록 · 이미지가 DAY 표에서 KOS 호출 0 으로 나가는지 보는 테스트 · 실물 기록을 찾지 못함"]),
 "C4":("undetermined",[T+"board/test_pen_chart_request_key.py:103",T+"board/test_pen_chart_request_key.py:125",T+"board/test_pen_chart_request_key.py:147","P3 재시도 키 · 저장 길만 — 검사 순서 · KOS 4xx 행 없음 · 파일 지움 · 연결 없는 병원 바로 행을 직접 보는 테스트를 찾지 못함"]),
 "C5":("undetermined",["P4 · P5 · P6(살아 있는 행 · 반영 대기 id 404 · 삭제 큐 · 409) 테스트 · 실물 기록을 찾지 못함"]),
 "C6":("undetermined",["된 것: KOS `AGREEMENT` 올리기 → 목록 보임 → delete-visitor-images 로 사라짐 = "+FIX1+"(DAY 를 거치지 않는 스크립트 · 한 장)","안 된 것: DAY ext P3(여러 장) → P6 실물 e2e 기록 없음"]),
 "C7":("pass",[W+"review-code-2-report.md 「OpenAPI(생성본 직접) — SPEC 008 · 009 표 대조」"]),
 "테스트":TEST, "A9":LOCAL,
}),
}
for iss,(n,specs,acc) in I.items():
    ap=json.load(open(f"{n}-apply-v2-approved.json"))
    pl=json.load(open(f"{n}-plan-v2.json"))
    ids=[(x.split(":",1)[0].strip() if ":" in x else f"A{i}") for i,x in enumerate(pl["contract"]["acceptance"],1)]
    assert ids==list(acc), (iss, ids, list(acc))
    r={"delivery_issue":iss,"contract_digest":ap["contract_digest"],"contract_version":2,"spec_baseline_revision":BASE,"code_pr":318,"code_pr_head_sha":HEAD,"code_merge_sha":MERGE,
       "acceptance":[{"id":k,"result":v[0],"evidence":v[1]} for k,v in acc.items()],"per_spec":[{"spec":s,"result":"none"} for s in specs],"implementation":"conformant","merged":True}
    json.dump(r,open(f"review-v2-merged-{iss}.json","w"),ensure_ascii=False,indent=1)
    print(iss, sum(v[0]=="pass" for v in acc.values()), "/", len(acc))
