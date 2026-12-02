# [frontend] code 고침 1 — 레드팀 1 웹 몫(H4 · M6)

같은 워크트리 · 네 브리프 §5 · §8 · §9 그대로(웹 라우터 · 템플릿 · day.js · 화면 테스트만). 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-1-report.md` H4 · M6. **backend 가 같은 워크트리에서 고침 3 · 4 를 하고 있다** — 서비스 결과 이름이 바뀌면 `[질문]`.

- **H4** 웹 차트 저장: `write_status` 가 `pending` · `unknown` 이면 보낸 글을 저장된 것처럼 그리지 않는다 — 앱처럼 「쓴 글은 그대로 두고 최근 저장 시각 · 저장 완료 표시는 바꾸지 않음」 · `write_settled` 오면 다시 읽기.
- **M6** 현황판 `_after` 가 `write_status` 를 쓴다(6초 넘김 = 「무반응」 대신 반영 대기 표시 — 글자는 OQ-W-5 미정이라 새 글자 짓지 말고 기존 「보내는 중…」 같은 기존 글자가 있으면 재사용 · 없으면 버튼 잠금만) · 409 `conflict` · `staff_login_required` · `blocked` 의 빈 토스트 = 지금처럼 빈 값 유지(글자 OQ) 하되 **빈 토스트를 띄우지 말고 화면을 다시 읽기** · 사진: 반영 대기 중 같은 업로드 다시 막기 · 공지: 200 + 옛 글로 다시 그려 쓴 글이 사라지는 것 막기(`writeStatus` 보고 confirmed 때만 다시 그림).
- 503 `kos_unavailable` 토스트 조각(backend 가 `web_errors` 에 등록) 을 화면이 받게.

검증: 바꾼 화면 테스트 · node 테스트만. 보고 `work/day-write-transaction/code-fix-1-fe-report.md`. 완료 보고 두 채널(subject 「frontend 완료: code 고침 1」).
