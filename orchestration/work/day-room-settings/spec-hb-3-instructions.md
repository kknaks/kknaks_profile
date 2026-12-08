# planner — 원내 현황 12-08 실물 피드백 스펙 반영(PR mediness#980 에 얹기 · 머지 금지)

같은 워크트리 `mediness-mediness/day-room-settings-spec`. 기준 = 결정 `_RESUME.md` §2 12-08 행 + 아래 지시서 셋(같은 폴더):
- `hb-fix-1-instructions.md`(직원 방 [직무] 이름 · 방 칸 어디든 상세 · 전체 호출 안 보임 · 직원 탭 2줄 이름 · 위치 / [상태] 시간 · 근무 중 없음 · 위치 규칙 · 방 칸 블록 순서)
- `hb-fix-2-instructions.md`(고객 카드 3벌 — 방 상세 = 방 줄 없음 · 고객 탭 = 예약 현황 원내 현황 = 이름 | 국적 · 배지 / 영문 / 방 / 상담 · 금액)
- `hb-fix-3-instructions.md`(고객 탭 칩 순서 · 숫자 없음 · 정렬 뒤집기 · 수납 필요 먼저 없앰 · 방 누르면 사이드만 · 카드 → 방 포커스 · **시술 현황 구역 칩** · 방 고르기 팝오버 정렬 · 위로 열림 뒤집기 · 시안 `design/v59/room-pick.html`)
닿는 곳 전수 grep: spec-011 · 006(예약 현황 원내 현황 탭 칩 · 정렬 · 카드) · 007(관리실 선택 팝오버) · 002(시술 현황 판 구역 칩 · 이동 · 점유 이동 팝오버). 앞 정의와 충돌하면 고치고 고침 번호 붙이기. 화면 글자 = 지시서 글자만.
lint `--strict` products/day ERROR 0 → 커밋 · push(PR #980). 리포트 `spec-hb-3-report.md` · 보고 처음 브리프 §9 두 명령(subject 「planner 완료: 12-08 피드백 스펙」).
