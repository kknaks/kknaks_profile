# day-room-board frontend fix-4 결과 보고 — 사용자 E2E U1 · U2

## 상태: done (U2 = 원인 확정 못 함 · 후보 좁혀 막음 — 아래)

`.py` 앱 코드 · 스택(11240) 손대지 않음 · 재시작 없음. 바꾼 것 = CSS · JS · 화면 시험(pytest 시험 파일 · node 시험)뿐. CSS 빌드 1회(+ 규칙 자리 옮긴 뒤 1회 · 재현 검사 통과).

## U1 — 방별 순 칸 높이 통일

| 바꾼 것 | 자리 |
|---|---|
| 토큰 `--day-room-h` = 판 카드 고정 높이(`max(--day-room-min-h, (100dvh − chrome)/2)`) — `.day-card--room { height: var(--day-room-h) }`(시술대기 순 값 그대로) | `backend/day/styles/app.css` `:root` · `.day-card--room` |
| fix-1 L13 `.day-room-col .day-card--room { height: auto }` 되돌림 → 방 칸 안 카드(①②③④) = `flex: 1 0 auto; height: auto; min-height: var(--day-room-h)` | 같은 파일 |
| 격자 `align-items: start` 뺌(행 stretch) · `.day-room-col > * { display:flex; flex: 1 0 auto; flex-direction: column }` — 칸 · 칸 안 여러 장이 행 높이를 나눠 채움 | 같은 파일 |
| ③ 안쪽 스크롤: `.day-room-col .day-card--room .day-card__scroll { contain: size }` — 시술 줄 내용이 칸 높이를 밀지 않음(시술대기 순처럼 고정 + 스크롤) · `:has(.day-memo.is-open)` 이면 `contain: none` → 메모 펼치면 그 카드가 내용만큼 늘고 행 전체가 같이 · 접으면 돌아옴 | 같은 파일(`.day-card__scroll` 기본 규칙 바로 뒤) |
| ① · ④ 빈 상태 글자는 남는 높이 가운데(`.day-card--slot > .day-empty { flex: 1 0 auto }`) | 같은 파일 |
| 머리 띠 높이 — 별도 변경 없이 ①~④ 모두 31px(측정) | — |

**헤드리스 Chrome 측정**(실DB 읽기 전용 스냅샷 렌더 · 1600×1000 · 판 카드 높이 398):
- 닫힘: 모든 칸 398 · 머리 31 · 한 행 4칸 같은 높이 · A-룸8(시술 7줄 · 메모)도 398(안쪽 스크롤).
- A-룸8 메모 펼침 → 그 행 4칸(A-룸8 · A-룸9 · A-시술실1 · A-시술실2) 모두 709 · 다른 행 398 그대로 → 접으면 398.
- 견본(한 칸에 ③+②+②+④ 쌓임): 그 칸 398×4+8×3 = 1616 · 같은 행 다른 칸도 1616(늘어남) · 칸 안 상자 각 398 · 깨짐 없음.
- 시술대기 순: `.day-card--room` 높이 같은 값 · 방 칸 규칙은 `.day-room-col` 안에서만.

## U2 — ② 칸 머리 아래 혼자 뜬 「1」

**재현 안 됨**: 사용자 스크린샷(A-룸1 · 이건학 상담 대기 56분)과 같은 데이터(실DB 읽기 전용 · 이건학 ② 로 되돌린 스냅샷)로 서버 렌더 · 헤드리스 Chrome 스크린샷 · jsdom(진짜 htmx · day.js · SSE 다시 받기 3회 · 65초)에서 「1」 없음. 서버 HTML 에 방 칸 안 숫자만 있는 글자 조각 0.

**후보 좁히기**(그 자리에 숫자가 나올 수 있는 것):
1. 서버 템플릿 ② 상자 — 머리 ↔ 고객 줄 사이 공백뿐(`board_parts.html` `pre_card` · `customer`) · 데이터(이름 · 발음 「ᄂᄂᄂᄂ」 · 성별 · 생일 · 국적 KR)에 숫자 단독 없음 → 아님.
2. 툴팁 `#day-tip`(G3) — 어두운 바탕 흰 글자 · 스크린샷은 검정 맨 글자 → 아님.
3. 팝오버(`.day-pop` · 원장 고른 수 `data-day-pick-count`) — 흰 상자 · 트리거 아래 → 아님. 액션바 `data-day-count` — ② 에 없음.
4. **토스트 자리 `#day-toasts`**(`base.html:79` · popover · `position: fixed` · `left: 50%` + `translateX(-50%)` · `color: inherit`) — **스크린샷 위치와 맞음**: 「1」 은 칸이 아니라 화면 가로 가운데(4칸 격자 넓은 화면 ≈ 1508 css px 의 가운데 = A-룸1 칸 가운데쯤)에 있고, 검정 맨 글자. 그때 backend 의 KOS 실물 시험으로 실패 토스트가 여러 번 떴다(B1). `day.js` 는 `[data-day-toast]` 요소만 2초 뒤 지우고(`day.js` `showToasts` · 1793~), 그 밖에 이 자리에 들어온 글자 · 요소는 **지울 주인이 없어 영원히 남는다**(popover 는 열린 채) → 판 위에 떠 보인다. 무엇이 「1」 을 넣었는지는 확정 못 함(웹 `kos_failed` = 토스트 HTML `routers/board_streams.py:41-55` · 조작 오류 = `ui.toast_oob` · 403/413 = `<template>` 복제 — 셋 다 토스트 요소). 
5. CSS 생성 글자(`content: attr()/counter()`) — medikit.css · day.css 에 없음 → 아님.

