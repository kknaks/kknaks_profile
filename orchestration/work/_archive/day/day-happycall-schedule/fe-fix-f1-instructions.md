# fe-fix-f1 — 예약 현황 오른쪽 「직원 현황」 탭 스크롤 안 됨 (dev 피드백 12-12)

## 증상 (사용자 dev 피드백)
https://day-dev.medisolveai.com/reservations 오른쪽 패널 「직원 현황」 탭 — 직원이 많으면 목록이 스크롤되지 않는다.
selector: `div#res-side-panel-staff > div > div.day-res-in`

## 코디가 본 원인 (확인하고 맞으면 고친다)
- `backend/day/templates/partials/reservations_parts.html:182~183` — 탭 패널 안에 `<div data-day-res-staff></div>`,
  `js/res-staff.js` 가 GET /hospital-board 조각의 `[data-day-hb-staff]` 를 그 안에 끼운다.
- 패널(`.day-res-side > .day-tab-panel`)은 flex column · min-height:0 이고 `.day-res-in` 은 flex:1 · overflow-y:auto 인데,
  사이의 `[data-day-res-staff]` 에 flex:1 · min-height:0(· flex column)이 없어 안쪽이 늘어나기만 한다.
- 「고객 현황」 탭 · 원내 현황 화면(/hospital-board) 직원 현황은 그대로여야 한다.

## 할 일
1. `[data-day-res-staff]` 및 끼운 조각 사이 감싸개 전부를 grep 해서 높이 사슬을 잇는다(CSS · 소스는 `backend/day/styles` · `backend/day/js`). `static/day.js` · 빌드 CSS 는 생성물 — 빌드 스크립트로 다시 만든다.
2. 확인: 로컬 스택 **켜지 않는다**(코디가 내려 둠 · KOS DEMO 공유). 대신 관련 프론트 시험 + 헤드리스로 정적 마크업(예약 현황 사이드 직원 탭에 직원 다수) 렌더해 스크롤 생기는지 스크린샷(전 · 후) 1장씩.
3. 회귀: 「고객 현황」 탭 · /hospital-board 직원 현황 스크롤 그대로.

## 산출
`orchestration/work/day-happycall-schedule/fe-fix-f1-report.md`(코디 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/`) — 원인 · 바꾼 파일 · 스크린샷 경로 · 돌린 시험. 끝나면 worker_done.

## 규칙
- 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` — backend 워커의 미커밋 시드 변경(scripts/seed_demo_board.py · backend/day/emr/kos/demo/* · dtos/demo_board.py · tests/scripts/*)이 있다. **건드리지 않는다.**
- commit · push · PR 금지. 시험은 관련만, 직렬로. 화면 문구 새로 만들지 않는다.
- 사용자 포트 · 프로세스 금지. 비밀값 출력 금지. 보고는 한국어.
