# 2루프 1 — frontend 결과 보고 (L2 · L3)

## 상태: done (미커밋 · base `origin/dev` 712eecd2)

## L2 우클릭 [동행 추가] → 하위 메뉴
- `templates/partials/reservations_dialogs.html` 우클릭 메뉴: [동행 추가] 줄에 `aria-haspopup` · `aria-expanded` · 메뉴 안 하위 칸 `[data-day-res-ctx-sub]`(메뉴 안이라 바깥 누르기 닫힘 판정 그대로).
- 새 `templates/partials/reservations_ctx_companions.html`: 후보 체크 목록(모달 「동행」 줄과 같은 꼴 · 국적 흐림 · 지금 묶인 사람 체크) · 빈 목록 「같은 시간 예약 없음」 · [취소] · [저장](후보 있을 때) — 글자 = 모달 글자 그대로. 폼 = 모달과 같은 `PUT /reservations/companions/group`(visit_id + mate_visit_ids · 묶음 통째) · `hx-swap="none"` · 다른 묶음 체크 = 그 묶음 전체(day.js 공용 그대로).
- `routers/reservation_detail.py` 새 `GET /reservations/visits/{visit_id}/companions`(코디 지시 — 화면 라우트 = frontend): 예약 보기 + **동행 edit 권한**(없으면 403) → backend `reservation_detail.companion_candidates(...)` → 위 조각.
- `static/day.js`: 하위 메뉴 열기 = [동행 추가] 호버 또는 누름(메뉴 그대로) · 조각 받기(같은 카드면 다시 안 받음) · 그 줄 높이에 · 화면 오른쪽 넘치면 왼쪽(`is-left`) · 다른 줄 호버 = 닫힘 · [취소] = 메뉴 닫힘 · 저장 성공 = 메뉴 닫고 **표 다시 받기**(동행 띠) · 알림 = 서버 `day:res-saved`(「동행 n명으로 묶었어요」) 그대로. 우클릭으로 모달 여는 옛 길(`resCompanionOpen`) 지움 — **모달 「동행」 줄 자체는 그대로**.
- `styles/app.css` `.day-res-ctx__sub` · `.is-left`(위치 · 간격만) · `static/day.css` 재빌드.
## L3 원내 현황 카드 → 표 카드
- `static/day.js`: `[data-day-res-in-card]` 누르기 → 표가 오늘이면 바로 · 아니면 오늘로 바꾸고(`resPick`) 표 조각 들어온 뒤(`resInit` 배치 · 필터 뒤) → 그 카드 `scrollIntoView` 가로 · 세로 가운데 + 선택 테두리 `is-sel` 잠깐(1.6초 뒤 `resSelMark` 로 열린 상세 기준 복원 · 옮기기 점선 아님) · 상세 모달 안 엶 · 필터로 흐린 카드(`is-filter` 표의 `is-match` 아님) = 움직이지 않음 · 글자 없음.

## 검증
- 화면 pytest: 새 `test_reservation_loop2_screen.py` 4(메뉴 자리 · 후보 조각 + 같은 API · 빈 목록 글자 · 동행 권한 없으면 403) + detail · book · reservations_screen · fix2 = **57 passed**(1회 — 첫 실행에서 내 정규식 1 · JS 고정본 1 실패 → 고침).
- JS 고정본 `scripts/frontend/tests/fixtures/reservations-page.html` = 메뉴 마크업이 바뀌어 문서대로 `DAY_UPDATE_FIXTURES=1` 로 다시 씀(손 편집 없음).
- JS 154/154(처음 1 실패 = 테스트 도구가 「마지막 인라인 htmx:afterRequest 리스너」를 잡아서 — 내 저장 리스너를 이름 함수로 바꿔 해결) · Prettier · ESLint · Stylelint · CSS 재빌드 + `--check`.
- `bash scripts/check.sh` 1차 = tests 3 실패(3454 passed) — 모두 내 변경: 조각의 CSS 없는 클래스 `day-res-ctx__form`(test_web_rules) · day.js 의 `swap: "innerHTML"` 글자(test_web_rules · test_board_page_chart_photos 공용 규칙) → 클래스 빼고 swap 지정 지움(htmx 기본 = 안 갈아 끼움). **2차 = 전체 통과**(evidence `.local/checks/20261201-001435-19085`).
- 로컬 스택 · KOS · 공용 계정 안 씀. 브라우저 눈 확인 = 코디 dev 확인 몫.
- 참고: `scripts/frontend/node_modules` = `scripts/check.sh` 가 1차 실행 때 lock 그대로 설치한 실제 폴더(gitignore) — 그대로 둠.
