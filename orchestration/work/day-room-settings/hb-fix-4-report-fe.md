# hb-fix-4 — 검수 WARN 고침 · frontend 결과 보고

## 상태: done (미커밋 위 · 스택 안 건드림 · 커밋 없음 · 라우터 · 템플릿 변경 = 11240 재시작 필요)

| # | 한 것 | 파일 |
|---|---|---|
| W1 | 시술 현황 조작 응답 뒤 판 전체 다시 받기 = 방별 순 **또는 구역 칩이 걸린 판**(정렬 모드 상관없이) — 고른 구역 판에 `data-day-board-zone` · `day.js` 조건에 더함 → 다른 구역으로 [이동]한 카드가 남지 않음 | `partials/board_main.html` · `static/day.js` |
| W3 | 도면 쪽 링크(방 칸 · 구역 탭)는 사이드 탭을 굳히지 않음(`room_url` · `zone_url` 에서 tab 뺌) · 사이드에 `data-day-hb-tab` · `day.js` `htmx:configRequest` 가 원내 현황 링크 주소에 tab 이 없으면 지금 사이드 탭을 붙임(사이드 링크 · 닫기는 자기 tab 그대로) | `routers/hospital_board.py` · `partials/hospital_board_side.html` · `day.js` |
| W2 화면 | `data-day-hb-focus` = **원내 현황 고객 탭만**(공용 카드 매크로에 `focus` 인자 · 예약 현황은 안 붙임) · 값 = backend `room_id` · `room_zone_id`(도면에 그려진 방 · 없으면 None → 속성 없음 = 반응 없음) | `partials/reservations_parts.html` · `hospital_board_side.html` |

## 검증
| 명령 | 결과 |
|---|---|
| pytest `-m "not infra"` web + architecture | 758 passed(W3 도면 링크 tab 없음 · 사이드 data-day-hb-tab / W1 data-day-board-zone 있고 없음 / W2 예약 현황 카드 포커스 속성 없음) |
| node 전부 | 201 pass(W3 tab 붙이기 시험 — 없을 때 붙임 · 있으면 그대로 · 원내 현황 밖은 안 건드림) |
| ruff · mypy · prettier · eslint · css build --check | 통과 |

## 다른 곳
- 없음.
