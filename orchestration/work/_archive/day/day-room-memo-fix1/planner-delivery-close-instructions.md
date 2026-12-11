# [planner · 마감] Delivery #361 · #362 재결속 + 닫기 (머지된 main 기준)

같은 터미널 · 같은 맥락. 먼저 읽어라: 같은 폴더 `planner-1-report.md` · `planner-b-1-report.md` ~ `planner-b-3-report.md` · `review-doc-1-report.md` W3 · `delivery/gen*.py`(key · version · digest) · 지난 같은 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/_archive/day/day-status-fix1/planner-delivery-close-instructions.md` · 그 폴더 `planner-delivery-close-report.md`.

상태(코디가 채움):
- SPEC PR mediness#990 **main 스쿼시 머지 `38f71460937417b68c30ce750baf6b5c4d4b24a4`**(코디가 main 위로 rebase — 30-work · log 충돌은 양쪽 줄 살림 · 사용자 12-11 「마감하자」).
- Code PR CENTURION_DAY **#364** dev 스쿼시 `b5e78b7c3c6e4d6ea947bd5f66792d721d87a5cd`(head `ea03f59fecea87fd3ebc2180727ddb770756396f` · A #361 + B #362 한 PR) · dev 배포 12-10 · dev QA FAIL 0(`qa-1-report.md`) · 로컬 `./scripts/check.sh` 전체 4355 passed.
- **prod 배포 12-11** — stg · prod = `095fb54a`(= b5e78b7c + 배포 스크립트 `(mergepoint)` 한 줄 · CENTURION_DAY#367 로 dev 에도 일반 머지) · prod migrate 0047 → 0049 · stg gate = skip_checks(로컬 check.sh 근거 · 지난번과 같음) · #366 은 제외. prod 특이사항 백필은 안 함(1시간 회차가 채움 · 사용자 12-11).

1. 문서 워크트리에서 `git fetch origin && git switch -c kknaksss/day-room-memo-fix1-close origin/main`.
2. `mediness start-delivery` 로 #361 · #362 를 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main `38f71460`** · 「계약 원천 = 미머지 PR #990」 줄 떼기 · scope_delta = 구현 중 바뀐 것만(B 의 특이사항 회차 범위 = 오늘 방문 + 오늘 일정 고객은 이미 v2 에 있음 → 없으면 「없음」). `--plan` → `--apply`. 재승인 요구 = **승인 receipt 적용**(사용자 위임 — 보고에 「재승인 적용」). 규칙이 막으면 우회 말고 출력 그대로 보고.
3. `review-delivery`(merged · code_pr 364 · head `ea03f59f` · merge `b5e78b7c`) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#364 dev 머지 `b5e78b7c` · dev 배포 12-10 · prod 배포 12-11(`095fb54a` · migrate 0049) · SPEC mediness#990 `38f71460` · 로컬 check.sh 4355 passed · dev QA FAIL 0」).
4. `products/day/30-work.md` Spec Coverage = 두 Issue 줄을 v2 · CLOSED · Code PR #364 · `in_prod` 로 · log 한 줄 · `python3 scripts/lint-pipeline.py --strict products/day` ERROR 0 · **커밋 · push 해도 됨**(이 새 브랜치 · PR 은 코디).

하지 말 것: SPEC 본문 수정 · 코드 워크트리 수정 · PR 만들기 · 머지.

보고 같은 폴더 `planner-delivery-close-report.md` — Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 끝나면:
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner Delivery 마감 완료 — <sha> · <한 줄>" --enter`
