# [planner · 마감] SPEC #988 main 반영 → Delivery #358 · #359 재결속 · 닫기

같은 터미널이면 앞 맥락 그대로. 먼저 읽어라: 같은 폴더 `delivery-1-report.md`(key · version · digest · 생성기 `delivery/gen.py`) · 지난 같은 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/_archive/day/day-reservations-fix3/planner-delivery-close-instructions.md` · 그 폴더 `planner-delivery-close-report.md`.

사용자 결정(12-10 「마감하자 ! 이슈도 다 닫고」) — 이 작업 전체 마감 승인. 재승인 receipt 가 요구되면 코디가 위임으로 만든다(아래 3).

## 상태(코디가 채움)

- SPEC PR **mediness#988**(draft · `kknaksss/day-bug-fix-spec` · head `238c5287`) = **CONFLICTING**. 먼저 머지된 #987(day-status-fix1 · 007 고침 21 · 22 · OQ-D89 ~ D100) · #989(그 Delivery 마감)와 `20-spec.md` · `30-work.md` · `log.md` 표 줄이 겹침(번호는 이미 고침 23 · OQ-D101 ~ D103 으로 피함).
- Code PR **CENTURION_DAY#360** dev 스쿼시 머지 **`7d00fdd5f59c16d9ed93b9bd1d34256a47399bdd`** · dev 배포 성공(12-10 16:44 KST). #358 · #359 본체 + 고침 1(검수 WARN 5) · 고침 2 ~ 4(edge caddy 128m · dev api 512m · worker 384m · 배포 문서 · 계약 시험 — 12-10 prod · dev 접속 불가 재발 방지 · Delivery 범위 밖 추가). migration 없음. 로컬 `scripts/check.sh` 전체 4359 passed + 배포 계약 시험 고친 뒤 32 passed · GitHub CI `skip-ci`(사용자 결정).
- 구현이 닫은 OQ: **OQ-R53** = `product_option.price_amount` 는 **공급가(VAT 별도)**(옵션 세 칸 있는 17/17) → 「옵션가 + VAT」 가 VAT 한 번 · 코드 그대로(`code-1-be-report.md` P0) / **OQ-R54** `count` null = 옛 R54 유지(dev null 132/1070 · 열린 채) / **OQ-R58** 실물 0행(열린 채).

## 할 것

1. **#988 을 origin/main 위로**: 문서 워크트리에서 `git fetch` → `origin/main` 에 rebase(또는 merge) · 충돌 = `20-spec.md` · `30-work.md` · `log.md` 표 줄 **양쪽 다 살림**(지우지 마라) · 번호 겹침 다시 확인(007 고침 · OQ-D · 006 개정 ㉒ · 002 ㊸ 이 main 과 안 겹치나). 006 OQ-R53 을 위 결과로 **닫음** · R54 · R58 에 실측 한 줄. lint `--strict` products/day ERROR 0 → push(force-with-lease 허용 · 이 브랜치만) → `gh pr ready 988`. **머지는 코디가 한다.** 끝나면 여기서 한 번 보고(아래 (2) 명령 · 「#988 준비 됨」)하고 코디의 「머지됨 sha」 를 기다려라.
2. (코디가 머지 sha 를 주면) `mediness start-delivery` 로 #358 · #359 를 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main sha** · 「계약 원천 = 미머지 PR」 줄 떼기 · scope_delta = 고침 1 요약(+ 고침 2 ~ 4 는 Delivery 범위 밖 운영 고침으로 #358 코멘트에만). `--plan` → `--apply`.
3. 재승인이 요구되면 **멈추고 digest 를 보고** — 코디가 receipt(`delivery/plan-approval-receipt-*-v2.json`)를 만들어 준다. 받으면 `--apply --plan-approval-receipt`.
4. `review-delivery`(merged · code_pr 360 · head · merge sha `7d00fdd5`) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#360 dev 머지 `7d00fdd5` · dev 배포 12-10 · SPEC mediness#988 `<sha>` · 로컬 check.sh 4359 passed · QA headless FAIL 0」).
5. `products/day/30-work.md` Spec Coverage = #358 · #359 · Code PR #360 · `in_dev` · log 한 줄 → **새 브랜치** `kknaksss/day-bug-fix-close`(머지된 origin/main 위) 에 커밋 · push(PR 은 코디).

## 금지
코드 수정 · SPEC 계약 바꾸기(충돌 풀기 · OQ 닫기 말고) · PR 머지 · receipt 직접 작성 · 규칙 우회.

## 보고
`planner-delivery-close-report.md`(같은 폴더) — #988 rebase 결과 · Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 단계마다 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] planner 마감 <단계> — <한 줄>" --enter`
