# [planner · 마감 2] spec-sync — SPEC 본문을 구현에 맞춤 (같은 브랜치 `kknaksss/day-room-memo-fix1-close`)

네 `planner-delivery-close-report.md` 의 spec-sync 두 건을 SPEC 본문에 반영한다(코디 승인 — 사용자 「마감하자」 · open 0 으로 닫기).

1. SPEC-007: OQ-D104 닫기 — 「메모 칸이 열린 동안 모달 다시 받기를 미루고, 칸이 닫히면 한 번 받는다」(fe-2 · 코디 결정 2026-12-10). 고침 24 머리의 열린 표시도 같이.
2. SPEC-000 `customer_memo` 권한 글 — #363 의 `customer.memos` 접근값(쓰기 / 읽기 = 목록만 / 숨김 = 블록 안 그림)과 맞춘다. 수정 · 삭제 주체 문구는 코드(`backend/day/services/customers.py` memo 관련 · #363 권한 매트릭스)를 읽고 실제대로. 추정 금지 — 코드 근거 줄을 보고에.
3. 하네스 spec-sync 명령(`run-spec-sync` 등)이 있으면 그대로 돌려 #361 · #362 next_action 을 닫는다. 규칙이 막으면 우회 말고 출력 그대로.
4. 개정 번호 · log 한 줄 · lint `--strict` products/day ERROR 0 · 커밋 · push(같은 브랜치 · PR 은 코디).

보고 = `planner-delivery-close-report.md` 끝에 「마감 2」 절 추가(바꾼 줄 · 근거 코드 줄 · 커밋 sha · spec-sync 결과). 끝나면:
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner spec-sync 완료 — <sha> · <한 줄>" --enter`

## 마감 3 (코디 결정 — 다시 열어 하네스로 닫기)

- 문서 PR mediness#992 **main 스쿼시 머지 `fa294cd765d1bb9f8caacdd4eb12cab567bc7f6f`**.
- `git fetch origin && git switch --detach origin/main`.
- #361 · #362 를 `gh issue reopen` → 하네스 spec-sync(`run-spec-sync` · dashboard-sync 등 규칙대로 · main `fa294cd7` 기준) → `spec-sync:pending` 걷히고 next_action 닫힘 확인 → 하네스 닫기 명령(없으면 `gh issue close` · 코멘트 「spec-sync mediness#992 `fa294cd7`」).
- 규칙이 막으면 우회 말고 출력 그대로. 파일 수정 · 커밋 없음(필요하면 멈추고 보고).
- 보고 = `planner-delivery-close-report.md` 끝 「마감 3」 절 · 각 Issue 최종 라벨 · 상태. 끝나면 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner 마감 3 완료 — <한 줄>" --enter`
