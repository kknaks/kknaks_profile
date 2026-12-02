# [backend] code 고침 7 — qa 로컬 웹 실물 결함(B1 · B2 · O1)

같은 워크트리 · 같은 규칙. 고침 6 뒤. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/qa-1-report.md`(스크린샷 `qa-1/` · 서버 로그 `/private/tmp/day-qa1/api.log`).
- **B1** [귀가 처리] 500 `MissingGreenlet`(`reservation_care_writes.py:693 discharge` → `reservation_detail_care.py:41 counselor_of`) — 쓰기 정착 뒤 만료된 ORM 객체를 다시 읽음. **같은 꼴(정착 · commit 뒤 ORM 속성 읽기)을 grep 으로 전수** 찾아 함께 고쳐라(값을 commit 전에 꺼내 두거나 다시 읽기). 회귀 = 상담 있는 방문 귀가.
- **B2** 「방 배정」 이름을 `visit_task` 과거 행이 아니라 `etc_task_type`(같은 id)에서 — 과거 행 없는 병원도 [상담 대기] 400 금지. 회귀.
- **O1** 2xx 뒤 6초 다시 읽기 불일치(`change-consultation-counselors` 2/4 · `reserve` 1/2 · `change-tasks-room` 1/4 → `unknown` → 동기화가 confirmed) — **KOS 반영 지연인지 대조 칸 잘못인지 가려라**: 각 쓰기의 확인 조건(`confirm`)이 다시 읽은 응답의 어느 칸을 보는지 KOS 명세(`/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/API.md`)와 대조 · 데모에서 직원 테스트 계정으로 1회씩 재현(테스트 고객 · 끝나면 되돌림 · `(local)` 해제). 대조 칸이 틀렸으면 고치고, 지연이면 근거(몇 초 만에 맞는지)를 report 에.
`scripts/check.sh` 전체 통과 → 커밋 · push(PR #318 에 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-7-be-report.md` · 완료 보고 두 채널(subject 「backend 완료: code 고침 7」).
