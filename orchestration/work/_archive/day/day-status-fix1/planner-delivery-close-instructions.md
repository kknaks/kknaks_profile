# [planner · 마감] Delivery #352 · #353 · #355 · #357 재결속 + 닫기 (머지된 main 기준)

같은 터미널 · 같은 맥락. 먼저 읽어라: 같은 폴더 `delivery-1-report.md` · `planner-2-report.md` · `planner-fix-2-report.md` · `planner-3-report.md` · `planner-fix-3-report.md`(key · version · digest · 생성기 `delivery/gen*.py`) · 지난 같은 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/_archive/day/day-reservations-fix3/planner-delivery-close-instructions.md` · 그 폴더 `planner-delivery-close-report.md`.

상태(코디가 채움):
- SPEC PR mediness#987 **main 스쿼시 머지 `e6f7191ab65fc2e1788e9c6288c67f5cf0431023`**(사용자 12-10 「스펙 머지하고 이슈 닫아야지」).
- Code PR CENTURION_DAY **#354** dev 스쿼시 `62ae72a5947100416638b510495031d89c1c9470`(A #352 · B #353 · C #355 · D #357 한 PR) · **dev 배포 · prod 배포 12-09 저녁**(prod migrate 0040 → 0047 · stg gate = skip_checks 우회 — 사용자 지시 · PR CI 는 프론트 300초 시간 초과 · 로컬 `./scripts/check.sh` 전체 exit 0 · 4304 passed).
- prod 데이터: 명동점 도면 18 방(레포 밖 스크립트) · 명동점 12월 근무표 521칸 · dev 데모 근무표 537칸.
- 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec` 는 새 브랜치 **`kknaksss/day-status-fix1-close`**(origin/main 위).

1. `mediness start-delivery` 로 #352 · #353 · #355 · #357 을 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main `e6f7191a`** · 「계약 원천 = 미머지 PR」 줄 떼기 · scope_delta = 구현 중 바뀐 것만(없으면 없음). `--plan` → `--apply`. 재승인 요구 = **승인 receipt 적용**(사용자 위임 — 보고에 「재승인 적용」). 규칙이 막으면 우회 말고 출력 그대로.
2. `review-delivery`(merged · code_pr 354 · head `e9f46908` · merge `62ae72a5`) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#354 dev 머지 `62ae72a5` · dev · prod 배포 12-09 · SPEC mediness#987 `e6f7191a` · 로컬 check.sh 4304 passed」).
3. `products/day/30-work.md` Spec Coverage = 네 Issue · Code PR #354 · `in_prod` · log 한 줄 · lint `--strict` products/day ERROR 0 · **커밋 · push 해도 됨**(이 새 브랜치 · PR 은 코디).

보고 같은 폴더 `planner-delivery-close-report.md` — Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner 완료: Delivery 마감" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner Delivery 마감 완료 — <한 줄>" --enter`
