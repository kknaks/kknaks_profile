# [frontend] code 3 — D 문진 /q v2 (같은 브랜치 · 오늘 저녁 배포)

같은 터미널이면 앞 맥락 그대로. 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` — branch **rebase 됨**: HEAD `9e510895`(dev `f27c7fe0` 위 A·B `803b323f` · C). 그 위에 이어 쌓는다. 커밋 · push 금지.

## SoT (planner 가 같은 시각에 SPEC-007 고침 22 를 쓴다 — 이 기준과 같게 적는다)
- **시안 정본(동작 · 모양 원본 · 읽기만)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/`(`qv2.js` · `qv2.css` · `qv2-form.js` · `qv2-sns.js` · `qv2-text.js` · `form.json` · `index.html?s=장면`) — 화면은 **이것과 같아야 한다**(장면별 headless 캡처로 대조).
- 결정 기록 `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-feedback.md` F1 ~ F47(F44 · F45 · F47 최종 · `design-1~4-report` · `design/` 보지 마라)
- 조사 `…/day-status-fix1/questionnaire-research.md`(코드 지도 · 장면별 바꿀 자리 표 · 서버 계약)
- 결정 `…/day-status-fix1/_RESUME.md` §2 **D 결정 ① ~ ⑦**

## 할 것
1. `static/day.js` 문진 블록(`startQuestionnaire` · :7637-8307 부근) 을 시안 꼴로 다시 그림 — 시작(머리 언어 day-combo · 약관 = KOS 대로 · 필수 약관 전 [시작] 꺼짐) → 1 기본(이름 + 여권 안내 ko 외 · 생년월일 달력 · 성별 · 이메일 필수 · 국가번호 day-combo 1:2 + `data-day-phone` · 메신저 고르기 + 줄 · 주소 · 방문 유형) → 2 시술(시술 · 예산 1열 · 보충 글 같은 줄 · 언어 3열 · 통역 2열) → 3 건강(복수 1열 먼저 · 이지선다 2열 아래 · [제출]) → 4 끝 · n/4 · [다음] 늘 켜고 빠진 칸 빨강.
2. 쪽 묶음 = 한국어 질문 제목 · 못 묶은 질문은 시술 쪽 끝 · 제출 answers 는 질문 id 그대로 · 이메일 → 양식 「이메일」 질문 답으로.
3. `styles/app.css` `.day-q*` 시안 qv2.css 꼴로 · CSS 빌드 · 인라인 0 · DS 토큰(SNS 브랜드색만 예외 · F38).
4. SNS 아이콘 에셋(Simple Icons CC0 — 시안 `qv2-sns.js`) 레포 자리 · CSP 확인.
5. 새 글자 = `presentation/questionnaire_text.py` 6개 언어(시안 `qv2-text.js` 값) · `test_screen_copy` 근거 표 필요하면 한 줄씩(근거 = SPEC-007 고침 22).
6. 서버는 바꾸지 않는 게 기본(필요하면 멈추고 `[질문]`).
7. 시험: node 행동 시험(쪽 묶음 · 필수 빨강 · 약관 [시작] · 메신저 줄 · 제출 본문 = 질문 id · 이메일 답) · 화면 pytest 렌더.

## 검증
바꾼 · 새 시험 1회 · npm check · ruff. 시안 장면별 headless 캡처(scratchpad) 와 새 화면 대조는 **로컬 스택 없이** 할 수 있는 만큼(정적 fixture) — 실물은 QA.

보고 `code-3-fe-report.md`. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "frontend 완료: code 3 문진" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] frontend code 3 문진 완료 — <한 줄>" --enter`
