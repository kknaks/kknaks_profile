# delivery-2 결과 보고 (planner) — Delivery CENTURION_DAY#370 재결속 v2

## 상태: done (승인 receipt 만들지 않음 · PR 머지 안 함 · 코드 · 스펙 계약 수정 0)

## 결과
- Issue **CENTURION_DAY#370** OPEN · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`(그대로)
- 같은 idempotency key `day/day-happycall-schedule` · **contract_version 1 → 2**(scope delta 기록 — 결과 계약 의미가 바뀌어 v1 승인은 stale)
- baseline = 새 origin/main **`83d031838cc040ce78e445ad1a34f608d61070c6`**(실행 직전 fetch · v1 은 fa294cd7) · spec_baseline_state = pending(SPEC-013 · 014 main 미머지)
- contract_digest `sha256:295d12b50bfef16357e9faf329dce4f80d92688b4d216c12e7a20ebd9d5cf647`
- **plan_digest `sha256:62106010142c064e97a674ce5f605da0515d96a53a682eb543d99605314bbc51`** ← 새 승인 receipt 에 이 값
- next_action = `review-delivery-plan`(human_gate) · `partial: true`(task projection 이 승인 전이라 막힘 — Issue 본체 정상)
- 두 번 apply: ① `scope-delta-recorded`(v2) ② `execution-updated`(dependencies 줄의 다음 재결속 번호 「contract_version 2」→「3」 · plan_digest 그대로)
- json: `delivery/request-v2.json` · `plan-v2.json` · `apply-v2.json` · `apply-v2b.json`(+ .err 빈 파일)

## 바꾼 줄 (request-v1 → v2)
| 자리 | 전 | 후 |
|---|---|---|
| scope_delta | — | 사용자 12-12 두 결정(013 고침 4 ea9ceece · 014 고침 3 d07bcd1c) |
| Target Delta [계약 원천] · Review Surface 첫 줄 | 3bbba519 · main fa294cd7 · 재결속 = contract_version 2 | d07bcd1c(+ 013 고침 4 · 014 고침 3 · 002 ㊻ · 007 고침 26 그 줄) · main 83d03183 · 재결속 = contract_version 3 · 결정 원천 12-12 추가 |
| P1 | 처음 값 = KOS 직무 이름 표 | + (총괄원장 = 원장팀 · 총괄 — 013 고침 4) |
| P6 해피콜 생성 | 귀가 대기 transaction(apply_schedules · home()/undo_home() _flow 뒤 · write_stage 재생) · 귀가 되돌림 = 지움 | 귀가 완료(completed)로 처음 들어오는 transaction(completed = ① apply_schedules — KOS 귀가 · 예약 상세 [귀가 처리] 확인 사본) · 귀가 대기 · [귀가 대기 취소] = 줄 없음 · 지움 없음 · completed 에서 벗어나면 지움 · 강제 귀가 취소 시술 빠짐 |
| A1 | 처음 값이 §2 표대로 | + (총괄원장 = 원장 · 총괄) |
| A3 | 귀가 대기 입구 셋 모두 줄 생성 · 되돌림 = 지움 | completed 로 처음 = 생성 · 귀가 대기 · [귀가 대기 취소] = 줄 0 · 지움 0(연결 없는 _flow · 연결 병원 재생) · 같은 completed 두 번 멱등 · completed 벗어남 = 지움 · 강제 귀가 = 취소 시술 빠짐 |
| A5(로컬 e2e) | 귀가 대기 줄 생성 · 두 번 귀가 대기 멱등 · 되돌림 | 귀가 대기 = 줄 없음 · 귀가(completed) 줄 생성 · 같은 귀가 두 번 멱등 · completed 되돌림 |
| Review Surface 착수 기본값 | HC-7 | ~~HC-7~~(닫힘 — 014 고침 3) |
| WP-H2 | 입구 셋 · 되돌림 · 멱등 | completed 처음 = 생성 · 벗어남 = 지움 · 판정 한 곳(flow_change/on_flow — be-fix-8) · ①②③ 모두 on_flow 를 거치되 ②③ 은 procedure_done 만이라 줄 없음 · 멱등 · 강제 귀가 |
| code_surface 해피콜 · 시험 | apply_schedules 끝 판정 · _flow 뒤 · 입구 셋 시험 | + sync_happycall.py(DISCHARGE_STEPS = completed · flow_change · on_flow) · _flow 뒤 on_flow(줄 없음) · 시험 = completed 생성 · 귀가 대기 줄 0 · 강제 귀가 |
| dependencies[0] | 재결속 contract_version 2 | 3 |

S1 ~ S4 · H1 · H3 ~ H5 · E · non_goals · verification · rollback · predeploy 그대로.

## 문서 커밋
- mediness `59a30c4d`(log.md 한 줄 · wp-change) push → PR #993 head = `59a30c4db50cd74baf9ecce22609d7ffe6bd92ff` · lint --strict 0 error · products/day 지적 없음.
- 스펙 고침 커밋 ea9ceece · d07bcd1c 는 앞서 push 됨.

## 재승인에 필요한 명령 (코디 — receipt 는 planner 가 만들지 않음)
```sh
W=/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery
cat > $W/plan-approval-receipt-v2.json <<'J'
{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":"sha256:62106010142c064e97a674ce5f605da0515d96a53a682eb543d99605314bbc51","note":"<사용자 위임 근거>"}
J
cd /Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec
uv run --project tools/harness mediness start-delivery --request $W/request-v2.json \
  --mediness-repo "$PWD" --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule \
  --github-repo MediSolveAIDev/CENTURION_DAY --apply --json \
  --plan-approval-receipt $W/plan-approval-receipt-v2.json > $W/apply-approved-v2.json
```
(receipt 옵션 이름 = v1 승인 때 코디가 쓴 것과 같게 — `apply-approved-v1.json` 만든 명령 참고. 하네스는 「Issue 를 먼저 갱신한 뒤 승인 기록」을 요구하므로 지금 상태에서 바로 적용 가능.)

## 다음
- 사용자 위임 재승인(위) → 구현은 이미 반영(be-fix-7 · be-fix-8) → mediness#993 머지 → 같은 key · **contract_version 3** · 새 main SHA 로 재결속(spec-baseline:ready).
- 참고: 연결 없는 병원은 DAY 조작으로 completed 로 가는 길이 없어 해피콜 줄이 생기지 않음(be-fix-8 주의 · 스펙 고침 3 과 같은 결과).
