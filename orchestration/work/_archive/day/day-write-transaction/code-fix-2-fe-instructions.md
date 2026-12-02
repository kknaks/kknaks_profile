# [frontend] code 고침 2 — qa 로컬 웹 실물(O2 · 409 뒤 예약 상세 바닥 · B1 화면)

같은 워크트리 · 네 브리프 §5 · §8 · §9 그대로(웹 라우터 · 템플릿 · day.js · 화면 테스트만). 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/qa-1-report.md` 「사용자가 실물에서 만날 자리」 1 ~ 3 · O2(스크린샷 47 · 48 · 50 · 54 · 17 · 20).
- **409 `conflict` 뒤 예약 상세**: 토스트 요소가 없고(본문 0바이트) 바닥 버튼이 회색 · [귀가 처리] 사라짐 · 관리실이 옛 값으로 남음 → 409 면 **상세를 다시 읽어 그린다**(버튼 살림 · 지금 값) · 토스트 글자는 OQ 미정이라 짓지 말 것(빈 토스트를 띄우지 말고 다시 읽기만).
- **6초 넘김(`pending`/`unknown`)** 동안 바닥 버튼 잠금 + 진행 막대는 그대로 두되, 6초 뒤 응답 200 `pending` 이면 「반영 중」 상태로 버튼 잠금 유지 → `write_settled` 오면 다시 읽기(지금은 200 뒤 아무 표시 없음 · 카드 글자 10초 뒤 바뀜).
- **500 응답**(B1 은 backend 가 고침) 일 때도 상세가 「누르기 전」 그대로 멈추지 않게 — 기존 공용 오류 토스트가 뜨는지 확인 · 안 뜨면 공용 처리에 맞춤.
검증: 바꾼 화면 테스트 · node 테스트만. backend 가 같은 워크트리에서 고침 6 · 7 중 — 서버 파일 건드리지 마라. 보고 `work/day-write-transaction/code-fix-2-fe-report.md` · 완료 보고 두 채널(subject 「frontend 완료: code 고침 2」).
