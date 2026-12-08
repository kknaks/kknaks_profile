# designer 3차 — 고객 탭 = 기존 예약 현황 원내 현황 디자인 그대로 + 칸만 더함 (사용자 12-07)

사용자: 「필터도 있어야 하고 지금 디자인이 너무 이상한데 우리 기존 거랑 다르다」.

고객 탭(S2 · S2b · S3 상세의 고객 카드)을 **기존 예약 현황 원내 현황 그대로** 다시 짠다:
- 위 칩 필터 줄 = 기존 `day-res-cats` · `day-res-chip`(「전체」 · 「접수」 · 「상담」 · 「시술」 · 「귀가 대기」 · 전체 = 검정 is-on · 꺾쇠) — 사용자 캡처 `design/ref-inhouse-chips.png` 와 같게. 칩 누르면 그 묶음만(전체 = 전부). 기획의 묶음 머리(「귀가 대기 2」 등)는 **없앤다**.
- 카드 = 기존 `day-res-in-card`(`inhouse_card` — CENTURION_DAY `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings/backend/day/templates/partials/reservations_parts.html` 의 클래스 · 구조 · 배지(수납 필요 / 수납 완료) · 상태 글자 · 금액 줄 그대로). 기준판 `reference/2026-12-03-day-design/pages/reservation/` 쪽 원내 현황 탭 시안이 있으면 그것이 정본.
- **더하는 칸만**(기획에만 있는 것): 관리실 이름(방 없으면 「데스크」 대신 접수대기 방 이름) · 원장 이름(실장 옆) · 상태 지난 시간 `n분` · 성명(외국 이름). 기존 카드 줄 구조 안에 끼워 넣고 새 부품 · 새 박스 만들지 마라.
- 직원 탭 · 도면은 그대로.
장면 다시 캡처(S2 · S2b · S3) · 기존 예약 현황 원내 현황 탭 캡처와 나란히 비교 이미지 `design/hospital-board-v2-S2-compare.png` · 리포트 `design-36-report.md` · 보고는 처음 브리프 두 명령(subject 「designer 3차 완료: 고객 탭 기존 디자인」).
