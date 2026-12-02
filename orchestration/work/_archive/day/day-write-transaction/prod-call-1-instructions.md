# [researcher · opus] prod 조사 — DAY 에서 만든 원장 호출(call-tasks-doctors)이 KOS 반영 확인에 실패(12-02)

너는 day `researcher` 워커다(역할 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/researcher/role.md`). **읽기 전용 조사** — 코드 · prod 데이터 수정 · KOS 재전송 금지. 산출물 = 리포트 1개. 추측으로 메우지 마라(확인 못 한 것은 「확인 안 됨」).

## 현상 (prod · 2026-12-02 · 판 `8f13d7ba`)
DAY 시술 현황에서 원장 호출을 만들면 `schedule/flow/v1/commands/call-tasks-doctors` op 이 KOS 로 간다. 이 op 이 3회 시도 뒤 failed(`value not reflected`) — 2xx 를 받았는데 다시 읽으니 반영이 안 보였다. 오늘 2건.

| 호출 생성(KST) | outbox id | visit_id | body |
|---|---|---|---|
| 11:00:30 (실패 확정 11:01:29) | 6fe9b101-3e7b-4f08-bb33-b5d1097fc583 | c75e7890-50d4-44c1-ba49-8f003249d280 | {"sequences":[2,3],"scheduleId":"ef249b18-56da-4e03-af6d-86b70fef80d2"} |
| 11:23:20 (실패 확정 11:24:19) | 11a44c00-747d-4c17-a201-749f0a9a25d3 | dee34280-38dd-4065-b8a6-1d39a5a83acf | {"sequences":[2,3,4,5,7,8],"scheduleId":"91c5a7f4-7db9-43a0-a75f-5c55c007e7f4"} |

- 두 건 모두 DAY 에서 만든 호출(api 로그 `POST /board/visits/{visit}/calls 200` · 02:00:30Z · 02:23:20Z) · 둘 다 시술 여러 개 묶음(2 · 6). 실패 확정 14 · 23초 뒤 원장이 DAY 에서 수락(call f3bf1bd7 · 4da96daf) — 수락 뒤 change-tasks-doctors · change-flow-step 은 confirmed.
- 같은 날 다른 call-tasks-doctors 4건(11:24:59 ~ 11:25:30)은 confirmed(1건 attempts 2). 그 무렵 같은 방문(dee34280)에서 호출 4xx 1 · 호출 4 · cancel-call 3 반복.
- 운영 기록: 11-25 confirmed 4 · 12-02 confirmed 4 · failed 2.

## 확인할 것
1. prod 판(`8f13d7ba` — `git -C /Users/kknaks/git/CENTURION_DAY show 8f13d7ba:<path>`)에서 call-tasks-doctors 의 확인 조건(`expect` · `outbox_rules` · `outbox_confirmation`)이 무엇을 보고 「반영됨」을 판정하는가 · 여러 sequence 묶음에서 어긋나는가(일부만 · 순서 · 다른 칸 · 10초 일정 조회에 그 칸이 오나).
2. prod 근거(읽기만): `ssh day-vm` → `sudo docker exec day-prod-api-1 python`(asyncpg · 설정 DSN · ssl='require') 로 위 두 outbox 행 · event_log(`outbox.failed` payload) · doctor_call · doctor_call_task · doctor_call_accept · 같은 방문의 앞뒤 op(change-tasks-assignees · room_assign.auto_complete) 시각 · api / worker 로그(02:00Z ~ 02:26Z). 경합 여부(3).
3. KOS 명세: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/`(API.md · INDEX.md 에서 `call-tasks-doctors` · `get-schedule-detail` · 일정 조회 응답의 호출 칸).
4. KOS 실물(데모 · 가능하면): 직원 테스트 계정 `~/.config/day/kos-test-account.env`(값 출력 금지 · UA 끝 `(local-ref)` · 끝나면 그 로그인 해제) 로 데모 지점 「테스트」 고객(`6b0e6ad57d1d849ac16e9f52`)에 시술 작업이 여러 개 있는 오늘 예약이 있으면 거기서 call-tasks-doctors 여러 sequence 를 보내고 바로 · 1초 간격으로 다시 읽어 **실제로 안 들어간 건지 · 확인만 틀린 건지**. 그런 예약이 없으면 새로 만들지 말고 「확인 안 됨」.
5. `8f13d7ba` 이전부터 있던 동작인지(dev 기록 · 테스트 · git log).
6. **진행 중 PR #318**(`/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` HEAD · 확인 방식이 「2xx 뒤 바로 다시 읽기」로 바뀜)에서 같은 쓰기의 확인이 어떻게 되는가 — 이 실패를 고치는지 · 같은 구멍이 남는지.

## 리포트
`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/prod-call-1-report.md` — 맨 위 결론 3줄(원인 · KOS 실제 상태 · #318 이 고치나) · 근거 표 · 고칠 방향 후보(결정은 하지 마라) · 확인 안 됨. 완료 보고 두 채널(subject 「researcher 완료: prod 원장 호출 조사」).
