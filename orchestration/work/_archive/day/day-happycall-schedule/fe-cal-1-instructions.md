# fe-cal-1 — 스케줄 조회 「캘린더 | 직무별」 탭 · 보기 전용 캘린더 구현 (사용자 승인 12-12 · 배포까지)

## 정본 = 시안 (되묻지 않음)
- 시안: 코디 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/`
  (schedule.js 의 `calHtml` · `RANK_IC` · `rankIcon` · `rankOf` · `S.view` · 오늘 포커스 / schedule.css 끝 `sc-cal*`) ·
  `STAFF-SCHEDULE.md` §3-1 캘린더 보기 · 리포트 `design-cal-1-report.md` · `design-cal-2-report.md` · 스크린샷 `qa-shots/cal2-*.png`.
- 시안 JS 를 옮겨 붙이지 말고 dev 코드 구조(`backend/day/js/schedule.js` · `templates/schedule.html` · `styles/schedule.css`)에 맞춰 넣는다. `static/day.js` · `day.css` 는 생성물 — 빌드 스크립트로.

## 화면 규칙 (확정)
1. 스케줄 조회 헤더 `day-page-head__right`(`data-sc-head-right`) 「확정」 칩 **왼쪽**에 탭 「캘린더 | 직무별」(기준판 `.day-seg`). 조회에만 · 등록에는 없음 · 수정 중에는 탭 없음.
2. **기본 탭 = 캘린더.** 직무별 = 지금 화면 그대로.
3. 캘린더 = 월 달력 · **월요일 시작** · 토 파랑 · 일 빨강. 칸 = 날짜 + 직무 묶음(원장 · 실장 · 코디 · 간호 · 관리 — 지금 팀 순서) · 묶음 머리 「원장 4」(출근 수) · 이름 ` | ` 나열 **한 줄 3명**.
4. 출근 셈 = 지금 출근 인원 · 상세와 **같은 함수/같은 셈**(휴무 · 대체 휴무 · 휴가 뺌 · 빈 칸 = 휴무 처리 규칙은 dev 현재 규칙 그대로 따름 — 시안과 다르면 dev 규칙 우선하고 보고).
5. 직급 아이콘(기존 `templates/icons.html` 아이콘): 대표원장 · 총괄원장 = `star` · 총괄실장 · 팀장 = `users` · 부팀장 = `user-round` · 평직원 없음. 판정 원천 = 이미 있는 payload `rank` / `badge`(`presentation/schedule.py` · `policies.schedule.staff_badge`) — 새로 짓지 않는다.
6. 반차 점(8px · 근무 유형 묶음 글자 색 토큰 — 오전 반차류 보라 · 오후 반차류 노랑). 
7. **호버**: 아이콘 = 직급 글자 · 점 = 그 사람 그날 근무 유형 이름(뱃지 글자). 기준판 `data-tip` 툴팁 그대로.
8. 칸 넘침 = 칸 높이 늘림 · 본문 세로 스크롤 · 요일 머리 sticky.
9. **열면 오늘 날짜 포커스**: 오늘이 그 달이면 오늘 칸이 보이게 스크롤 + 기준판 오늘 표시(`day-res-cal__day is-today` 꼴). 병원 현지 날짜.
10. 보기 전용: 칸 클릭 = 오른쪽 「상세」(그날) 열기만 · 칠하기 · 팝오버 없음. **[수정] = 어느 탭에서든 잔디 수정 중**(캘린더면 직무별로 바뀌며 수정 중).
11. 빈 달(근무표 없음) = 지금 빈 상태 그대로.
12. 화면 새 문구 = 「캘린더」 · 「직무별」만.

## 확인
- 관련 프론트 시험 추가(탭 기본값 · 셈 = 상세 셈 · 3명 줄바꿈 · 아이콘 매핑 · [수정] 전환) + 기존 시험 · `npm check` · 관련 pytest. **직렬로.**
- 로컬 스택은 코디가 내려 두었다 — 켜지 않는다. 헤드리스로 화면 확인이 필요하면 코디에게 ask(코디가 스택을 띄워 준다).
- 코드 워크트리에 미커밋 변경(F1 res-board.css · day.css · 시드 스크립트)이 있다 — **지우거나 되돌리지 않는다**(같이 PR 나감). day.css 는 다시 빌드해도 F1 이 들어가 있어야 한다.

## 산출
`orchestration/work/day-happycall-schedule/fe-cal-1-report.md`(코디 워크트리) — 바꾼 파일 · 시안과 다른 점 · 돌린 시험. 끝나면 worker_done.

## 규칙
commit · push · PR 금지. 사용자 포트 · 프로세스 금지. 비밀값 출력 금지. 보고는 한국어.
