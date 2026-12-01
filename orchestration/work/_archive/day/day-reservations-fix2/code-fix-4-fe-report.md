# code 고침 4 — frontend 결과 보고 (qa-1 F-1 · F-2 · F-3)

## 상태: done (미커밋 · 스택 재시작 안 함)

- **F-2 ①** `templates/partials/reservations_detail.html` 바닥 줄 조건에 `sending` 추가 — 단계 쓰기 보내는 중이면 다음 단계에 버튼이 없어도 바닥 줄이 그려지고 그 자리에 `보내는 중…`(기존 글자 · 새 글자 없음).
- **F-2 ②** 같은 템플릿: 보내는 중이면 `t.pickable` 줄의 「오늘」 체크 칸을 (꺼진 채) 그림 · `day.js` `resRestore` 가 반영 대기(`data-day-res-wait`) 모달에서는 꺼진 칸에도 누른 ✓ 를 되살림 → `resOrderShow` 가 이번 회차 `{used+1}` 파랑 유지. 확정 뒤엔 서버가 스냅샷(작업 있음)으로 그려 체크 칸이 없어 서버 값으로 바뀜. 상태 글자(「미진행」)는 서버 값 그대로(지어내지 않음).
- **F-3** `day.js`: 「신분증 확인」 폼(`[data-day-res-id-form]`) 요청 직전 `resKeep = resSnapshot(...)` — 다시 받은 모달에서 기존 B16 `resRestore` 로 「오늘」 ✓ · 시술만 진행 · 오더 메모 · 상담사 · 관리실 고름을 되살림(템플릿 머리 규칙 그대로).
- **F-1** `templates/partials/reservations_book.html` 폼에 `hx-disinherit="hx-disabled-elt"` — 저장 잠금(`find button`)은 폼 요청에만 · 고객 찾기 입력이 물려받지 않음(htmx 2.0.4).

## 검증
- 화면 pytest(fix2 + detail · book · stages · display) **64 passed** — 새 2건: 보내는 중 바닥 줄 + 꺼진 ✓ 칸 · 회차 자리 / 등록 폼 `hx-disinherit`.
- `PYTHONPATH=.:backend uv run pytest -q backend/tests/architecture` **395 passed**.
- 예약 JS `node --test tests/res-*.test.mjs` **47/47** · Prettier · ESLint · Stylelint · CSS `--check` 같음 · ruff · mypy(바꾼 테스트) 통과.
- 브라우저 재현 확인은 안 함(스택 그대로 · 코디 qa 재실행 몫) — F-2 ② · F-3 은 JS 동작이라 눈 확인 필요.
