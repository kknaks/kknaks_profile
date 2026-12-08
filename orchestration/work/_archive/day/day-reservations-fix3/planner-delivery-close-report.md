# planner-delivery-close 결과 보고 — Delivery #340 · #341 · #342 재결속 + 닫기

## 상태: done — 셋 다 CLOSED

- 세 Issue 를 같은 key · **contract v3** 로 재결속했다.
  - baseline = 머지된 main `c5c2e4788fa67b652c0b033adc358b67f6cdad86`(mediness#981) · `spec-baseline:ready`
  - 「[계약 원천 v2] 미머지 PR」 줄을 뗐다(target_delta · review_surface).
  - DAY-SPEC-000 「⑬ → ⑭」 을 제목 · 본문에 반영했다(main #984 ⑬ 과 겹침).
  - non_goals 의 「SPEC PR #981 머지」를 「머지됨」으로 고쳤다.
- scope_delta(묶음마다 `[v3]` 줄):
  - #340: 고침 6([예약 변경] 유입 · 메모) · F8 · F9 담당자 · 귀가희망시각 비움 = 빈 글 · F6 등록 창 생년월일
  - #341: 변화 없음
  - #342: 고침 5([상담 대기] 시술권 작업) · F1 ~ F6 · F10 · 코드 검수 정한 것
- **재승인 적용** — 사용자 12-08 「이슈 다 닫고 … 머지해줘」 · receipt `reviewer_type human · kknaksss`
  - 셋 다 `delivery-plan:approved` · next `implement-and-open-code-pr`
  - 이번에는 receipt apply 가 일반 갈래(#340 · #342 = `execution-updated` · #341 = `plan-approved`)를 타서 제목도 v3(⑭)로 맞았다.
- **review-delivery = 셋 다 기록 안 됨.** `--plan` exit 2 conflict 「conformant review requires passing evidence for every Contract Acceptance」
  - 원인: 실물 완료 조건(#340 A7 · #341 A5 · #342 A5)이 「로컬 스택 e2e」라 undetermined 였다.
  - 우회하지 않았다. 코디에게 물었다.
- 코디 답 a) — fix2 #306 처럼 review 기록 없이 `gh issue close` + 증거 코멘트로 셋 다 닫았다.

## Issue 마다

| Issue | key | version | risk | plan_digest(승인) | contract_digest |
|---|---|---|---|---|---|
| #340 | `day/day-reservations-fix3-a-book` | 2 → **3** | L3 | `sha256:ce39abba94d846853bdf306a0e26aa234dee11188ce61ce63f320af304481a1c` | `sha256:d4cdd8edc32c8cde5e887873e674f086c92dafdaa0baf9628ab1e2a03bbc663c` |
| #341 | `day/day-reservations-fix3-b-board` | 2 → **3** | L2 | `sha256:43caa9bcd4a4fe20bb379b1c343cdeb2fa1f20cd4151433c676a3a9f06266156` | `sha256:bd5ed458abcdeba236f194b083b1cc5ef9d88dc4d009a896259002a35ccceafb` |
| #342 | `day/day-reservations-fix3-c-detail` | 2 → **3** | L3 | `sha256:a1bfa110d43e0f20ef3a15ca8ac8ac7e00c0f9e03925b66261c9413533d40d62` | `sha256:efd2839d45d363427c5c5a5be347fa173706bcfdbbf5489cf71b1ee7abcb2d6f` |

상태 · 라벨(gh 확인 · 셋 같음):
- 상태: **CLOSED**
- 라벨: `execution-plan:ready` · `delivery-plan:approved` · `spec-baseline:ready`
- implementation 라벨은 없다(review 기록 없음).

## 닫기 코멘트 (본문 = `delivery/close-comment-{340,341,342}.md`)

공통:
- CENTURION_DAY#345 `3be71269` (+ #346 `c7fbba19`) · migration 0045
- mediness#981 `c5c2e478` · v3 digest
- review conflict 그대로
- 실물 조건 증거:
  - 로컬 스택 e2e 는 안 함(Docker 부하 · 공용 KOS 계정 5기기 · 사용자 결정).
  - 대신 dev 사용자 E2E 12-08(#345 → 피드백 → 고침 6 · 7 → #346).
  - KOS DEMO 어댑터 실물은 항목별로 전부 pass.
  - 로컬 전체 시험 4074 passed(`c7fbba19`).
- 나머지 Acceptance = 시험 file:line @ `c7fbba19`
- 앱 배포는 나중.

## harness 흐름 (json = `delivery/`)

1. `gen3.py`(인자 = main SHA) → `*-request-v3.json`
2. `--plan` → planned · review-delivery-plan (`*-plan-v3.json`)
3. `--apply` → `scope-delta-recorded` (`*-apply-v3.json`)
4. receipt(`*-approval-v3.json`)를 붙여 apply (`*-apply-v3-approved.json`)
5. `gen-review-v3.py` → `review-v3-merged-{340,341,342}.json`
   - code_pr: #340 · #342 = 346 head `98c99166` / merge `c7fbba19` · #341 = 345 head `93a3048a` / merge `3be71269`
   - per_spec 전부 `none`
   - `--plan` = conflict (`review-v3-merged-plan-*.json`)
   - 처음 한 번은 ID 꼴이 틀려 「exactly one result」 conflict 가 났다. 하네스 ID = 첫 「:」 앞 전체(`A1(R1 · R2)`)로 고쳤다.
6. spec-sync 하네스 단계는 건너뛰었다(지난 마감과 같음). SPEC 은 #981 spec-sync 2 로 이미 코드에 맞췄다.

## 30-work 바뀐 줄 · 커밋

- 브랜치 `kknaksss/day-reservations-fix3-close`(origin/main `c5c2e478` 위) · push 했다 · PR 은 코디.
- **Spec Coverage** — DAY-SPEC-000 · 003 · 006 · 007 · 008 줄의 fix3 꼬리(다섯 줄 같은 문장)

| | 내용 |
|---|---|
| 전 | (… **contract v2**(고침 3 · 4) · baseline main `92a96247` · 정본 = mediness #981 미머지 · 머지 뒤 v3 재결속 · delivery-plan:review — 사용자 재승인 대기) |
| 후 | (… 재결속 **contract v3**(고침 5 · 6 · 7) · baseline main `c5c2e478`(#981 머지) · 재승인 적용 · **CLOSED**(실물 = KOS DEMO 어댑터 · 로컬 스택 e2e 대신 dev 사용자 E2E — review 기록 없이 닫음)) · Code PR #345(`3be71269` · head `93a3048a`) · #346(`c7fbba19` · head `98c99166`) · migration 0045 |
| 구현 상태 | `in_dev` 그대로(→ `done` 은 spec-sync 단계 몫) |

- `log.md`: wp-status 한 줄(2026-12-08 · Delivery 마감)
- 커밋: **`49d92df8543931a043fb51d6a67b6bbbc5d91348`**
- lint `--strict` = 0 error · products/day 0

## 남은 것

- 코디: `kknaksss/day-reservations-fix3-close` PR 을 만들고 머지
- 로컬 스택 e2e(KOS 화면 · DB · outbox 증거)는 하지 않은 채 닫았다(코멘트에 기록).
- 앱 배포는 나중이다.
