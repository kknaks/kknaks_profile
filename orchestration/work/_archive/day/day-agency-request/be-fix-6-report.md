# be-fix-6 — 임시 prod 메뉴(시술 현황만) · 2026-11-30 · 내일 되돌림

## 상태: done (커밋 · push 없음)

## 바꾼 파일
| 파일 | 무엇 |
|---|---|
| `backend/day/menu.py` | `PROD_HREFS = {"status": "/board", "procedure_board": "/board"}` · `board_only()`(= `get_settings().app_env == "prod"`) · `_hrefs()` 로 `rail_menus` · `header_tabs` 가 prod 면 `PROD_HREFS` 를 씀. prod 결과: 아이콘 줄 「현황」 = `/board` · 「고객」 href None · 헤더 「예약 현황」 · 「원내 현황」(원래 None) href None · 「시술 현황」 = `/board`. 고객 화면 머리 탭 「고객」도 같은 키라 href None(직접 주소로 들어왔을 때만 보임). |
| `backend/day/routers/login.py` | `after_login()` 이 prod 면 `/board`. 로그인 3곳(비밀번호 · 기기 고르기 · 병원 고르기) + `/` 가 모두 이 함수를 씀. |
| `backend/tests/day/web/test_menu_prod_temp.py`(새) | prod 메뉴 값 · 셸 렌더(아이콘 줄 링크 = status `/board` 하나 · `/customers` · `/reservations` 링크 없음 · 「예약 현황」 = `span aria-disabled`) · dev 그대로. |
| `backend/tests/day/web/test_login_device.py` | `test_임시_prod_메뉴_로그인_뒤는_시술_현황` — 303 · HX 204 둘 다 `/board`. |

템플릿(`base.html`) 안 고침 — href None 이면 이미 글자만(span) 그린다. 새 화면 글자 없음. 주소 직접 접근 · 앱 · ext · API 안 건드림.

## 되돌리기
- grep 키: `임시 — prod 메뉴` → `day/menu.py`(PROD_HREFS · board_only · _hrefs 3곳) · `day/routers/login.py`(1곳) · `tests/day/web/test_menu_prod_temp.py`(파일 통째로 지움) · `tests/day/web/test_login_device.py`(시험 1개 지움).
- `menu.py` 의 `from common.config import get_settings` · `login.py` 의 `from day import menu` 도 같이 지운다(ruff 가 잡음).

## 시험
- `scripts/test.sh -q` test_menu_prod_temp · test_login_device · test_login_page · test_reservations_screen · board/test_customer_chart · test_board_page_chart_photos · architecture 전체 → **474 passed**. ruff · ruff format · mypy(backend/day + 시험) 통과.
- 「로컬 · 테스트」는 `app_env` 가 `dev | prod` 둘뿐이라 dev 로 덮임(`AppEnvironment = Literal["dev", "prod"]`).

## 셸 메뉴 · 이동 grep — 빠진 곳
- `day/web.py:251-252` — 셸 값은 `rail_menus` · `header_tabs` 한 곳에서만 나옴(고객 화면 header_tabs 포함) → 다 덮임. `hx-boost`(base.html:31)는 `item.key == "customer"` 이면서 href 있을 때만 → prod 에서는 span 이라 없음.
- `/`(login.py:248 `home`) — `after_login()` 을 써서 prod 면 `/board`(덮임).
- 남은 링크(prod 셸에서 닿지 않음 · 직접 주소로 들어온 화면 안에서만): `templates/customer_chart.html:4` 「고객 목록」 `/customers` · `partials/customers_list.html` 필터 · `reservations.html:26` 세션 끝 `hx-get` · `reservations_main.html:36` 다시 읽기 · `static/day.js:1983` `resGo` — 모두 그 화면 안에서 자기 자신을 다시 부르는 것 · 직접 접근은 막지 않는다는 지시대로 둠.
- 시술 현황(`/board`) 화면에 예약 현황 · 고객으로 가는 링크 없음(grep 0).
- 앱(Flutter 예약현황 탭)은 지시대로 안 건드림 — prod 앱에서는 그대로 보인다.
