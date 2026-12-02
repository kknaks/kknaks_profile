# [mobile] code 고침 2 — 반영 대기 화면 1초 조회로 마무리

같은 워크트리 · 네 브리프 §5 · §8 · §9 그대로(`app/` 만). 계약 = backend 고침 4: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/code-fix-4-be-report.md` 「앱 쓰기 상태 조회」 절(22 ~ 38 줄 근처) — `GET /api/writes/{writeId}`(직원 세션) → `{writeId, status: pending|unknown|confirmed|failed, error?}` · 앱 쓰기 응답 `writeId`(여권 스캔 늘 · 그 밖은 report 목록대로 · 반영 중이면 여권 `identity` · `photo` = null).

- 응답이 `pending` · `unknown` 이고 `writeId` 가 있으면 **1초 간격으로 조회** → `confirmed` = 그 화면을 확정(여권: 「저장됨」 · 원본 버림 / 사진 · 차트 · 판 조작: 다시 읽기) · `failed` = 기존 실패 토스트 글자(새 글자 짓지 말 것) · 화면 값은 확정하지 않음.
- 상한: 서버 `unknown` 마무리 상한(180초)을 넘기면 멈추고 반영 대기 표시 유지(다시 들어오면 그때 조회). 화면을 떠나면 조회 멈춤 · 404 `write_not_found` = 멈춤.
- 테스트: 가짜 클라이언트로 pending → confirmed · failed · 404 · 화면 떠남.

검증: flutter analyze · 바꾼 테스트 · build ios --no-codesign. 보고 `work/day-write-transaction/code-fix-2-app-report.md`. 완료 보고 두 채널(subject 「mobile 완료: code 고침 2」).
