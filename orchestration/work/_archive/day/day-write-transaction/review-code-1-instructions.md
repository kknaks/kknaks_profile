# [reviewer] 코드 검수 1 — Delivery #315 A · #316 B · #317 C (code 1 · backend · frontend · mobile)

너는 **day `reviewer` 워커**다(read-only). 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더). **앞 맥락이 없다.**

검수 대상: 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(branch `kknaksss/day-write-transaction` · base `origin/dev` `dbd930fb` · 미커밋 변경 = `git status` · `git diff` + 새 파일). **backend 가 같은 워크트리에서 「code 고침 1」을 진행 중이다** — 아무것도 고치지 마라. 아래 「검수에서 뺄 것」은 backend 가 지금 닫고 있다.

## 1. 기준
- Delivery Issue 3개 본문: `gh issue view 315|316|317 --repo MediSolveAIDev/CENTURION_DAY`(acceptance · non_goals · review_surface)
- SPEC(계약 원천 PR #977): `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/` — 정본 spec-000 §2.2(원칙 · 상태 · 409 · 검사 순서 · 2xx 뒤 다시 읽기 표 · 케이스 매트릭스 · 2.2.9) · 001 ⑱ · 002 ㉟ · 003 ㉕ · 006 ⑱ · 007 고침 11 · 008 개정 ② · 009
- 계약 표: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/` — `delivery-1-report.md` 「계약」 · `code-1-contract-web.md` · `code-1-instructions.md` · 층별 보고 `code-1-be-report.md` · `code-1-fe-report.md` · `code-1-app-report.md`
- KOS 실물(HAR · 경로 · 칸만): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-01-pen-chart/`

## 2. 볼 것
1. **원칙 ① ~ ⑤ 가 코드에서 지켜지나** — DAY → KOS 쓰기 전부가 `external_outbox` 하나로 가나(직접 호출 · `partner_outbox` 잔존 grep) · 계정(읽기 = 시스템 · 쓰기 = 그 직원 · ext = `X-Ext-Staff-Id` 검사) · 2xx 판정 · 다시 읽기 · 4xx = 실패 · 5xx · 시간 초과만 `unknown` · 재전송 없음 · DAY 값 반영 = `confirmed` 때 · DB transaction 을 KOS 호출 동안 열지 않음 · 반영 대기 409 · 공개(open) KOS 경로 = 문진 3개뿐.
2. **계약** — 웹 · 앱 · ext 이름(`writeStatus` 네 값 · 오류 코드 · `write_settled` · 202 `{writeId, status}` · `signedAgreementIds` · `GET /writes/{writeId}`)이 BE · FE · 앱에서 같은가 · **ext OpenAPI(Swagger)** 가 SPEC 008 · 009 의 OpenAPI 글 표 · 검사 순서와 맞나(생성된 openapi 를 직접 확인).
3. **동시성 · 데이터** — 잠금 순서 · savepoint · `order_key` 순번 · `unknown` 마무리 · 같은 대상 409 · 여러 장 = 한 건 · 실패 시 저장소 파일 · migration 0037 ~ 0039 upgrade/downgrade · 소프트 딜리트 · 업체 칸 금지(KOS id 는 `external_ref` 만) · 펜차트 표 셋.
4. **조용히 통과하는 자리** — 테스트가 약화됐거나(기대 바꿔 통과) · 예외를 삼켜 성공으로 보이는 곳 · 로그에 토큰 · 비밀 · 고객 이름.
5. **사용자가 실물에서 만날 자리**(화면 · 앱 · ext 연동처) 목록.

## 3. 검수에서 뺄 것(backend 가 고침 1 로 닫는 중)
방 배정 연쇄 테스트 12건 · 시스템 자동 조작의 원칙 ④ 미적용 · 연결 없는 병원 예약 상세(A6) · 6초 뒤 실패 파일 삭제 · 「방 배정 이름 없음」 토스트 · 데모 e2e — **이것들은 지적하지 말고**, 다만 그 고침이 건드릴 자리에 다른 결함이 보이면 적어라.

## 4. 리포트
`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-code-1-report.md` — 판정 FAIL/WARN/PASS · 지적 표(심각도 · 층(be/fe/app) · 파일:줄 · 근거(SPEC 절) · 고칠 방향) · 사용자 실물 자리. 테스트는 돌려도 되나(읽기 전용 · 격리 DB) 사용자 포트 · 프로세스 · KOS 금지.
