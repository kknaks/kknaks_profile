# [backend] 문진 dialOptions 에 region 칸 — 짧은 일

같은 터미널 · 같은 워크트리(HEAD `9e510895` 위 · frontend 가 day.js 문진을 동시에 고치는 중 — 그 파일 건드리지 마라). 커밋 금지.
- 공개 문진 응답 `dialOptions` 항목에 `region`(ISO 지역 코드 KR · TW · JP · CN · HK · US …) 추가 — `policies/questionnaire.dial_options` + `schemas/public_questionnaire.py` DialOption. 원천 = 이미 있는 `policies` NATIONS(국적 코드). 국가번호 하나에 나라 여럿(+1)이면 그 목록이 정한 대표 그대로 · 없으면 null.
- 계약 이름 `region`(frontend 가 이 이름으로 Intl 나라 이름을 짓는다). 근거 = SPEC-007 고침 22(planner 작성 중) · 문진 시안 F3 · v2-3.
- 시험: 해당 정책 · 스키마 시험 1회 · ruff · mypy.
보고 `be-dial-region-report.md` 한 단락. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: dial region" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend dial region 완료 — <한 줄>" --enter`
