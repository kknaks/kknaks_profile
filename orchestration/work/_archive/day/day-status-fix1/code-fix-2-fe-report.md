# day-status-fix1 code 고침 2 — frontend 결과 보고 (QA 1 WARN: 입력 칸 글자 +2px)

## 상태: done (커밋 없음)

| 바꾼 곳 | 내용 |
|---|---|
| backend/day/styles/app.css → static/day.css(빌드) | `.day-res-dt .day-input--ss > input, .cc-profile-fields .ms-input > input { padding-inline: 0 }` — 칸 안 맨 `<input>` 의 브라우저 기본 좌우 여백(2px)을 ① 예약 상세 [고객 정보 수정] · ③ 고객 차트 「기본 정보」 편집 자리에서만 없앰. 글자 시작 = 칸 padding + border = 콤보 트리거와 같음(① 8+1 · ③ 16+1). `.ms-input` 전역 · ② 등록 창은 그대로 |
| backend/tests/day/web/test_day_status_fix1_screen.py | 빌드된 CSS 에 위 규칙이 있음 · 전역 `.ms-input>input` 규칙은 없음 단언 |

곁효과: ① 생년월일 칸 글자 자리가 2px 넓어짐(QA A6 여유 0.8px → 약 2.8px).

## 검증 (1회)
- CSS 빌드 1회 · `npm --prefix scripts/frontend run check`(CSS 재현 · ESLint · Stylelint · Prettier · node 220/220) 통과
- `uv run pytest -q backend/tests/day/web/test_day_status_fix1_screen.py` = 20 passed · ruff check · format 통과
- 실제 렌더 숫자(입력 = 콤보 357 = 357) 재측정은 QA 몫(로컬 스택 금지)
