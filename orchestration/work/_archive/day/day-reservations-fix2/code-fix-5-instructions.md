# [code 고침 5] PR #311 CI 실패 4건 — 건드린 테스트 밖에서 깨진 것

워크트리 그대로(커밋 · push 는 코디). CI run 46418526199: **4 failed · 3448 passed**. 우리가 「건드린 테스트만」 돌려 못 본 것. 네 층 몫만.

**backend**
- `backend/tests/day/test_reservation_inhouse_queries.py::test_W2_4_오늘을_보면_방문을_한_번만_읽고_결과는_같다` — `assert 18 == 17`(:389)
- `backend/tests/day/test_reservation_queries.py::test_쿼리_수는_방문_수와_상관없다` — `assert 15 == 14`(:299)
- 원인 후보: 고침 1 F2 `pending_actions` 조회가 표 조회에 한 번 더함. 쿼리 수가 **방문 수와 무관한 고정 +1** 이면 기대값을 고치고 그 이유를 테스트 주석 한 줄에(F2 · 007 ⑧ ②). 방문 수에 따라 늘면 고쳐서 한 번으로.

**frontend**
- `backend/tests/day/web/test_agency_page.py::test_day_js_에이전시_화면은_한글_0_쓰는_글자_키는_표에_있다`(:142) — 에이전시 JS 조각에 한글(`없음` · `사용` · `선택` …)
- `…::test_고르기_칸은_day_combo_시간_표는_A4_rows_closed`(:175) — 에이전시 JS 조각에 `node("select", "ms-input day-q__input")`(/q 국가번호 셀렉트)
- 원인 후보: /q 코드(국가번호 셀렉트 · 메신저 · 「없음」)가 테스트의 `_agency_js()` 가 자르는 범위 안에 들어감(또는 경계 표시가 밀림). /q 코드는 /q 구역에 두고 에이전시 구역 경계를 지켜라. **테스트를 느슨하게 고치지 마라.**

**둘 다**: 이번엔 그 4 테스트 + **그 파일 전체** 1회 · 그리고 `bash scripts/check.sh` 가 있으면 1회(전체 검사 — CI 와 같은 것)로 다른 실패 없는지. 보고 `code-fix-5-<층>-report.md` · 완료 보고 두 명령(subject 「<층> 완료: code 고침 5 CI」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
