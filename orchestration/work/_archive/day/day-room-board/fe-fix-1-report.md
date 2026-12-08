# day-room-board frontend fix-1 결과 보고 — 코드 검수 r1 반영

## 상태: done

## 수행 — 항목별

| ID | 고친 것 | 파일 |
|---|---|---|
| W3 | 방 칸에서도 `rememberOwnVersion(own)` 을 늘 하고(자기 신호 건너뜀), 2xx 면 `flushRefresh()` 로 판 전체를 **한 번** 다시 받음. 신호가 조작 응답보다 먼저 와서 이미 그 판(이상)을 받고 있거나 받았으면(`max(haveVersion, fetchingVersion) >= own`) 또 받지 않음. `fetchingVersion` = 실제로 보낸 판 다시 받기 중 가장 큰 신호 version(`htmx:beforeRequest` 에서 skip · 미룸이 아닐 때만 올림). 창 · 메뉴가 열려 있으면 기존 미루기 그대로 | `backend/day/static/day.js` |
| W2 | 소스 글자 단언을 지우고 node 동작 시험 `scripts/frontend/tests/board-room-view.test.mjs`(진짜 htmx.min.js · day.js · jsdom · 가짜 시계 · XHR — `res-dom.mjs` 모양) 5건: ① 2xx → 다시 받기 1번(`/board?sort=room`) · 뒤에 온 자기 신호 건너뜀 · 판 version 8 ② **신호가 응답보다 먼저 → 1번**(W3) ③ 409(`X-Day-Error`) → 0번 ④ `dialog[open]` 이면 0번 → 닫히면 1번 ⑤ 시술대기 순은 조작 뒤 0번(회귀). pytest 에서는 이 시험이 올리는 줄인 DOM(`BOARD_MAIN` · `ROOM_FORM` · `HOME_BUTTON` 쓰기 속성)이 실제 렌더와 같은지만 지킴 | `scripts/frontend/tests/board-room-view.test.mjs`(새) · `backend/tests/day/web/test_board_room_view_page.py` |
| L9 | `kit_board.py` 의 복제 판단을 `policies.board_rule_values.board_sort()` 로. 같은 복제인 `routers/board.py` `_sort()` 도 지우고 `board_sort()` 사용(다른 호출 없음 확인) | `backend/day/routers/kit_board.py` · `backend/day/routers/board.py` |
| L10(웹) | 칸 머리 `col.room.title or ""`(「None」 금지) · `toRoom.title` 이 없는 ④ 줄은 그리지 않음 · 그 칸에 그릴 게 없으면 방 이름 머리만 | `backend/day/templates/partials/board_parts.html` |
| L11 | 옛 「방별 순 = 카드 줄」 분기 제거 — `sort == room` 이면 늘 방 칸(`roomView` 없거나 [] 면 판 비움) · 아니면 시술대기 순 카드 줄(끌기 · 순서 저장) | `backend/day/templates/partials/board_main.html` |
| L13 | `.day-room-col .day-card--room { height: auto }` — 방 칸 안 ③ 판 카드도 내용 높이(①②④ 와 같게). 시술대기 순 `.day-card--room` 고정 높이 그대로. `.day-card--slot` 은 hover 들뜸 막기에만 남김 | `backend/day/styles/app.css` · `static/day.css`(빌드) |
| L14 | `--day-empty-line-gap: 4px` 토큰 + `.day-empty--compact > .day-empty__title + .day-empty__title { margin-top: var(--day-empty-line-gap) }` — ④ 여러 줄 사이 4(앱과 같음) | `backend/day/styles/app.css` · `static/day.css`(빌드) |

W6(`test_screen_copy.py`)은 사후 승인. 이번에는 바꾸지 않음.

## 검증 — 명령과 결과

- `node --test tests/board-room-view.test.mjs` → **5 pass**. 변이 확인: r1 로직(방 칸이면 기억 안 함 · 늘 flush)으로 되돌리면 ①② 실패, 다시 받기를 빼면 ①④ 실패 → 시험이 동작을 잡음(원복 후 통과)
- `npm --prefix scripts/frontend run check` → CSS 재현 · ESLint · Stylelint · Prettier · node 시험 **127 pass / 0 fail**
- `uv run pytest -q backend/tests/day/web/test_board_room_view_page.py` → **12 passed**(소스 글자 단언 1건 빼고 3건 더함: DOM 같음 · L10 · L13/L14)
- `./scripts/build-css.sh` → day.css 137.6KB · 빌드 산출 반영
- 내 파일 ruff check · format · mypy → 통과
- `./scripts/test.sh --pure -q backend/tests/day/web backend/tests/architecture` → 581 passed · **6 failed — 무관**: 전부 `test_schema_derivation.py`(`projection() takes 1 positional argument` · `schemas/board_room_view.py` 없음). backend 가 같은 워크트리에서 고치는 중인 `scripts/devtools/contracts.py` · `schemas/board_room_view.py` 쪽
- `./scripts/check.sh --static` → 내 파일 밖에서 실패 — **무관**: ruff F821 · mypy `Name "pre_stage" is not defined`(`backend/day/presentation/board_room_view.py:100` — backend 가 고치는 중). backend 작업이 끝난 뒤 코디가 전체 검사를 다시 돌려야 함
- grep: 바꾼 템플릿에 `<script` · `style=` 0

## 계약 대조

- 화면 글자 바뀜 없음(새 글자 없음) · 서버 로직 · `app/` · `routers/api/` 안 건드림 · 커밋 · push 없음 · 사용자 포트 · 프로세스 안 건드림

## 이슈 · 코디가 확인할 것

1. backend 병렬 작업 때문에 `check.sh --static` · architecture `test_schema_derivation` 이 지금 워크트리에서 실패 — 내 변경과 무관. backend 끝난 뒤 전체 검사 한 번.
2. L13 로 방별 순 ③ 카드가 시술 줄 수만큼 길어짐(안쪽 스크롤 없음) — 결정대로. 스크린샷 확인은 코디 E2E 에서.
3. L9 를 `routers/board.py` 의 같은 복제(`_sort`)까지 넓힘 — 같은 함수 · 동작 같음.
