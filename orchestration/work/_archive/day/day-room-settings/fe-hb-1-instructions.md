# frontend 2판 — 원내 현황 화면 · 고객 탭 교체 · 방 고르기 팝오버(WP-6 · WP-7 화면 · WP-8 화면) · Delivery #335 v2

같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(PR #336). backend 가 서버 쪽을 미커밋으로 남겼다 — **backend 파일은 고치지 마라**(모자라면 질문).

## 기준
- 스펙 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-011-hospital-board.md` + 006 개정 ⑲ · 007 고침 14 · 002 개정 ㊳.
- **시안(화면 정본)** `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/design/hospital-board-v2.html`(#S1 ~ #S6 · #S2b · #S3 · #S3b) + `design/hb-journey.js` — 구조 · 글자 · 부품 그대로. 방 고르기 팝오버 = 스펙 「방 고르기 팝오버 — 공통」(구역 탭 · n/m · 사용 가능/불가 · 아래 버튼).
- backend 계약 `.../day-room-board/be-hb-1-report.md` §3 · §4.
- 기준판 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/reference/2026-12-03-day-design/`(셸 · 부품 · 예약 현황 오른쪽 패널).

## 할 것
1. **원내 현황 화면**(메뉴 「현황」 원내 현황 탭 · 경로 · 권한 `board`): 구역 탭 · 도면(칸 폭 하한 128 · 도면 상자만 가로 스크롤 · 트윈 2칸) · 방 칸(고객 블록 · 붙은 직원 `[직무] 이름` · 빈 관리실 · 점유 중 · 접수대기 · 직원 방) · 오른쪽 사이드 탭 「직원 · 고객」 + 방 누르면 「상세」 탭(사이드 전체 높이 · 다른 탭/닫기면 사라짐) · 직원 탭 자리 비움 / 복귀 · SSE 갱신.
2. **고객 탭 = 예약 현황 오른쪽 원내 현황 교체**(같은 조각 하나 · 칩 건수 · 이름 옆 영문 성명 · 관리실/국적 · n분 · 금액 3줄 · 수납 완료 배지 없음).
3. **방 고르기 팝오버 공통** — 예약 상세 「관리실 선택」 · 시술 현황 「이동」 · 「점유 이동」 셋을 같은 부품으로.
4. 앱은 건드리지 않음(OQ-HB-14).

## 하지 말 것
커밋 · push 금지. 스택 켜고 끄기 금지(사용자가 11240 으로 보고 있을 수 있음 — 렌더 확인이 필요하면 네가 따로 띄운 포트만 · 끝나면 내림 · KOS 시스템 계정 자리 주의). 전체 check.sh 금지.

## 검증 · 보고
관련 화면 시험 · node 시험 · eslint · stylelint · CSS 빌드 1회씩. 리포트 `fe-hb-1-report.md`(장면 ↔ 템플릿 · JS 대응 · 시안과 다른 곳) · 보고는 처음 브리프 §9 두 명령(subject 「frontend 완료: 원내 현황 화면」).
