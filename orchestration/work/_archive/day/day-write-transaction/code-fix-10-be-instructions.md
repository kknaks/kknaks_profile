# [backend] code 고침 10 — 원장 호출 확인 「KOS 가 이미 넘어감」도 confirmed(prod 조사 후보 C · 사용자 12-02)

같은 워크트리 · 같은 규칙. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/prod-call-1-report.md`(결론 · §1 · §7 C).

현상: 처음 호출(`call-tasks-doctors`) 확인 = 모든 sequence `status == waiting` 하나뿐 → 원장이 KOS 쪽에서 첫 다시 읽기 전에 수락하면 끝내 안 맞음(prod 12-02 2건 · 호출은 KOS 에 들어감). #318 에서는 `unknown` 180초 + 그동안 그 방문 409(원장 수락 막힘).

1. **C** — 호출 확인 중 그 sequence 작업이 이미 `waiting` 을 지나(`ready` · `doing` · `done`) **`doctors` 에 원장이 있으면** confirmed(「밀려남」 · `memo_overtaken` 과 같은 자리 · 같은 꼴). sequence 마다 판정 · 전부 맞으면 confirmed. 다시 호출(`recall`)의 `status_in [waiting, ready]` 와 맞춰라. 「호출 전부터 이미 원장이 붙어 있던 작업」이 호출 없이 통과하지 않게(보내기 전 상태와 비교하거나 근거를 report 에).
2. 같은 꼴 전수 — 다른 작업 쓰기(시작 · 종료 · 담당자 · 방 등) 중 「KOS 가 사람 조작으로 먼저 다음 단계로 넘어가 확인 조건을 영영 못 맞추는」 경우가 있는지 표로(있으면 같은 방식으로 · 없으면 근거).
3. 회귀 — 호출 2xx 직후 KOS 상태가 이미 `ready` + doctors(수락됨)인 가짜 → confirmed · 409 없음 · 여러 sequence 묶음 · 일부만 넘어감.
`scripts/check.sh` 전체 통과 → 커밋 · push(PR #318 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-10-be-report.md`. 완료 보고 두 채널(subject 「backend 완료: code 고침 10」).
