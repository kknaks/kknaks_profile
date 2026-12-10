# planner-delivery-close 결과 보고 — #988 main 반영 → #358 · #359 재결속 · 닫기

## 1. #988 rebase · ready (done — 코디 머지 대기)

| 항목 | 값 |
|---|---|
| base | origin/main `6d79b2cb`(#989 · #987 위) |
| 커밋 | `810dc7a0` SPEC(옛 `cd3da89c`) · `9dda7e0e` Delivery 발행(옛 `238c5287`) · **`77e36b43`** OQ-R53 닫음 · 실측 |
| head | **`77e36b4327138f9b53fd9c53726546c31869acdc`** · force-with-lease push(이 브랜치만) · `gh pr ready 988` → draft 아님 · MERGEABLE |
| lint `--strict` | 0 error · products/day 0줄(263 warning = 타 제품) |

충돌 풀기(양쪽 다 살림 · 지운 것 없음):
- `20-spec.md` — 최종 수정 12-10 · main 줄 넷(고객 정보 모달 셋 · 문진 v2 · 근무표 · 원내 현황(출근 = 근무표로 고친 main 판)) + 이 PR 줄 하나(원내 현황 줄은 main 판 하나만 — 이 PR 쪽 옛 판은 main 고침에 밀림)
- `spec-007` — sources · 머리 고침 줄 · OQ 절 = 고침 23(이 PR) 위 + 고침 22 · 21(main) 아래 · U-3 = 이름 줄 이 PR(고객 차트) · 내국인/외국인 줄 main(고침 21 A4)
- `30-work.md` Spec Coverage 002 · 006 · 007 = main 행 + 이 PR 꼬리(#358 · #359)
- `log.md` — 이 PR 12-10 행 셋 + main 행 전부 · 옛 행 오타 「OQ-D101 ~ D91」 → 「~ D103」
- 번호 겹침 다시 확인: main = 007 고침 20 ~ 22 · OQ-D ~ D100 · 006 ㉒ 없음 · 002 ~ ㊷ → 이 PR 고침 23 · OQ-D101 ~ D103 · 006 ㉒ · OQ-R53 ~ R58 · 002 ㊸ · OQ-126 겹침 없음

OQ(근거 `code-1-be-report.md` · CENTURION_DAY#360 `7d00fdd5` · dev DB):
- **OQ-R53 닫음** — `price_amount` = 공급가(VAT 별도 · 세 칸 있는 옵션 17/17) → 「옵션가 + VAT」 = VAT 한 번 · 코드 그대로(006 §3 본문 · OQ 표 · 머리 · 20-spec 요약)
- OQ-R54 실측 — `count` null 132/1070(group 99 · 빈 옵션 33 · 그중 수납필요 줄 있는 것 5) · 구현 = 옛 R54 · 열린 채
- OQ-R58 실측 — 0행 · 열린 채
- log 한 행(spec-change, open-resolve)

## 2 ~ 5 — 코디 「머지됨 sha」 대기

## 2. 재결속 v2 (done — 재승인 대기)

- #988 머지 `e8feca229236e073a0ea092be5aaaf556fc5ea1d` · 생성기 `delivery/gen2.py`(v1 request → v2: 「[계약 원천] 미머지 PR」 줄 뗌 · baseline = 머지 sha · non_goals · dependencies 의 #988 머지 문구 · A open_questions R53 닫음 · scope_delta = 공통 + 묶음 [v2] 줄 · 고침 2 ~ 4 는 #358 코멘트에만이라고 적음)
- `--plan` → planned · `--apply` → **scope-delta-recorded** · exit 0 · `.err` 빈 파일 · 라벨 = `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready` · next `review-delivery-plan`(human gate)

| Issue | key | version | contract_digest | **plan_digest(receipt 에 쓸 값)** |
|---|---|---|---|---|
| #358 A 수납 | `day/day-bug-fix-a-payment` | 1 → **2** | `sha256:42542a33a1eb9fdb8da97f603a61326701ccc0bc5174066419c179c9b854c530` | `sha256:407d0787d01b71a9e8eff5373e0aeccc599de328dfbc608e969257055a0d58b6` |
| #359 B 카드 · 바운스 · 예약자명 | `day/day-bug-fix-b-card-bounce-chart` | 1 → **2** | `sha256:dc2136600c2dc9d5200990768e9a9ffc9f7a3943bd4985a104cdbeb5a7642307` | `sha256:94ce7b64254cee9d06942f562097c14988bd951830ed591f5a0cce35bc8651fd` |

json = `delivery/{a-payment,b-card-bounce-chart}-{request,plan,apply}-v2.json` · `.err`.


## 3. 재승인 적용 (done)

코디 receipt `delivery/plan-approval-receipt-{a-payment,b-card-bounce-chart}-v2.json`(수정 안 함)으로 `--apply --plan-approval-receipt` · exit 0 · 결과 `delivery/*-apply-approved-v2.json`.

| Issue | status | 라벨 |
|---|---|---|
| #358 | **plan-approved** | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` |
| #359 | **plan-approved** | 같음 |

## 4. review-delivery · 닫기 (done)

생성기 `delivery/gen-review-v2.py` — merged · code_pr 360 · head `69928386` · merge `7d00fdd5` · baseline `e8feca22` · contract v2 · per_spec 전부 none · 근거 = merge 커밋 시험 file:line · `qa-1-report.md` · `code-1-be-report.md:8-12`.

| Issue | acceptance | `--plan` | `--apply` | 라벨(지금) | 상태 |
|---|---|---|---|---|---|
| #358 A 수납 | A1 ~ A5 pass | planned | **recorded** | `implementation:conformant` · `spec-sync:pending` + 위 셋 | **CLOSED**(코멘트 `delivery/close-comment-358.md` · 고침 2 ~ 4 운영 고침 여기만) |
| #359 B 카드 · 바운스 · 예약자명 | B1 · B2 · B4 pass · **B3 pass**(아래) | 처음 exit 2(B3 undetermined) → 코디 b) 뒤 planned | **recorded** | 같음 | **CLOSED**(코멘트 `delivery/close-comment-359.md`) |

- #359 B3 증거 = 「사용자 맥 실기 확인 2026-12-10 dev(`7d00fdd5`) · 바운스 없음」(맥 트랙패드 · 흰 배경 안 보임 · 코디 전달) + 시험 `test_reservation_bugfix_screen.py:259` + headless 계산 스타일(qa-1 시나리오 8).
- next_action = `run-spec-sync` — 하네스 spec-sync 는 건너뜀(SPEC 은 #988 에 이미 반영 · per_spec 전부 none · 지난 마감과 같음). 두 이슈에 `spec-sync:pending` 라벨이 남아 있다.

## 5. 30-work · log (done)

브랜치 `kknaksss/day-bug-fix-close`(origin/main `e8feca22` 위) · 커밋 **`6da49542928eb1b7b04e809410361e6bc8190b40`** · push 됨 · PR 안 엶(코디).

- `products/day/30-work.md` Spec Coverage DAY-SPEC-002(#359) · 006(#358 · #359) · 007(#358 · #359) 꼬리 3곳: 「baseline origin/main `3267a1ff` · 계약 원천 mediness #988 미머지(…) · delivery-plan:review」 → 「재결속 **contract v2** · baseline main `e8feca22`(#988 머지) · 재승인 적용 · implementation:conformant · **CLOSED** · Code PR CENTURION_DAY#360(dev `7d00fdd5` · head `69928386` · dev 배포 2026-12-10 · migration 없음)」 · 구현 상태 `in_dev` 그대로
- `products/day/log.md` 한 행(wp-status · DAY-SPEC-006 · 007 · 002 · day-bug-fix Delivery 마감)
- lint `--strict` 0 error · 263 warning(타 제품 기존) · pre-commit 통과
