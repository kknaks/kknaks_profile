# backend 2판 — 원내 현황 서버(WP-4 · WP-5 · WP-7 서버 · WP-8 서버) · Delivery #335 확장

같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(브랜치 `kknaksss/day-room-settings` · PR #336 · HEAD `1d527c15` 위 미커밋 0). 화면(templates · static · styles · 화면 라우터 · menu)은 frontend 몫.

## 기준
- 스펙 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-011-hospital-board.md`(고침 1 · `6c650e1d`) 전체 + 000 개정 ⑩(staff_away · migration 0042) · 002 개정 ㊳ · 006 개정 ⑲ · 007 고침 14.
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/survey-board-impl-report.md`(원천 칸 · 구현 표면 §8).
- 시안 `.../day-room-board/design/hospital-board-v2.html` + `hb-journey.js`(규칙 `attached` · `activity` 가 데이터 조건의 그림판).
- Delivery #335(넓힌 판) Acceptance.

## 할 것
1. **WP-4**: migration 0042 `staff_away`(스펙 칸 · 부분 유일 인덱스) · 모델.
2. **WP-5**: 원내 현황 조회(도면 · 방 칸 고객 · 방에 붙은 직원 · 직원 탭 · 상세 탭 · 오늘 받는 시술) · 자리 비움 / 복귀 쓰기(지난 열린 행 닫기 · 상담 중 · 시술 중 막힘) · board_events 신호 · 권한 `board`.
3. **WP-7 서버**: 예약 현황 원내 현황 = 고객 탭 데이터(칩 건수 · 금액 3줄 상담 대기부터 = `AMOUNT_STAGES` 바꿈 · 관리실 · 원장 · n분 · 성명) — 순서는 지금 그대로.
4. **WP-8 서버**: 방 고르기 공통 데이터(구역별 · 구역 안 `sort_order` · 사용 수/정원 · 처음 구역 = 방문 구역) — 예약 상세 관리실 · 시술 현황 이동 · 점유 이동 셋이 같이 씀.
5. **frontend 계약**: 서비스 · 조회 · DTO 목록을 리포트 §계약에.

## 하지 말 것
커밋 · push · PR 금지(코디가 한다). 화면 파일 금지. 스택 · KOS 실제 쓰기 · 사용자 포트 금지. 전체 check.sh 금지(관련 시험만).

## 검증 · 보고
관련 시험 · ruff · mypy 1회씩. 리포트 `be-hb-1-report.md`(같은 폴더) · 보고는 처음 브리프 §9 두 명령(subject 「backend 완료: 원내 현황 서버」).
