# [researcher · 문서] 문서 고침 — 문서 검수 1 FAIL F1 ~ F3 · WARN W1 ~ W9

같은 문서 2개(`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-02-day-write-principles/`)만 고친다 · 커밋 금지. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-docs-1-report.md` — 표의 「맞는 값」 그대로 + 코디 결정:
- **F1** 공지 P3 키 = 「병원 안에서 한 번만 · 저장마다 새 키(UUID 권장) · 같은 키를 다른 예약에 쓰면 409 `idempotency_conflict`」(backend 가 코드를 그렇게 고치는 중 — 고침 6).
- **F2** 안내 §2.1 순서표를 코드 순서로 · ext 는 방문 잠금 안 잡음 · 현황판은 잠금이 먼저.
- **F3** `blocked` = `_block_later` · 600초 = `decide_stale`.
- **W4 폴링 간격 = 코디 결정**: 「1초 간격 · 최대 180초(그 뒤 `unknown_timeout` 으로 끝남)」 — 앱과 같은 값.
- **W1 ~ W3 · W5 ~ W9** 리포트 「맞는 값」 그대로(W7 잠금 순서 = 병원 → 순서 키 → (방문) → 행 · 「이 순서를 어기면 교착」 한 줄).
완료 보고 두 채널(subject 「researcher 완료: 문서 고침」).
