# hb-fix-3 로직 묶음 — frontend 결과 보고

## 상태: done (hb-fix-1 · 2 미커밋 위 · backend 「준비됨」 계약 연결 · 스택 안 건드림 · 커밋 없음 · 라우터 · 템플릿 변경 = 11240 재시작 필요)

## 수행
| # | 한 것 | 파일 |
|---|---|---|
| ① 칩 | 칩 숫자 뺌(`chip.label` 만) · 순서 · 정렬은 서버 값 그대로(전체 · 귀가 대기 · 시술 · 상담 · 접수 / 귀가 대기 → … → 접수 · 수납 필요 먼저 없앰) — 예약 현황 · 원내 현황 같은 조각 | `partials/reservations_parts.html` |
| ② 사이드만 교체 | 방 칸 · 사이드 탭 · [닫기] = `hx-target="#hospital-board-side" hx-select="#hospital-board-side"`(사이드만 갈아 끼움 · 도면 안 다시 그림 · 번쩍임 없음) · 고른 칸 테두리는 day.js 가 요청 직전에 바로(`htmx:beforeRequest` — 방 = 그 칸 · 탭 · 닫기 = 풂) · 주소(room=) 갱신 = 서버 `HX-Replace-Url` 그대로 · SSE 다시 받기 자리를 사이드 안으로 옮겨 늘 지금 주소(열린 방 포함)로 받음 → 선택 유지 · 구역 탭만 도면째 | `partials/hospital_board_{ui,plan,side,detail,main}.html` · `static/day.js` |
| ③ 카드 → 방 포커스 | 직원 카드(`location_room_id` · `location_zone_id`) · 고객 카드(`room_id` · `room_zone_id`) = **id 로**(이름 맞춤 안 씀 · 코디 지시) — 누르면 도면 칸 `is-focus` 강조 테두리 + `scrollIntoView` · 다른 구역이면 그 구역 탭을 눌러 도면을 받은 뒤(`htmx:load`) 강조 · 방 없는 카드는 속성 없음 = 반응 없음 · 상세 안 열림 · 다른 데 누르면 풀림 · SSE 다시 받아도 강조 유지 | `partials/hospital_board_side.html` · `partials/reservations_parts.html`(카드에 `data-day-hb-focus` — 예약 현황은 쓰지 않음) · `day.js` · `app.css` |
| ④ 시술 현황 구역 칩 | 라우터 `zone = board_zone(query)` → `board.board(..., sort, zone)` → `zone_board(rules, snapshot)` → 템플릿 `zb` · 정렬 탭 왼쪽 `[전체] [구역 …]`(ms-chip 링크 · 구역 1개 이하 = 칩 없음 · 처음 = 전체) · 판 가운데 = `zb.cards` / `zb.room_view` · 인박스 · 수락 대기 · 시술 완료 = 스냅샷 그대로(늘 전체) · 정렬 탭 · 구역 칩 · SSE 다시 받기(#board-main hx-get) 주소 모두 `sort` · `zone` 같이 · 고른 구역 안 끌어서 순서 = 서버 `merge_order` 가 부분 목록을 합침(안전 확인) | `routers/board.py`(692줄) · `templates/board.html` · `partials/board_main.html` · `app.css` |
| ⑤ 방 고르기 위치 · 뒤집기 | 두 곳(시술 현황 이동 · 점유 이동 / 예약 상세 관리실) 줄 꼴 = **`day-opt` 한 가지**(예약 상세도 · 사용 불가 줄 `is-busy`) · 정렬 = 서버(사용 가능 먼저 → 사용 불가 · sort_order) · **위로 열림**(공용 G16 `placePop` 이 `is-up`) = CSS order 로 위에서부터 **사용 불가 → 사용 가능 → 구역 탭(단추 쪽)** · 목록 높이 = 내용(짧아도 **아래 끝이 단추에 붙음**) — 시안 v59 `room-pick.html` 장면 ① ~ ⑤′ | `partials/room_picker.html` · `board_parts.html` · `reservations_detail.html` · `day.js`(placePop · 예약 상세 이름 고리 `data-day-res-pk-name`) · `app.css` |

## 검증
| 명령 | 결과 |
|---|---|
| pytest `-m "not infra"` web + architecture | **757 passed**(새 `test_board_zone_chips_screen.py` 2 · 원내 현황 화면 8 — ② 사이드 대상 · 갱신 자리 · ③ id 속성 · ① 칩 숫자 없음 · 판 이동 / 관리실 팝오버 줄 꼴 · 순서 갱신) |
| node 전부 | 200 pass |
| eslint · stylelint · prettier · css build --check · check_structure · taut | 통과 · Taut diagnostics 0 |
| 실제 마우스(헤드리스 · 가짜 렌더) | ② 방 누름 = 그 칸 `is-selected` · 요청 대상 `hospital-board-side` / ③ 고객 카드 누름 = 그 방 `is-focus` · 바깥 누름 = 풂 / ⑤ 아래로 = [구역 탭] → 가능 → 불가 · 위로 = 불가 → 가능 → [구역 탭] · 단추와 6px · 방 1개도 6px(`qa-shots/fe-hbfix3-pk-{down,up,one}.png`) |
| 예약 현황 고정본 | 재생성(칩 숫자 없음) |

## 시안 · 지시와 다른 곳 · 확인할 것
1. ⑤ 시술 현황 팝오버가 위로 열릴 때 아래 버튼([점유 이동] [이동])은 맨 아래 그대로(목록 → 구역 탭 → 버튼) — 시안 위로 열림 장면은 관리실(버튼 없음)만 있어 버튼 자리는 정함.
2. ③ 다른 구역 방 포커스 = 구역 탭을 눌러 도면을 받는 것이라 그 구역 주소로 바뀜(사이드 탭은 그대로).
