# day-happycall-schedule — frontend 고침 2(재검수 R3 화면 · R6) 결과 보고

## 상태: done(커밋 없음 · 백엔드 파일 0)

- 워커: day frontend · task_3ed19a0798b0 · 2026-12-11 · 근거 `review-code-2-report.md` R3 · R6

## 처분

| # | 처분 | 파일 |
|---|---|---|
| R3 | 방문 상세 「연락」 카드의 `전화` · `보조` 두 줄을 `{%- if can_view_phone %}` 로 감쌈 — 권한 없으면 **줄 자체가 없다**(고객 정보 `customer_info.html:64` 「휴대폰」 줄과 같은 꼴 · 새 글자 0). SNS · 이메일 그대로 | `templates/partials/customer_happycall_detail.html` |
| R3(JS) | 상세는 서버 조각(`GET /customers/happycall/visits/{id}`)을 그대로 끼우고 JS 가 `detail_json` 으로 다시 그리지 않는다 → `canViewPhone` 을 JS 가 읽을 자리가 없음(서버 템플릿 판정 하나로 끝) | — |
| R6 | `htmx:beforeRequest` 에서 요청 주인이 거르기 폼(`#hc-filters`) · [지우기](`#hc-reset`)면 `hcDetailUrl = null` — 그 뒤 발송 체크의 다시 읽기가 닫힌 앞 상세를 되살리지 않고 주소에 `?detail=` 도 다시 넣지 않음 · 그 사이 늦게 온 상세 응답도 버림. `?detail=` 은 처음 열 때(`hcStart`)만 읽음 | `js/happycall.js` |
| 생성물 | build-js · build-css | `static/day.js` · `static/day.css` |
| 시험 | 템플릿 직접 그리기로 권한 참 · 거짓 두 갈래(전화 · 보조 줄 있음/없음 · SNS · 이메일 그대로) · R6 갈고리 · 라우트 시험의 「보조 없음」 단언은 권한과 무관한 `SNS 없음` 으로 | `backend/tests/day/web/test_happycall_screen.py` |

## 검증(1회씩)

| 명령 | 결과 |
|---|---|
| build-js · build-css | day.js 595.1KB · day.css 260.0KB |
| `scripts/test.sh --pure backend/tests/day/web + test_screen_copy + test_web_rules` | **577 passed** |
| `npm --prefix scripts/frontend run check` | 통과 · node **285/285** |
| ruff · mypy(시험 파일) | 통과 |
| jsdom(scratchpad · 커밋 안 함) | R6: 상세 연 채 거르기 요청 → 체크 → 상세 읽기 0번 · 목록 다시 읽기 1번 · 앞 묶음(설정 · 목록 · `?detail` · 두 번 누름) 그대로 통과 |

## 주의 · 코디 확인
1. **백엔드 맞물림**: 이 트리에서 라우터가 아직 `can_view_phone` 을 넘기지 않으면 Jinja 에서 비어 있어 **모든 직원에게 두 줄이 안 보인다**(안전한 쪽). backend 고침이 `can_view_phone` 을 넣으면 권한 있는 직원에게 보인다 — 합친 뒤 권한 있는 세션으로 한 번 확인 필요(라우트 단 시험은 backend 쪽 R3 시험 몫).
2. 「권한 없음」 같은 새 글자는 쓰지 않았다(브리프 · 기존 고객 정보와 같게 줄 빼기).
