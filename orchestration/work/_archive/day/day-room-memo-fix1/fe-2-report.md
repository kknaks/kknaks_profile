# day-room-memo-fix1 B frontend 2차 결과 보고 — OQ-D104 메모 쓰는 중 다시 그리기 미룸

## 상태: done (커밋 없음)

## 수행
- `backend/day/static/day.js` `resDetailRun` — 다시 받기(`refresh`) 요청이고 예약 상세 안에 `[data-cc-memo-detail][open]`(메모 추가 · 수정 · 삭제 확인 칸)이 있으면 요청을 그대로 남겨 두고 돌아간다. 모달 안 팝오버(D45)와 같은 「미루고 닫히면 한 번」 길이다. 다른 방문 열기(`refresh:false` · 동행 이름 · 카드)는 막지 않는다.
- 닫힘 감지 — 예약 상세 안 메모 칸 `toggle`(닫힘 = 취소 · Esc · 저장 뒤 닫기) · 저장 응답 OOB 로 메모 칸이 갈아 끼워질 때(`htmx:oobAfterSwap` · `[data-cc-memos]` · 열린 칸이 toggle 없이 사라짐) → `resDetailRun` 한 번(합쳐서 1회).
- 고객 차트는 그대로다. 조건이 `dialog[data-day-res-detail]` 안 메모 칸만 보고, 고객 차트 코드는 손대지 않았다.
- 새 jsdom 시험 `scripts/frontend/tests/res-detail-memo.test.mjs` 3건: ① 칸 열림 + SSE `display` 2번 → 다시 받기 0 · 쓴 글 그대로 → 닫힘 → 1번만 ② 칸 닫힘 → 바로 받음(지금 그대로) ③ 칸 열림 + `write_settled`(기다리던 쓰기) → 0 → 닫힘 → 1.

## 검증
- 새 시험: 가드를 빼면 ①③ 실패(2 fail), 넣으면 3 pass.
- `npm run test` **234 passed**(1차 231 + 3) · ESLint · Stylelint · Prettier 통과 · CSS check 통과(CSS 바뀐 것 없음)

## 이슈
- 1차 이슈 1(겹쳐 연 차트에서 쓴 메모 → 예약 모달 칸은 다음 다시 그리기까지 옛 목록)은 지시대로 그대로 뒀다.
- 미루는 동안 [고객 정보 수정] 잠금 풀기 등 다른 다시 받기도 같이 미뤄진다. 칸이 닫히면 한 번에 따라온다(팝오버 규칙과 같음).
