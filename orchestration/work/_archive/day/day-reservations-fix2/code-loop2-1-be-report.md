# 2루프 1 — backend 결과 보고(L2 우클릭 동행 하위 메뉴 · 서버 값)

## 상태: done(backend 몫) — 전체 검사 실패는 frontend 진행 중 파일(아래)

base = `origin/dev` `712eecd2` · 커밋 없음.

## L2 — 계약 `code-loop2-1-contract.md` 그대로
- `services/reservation_detail.companion_candidates(session, current, visit_text, now) -> {visit_id, candidates}` — 모달 「동행」 줄과 같은 `_companions`(같은 열 ∧ 같은 시작 시각 ∧ 안 닫힌 카드 · 지금 묶인 사람 `checked`) · `load_visit`(그 병원 · 없으면 404) · `now` 는 계약 꼴(후보 규칙은 시각 안 씀).
- 라우트(`routers/reservation_detail.py` · 권한 동행 edit 403) · 조각 템플릿 = frontend(코디 답 12-01). 처음 만든 JSON 경로(`/api/…/companions`) · 스키마는 계약에 따라 **지움**.
- L3 = frontend 만(서버 변경 없음).

## 검증
- 테스트: `backend/tests/day/board/test_reservation_detail_fix10.py` 에 `test_2루프_L2_우클릭_동행_후보는_모달_동행_줄과_같은_원천`(같은 그룹 · 같은 시작 후보 2 · 닫힌 카드 · 다른 시작 빠짐 · 묶인 사람 checked · 모달 `reservation.candidates` 와 같은 값) — `bash scripts/test.sh -q` 그 파일 → **4 passed**.
- ruff · format · mypy(바꾼 파일) 통과.
- **`bash scripts/check.sh`**: 1회차 = `scripts/frontend/node_modules` 없음(워크트리를 712eecd2 로 다시 맞추며 사라짐 · `@tailwindcss/postcss` 못 찾음) → README 대로 `npm ci --ignore-scripts --prefix scripts/frontend`(lock 그대로 · 로컬) 뒤 2회차 = frontend JS 시험 1 실패(`scripts/frontend/tests/chart-save.test.mjs:162` `resEl is not defined` — 진행 중 `day.js` 변경) 로 멈춰 tests 단계 안 돎.
- 그래서 tests 단계와 같은 명령 `bash scripts/test.sh -q`(전체 · 격리 스택) 1회 → **3454 passed · 3 failed — 셋 다 frontend 진행 중 파일**:
  - `architecture/test_web_rules.py::test_템플릿이_쓰는_ms_day_클래스는_빌드된_CSS_에_있다`(빌드 CSS 다시 만들기)
  - `architecture/test_web_rules.py::test_day_js_는_innerHTML_로_글자를_넣지_않는다`
  - `day/web/test_board_page_chart_photos.py::test_3루프_10초_확인은_목록만_고르기_숨김_삭제_엇갈림_토스트_층`
- backend 파일에서 난 실패 0. frontend 가 끝난 뒤 `bash scripts/check.sh` 다시 1회 필요(코디).
