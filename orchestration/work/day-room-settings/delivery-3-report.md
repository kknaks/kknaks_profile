# planner delivery-3 결과 보고 — #335 넓힘 (contract v2) · 승인 receipt 보류

## 상태: 넓힘 done · **승인 적용 보류 (질문)**

## #335 v2
- 같은 idempotency key `day/day-room-settings` · **contract_version 2** · `scope_delta` = 원내 현황 추가 (사용자 12-08 「이게 하나의 PR」)
- target_specs = DAY-SPEC-010 · **011** · 000 · 002 · **006** · 007 · 008
- Target Delta 에 WP-4 (staff_away · 0042) · WP-5 (원내 현황 서버) · WP-6 (화면) · WP-7 (예약 현황 고객 탭 교체) · WP-8 (방 고르기 팝오버 공통) 를 더했다.
- Acceptance 에 A7 ~ A11 (pytest · 프런트) 와 **A12 로컬 + KOS 데모 실물 e2e (목데이터)** 를 더했다.
- Execution phase 에 P5 ~ P9 를 더했다.
- 비목표에 근무표 · 자리 비움의 다른 화면 영향 · 앱 · 수납 신호를 더했다.
- 설정 범위 (WP-0 ~ 3 · A1 ~ A6) 는 그대로다.
- baseline = origin/main `b87a2e6a` · `spec-baseline:pending` · 계약 원천 = mediness#980 `6c650e1d`
- plan → apply 모두 exit 0 · status `scope-delta-recorded` · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- **plan_digest `sha256:edfdffd9bbbd9d6e35c7b1719e5ab03d252a35d585e97fbb224e79a60c2f971c`** · contract_digest `sha256:6d8a0f990d592826624b7745040588b121f78a42fd397f8ede6e3adf6bfebe35`
- 파일: `delivery/room-settings-request-v2.json` · `room-settings-plan-v2.json` · `room-settings-apply-v2.json` (+ .err)
- mediness: 30-work SPEC-011 행 = Delivery #335 v2 · log 1행 → 커밋 `e7688f4c` push (PR #980 · 머지 안 함 · lint 0)

## 승인 receipt — 만들지 않음 (질문)
- 지시는 「receipt `{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":"<새 digest>"}` 를 만들어 바로 적용」이었다.
- 그러나 `rules/delivery-workflow.md` (Agent Skill = 「승인 대행 · 모호한 ID 추정」 소유 안 함 · 「L2/L3 결과 계약은 담당자 한 명이 직접 확인하고 승인」) 와 start-delivery 스킬 (「Agent 가 승인 카드를 대신 승인하지 않는다」) 에 걸린다.
- 이 새 digest (원내 현황 WP-4 ~ 8) 를 사용자가 직접 본 적이 없다. 그런데 receipt 에는 `reviewer_type: human · reviewer: kknaksss` 로 찍힌다. 대리라는 사실을 남길 칸도 없다. 그래서 planner 가 쓰면 사람 직접 승인 기록을 에이전트가 만드는 꼴이 된다.
- `orca orchestration ask` 는 「active supervised Dispatch 없음」으로 거절됐다. 그래서 질문을 보고로 올린다.
- 선택지:
  - **(A, 권장)** 코디가 사용자에게 #335 v2 (digest 위) 를 보이고, 그 답으로 `delivery/plan-approval-receipt-v2.json` 을 직접 만든다. 그러면 planner 가 `--apply --plan-approval-receipt` 만 실행한다 (1분).
  - **(B)** 사용자 위임 근거로 planner 가 작성 · 적용하라고 코디가 명시적으로 지시한다. 그 경우 보고와 log 에 「사용자 위임에 따른 코디 승인」으로 적는다.

## 추가 (2026-12-08) — 안 B 적용
- 코디가 위임에 따라 쓴 `delivery/plan-approval-receipt-v2.json` (note = 사용자 「이슈 너가 승인한 다음에」 위임 기록) 으로 `--apply --plan-approval-receipt` 를 실행했다 → exit 0 · status `execution-updated` · plan_review approved (`sha256:edfdffd9…971c` · reviewer kknaksss · human).
- 라벨: `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:pending` · OPEN. next_action = `prepare-spec-baseline` (human_gate false — #980 머지 뒤 v3 재결속).
- 주의: harness 결과 json 의 plan_review 에는 receipt 의 `note` (위임 기록) 가 실리지 않는다. 위임 사실은 이 보고 · receipt 파일 · 코디 `_RESUME` 에만 남는다.
- 결과: `delivery/room-settings-apply-approved-v2.json` (.err)