**막은 것**: `#day-toasts` 관찰자(`backend/day/static/day.js` `boot` 의 toast-observer)가 토스트(`.day-toast` 요소)와 공백 글자 말고 들어온 노드는 즉시 지운다 — 순수 함수 `isToastNode`(`day.js` `day-toast-node:start` 블록). 진짜 토스트 · 예약 현황 실패 토스트(`day-toast day-res-fail`)는 그대로.

## 검증

- `node --test tests/board-room-view.test.mjs` → 6 pass(새 U2 1건: 바로 넣은 「1」 · 빈 요소 지움 + 조작 응답 OOB `beforeend:#day-toasts` 로 온 「1」 지움 · 같이 온 진짜 토스트는 남음). 변이: 지우기를 끄면 U2 시험 실패 확인.
- `npm --prefix scripts/frontend run check` → CSS 재현 · ESLint · Stylelint · Prettier · node 128 pass / 0 fail.
- `uv run pytest -q backend/tests/day/web/test_board_room_view_page.py` → 15 passed(U1 규칙 시험으로 L13 시험 바꿈 · U2 서버 렌더 숫자 조각 0 시험 1건 더함).
- `./scripts/test.sh --pure -q backend/tests/day/web backend/tests/architecture` → 593 passed(첫 회 1 실패 = `test_board_page_rendering` 이 첫 `.day-card__scroll {` 블록을 읽는데 내 규칙이 앞에 있었음 → 규칙을 기본 블록 뒤로 옮겨 해결).
- 템플릿 `<script` · `style=` 0. 템플릿은 이번에 안 바꿈.

## 이슈 · 코디가 확인할 것

1. U2 원인 미확정 — 다시 보이면 브라우저 개발자 도구로 「1」 의 부모가 `#day-toasts` 인지 확인 부탁(맞으면 이번 수정으로 사라짐 · 넣은 쪽은 그때 찾음). 부모가 다른 곳이면 알려 달라.
2. U1 — 한 칸에 여러 장이 쌓이면(③+②…) 그 행의 다른 칸도 그 높이까지 늘어난다(사용자 규칙 「한 줄은 가장 긴 칸에 맞춰」 그대로). 늘어난 ③ 판 카드는 늘어난 만큼 안을 더 보여 준다.
3. 측정용으로 실DB 를 읽기 전용(`SET TRANSACTION READ ONLY` · rollback)으로 한 번 읽음 — 쓰기 0 · 스택 · 프로세스 무관.

## U2 되돌림 (fix-4b · 2026-11-26)

사용자: 「1」 은 버그가 아니라 Orca 에서 댓글을 남길 때 찍힌 표시 — U2 변경을 전부 되돌림. U1 은 그대로.

- `backend/day/static/day.js` — `isToastNode`(`day-toast-node` 블록) · toast-observer 의 「토스트 아닌 노드 지움」 분기 · 머리 주석 한 구절 삭제. 토스트 관련 줄은 HEAD 와 같음(남은 diff = fix-1 W3 방 칸 다시 받기뿐).
- `scripts/frontend/tests/board-room-view.test.mjs` — U2 시험(토스트 자리) 삭제 → 5건.
- `backend/tests/day/web/test_board_room_view_page.py` — `test_칸_안에_혼자_뜬_숫자_글자가_없다` 삭제 → 14건.
- 검증: CSS 빌드(138.0KB · 바뀜 없음) · `npm run check`(재현 · lint · Prettier · node 127 pass / 0 fail) · `pytest test_board_room_view_page.py + test_board_page_rendering.py` 54 passed · ruff 통과.
- 위 「U2」 절의 후보 분석은 기록으로만 남김(코드 변경 없음).
