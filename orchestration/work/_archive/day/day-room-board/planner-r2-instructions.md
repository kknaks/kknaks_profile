# planner r2 — 검수 r1 FAIL 반영 + 사용자 결정 반영

앞 판: `spec-r1-report.md`(네 보고) · 검수 `review-doc-r1-report.md`(FAIL — 반드시 전문을 읽어라). 원 브리프 `day-room-board-spec-brief.md` 의 제약(§7)은 그대로다. 워크트리 · allowed_paths 같음 + 이번엔 `spec-001-login-session.md` · `spec-007-reservation-detail.md` 도 고친다.

## 1. F1 — origin/main 위로 rebase · 번호 다시 매기기
- `git fetch origin && git stash`(또는 diff 저장) → `origin/main`(#965 · #966 포함) 위로 미커밋 변경을 옮긴다. 커밋 · push 금지는 그대로 — 브랜치 기준만 origin/main 최신으로(`git reset --keep` 등 · 방법은 네가 고르되 변경 유실 금지).
- SPEC-002: 개정 ㉛ · 규칙 41(자동 완료) · 규칙 42(방별 순 칸) · OQ-108~ (main 최댓값 다음) — 본문 참조 전부 · SPEC-003 · log.md 참조까지. X1~X16 · SPEC-003 번호는 그대로.
- OQ ID 중복은 lint 가 못 잡는다 — `grep -n "^| OQ-" ` 로 직접 중복 0 확인해 보고.

## 2. W1~W8 · OQ-100 — 검수 「고칠 방향」대로 전부 반영
- W1 판정 위치 = 같은 회차 transaction 에서 `outbox.confirm` · `follow_room_assign` 이 쌓은 뒤 commit 직전 · 인수조건 테스트 1건.
- W2 「영영 pending」 → 「`outbox_token_wait_seconds`(1800초) 뒤 failed · 그 방문 뒤 pending 쓰기도 failed」.
- W3 · W4 · W5 · W6 · W7 · W8 · 표 3번 행(OQ-100 에 [귀가 대기] 같이 failed 경우 한 줄) — 검수 리포트 그대로.

## 3. 사용자 결정 (2026-11-25 · 되묻지 마라 · 각 줄 근거 「사용자 2026-11-25」)
1. **토큰(옛 OQ-99) 닫음 = ⓐ 병원 시스템 계정 토큰.** 자동 완료 op = 시스템 계정 직원 발신 → Redis 시스템 토큰(SPEC-001 규칙 9 · 401 이면 규칙 9 ⓑ)으로 보낸다(W3 경로를 규칙에). **SPEC-001 규칙 4 에 예외 한 줄 개정**(자동 완료 쓰기만). 데모 실물 1회 확인은 OQ-101 류로 남김.
2. **OQ-51 · 옛 OQ-105 ⓐ 닫음** — 상담 대기 · 상담 진행 방문(방 있음)의 방도 방 옮기기 목록 「배정됨」에 센다(`ROOM_TAKEN_STEPS` 에 두 단계 더함). 사용자: 「방배정이 되어있는데 방이 사용중이 아니라고?」. U-15 · 규칙 · X6 · X7 · OQ-51 줄 고침(옛 문장 취소선). 이 변경이 방 옮기기 · 점유 이동 · hold 다른 판정(`room_move_block` 등)에 번지는 곳이 있으면 X 표에 행 추가.
3. **옛 OQ-105 ⓑ 닫음** — 점유 이동으로 잡아 둔 방(고객은 다른 방에서 시술 중)의 방별 순 칸 = 빈 방이 아니라 글자 **「{옮겨 간 방 이름} 시술 중에서 이동 진행중입니다」**(사용자 글자 그대로 · `{}` 자리 = 그 고객이 지금 있는 카드 방 이름). U-17 에 ④ 분기로 · `roomView` 에 kind 추가 · 웹 · 앱 같게(SPEC-003 U-23). 그 칸에 다른 ②/③ 카드도 있으면 쌓는 순서 기본값을 정해 적어라. 점 · 아이콘 · 다른 글자는 덧붙이지 마라(모양은 기존 `empty_state` 자리에 이 글자 — 아이콘 유무는 OQ + 기본값 「아이콘 없음 · 글자만」).
4. **옛 OQ-108 닫음 = 이번에 고침** — 예약 상세 「방 배정 있음」 판정을 판과 같게 「취소 아님」(완료 포함)으로. **SPEC-007 개정**(W5: 상담 대기 방문만 해당 · 범위 문구 좁힘).

## 4. 검증 · 보고
- lint `--strict` products/day ERROR 0 · OQ ID 중복 0.
- 리포트 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/spec-r2-report.md` — F1 · W1~W8 · OQ-100 · 결정 1~4 각각 어디에 들어갔나 표 + 새 번호 대응표(옛 → 새).
- 완료 보고는 원 브리프 §9 그대로(두 채널).
