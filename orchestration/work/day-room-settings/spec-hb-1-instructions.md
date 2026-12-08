# planner — 원내 현황 스펙(같은 PR #980) · DAY-SPEC-011 또는 010 확장

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec`(브랜치 `kknaksss/day-room-settings-spec` · PR mediness#980 · 커밋 · push 는 이번엔 해도 된다 — PR #980 에 얹는다 · 머지 금지).

## 기준(먼저 읽기)
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/_RESUME.md` §2 — **2026-12-07 ~ 12-08 의 원내 현황 행 전부**(방 칸 고객 블록 규칙 · 방 칸 직원 = 지금 방에 붙은 사람 · 호출 배지 방 칸 없음 · 트윈 가로 2칸 · 칸 폭 하한 128 · 도면 가로 스크롤 · 방 상세 = 사이드 「상세」 탭(고객 · 상담 · 시술(오늘 받는 것) · 직원 카드 · 제목 카드 밖 · 시각 로그 없음) · 고객 탭 = 예약 현황 원내 현황 갈아 끼움(칩 건수 · 금액 3줄 상담 대기부터 · 수납 완료 배지 뺌 · 영문 성명 이름 옆) · 자리 비움 · 출근 = 전원 출근 가정 · 정원 = 관리실 목록 사용 중/정원 표시 · N1 ~ N13 처분).
- 구현 가능성 조사 `.../day-room-board/survey-board-impl-report.md`(원천 칸 · 구현 표면 · N1 ~ N13).
- 시안(화면 정본) `.../day-room-board/design/hospital-board-v2.html`(#S1 ~ #S6 · #S2b · #S3 · #S3b) + `design/hb-journey.js` · 비교 `design/customer-card-compare.html`(③ 제안 열 = 시안). 화면 글자 = 시안 글자 · 없는 글자 짓지 마라.
- 앞서 쓴 SPEC-010 · 000 ⑨ 와 같은 관례. 원내 현황이 기존 스펙(006 예약 현황 원내 현황 탭 · 007 관리실 목록 · 002 board_events)에 닿는 곳 전수 grep.

## 할 것
1. 원내 현황 스펙(새 번호 또는 010 에 절 추가 — 관례대로 판단 · 보고) : 화면 구역 · 장면 · 데이터 원천(칸) · 규칙(방 칸 · 직원 · 고객 탭 · 상세 탭 · 직원 탭 · 자리 비움) · 실시간 갱신 · 권한(`board`) · 새 저장 = 자리 비움 표(칸 · 쓰기 경로 — 조사 §6-1 안 A 기준) · migration.
2. 닿는 스펙 개정: 006(예약 현황 오른쪽 원내 현황 탭 교체 · 금액 단계 · 칩 건수 · 순서 그대로) · 007(관리실 목록 사용 중/정원 표시) · 000(자리 비움 표).
3. 열린 것은 OQ(기본값). lint `--strict` products/day ERROR 0 → 커밋 · push(PR #980).
4. 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/spec-hb-1-report.md` — 변경 · grep 표 · OQ · 시안과 다른 곳. 처음 브리프 §9 두 명령(subject 「planner 완료: 원내 현황 스펙」).

## 추가(사용자 확정) — 방 고르기 팝오버(예약 상세 「관리실 선택」 · 시술 현황 「이동」 · 「점유 이동」) 공통
지금 꼴 = `design/ref-room-select-now.png`(「빈 방 32개」 · 방 이름 · 비어 있음).
바꿀 꼴:
```
(구역이 2개 이상일 때만) [구역명 | 구역명 | …]   ← 탭
-------------------------------------------------
시술실1        n/m   사용 가능
시술실2        m/m   사용 불가
```
- 구역 1개면 탭 없이 목록만.
- 목록 = 혼합 타입 + 타입 없는 방(지금 조건) · 그 구역 방만.
- 줄 = 방 이름 · `사용 수/정원`(정원 = `room.capacity` · 비면 1) · 정원 미만 = 「사용 가능」 · 다 참 = 「사용 불가」(누를 수는 있게 할지 막을지 = OQ · 기본 = 막지 않음 · 앞 결정 「정원 = 표시만」).
- 처음 열린 탭 = 그 방문의 구역(접수 → 현재 → 예약 구역).
- 시술 현황 이동 · 점유 이동도 구역별로(지금은 병원 방 전체가 한 줄 — 바뀜).
스펙: 007(관리실 목록) · 002(방 옮기기 · 점유 이동 U-15) 개정 + 원내 현황 스펙에 공통 팝오버 규칙.
- 시술 현황 방 옮기기 팝오버 지금 꼴 = `design/ref-room-move-now.png` — 구역이 섞여 순서가 엉킴(QA방 · VIP실 · A-룸2 · 상담실2 …: `sort_order` 가 구역 안 1..N 인데 병원 전체로 정렬 · OQ-RS-15). 바꿀 꼴 = 위 공통 팝오버(구역 탭 · 그 구역 안 `sort_order` 순 · n/m · 사용 가능/불가) + 아래 버튼 [점유 이동] [이동] 그대로.
