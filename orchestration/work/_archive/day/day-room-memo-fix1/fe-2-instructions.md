# [frontend] 2차 — OQ-D104: 메모 쓰는 중 모달 다시 그리기로 글이 사라짐 막기

코디 결정(12-10): **[고객 정보 수정] 칸과 같은 규칙** — 예약 모달에서 직원 메모 추가 · 수정 칸(`[data-cc-memo-detail][open]` 또는 쓰는 중인 편집 칸)이 열려 있으면 `resRefreshDetail` 이 다시 받지 않고 미뤄 둔다. 칸이 닫히면(저장 · 취소 · Esc) 미뤄 둔 다시 받기를 한 번 한다. 새 규칙 · 문구 없음.

- 고객 차트 쪽 동작은 그대로(회귀 0).
- jsdom 시험: 칸 열림 + SSE `write_settled` → 다시 받기 안 함 · 닫힘 → 한 번 다시 받음 · 칸 닫힌 상태 → 지금처럼 바로.
- 바꾼 시험만 + `npm run test` 1회 · ESLint/Prettier.
- 이슈 1(겹쳐 연 차트에서 쓴 메모가 예약 모달에 다음 다시 그리기 전까지 옛 목록)은 그대로 둔다.

보고 `fe-2-report.md` 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] frontend 2차 완료" --enter`
