# [planner] 고침 1 — review-doc-1 WARN 1 · 2 (문구 한정만)

근거: `review-doc-1-report.md` W1 · W2. 같은 워크트리 · 같은 PR #990 에 커밋 · push(머지 X).

1. W1 — `spec-002` 흐름 5(`:647` 근처) 「「방 배정」을 새로 만드는 곳은 [점유 이동]뿐」 → **「시술 단계 이후」** 한정을 붙여 ㊹ ③ · 규칙 41 머리와 같게(상담 단계 만들기 C2 는 그대로임을 읽을 수 있게).
2. W2 — 규칙 41 ⑦ 거둠 문장 끝(`:1451`) 「⑦ 이 만든 열린 「방 배정」도 ① 이 다음 회차에 완료」 → X41 과 같게 **「카드 방에 있는 것은」** 한정(방 없는 것은 [귀가 대기]가 완료 · 이미 귀가 대기면 남음).
3. W3 · W4 는 코디가 처리한다(W3 = #990 머지 뒤 v2 재결속 · W4 = R3 그대로 · 배포 전 dev 큐 확인) — 손대지 마라.
4. lint `products/day/` ERROR 0 → 커밋 · push. 다른 문장은 바꾸지 마라.

보고: `planner-fix-1-report.md`(고친 줄 전 → 후 · 커밋 sha) 뒤
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner 고침 1 완료 — <sha>" --enter`
