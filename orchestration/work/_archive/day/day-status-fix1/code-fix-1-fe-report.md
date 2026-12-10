# day-status-fix1 code 고침 1 — frontend 결과 보고 (검수 1 FAIL 1 · WARN 4)

## 상태: done (커밋 없음)

| # | 바꾼 곳 | 내용 |
|---|---|---|
| F1 | backend/day/static/day.js — 공용 `dayOnAdopt`(document `day:adopt` 리스너 · 공용 `init` 옆) · `hbAdopt` · `rsAdopt` · rs 새 dialog 추가 자리 | 부분 교체로 끼운 요소마다 `day:adopt`(bubbles) 를 쏘고, 공용 블록이 받아 `init(el)`(= `elapsed.register` 포함 · 통째 교체와 같은 초기화). 바뀐 방 칸 · 사이드의 n분이 계속 흐름 |
| W3 | 같은 `dayOnAdopt` | 끼운 조각(자신 또는 안)의 `[autofocus]` 에 `focus({preventScroll})` — 방 추가 · 타입 추가 이름 칸 커서 |
| W4 | day.js 시술실 관리 `go()` · `rsOnBeforeSwap` | 전역 `rsPartial` 없앰 → partial 요청만 `htmx.ajax(..., {headers: {"X-Day-Rs-Partial": "1"}})` · beforeSwap 이 `e.detail.requestConfig.headers` 로 판정(저장 · 되돌리기 응답은 늘 통째) |
| W2 | styles/app.css → static/day.css(빌드) · day.js `placePop` | 한 줄 규칙 = 떠 있는 목록만 `.day-combo__list:not(.day-pop--static) .day-combo__opt > span { min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap }` · 제자리 목록 `.cc-filter-box .day-combo__list .day-combo__opt > span { overflow:visible; white-space:normal }`(예전처럼 꺾임) · `placePop` 이 열 때 말줄임된 항목에만 `title` = 전체 글자 |
| W1 | scripts/frontend/tests/day-status-fix1.test.mjs(새 · 11) | 실제 day.js 함수(jsdom): B3② 같은 판 · 옛 판 = 요청 취소 / 새 판 · 본문 없음 = 받음 · B3③ 한 방만 다름 = 그 칸만 replaceWith(다른 칸 노드 `===`) + 끼운 직후 자리 · n분 · 고른 칸 표시 · style 만 다름 = 교체 0 · 모양(열 · 방 목록) 다름 = 통째 · 사이드만 바뀜 = 사이드만 + 스크롤 유지 · F1 끼운 칸 n분 60초 뒤 흐름(실제 createElapsedClock) · W3 autofocus · B4 같은 구역 방 누르기 = plan · world · 칸 노드 `===` · 고른 칸 클래스 · 손잡이 · 사이드 스크롤 유지 · 구역 다름 = 통째 + 사이드 스크롤 기억 · W4 저장 · 방 누르기 겹침(헤더 없는 응답 = 통째 · 앞 요청이 끊겨도 깃발 안 남음) · 방 추가 = 도면 판만 + 사이드 끼움 갈고리 |
| 시험 고침 | backend/tests/day/web/test_day_status_fix1_screen.py | A2 CSS 단언을 새 규칙(떠 있는 목록 · 필터 상자 꺾임)으로 |

## 검증 (바꾼 · 새 시험만 1회)
- `npm --prefix scripts/frontend run check` = CSS 재현 · ESLint · Stylelint · Prettier · node **220/220 pass**(새 11 포함)
- 새 시험 변이 확인: `day:adopt` 쏘기를 빼면 F1 시험 실패 · partial 판정을 늘 true 로 하면 W4 시험 실패 → 되돌림(확인)
- `uv run pytest -q backend/tests/day/web/test_day_status_fix1_screen.py` = 20 passed · architecture test_web_rules · test_screen_copy = 25 passed(innerHTML 0 유지)
- ruff check · format 통과 · 로컬 스택 안 씀

## 남은 것
- W2 고객 필터 · 떠 있는 목록 최대 폭 말줄임의 실제 렌더 = QA 캡처 몫(스택 금지).
- 검수 「참고」(주석 어긋남 등)는 이번 지시 밖이라 손대지 않음.
