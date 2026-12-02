# [planner] SPEC 고침 — DAY-SPEC-008 U-1 목록 범위(사용자 12-02 (가))

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(PR #977 draft · 머지 금지). `products/day/20-spec/spec-008*.md` 에 개정 한 줄:
- U-1 「든 것」 = 「요청됨」 전부 **+ 확정 스레드 중 링키 쪽 안 읽은 새 글(댓글)이 있는 것**(상태는 확정 그대로 · 병원이 열어 읽으면 빠짐 · 빨간 점과 같은 조건). 「확정 · 취소됨 · 닫힘은 빠진다」 줄을 `~~…~~(→ 2026-12-02 개정 ③)` 로 · 164행 표 「처리할 스레드만」 행도 맞춤 · 머리말 개정 ③ 한 줄(근거 = 사용자 12-02 「확정 뒤 댓글이 예약 현황에 안 뜸」 · dev 7일 9건). 같은 뜻의 다른 줄을 spec-008 · spec-006 에서 grep 해 함께 맞춘다. 새 화면 글자 없음.
`python3 scripts/lint-pipeline.py --strict` products/day ERROR 0 → 커밋 · push(PR #977). 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/planner-fix-8-report.md`. 완료 보고 두 채널(subject 「planner 완료: SPEC U-1 목록 범위」).
