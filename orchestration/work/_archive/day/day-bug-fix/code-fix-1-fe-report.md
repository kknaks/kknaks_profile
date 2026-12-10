# day-bug-fix code 고침 1 결과 보고 — frontend
## 상태: done (커밋 안 함)

## 수행
- WARN-4: `backend/tests/architecture/test_screen_copy.py` — 「수납하기」 · 「선불 차감」 두 줄을 HIDDEN(옛 :478-479)에서 **VISIBLE** 끝(:393-394)으로 옮김. 근거 글 그대로. 다른 줄 무변경.

## 검증
- `uv run pytest -q backend/tests/architecture/test_screen_copy.py` → 2 passed (1회)
- ruff check · ruff format --check 통과

## 정정
- code 1 보고에서 「VISIBLE 에 추가」라고 적었으나 실제로는 HIDDEN 에 들어가 있었다(삽입 기준 줄 「원 수납」이 HIDDEN 표에 있었음). 이번에 바로잡음.

## 이슈
- 없음. 다른 WARN(1 · 2 · 3 · 5)은 backend 몫 · 코디 결정.
