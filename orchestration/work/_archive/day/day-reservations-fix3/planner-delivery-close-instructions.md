# [planner · 마감 2] Delivery #340 · #341 · #342 재결속 + 닫기 (머지된 main 기준)

같은 터미널 · 같은 맥락. 먼저 읽어라: 같은 폴더 `delivery-1-report.md` · `delivery-2-report.md`(key · version · digest · 생성기 `delivery/gen2.py`) · 지난 같은 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-reservations-fix2/planner-delivery-close-instructions.md` · 그 폴더 `planner-delivery-close-report.md`.

상태(코디가 채움): SPEC PR mediness#981 **main 머지** `c5c2e4788fa67b652c0b033adc358b67f6cdad86`. Code PR CENTURION_DAY **#345**(dev 스쿼시 `3be71269` · #340 ~ #342 본체 · 고침 1 ~ 5) · **#346**(dev 스쿼시 `c7fbba19` · dev E2E 고침 6 · 7 · CI 고정본). migration `0045_interpreter_language`(방문 통역 · 희망시술 · 언어 표). 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec` 는 새 브랜치 `kknaksss/day-reservations-fix3-close`(origin/main `c5c2e478` 위).

1. `mediness start-delivery` 로 #340 ~ #342 를 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main `c5c2e478`** · 「계약 원천 = 미머지 PR」 줄 떼기 · scope_delta = 고침 5(상담 대기 시술권 작업 · #342) · 고침 6 · 7(F1 ~ F10 · #342 · F9 담당자 · F7 유입 메모는 #340 이면 그쪽) 요약. `--plan` → `--apply`. 재승인이 요구되면 **승인 receipt 적용**(사용자가 이 작업 전체 마감 승인 — 12-08 「이슈 다 닫고 … 머지해줘」 · 보고에 「재승인 적용」 명시). 규칙이 막으면 우회 말고 출력 그대로 보고.
2. `review-delivery`(merged · code_pr 345(+ 346 은 고침 6 · 7 이 든 묶음에) · 각 head · merge sha) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#345 dev 머지 `3be71269`(+ #346 `c7fbba19`) · SPEC mediness#981 `c5c2e478` · 로컬 전체 시험 4074 passed(c7fbba19) · 앱 배포는 나중」).
3. `products/day/30-work.md` Spec Coverage = #340 ~ #342 · Code PR #345 · #346 · `in_dev` · log 한 줄 · lint `--strict` products/day ERROR 0 · **커밋 · push 해도 됨**(이 새 브랜치 · PR 은 코디).

보고 같은 폴더 `planner-delivery-close-report.md` — Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 끝나면:
`orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner Delivery 마감 완료 — <한 줄>" --enter`
