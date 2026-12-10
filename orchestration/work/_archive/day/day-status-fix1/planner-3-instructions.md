# [planner] SPEC 개정 3 — D 문진 /q v2 + Delivery D(같은 PR #987)

같은 터미널 · 같은 워크트리(PR #987). ⏱ 오늘 저녁 배포 — 짧게. frontend 가 같은 시각에 코드를 짓는다(조사 + 결정 기준) — 너는 SPEC 을 그 기준대로 적고 다르면 즉시 `[질문]`.

## SoT
- `_RESUME.md` §2 **「D. 문진 /q v2」 + D 결정 ① ~ ⑦**(다시 열지 마라)
- 시안 정본(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` · 결정 기록 `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-feedback.md` F1 ~ F47(F44 · F45 · F47 최종 · 중간본 보지 마라)
- 조사 `…/day-status-fix1/questionnaire-research.md`

## 할 것
1. SPEC-007 문진 /q 절(고침 10 등) 개정 = 고침 22: 쪽 구성(시작 · 언어 · 약관 → 1 기본 → 2 시술 · 언어 · 통역 → 3 건강 [제출] → 4 끝 · n/4) · 질문 쪽 묶음(한국어 제목 · 못 묶은 질문 자리) · 부품(메신저 줄 · 보충 글 같은 줄 · 1열/2열/3열 · 생년월일 달력 · 국가번호 1:2 · 머리 언어 고르기 · SNS 아이콘 에셋) · 필수(화면만) · 이메일 → 양식 답 · 약관 = KOS 대로 · 글자 키 · 케이스. 옛 문장 취소선.
2. 20-spec · log → lint 0 → 커밋 push(#987 · 머지 금지).
3. Delivery D Issue 하나 · 승인 receipt(위임) · 30-work · log push.

보고 `planner-3-report.md`. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner 완료: 개정 3 문진 + Delivery D" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner 개정 3 문진 완료 — <한 줄>" --enter`
