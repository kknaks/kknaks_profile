# delivery-1 결과 보고 — DAY-SPEC-008 개정 ①(외부 에이전시) Delivery 발행

## 상태: done (사람 gate 에서 멈춤 — delivery-plan:review)

## 수행 내용

- **Delivery Issue**: [MediSolveAIDev/CENTURION_DAY#304](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/304) — 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready`(아래 「baseline」)
  - idempotency key `day/day-spec-008/agency-request` · contract version 1 · **L3** · target SPEC = DAY-SPEC-008 · DAY-SPEC-000
  - contract digest `sha256:c5699e0604dd500f8e66aa6a07661b3a4270829d88bdcbc09baffa1e0a578128`
  - **plan digest `sha256:5de8794fd9cb119ae5e5a306cd5c2e115058ac0260512d6b4a1fcc8ce4a31888`**
  - next_action = `review-delivery-plan`(human_gate) · Task projection = blocked(review-required — 정상)
- json: `delivery/request-v1-agency-request.json` · `plan-v1-agency-request.json` · `apply-v1-agency-request.json`(`.err` = uv 빌드 로그만)
- mediness: `30-work.md` Spec Coverage SPEC-008 · SPEC-000 행에 #304 · `log.md` wp-add 한 줄 → 커밋 **`881fb905`** push(브랜치 `kknaksss/day-agency-request-spec` · PR #973 위 · 머지 안 함) · lint `--strict` 0 error · 263 warning(products/day 0)

## baseline — 지시와 다른 곳 (중요)

- CLI 는 새 Delivery 의 baseline 을 **fetch 한 latest origin/main** 으로만 받는다(`tools/harness/references/requests.md` 첫 줄 · `workflow.py:925`) → baseline = **origin/main `dd7a2331d949e2908e6fb1128506e7590c5fdb82`**.
- 지시는 `spec-baseline:pending` 을 기대했지만, CLI 는 **target SPEC 이 그 baseline 에 stable 로 있으면 ready** 로 판정한다(`surfaces.py:123` `"pending" if missing else "ready"`). main 에 SPEC-008 이 이미 stable(개정 전)이라 **ready** 로 붙었다. 개정 ①(에이전시)은 #973 미머지라 baseline 에 없다.
- 우회하지 않고 코디에게 물음 → **(a) 그대로 --apply** 답. Issue Review Surface 첫 줄에 「**SPEC 정본 = mediness #973 `273763a9`(미머지)** · `spec-baseline:ready` 표시는 개정 전 SPEC-008 기준 · #973 머지 뒤 같은 key · contract_version 2 · 새 origin/main 으로 재결속」을 적었다.

## WP 표 (한 Delivery · Issue Execution phases)

| WP | 범위 | 의존 | 완료 조건 |
|---|---|---|---|
| WP-0 BE 바닥 | ① **착수 전 실물 확인**(데모 지점 · 결과를 Issue 에): OQ-Q38 전액 환불(`purchase.status = refunded`) 수납 건 항목 `adjusted_amount` 값 · OQ-Q35 「방문 전」 구분 칸 ② migration 0033(`agency` · `agency_session` · `reservation_request.agency_id` · 유일키 login_id · funnel_id · (hospital_id, client_code) · 인덱스 (agency_id, updated_at)) · 모델 ③ 「키 또는 토큰」 의존성(`ext.py:664` add_routes 자리) · `ExtCallerData` 에이전시 칸 · 한도 10000(`ext.py:130`) / 500 · scrypt · A1 · A2 · 실패 한도(Redis · 5회 → 15분) ④ 데모 계정 넣는 스크립트(비밀값 env/표준입력 · 레포 금지) | 없음(첫 단계) | 실물 확인 둘 기록 · alembic up/down · 기존 ext 회귀 없음 |
| WP-1 BE ext | E1 ~ E8 토큰 갈래(자기 스레드 · `funnelId` 무시 · `client` · 글쓴이 · `customerId` 무시/null · staff id 기존 계약) · 키 = 에이전시 스레드 안 봄 · Idempotency 호출자 범위 · 병원 화면 · 알림 「링키」 자리 = 보낸 쪽 이름(Rule 14) · 스웨거 | WP-0 ②③ | A1 · A2 · A3 계약 테스트 |
| WP-2 BE 에이전시 읽기 | A3 판정 · A4 시간 표(`read_day` 집계 떼기) · A5 요청 목록 · 금액(Rule 10 ~ 12) · A6 엑셀(xlsx 부품 새로) · A7 좁힌 직원 목록 | WP-0 ②③ · (WP-1 과 병렬) | A4 · A5 |
| WP-3 FE | `/agency`(같은 서버 · 같은 도메인 · 템플릿 한 장 + 정적 JS → ext JSON · Bearer · `sessionStorage` — 선례 고객 문진 웹 `/q` · 조사 Q3 · `ASSET_NAMES` · CSP 그대로) · 로그인 · 요청 현황 3칸 · 폼 + 판정 + 시간 표 · 요청 목록 표 · 품목 접기 · 모달 · 엑셀 받기 · 반응형(≤ 900) | 계약(SPEC-008)만 — WP-0 과 같이 시작 | A6 |
| e2e | 로컬 스택 + KOS 데모 지점 실물 1회 — 에이전시 로그인 → 판정 · 시간 표 → 새 요청 → 병원 [예약 생성] → 에이전시 스레드 확정 · 시스템 줄 → (수납 뒤) 요청 목록 시술 금액 → 수정 요청 · 철회 · 로그아웃 → 사용자 화면 확인 | 넷 다 | A7 |

## BE ↔ FE 계약 (SPEC-008 개정 ① 인용 — 새로 짓지 않음)

- **인증** = `Authorization: Bearer {토큰}`(쿠키 · CSRF 없음) · 401 어디서든 → 화면은 토큰 버리고 로그인 · 토큰 = `sessionStorage`(A1 응답 이름도 같이)
- **A1** `POST /api/ext/agency/token`(form `grant_type=password` · `username` · `password`) → `{access_token, token_type, expires_in, agency{name}, hospital{name}, funnel{name}}` · 401 `invalid_credentials` · 429 `too_many_login_attempts`
- **A2** `POST /api/ext/agency/logout` → `{status: "signed_out"}`
- **A3** `POST /api/ext/agency/customer-match` `{name, birthDate?, nationality?, phone?, sns?, email?}` → `{result: new|returning|ambiguous}`
- **A4** `GET /api/ext/agency/day-summary?date=` → `{date, groups[{groupId,name}], rows[{hour, counts[]}]}`
- **A5** `GET /api/ext/agency/reservations?from&to&status*&name` → `{items[{requestId?, reservationId?, status, visitAt, phoneticName, name, nationality, groupName, requestedAt?, amount?, beforeVisit, items[{name, amount, canceled, parts[]}]}], totals{requests, confirmed, amount}}` · **A6** `.xlsx` 같은 쿼리
- **A7** `GET /api/ext/agency/staff` → `{items[{staffId, name, roleTags(DOCTOR|COUNSELOR)}]}`
- **E1 ~ E8** = SPEC-008 §3 표 그대로(본문에 `funnelId` · `customerId` 없이 · E4 → 바뀐 것만 E5)
- 오류 모양 = `ExtErrorResponse {error{code, message}}` · 화면 글자 = SPEC-008 §2 「에이전시 임시 글자 목록」만(새 오류 글 = 비움)

## 승인 receipt 적용 명령 (코디 / 사용자 몫 — 적용하지 않음)

담당자가 Issue #304 의 결과 계약(Target Delta · Acceptance · Non-Goals · Review Surface)을 확인한 뒤:

```bash
D=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery
cat > $D/approval-v1.json <<'EOF'
{"decision":"approved","reviewer_type":"human","reviewer":"<사람 이름>","plan_digest":"sha256:5de8794fd9cb119ae5e5a306cd5c2e115058ac0260512d6b4a1fcc8ce4a31888"}
EOF
cd /Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec
uv run --project tools/harness mediness start-delivery \
  --request $D/request-v1-agency-request.json \
  --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec \
  --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request \
  --github-repo MediSolveAIDev/CENTURION_DAY \
  --plan-approval-receipt $D/approval-v1.json --apply --json
```

- 기존 Issue 재실행은 request 의 baseline(`dd7a2331`)을 그대로 쓴다(`workflow.py:929`) — 그 사이 main 이 나아가도 문제없음.
- #973 머지 뒤: 같은 key · `contract_version: 2` · 새 origin/main SHA 로 `--apply`(결과 계약이 같으면 재승인 없음).

## 막힌 것 · 주의점

- 막힌 것 없음. **baseline 표시가 ready 지만 정본은 #973**(위 · 코디 확인 (a)).
- 코드 수정 없음 · SPEC 본문 변경 없음 · 승인 receipt 적용 없음 · PR 머지 없음.
- 1 Code PR 이 크다(BE 셋 + FE) — Review Surface 에 「WP 별 커밋」 적음. 엑셀 = 새 의존성(xlsx 부품 — DAY 에 없음 · 조사 Q10).
