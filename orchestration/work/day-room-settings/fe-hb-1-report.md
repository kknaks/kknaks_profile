# day-room-board 2판 frontend — 원내 현황 화면 · 고객 탭 교체 · 방 고르기 팝오버 공통(WP-6 · WP-7 화면 · WP-8 화면) 결과 보고

- 워크트리 `CENTURION_DAY/day-room-settings`(PR #336) · 커밋 · push 없음 · backend 파일 안 고침 · 스택(11240) 안 건드림
- 정본: DAY-SPEC-011(고침 1) · 006 ⑲ · 007 고침 14 · 002 ㊳ · 시안 `hospital-board-v2.html` + `hb-journey.js` · backend 계약 `be-hb-1-report.md` §3

## 상태: done

## 수행 — 파일
| 파일 | 무엇 |
|---|---|
| `routers/hospital_board.py`(새 · 202줄) | `GET /hospital-board`(주소 상태 `zone` · `tab`(staff · cust) · `room`) · `GET /hospital-board/rooms/{room_id}`(= `?room=`) · `GET /hospital-board/stream`(SSE — 예약 현황 `reservation_stream_events(app=True)` 재사용 · guard = `board` 키 · 판 채널 `board` · `reservation` → `reservation` 이벤트) · `POST /hospital-board/staff/{id}/away` · `/back`(쓰고 같은 주소 조각 다시 그림) · 권한 = `board` view(자리 비움도 · OQ-HB-1) · HX 면 `HX-Replace-Url` |
| `main.py` · `menu.py` | 등록 · `HREFS["hospital_board"] = "/hospital-board"`(헤더 탭 링크 — RV-03) |
| `routers/reservations.py` | 렌더 값에 `now` 하나(카드 「{n}분」 첫 글자) |
| `templates/hospital_board.html` · `partials/hospital_board_{main,plan,side,detail,ui}.html`(새) | 셸 + SSE 연결 / 조각 #hospital-board-main(머리 구역 탭 · 도면 · 사이드) / 도면 / 사이드(직원 · 고객 · 상세 탭) / 방 상세 / 공용 매크로(go · mins · stage · job) |
| `partials/reservations_parts.html` · `reservations_main.html` | 개정 ⑲ — 칩 「{칩} · {건수}」 · 카드 = 이름 + 영문 성명 · 「수납 필요」만(「수납 완료」 배지 뺌) · 단계 + 「{n}분」 · 아래 줄 (접수면 예약 일시 /) 방 / 국적 · 상담 = 「실장 · 원장」 · 금액 3줄(서버가 상담 대기부터) — **원내 현황 고객 탭이 같은 `inhouse_panel` · `inhouse_card` 매크로를 그대로 씀**(방 상세 카드도 같은 매크로 · `filtered=false`) |
| `partials/room_picker.html`(새) · `board_parts.html` · `reservations_detail.html` | 방 고르기 공통 — `picker.picker(group, rooms, initial, zone_key, title_key)` + `usage` · `state`: 구역 탭(목록에 방 있는 구역 2개 이상일 때만 · 세그먼트 · G2 전환) · 처음 탭 = 방문 구역(없으면 첫 구역) · 서버 순서 그대로 · 줄 = 이름 · 「n/m」 · 「사용 가능」/「사용 불가」 · 꺼짐 없음. 시술 현황 이동 · 점유 이동(사용 수 = takenBy − 자기 · 푸터 그대로) · 예약 상세 관리실(「빈 방 n개」 머리 · 「비어 있음」 · 「사용 중」 비활성 없앰 · 고른 방 = 「선택됨」) |
| `static/day.js` | 원내 현황 IIFE — 도면 칸 자리 · 줄 높이(방 있는 줄 180 · 없는 줄 16) · 칸 폭 하한 128 + 최소 폭(넘치면 도면 상자만 가로 스크롤) · SSE · 자리 비움 뒤 다시 받기 때 도면 · 사이드 스크롤 지킴(구역 · 탭 · 방 · 닫기는 처음 자리). 칩 거름 · 「n분」 1초 갱신은 기존 예약 현황 · G13 코드가 그대로 맡음 |
| `styles/app.css` → `static/day.css` | 시안 `hb-*` · `hb-j__*` → `day-hb-*`(값 그대로) · 카드 `__sub` · `__min` · 팝오버 `day-pick-zones` · `day-pick-zone` · `day-res-dt__pk-u` |
| 시험 | 새 `tests/day/web/test_hospital_board_screen.py`(7) · `test_reservations_inhouse_screen.py`(1 — 700줄 상한으로 분리) · `scripts/frontend/tests/hospital-board.test.mjs`(3) · `tests/architecture/hospital_board_copy.py`(문구 근거) · 고침 `test_board_page_rendering`(이동 팝오버 줄) · `test_reservation_detail_stages_screen`(관리실 → 공통 꼴 · ROOMS 새 칸) · `test_reservations_screen`(칩 건수 · 수납 완료 배지 없음) · 고정본 `fixtures/reservations-{page,fragment}.html` 재생성 |

**함께 고친 내 1판 회귀**: 1판 시술실 관리 IIFE 의 인라인 `document.addEventListener(type, () => …)` 가 `production("listener:…")` 시험(마지막 인라인 리스너를 뽑음)을 가려 node 시험 4개(chart-save · layout-lifecycle 등)가 실패하고 있었다 — 시술실 관리 · 원내 현황 리스너를 이름 있는 함수로 바꿔 **197/197 통과**.

## 장면 ↔ 템플릿 · JS
| 장면 | 템플릿 | JS |
|---|---|---|
| S1 첫 화면 | main(머리 「원내 현황 │ 구역 탭」 · 숫자 없음) · plan · side 직원 탭 | 도면 자리 · 줄 높이 · 128 하한 |
| S2 고객 탭 | side → `parts.inhouse_panel(inhouse, now)` | 기존 칩 거름(resApplyInhouse) · 칩 고름은 다시 받아도 유지 |
| S2b 예약 현황 | reservations_parts(같은 매크로) | 같음 |
| S3 방 상세 | 혼합 방 이름 단추(고객 있을 때만) → `?room=` · side 셋째 탭 「상세」 · detail(섹션 넷 · 제목 카드 밖 · 비면 「—」 · 사용 중 · 점유) · 칸 강조 | — |
| S3b 닫기 | [닫기] · 「직원」 · 「고객」 탭 = room 뺀 주소(앞 탭) | — |
| S4 자리 비움 | 직원 줄 배지 + n분 · [자리 비움](상담 · 시술 중이면 꺼짐) / [복귀] = 공용 쓰기 속성 POST → 조각 | 스크롤 지킴 |
| S5 아무도 없음 | 혼합 방 「빈 관리실」 · 이름 꺼짐 · 고객 탭 빈 글자(기존) | — |
| S6 열 많음 | — | 최소 폭 = 열 × 128 + 간격 → `day-board` 만 가로 스크롤 |
| 실시간 | `sse-connect` 는 조각 밖 · `hx-trigger="sse:reservation"` 받는 자리는 조각 안(지금 주소) | — |

## 검증
| 명령 | 결과 |
|---|---|
| `pytest -m "not infra" backend/tests/architecture backend/tests/day/web` | **752 passed**(구조 700줄 포함) |
| node `tests/*.test.mjs` 전부 | **197 pass** |
| eslint · stylelint · prettier --check · `build.mjs --check` | 통과 |
| ruff check · format · mypy(만진 py) · `check_structure()` · taut audit · check | 통과 · Taut diagnostics 0 |
| 렌더 확인 | 가짜 서비스 TestClient 전체 페이지 → 정적 파일 + 빌드 CSS/JS 로 헤드리스 캡처 `qa-shots/fe-hb-render-s{1,2,3}.png`(서버 안 띄움 · 11240 안 건드림) — 시안과 구조 같음 |

**pending**: 실제 DB 붙은 실렌더 · SSE 실동작 · 자리 비움 실저장 · 장면 캡처 S1 ~ S6 = QA 몫. 앱 안 건드림(OQ-HB-14).

## 시안과 다르게 한 곳
| 곳 | 한 것 | 이유 |
|---|---|---|
| 고객 탭 정렬 · 직원 묶음 · 출근 · 금액 | 서버 값 그대로(예약 현황 순서 · KOS 직무 · 전원 출근 · 006 수납) | 스펙 「시안과 다른 곳」 |
| 영문 성명 | 한국어 이름과 같으면 안 그림(방 칸 · 카드) | 발음 없는 고객이면 같은 글자가 두 번 — 사용자 확인 권함 |
| 구역 탭 · 사이드 탭 | 누를 때마다 서버 조각 다시 받기(주소 상태) | SSE 다시 받기에도 상태 유지 · 시안은 화면 안 상태 |
| 방 상세 경로 | `?room=` 와 `/hospital-board/rooms/{id}` 둘 다 같은 조각 | 스펙 이름 제안 유지 |
| 방 고르기 구역 탭 | 세그먼트(`day-seg` · 폭 가득) | 팝오버 꼴 시안 없음 — 기준판 탭 부품 중 팝오버 폭에 맞는 것 |
| 팝오버 「사용 불가」 | 꺼짐 없음 · 예약 상세 「사용 중」 비활성 없앰 | OQ-HB-10 · 고침 14 ③ |

## 이슈 · 코디가 확인할 것
1. 렌더 확인 중 11240 에 `curl /hospital-board`(인증 없음 · 시간 제한 없음)를 한 번 보냈는데 응답이 오지 않아 끊었다 — 스택 상태 확인 권함(새 라우트는 서버 재시작 뒤 보임).
2. 영문 성명 같은 값 숨김(위 표).
3. 커밋 · push 안 함.
