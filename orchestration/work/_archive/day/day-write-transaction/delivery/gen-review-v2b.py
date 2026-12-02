import json
exec(open("gen-review-v2.py").read().split("for iss,(n,specs,acc) in I.items():")[0])
Q3=W+"qa-3-report.md(dev ext 실물 · 03262824 · 2026-12-02)"
DB="코디 prod DB 읽기 2026-12-02(배포 전): event_log type like 'ext_reservation%' = 0건 · partner_outbox = 0건"
I[316][2]["B1"]=("pass",[T+"test_ext_contract.py:96(OpenAPI 경로에 /reservations 없음)",DB])
I[316][2]["B9"]=("pass",[Q3+" 「ext 상담 시작 · 상태 조회」 #2 ~ #8 — 202 → GET /writes confirmed 1.26초 · 같은 요청 = 같은 writeId · KOS flowStep CONSULTATION",FIX1+" — ext 언어 경로(visitor_personal) · ext 상담 메모 → KOS 상담 카드 「상담 메모」 · 오더 메모(change-order-memo) 2xx + 다시 읽기 맞음"])
I[317][2]["C3"]=("pass",[Q3+" #1 · #2 — P1 200 분류 5 · 양식 7 · P2 200 PNG 919,634 바이트","코디 dev 실물 2026-12-02: dev 백필 받음 7 · Blob 7/7 크기 일치",T+"test_redteam_fix4_pure.py:72"])
I[317][2]["C4"]=("pass",[Q3+" #4 · #5 — P3 2장 + Idempotency-Key 202 signedAgreementIds · P7 confirmed 1.32초 · 큐 confirmed · 「실패 꼴」 X-Ext-Staff-Id 없음 400 · 없는 양식 400 invalid_request · 같은 키 재시도 = 같은 writeId",T+"board/test_pen_chart_request_key.py:103",T+"board/test_pen_chart_request_key.py:125",T+"board/test_pen_chart_request_key.py:147"])
I[317][2]["C5"]=("pass",[Q3+" #6 · #7 · #9 ~ #13 — P4 살아 있는 행만 · P5 sha256 같음 · P6 202 → confirmed → 소프트 삭제 · 지운 id P5 404 signed_agreement_not_found"])
I[317][2]["C6"]=("pass",[Q3+" #4 ~ #13 — P3 2장 → KOS get-visitor-images source=AGREEMENT 2행(파일 이름 32 hex = 서명본 id) → P6 → KOS deleted:true(OQ-P8 삭제 칸 데모 확인)"])
for iss,(n,specs,acc) in I.items():
    ap=json.load(open(f"{n}-apply-v2-approved.json")); pl=json.load(open(f"{n}-plan-v2.json"))
    ids=[(x.split(":",1)[0].strip() if ":" in x else f"A{i}") for i,x in enumerate(pl["contract"]["acceptance"],1)]
    assert ids==list(acc)
    r={"delivery_issue":iss,"contract_digest":ap["contract_digest"],"contract_version":2,"spec_baseline_revision":BASE,"code_pr":318,"code_pr_head_sha":HEAD,"code_merge_sha":MERGE,
       "acceptance":[{"id":k,"result":v[0],"evidence":v[1]} for k,v in acc.items()],"per_spec":[{"spec":s,"result":"none"} for s in specs],"implementation":"conformant","merged":True}
    json.dump(r,open(f"review-v2b-merged-{iss}.json","w"),ensure_ascii=False,indent=1)
    print(iss, sum(v[0]=="pass" for v in acc.values()), "/", len(acc), [k for k,v in acc.items() if v[0]!="pass"])
