# day-room-memo-fix1 B frontend 결과 보고 — 예약 상세 모달 직원 메모 · 예약 정보 2열 · 예약메모 152px

## 상태: done (커밋 · push 없음 · 워크트리 변경만)

## 수행 — 파일

| 파일 | 바꾼 것 |
|---|---|
| `templates/partials/customer_memos.html` | 공용 부품화 — `memo_scope`(기본 chart / reservation) · id 앞말 `pfx()` = cc / rd(`rd-memo-summary` · `rd-memo-{id}` · `rd-memo-menu-{id}` · `rd-more-memos`) · 목록 부분을 `memo_list()` 로 뽑아 두 칸이 같이 씀 · 예약 모달 칸 = `<section class="day-res-dt__sec cc-memos" data-cc-memos hx-headers='{"X-Day-Memo-Scope":"reservation"}'>` + 머리 `day-res-dt__h` h4 「직원 메모」(시안 v2) · 「기존 고객 메모」 안 그림. 고객 차트 칸은 `data-cc-memos` 속성 하나만 더함(id · 클래스 · 글자 그대로) |
| `customer_memo_reply.html` · `customer_memo_error.html` | 토스트 자리 — reservation = `ui.toast_oob`(`beforeend:#day-toasts` · 모달 위 top layer, 예약 모달의 다른 토스트와 같은 길) / chart = `#cc-toasts` 그대로 |
| `templates/partials/reservations_detail.html` | 특이사항 줄 뒤 · 예약 정보 앞에 `memo_summary()`(맥락 있을 때) · 예약 정보 = `.day-res-dt__rows.is-two` 순서 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술 / 동행(`is-wide`, 맨 아래 전체 폭) → 예약메모 `.day-res-dt__mbox.is-tall` |
| `routers/reservation_detail.py` | `detail_fragment()` — 최상위 `staff_memo` 를 꺼내 맥락에 펼치고 `chart_path`(`/customers/{id}/chart`) · `admin`(`sessions.grants`) · `memo_scope="reservation"` 을 붙임. 예약 상세를 그리는 경로 5곳 + `render_detail_modal` 전부 이 함수를 씀 |
| `routers/reservation_customer.py` | [고객 정보 수정] 칸 열기도 `detail_fragment` 를 씀 |
| `routers/customers.py` | 메모 API(경로 · 칸 · 권한 그대로) — 요청 헤더 `X-Day-Memo-Scope: reservation` 이면 응답 조각 · 토스트를 예약 모달용으로 그림(없으면 지금 그대로) |
| `static/day.js` | 메모 클릭 처리를 `ccMemoClick(host, …)` 로 뽑음 — 고객 차트는 `root` 그대로 이 함수를 부르고, 차트 밖은 `[data-cc-memos]` 를 범위로 부름. toggle([메모 추가] 잠금 · 초점) · `oobBeforeSwap`(펼침 · 초점 복원) 은 `#cc-memo-summary` 대신 `[data-cc-memos]` 를 봄. Esc · busy · 오류 · 재조회는 원래 범위 무관 |
| `styles/app.css` → `static/day.css`(빌드) | `.cc-memos` 를 `.cc-dialog` 범위 규칙(변수 · 단추 초기화 · summary · [hidden] · 여백 · focus)에 더함 · ⋮ 숨김 `:is(.cc-layout, .cc-memos):has([data-cc-memo-detail][open])`(D105) · [메모 추가] 자리(`.cc-memos > [data-cc-memo-add] > summary` 절대 위치 · 머리 28px) · 2열 판 `.day-res-dt__rows.is-two`(grid auto/1fr ×2 · gap 8 12 · kv `display:contents` · `is-wide` 라벨 1열 + 값 `2 / -1`) · `.day-res-dt__mbox.is-tall { height:152px }` — 시안의 손 스타일을 전부 클래스로 옮김(시안의 빈 `<span>` 2개 대신 `grid-column:1` 로 새 줄) |
| `tests/day/web/test_reservation_detail_memo_screen.py`(새) | TestClient 화면 시험 14 — 자리 · 공용 부품 · rd id · cc id 없음 · 기존 고객 메모 없음 · 권한(admin / 아님) · 빈 상태 · 7 단계/날짜 · 2열 순서 · 152 · 응답 OOB · 토스트 · 오류 · 재조회 범위 · 고객 차트 응답 그대로 |
| `tests/day/board/test_reservation_detail_memo.py`(새 · infra) | 실제 PostgreSQL + 실제 `detail_view`(backend 의 `staff_memo`) — 빈 상태 → 예약 모달 범위로 만들기 → 다시 그린 모달에 rd 메모 · 같은 고객 차트에는 cc 메모 · `#cc-toasts` 그대로 |
| `tests/day/web/test_reservation_detail_screen.py` | 예약메모 상자 단언 1곳을 `is-tall` 로 |

