# fe-cal-1 — 스케줄 조회 「캘린더 | 직무별」 탭 · 보기 전용 캘린더 결과 보고

## 상태: done(커밋 없음 · F1 · 시드 미커밋 변경 그대로 · 로컬 스택 안 켬)

## 바꾼 파일
| 파일 | 내용 |
|---|---|
| `backend/day/js/schedule.js` | `SC_VIEWS` · `SC_RANK_IC`(Map: 직무 뱃지 → 아이콘 이름) · `todayIso`(병원 현지 `Asia/Seoul` = 기존 `SC_ZONE`) · 상태 `S.view`(기본 `"cal"`) · `viewTabs`(「확정」 칩 왼쪽 `.day-seg`) · 캘린더 `isCal` · `calWorkers` · `calLines` · `rankIcon` · `halfDot` · `calName` · `calGroup` · `calDay` · `calNode` · `focusToday` · `renderPanels` 분기(`sc-main--cal`) · 누름: `[data-sc-view]` 전환 · `[data-sc-cal-date]` = 상세만 · `[data-sc-vedit]` = `S.view = "job"` + 수정 중 · 키 Enter/Space = 상세 |
| `backend/day/templates/schedule.html` | `<template data-sc-rank-icons>` — `icon('star'|'users'|'user-round', 12, 'brand')` 를 서버가 그려 두고 JS 가 복제(JS 에 SVG 경로 없음 · 조회 페이지에만) |
| `backend/day/styles/schedule.css` | 끝에 `sc-cal*`(시안 규칙 그대로 · 한 줄 한 선언 꼴 · 토큰만 · 새 색 0) |
| `backend/day/static/day.js` · `day.css` | 빌드(616.3KB · 267.1KB) — `day.css` 에 F1 `[data-day-res-staff]` 규칙 남아 있음 확인 |
| `scripts/frontend/tests/schedule-calendar.test.mjs` | 새 jsdom 시험 6개(진짜 day.js · 가짜 조회 JSON) |
| `backend/tests/day/web/test_schedule_screen.py` | 조회 페이지 아이콘 template 3종(12px · brand) · 등록 페이지엔 없음 |
| `backend/tests/architecture/schedule_copy.py` | 새 글자 근거: 캘린더 · 직무별(시안 schedule.js:272) · 대표원장 · 총괄원장 · 팀장 · 부팀장(시안 RANK_IC 432~436 · 서버 뱃지) |

## 화면 규칙 대응
1. 탭 = 조회 보기 · 확정본 있을 때만 · 「확정」 칩 왼쪽 · 수정 중 없음 · 등록 없음.
2. 기본 = 캘린더(주소 · 달 이동은 새 페이지라 늘 캘린더). 직무별 = 지금 잔디 그대로.
3. 월요일 시작 · 토 파랑 · 일 빨강 · 칸 = 날짜 + 팀 묶음(D.panels 순서) · 머리 「원장 4」 · ` | ` 한 줄 3명.
4. 셈 = 상세와 같은 `works(valueAt())`(dev 규칙: 쉼 뺌 · 조회 빈 칸(null) = 휴무 → 안 셈 · 반차 포함). **시안과 다른 점**: 시안은 빈 칸 = 종일로 셈 — dev 규칙(계약 re1 D6) 우선.
5. 아이콘 = 서버 `badge`(policies.schedule.staff_badge) 글자로 판정: 대표원장 · 총괄원장 → star · 총괄실장 · 팀장 → users · 부팀장 → user-round · 그 밖 없음. payload `rank` 는 안 씀(badge 가 rank + 역할을 이미 합친 값).
6. 반차 점 8px · 근무 유형 묶음(`group` half_am → `--ms-purple` · half_pm → `--ms-yellow`) — 복지 반차도 묶음 따라.
7. 호버(기준판 `data-tip` · G3): 아이콘 = 직급 글자 · 점 = 그 사람 그날 근무 유형 **이름**(`t.name` = 상세 뱃지 글자와 같음). 시안의 「뱃지 글자 오후복반」은 시안 가짜 값 — dev 상세 뱃지는 유형 이름이라 그것을 따름.
8. 주 줄 최소 96px · 내용만큼 늘어남 · `.sc-main` 만 세로 스크롤 · 요일 머리 sticky.
9. 오늘(병원 현지) 칸 = `sc-cal__date day-res-cal__day is-today is-on` · 열 때 안 보이면 요일 머리 아래 가운데로 스크롤 · 다른 달 = 맨 위.
10. 보기 전용: 칸 누름 · Enter/Space = 상세만(`is-col` 바탕) · 칠하기 · 팝오버 없음 · [수정] = 직무별로 바뀌며 수정 중 · [취소] 뒤 직무별 그대로.
11. 빈 달 = 지금 빈 상태 그대로(탭도 없음 — 「확정」 칩이 없는 달이라 탭 자리도 없음으로 둠).
12. 새 화면 글자 = 캘린더 · 직무별뿐(직급 글자는 서버 뱃지 값 · 툴팁).

## 돌린 시험(직렬)
- `node --test tests/schedule-calendar.test.mjs` → 6/6(기본 탭 · 칩 왼쪽 · 월 시작 35칸 · 오늘 = 서울 날짜(UTC 12-17 15:30 → 12-18) · 묶음 셈 = 상세 셈(쉼 · null 뺌) · 3명 줄바꿈 [3,1] · 아이콘 매핑 · 반차 점 · 탭 전환 · Enter 상세 · [수정] 전환 · [취소])
- `npm --prefix scripts/frontend run check` → 통과 · node 292/292
- `scripts/test.sh --pure backend/tests/day/web test_web_rules test_screen_copy` → 592 passed · ruff check/format 통과

## 헤드리스 확인(스택 없이 · scratchpad 가짜 서버 = 시험 fixture 앱 + 조회 JSON 만 큰 가짜 5팀 24명 · 1440×900)
- 오늘 2026-12-12 칸 `is-today is-on` · 처음부터 보임(scrollTop 0) · 요일 머리 sticky · JS 오류 0
- 줄당 최대 3명 · 아이콘 204 · 점 83(8×8 · 노랑 rgb(253,148,0))
- 호버: 아이콘 → 「총괄원장」 · 점 → 「오전 반차」
- 12-12 칸 누름 → 상세: 원장 4/4 · 실장 6/6 · 코디 1/1 · 간호 4/4 · 관리 1/1 · 총원 16/16(캘린더 = 상세)
- [수정](캘린더에서) → 탭 없음 · 잔디 · [저장] 있음
- 스크린샷 `qa-shots/`: `fecal-today.png` · `fecal-tip-icon.png` · `fecal-tip-dot.png` · `fecal-detail.png` · `fecal-job.png` · `fecal-edit-from-cal.png`

## 주의 · 확인 거리
1. **줄 넘침(최악)**: 한 줄 세 명 모두 아이콘 + 반차 점이면 1440 폭(칸 ≈155px)에서 끝이 몇 px 칸 밖으로 나간다(가짜 데이터 한 달 줄 7개). 규칙이 「한 줄 3명」 고정이라 줄바꿈 · 말줄임을 짓지 않았다 — 필요하면 사용자 결정.
2. 오늘 기준 시간대 = 기존 `SC_ZONE`(Asia/Seoul) — 병원별 시간대 값은 payload 에 없음.
3. 총괄원장 = star 는 design-cal-2 의 코디 기본값 그대로.
4. 실물(dev)은 배포 뒤 QA.
