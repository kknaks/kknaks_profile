# [mobile] code 고침 1 — 레드팀 1 앱 몫(H3 · L10)

같은 워크트리 · 네 브리프 §5 · §8 · §9 그대로(`app/` 만). 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-1-report.md` H3 · L10.

- **H3** 여권 스캔: 응답 `writeStatus` 가 `pending` · `unknown` 이면 「저장됨 ✓」으로 넘어가지 말고 원본 사진을 버리지 마라 — 반영 대기 표시(새 글자 짓지 말 것 · 기존 글자 재사용 · 없으면 버튼 잠금 + 상태만) · `confirmed` 때만 저장됨.
- **L10** 판 조작 응답이 `pending` 인데 본문이 새 값(차트 `tasks` · `acceptedTaskIds` · `callId`) — 앱은 pending 이면 그 새 값으로 화면을 확정하지 말고 다음 판 스냅샷(또는 `kos_failed`)을 기다린다.

검증: flutter analyze · 바꾼 테스트 · build ios --no-codesign. 보고 `work/day-write-transaction/code-fix-1-app-report.md`. 완료 보고 두 채널(subject 「mobile 완료: code 고침 1」).