## 검증

- `scripts/test.sh --pure` 화면 4파일 + `tests/architecture` — **450 passed**
- `scripts/test.sh`(격리 일회용 인프라 · 임의 포트) `test_customer_chart.py` + 새 infra + `test_reservation_detail_origin.py` — **30 passed**(고객 차트 27 그대로 통과)
- `npm run test`(scripts/frontend · jsdom) **231 passed** · ESLint · Stylelint 통과 · Prettier 적용
- CSS 빌드 1회(`build-css.sh`) + `build.mjs --check` 통과
- ruff check · format · mypy(라우터 · 새 시험) 통과
- 인라인 스크립트 · `style=` · `<style` — 바꾼 템플릿 추가 줄 0 · 화면 시험 `_get` 이 응답마다 검사

## 계약 대조

| 항목 | 결과 |
|---|---|
| 맥락 `staff_memo`(최상위 · customer · memo_token · memos · staff_names) | 같음 — 코디 3차 알림대로 최상위에서 꺼냄 · 실제 맥락 infra 시험 통과 |
| `chart_path` · `admin` 라우터에서 | 같음(`sessions.grants` — 고객 차트와 같은 방식) |
| 쓰기 API 그대로 | 같음 — 경로 · form 칸 · 권한 · 낙관 잠금 그대로, 응답 대상만 헤더로 가름 |
| 특이사항 줄 | 그대로(`cu.notes`) |
| 2열 순서 · 동행 맨 아래 전체 폭 · 152px | 같음 |
| [메모 추가] 열린 동안 ⋮ 숨김(D105) | 같음(CSS) |
| 문구 | 새 글자 0(고객 차트 · 모달 글자만) |
| 겹쳐 열기 id 충돌 | 없음 — 예약 모달 rd- · 고객 차트 cc- · 토스트 #day-toasts / #cc-toasts 따로 |

## OQ-D104 — 지금 동작(정책 안 만듦)

예약 모달은 쓰기 응답 · SSE(`write_settled` · `reservation` · `day:payment-refreshed` → `resRefreshDetail`)마다 `#modal-root` 를 통째로 다시 그린다. `resRefreshDetail` 이 다시 받지 않는 경우는 [고객 정보 수정] 칸(`[data-day-res-cust-form]`)이 열린 때뿐이다. 그래서 **메모 추가 · 수정 칸을 열고 쓰는 중에 다시 그리기가 오면 열린 칸과 쓴 글이 사라진다**(코드로 확인 · 실물 미실행). 메모 쓰기 자체(메모 API)는 모달 전체를 다시 그리지 않고 메모 칸만 OOB 로 고친다.

## 이슈 · 코디가 확인할 것

1. 고객 차트를 예약 모달 위에 겹쳐 열고 메모를 쓰면 차트 칸만 바뀐다. 차트를 닫은 뒤 예약 모달 메모 칸은 다음 다시 그리기 전까지 옛 목록이다(id는 안 섞임). 고칠지는 결정할 일.
2. 헤드리스 확인(시안 M1~M8 대조 · 겹쳐 열기 · JS 동작)은 하지 않았다. 범위 밖이라 dev 에서 코디가 한다 — **pending**.
3. `.agents/skills/verify-day-chart/specs/source-map.json` 이 바뀌어 있다 — 내가 고친 파일이 아니다(backend 쪽이거나 훅).
4. `routers/api/reservations.py` 는 `detail_view` 값을 `from_internal` 로 넘긴다. 실제 infra 시험 `test_reservation_detail_origin`(앱 상세 GET 포함)이 통과해서 `staff_memo` 가 JSON 을 깨지 않음을 확인했다.
