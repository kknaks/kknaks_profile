# 관리 — 직원 스케줄 시안(최종 · 2026-12-07 사용자 확인)

- 실제 코드에서 뜬 화면이 아니다. 기준판 셸(레일 · 헤더)과 예약 현황 판 부품(`day-res-sched` · `day-res-col-head` · `day-res-times` · `day-res-side`)으로 그린 **시안**이다. 레일에 「관리」 한 칸을 더했다(`aria-current`). 작업: `orchestration/work/day-staff-schedule/`.
- 한 페이지 · 두 보기(머리 오른쪽 끝 `출근 기준 | 휴무 기준`) — 같은 데이터, 출근 = 전체 − 휴무.
  - **출근 기준(스케줄)** = 근무표(직원 × 날짜). 당일 · 일부 수정. 칸을 누르면 오른쪽 「출근 현황」 위 = 그날 직무별 출근자, 아래 = 그 사람 그날 근무 바꾸기.
  - **휴무 기준** = 월 달력. 한 달 휴무를 키보드로 짜기(직군 줄 입력칸 → 사람 목록 → 이유 하위 메뉴).
- 데이터: `manage-schedule-data.js`(가짜 · 커밋) 위에 `manage-schedule-data.real.js`(명동점 12월 실제 · KOS 계정 이름 · **.gitignore — 커밋 금지**)가 있으면 그걸 쓴다.
- 주소 `#S4-off` 처럼 장면 · 보기를 고를 수 있다.

| 장면 | 파일 | 상태 |
|---|---|---|
| S1 | [manage-schedule-s1](manage-schedule-s1.html) | 새 달(2027-01) 빈 스케줄 — 출근 기준 |
| S2 | [manage-schedule-s2](manage-schedule-s2.html) | 휴무 기준 · 01-05 실장 줄 직원 목록 열림 |
| S3 | [manage-schedule-s3](manage-schedule-s3.html) | 휴무 기준 · 01-12 원장 한 사람 → 이유 하위 메뉴(오후복반) |
| S4 | [manage-schedule-s4](manage-schedule-s4.html) | 12월 근무표 · 12-09 한 칸 고름(출근 현황 + 근무 바꾸기). `#S4-off` = 같은 달 휴무 기준 |
| S5 | [manage-schedule-s5](manage-schedule-s5.html) | 엑셀 올리기 미리보기 — 명단 밖 이름 1 · 휴일종류 밖 메모 1 · 취소 / 적용 |
