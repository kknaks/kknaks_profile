# [qa] 로컬 실물 검수 3 — #357 D 문진 /q v2 (약관 1개 · 2개)

너는 **day `qa` 워커**다. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/qa/role.md`(+ 같은 폴더). 앞 맥락 없음. ⏱ 오늘 저녁 배포 — 핵심 먼저.

대상: 로컬 스택 `http://127.0.0.1:11440`(코디가 띄움 · 미커밋 D 코드 · KOS DEMO · worker 켜짐). 스택 · 코드 · 문서 수정 금지. 로그인 `/Users/kknaks/.config/day/dev-login.local.json`(값 출력 금지). 로컬 DB `deploy/local.env` `DATABASE_URL`(출력 금지 · SELECT 만).

## 기준
Issue #357(`gh issue view 357 -R MediSolveAIDev/CENTURION_DAY` · 완료 조건 A2 · A2b) · SPEC-007 고침 22(`/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-007-reservation-detail.md`) · **시안 정본** `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/index.html?s=<장면>`(같은 장면 나란히 캡처 대조) · `…/day-status-fix1/prod-agreements-check.md`.

## 시나리오 (PASS / FAIL · 시안 대조 스크린샷 · 휴대폰 390 + 태블릿 820)
1. 예약 상세 [문진 QR] → 링크 복사(또는 링크 열기)로 /q 토큰 링크 얻기(DAY 안 동작 · KOS 쓰기 없음) — 데모 시험 고객 하나(한국인 · 외국인 둘이면 좋음).
2. 시작: 언어 자동 · 머리 언어 고르기 · 약관(DEMO 1개) · 필수 안 켜면 [시작] 꺼짐.
3. 1 기본 · 2 시술 · 3 건강 · 4 끝 — 시안과 장면별 대조 · 빈 칸 [다음] 누르면 빨강 · 메신저 줄 추가/삭제 · 국가번호 1:2 · `-` 자동 · 생년월일 달력 · 외국어 화면 나라 이름(region) · 여권 안내.
4. **제출 1회**(시험 고객 하나만): [제출] → 끝 화면 → DAY DB `questionnaire_history` 행 · answers = 질문 id · 이메일 답 · 약관 agreed · KOS 제출 상태(성공/재시도) — 예약 상세 「초진 문진」 줄 제출됨 시각.
5. **A2b 약관 2개**: 불러오기 응답 `agreements` 를 prod 꼴 2개로 바꾼 화면(Playwright route 로 응답만 바꿈 · KOS 쓰기 0 · **제출하지 마라**): 「필수」 배지 1 · 개인정보만 켜면 [시작] 켜짐 · (제출 직전 요청 본문 가로채 보기만) agreements[1].agreed=false.
6. 언어 2개 이상(영어 · 중국어) 화면 글자 · 줄바꿈.
7. 콘솔 · 4xx/5xx 0.

## 하지 말 것
레포 수정 · 커밋 · 4번 밖 제출 · 예약 만들기 · KOS 쓰기(4번 문진 제출 1회 빼고) · 실명 출력 · 스택 조작.

## 산출물
스크린샷 `…/day-status-fix1/qa-3/` · 리포트 `…/day-status-fix1/qa-3/qa-3-report.md`(맨 위 표). 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "qa 완료: QA 3 문진" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] qa 3 문진 완료 — <한 줄>" --enter`
