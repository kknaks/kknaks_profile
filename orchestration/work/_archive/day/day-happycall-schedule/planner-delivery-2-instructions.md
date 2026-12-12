# [planner] Delivery #370 플랜 갱신 — 해피콜 = 귀가(completed) 때만 · 총괄원장 = 총괄

같은 터미널 · 같은 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec`. 스펙 고침은 이미 커밋 · push 됨(`ea9ceece` 스케줄 고침 4 · `d07bcd1c` 해피콜 고침 3).

1. Delivery **CENTURION_DAY#370** 본문의 WP · 완료 조건을 이번 두 결정에 맞게 고친다(네가 보고한 H2 WP 본문 「입구 셋 · savepoint 재생」 등 · 로컬 e2e 완료 조건의 「귀가 대기 줄 생성」 → 「귀가(completed) 줄 생성」). 코드는 이미 반영됨(`be-fix-7-report.md` · `be-fix-8-report.md` 같은 폴더 — 입구 ② 는 `on_flow` 로 통일, 귀가 대기 = 줄 없음).
2. 바뀐 spec head 로 **재바인드**(delivery-workflow 절차대로 · pending baseline 유지 · 라벨 `spec-baseline:pending` 그대로). 새 plan_digest 를 보고. **승인 receipt 는 만들지 마라** — 코디가 사용자 위임으로 다시 적용한다.
3. `log.md` 한 줄 · lint --strict 0 error · 커밋 · push(PR 머지 금지).

금지: 코드 수정 · 스펙 계약 변경.
보고: `delivery-2-report.md`(같은 폴더) — 바꾼 WP 줄 · 새 digest · 재승인에 필요한 명령. 완료 = §9 두 명령(subject 「planner 완료: Delivery 2」).
