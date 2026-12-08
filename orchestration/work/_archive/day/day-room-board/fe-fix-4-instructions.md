# frontend fix-4 — 사용자 E2E 피드백 U1 · U2

`/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/e2e-feedback.md` U1 · U2 를 읽어라. 원 브리프 제약 · 검증 그대로.
- **U1**: 방별 순 — ③ 카드 = 시술대기 순과 같은 고정 높이 + 안쪽 스크롤(fix-1 의 L13 `height: auto` 되돌림) · ①②④ 칸 최소 높이 = 판 카드 고정 높이 · 한 줄(격자 행)은 가장 긴 칸에 맞춰 같이 늘어남(오더 메모 펼치기로 길어지면 그 줄 전체가 같이 · 접으면 돌아옴 · 다른 줄 영향 없음) · 머리 띠 높이 ①~④ 같음. 칸 안에 여러 장 쌓인 경우도 깨지지 않게. 시술대기 순은 그대로.
- **U2**: ② 칸 머리 아래 혼자 보이는 「1」 — 원인(템플릿 · 매크로 인자 · 숫자 새어 나옴) 찾아 제거 · 화면 시험 1건.
**주의**: backend 가 같은 스택(11240)에서 KOS 실물 시험 중 — **.py 파일은 만지지 마라**(API 리로드). 템플릿 · CSS · JS · 화면 시험만. CSS 빌드 1회. 스택 재시작 금지.
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/fe-fix-4-report.md`(원인 file:line 포함). 완료 보고 원 브리프 §9 두 채널(코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
