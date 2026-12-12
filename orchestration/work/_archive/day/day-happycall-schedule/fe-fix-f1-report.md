# fe-fix-f1 — 예약 현황 오른쪽 「직원 현황」 탭 스크롤 결과 보고

## 상태: done(커밋 없음 · 백엔드 워커 시드 변경 안 건드림 · 로컬 스택 안 켬)

## 원인(코디 진단 맞음)
- 패널 `.day-res-side > .day-tab-panel:not([hidden])` = flex column · min-height:0, 목록 `.day-res-in[data-day-hb-staff]` = flex:1 · min-height:0 · overflow-y:auto.
- 그 사이 감싸개 `<div data-day-res-staff>`(`partials/reservations_parts.html:182`)에는 아무 규칙이 없었다. 블록이라 목록 높이만큼 늘어나기만 해서, 목록의 flex:1 · overflow 가 먹지 않았다.
- 끼우는 조각(`js/res-staff.js` → `rsPut`)은 `[data-day-hb-staff]` 노드 자체(= `.day-res-in`)라, 높이 사슬에서 빠진 감싸개는 이 하나뿐(grep 확인 — `data-day-res-staff` 규칙 0개였음).

## 바꾼 파일
| 파일 | 내용 |
|---|---|
| `backend/day/styles/res-board.css` | 탭 패널 규칙 바로 뒤에 `.day-res-side [data-day-res-staff] { display:flex; flex:1; flex-direction:column; min-height:0 }`(새 색 0 · 템플릿 · JS 변경 없음) |
| `backend/day/static/day.css` | `scripts/build-css.sh` 로 다시 만듦(264.8KB) |

## 확인(헤드리스 정적 마크업 · 600×700 · 직원 5팀×5명)
`.day-res-in` 의 clientHeight / scrollHeight / scrollTop=400 시도 결과:

| 경우 | 전 | 후 |
|---|---|---|
| 예약 현황 「직원 현황」 | 1887 / 1887 / **0**(스크롤 없음 · 목록이 화면 밖으로 늘어남) | 659 / 1887 / **400**(스크롤됨) |
| 예약 현황 「고객 현황」(회귀) | 659 / 1872 / 400 | 659 / 1872 / 400(그대로) |
| /hospital-board 직원 현황(회귀) | 659 / 1887 / 400 | 659 / 1887 / 400(그대로) |

스크린샷(`qa-shots/`, 400px 스크롤 시도 뒤): `f1-res-staff-before.png` · `f1-res-staff-after.png`(탭 고정 · 목록만 스크롤) · 회귀 `f1-res-cust-after.png` · `f1-hb-staff-after.png`.
정적 마크업 · 스크립트는 scratchpad(커밋 안 함). file:// 렌더라 토큰 · 글꼴 일부가 실물과 다르게 보인다(배치 · 스크롤 확인용).

## 돌린 시험(직렬)
- `npm --prefix scripts/frontend run check` → 통과 · node 286/286
- `scripts/test.sh --pure test_reservations_screen.py test_hospital_board_screen.py test_web_rules.py` → 57 passed

## 주의
- 실물(dev) 확인은 배포 뒤 QA 몫.
