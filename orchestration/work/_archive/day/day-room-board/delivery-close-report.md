# delivery-close (close-1) — 상태: 막힘 · 재승인 필요 (2단계에서 멈춤)

## 1. 워크트리 — done
- origin/main `ae8cec61`(#967 스쿼시) 위에 새 브랜치 `kknaksss/day-room-board-close`. 커밋 없음.

## 2. #289 · #290 · #291 재결속 v2 — `--plan` 까지 · **재승인 필요 → 멈춤**
- 요청: `delivery/wp{1-be,2-web,3-app}-request-v2.json`(생성기 `delivery/gen/make-v2.py`). v1 에서 바꾼 것:
  - `contract_version` 2 · `spec_baseline_revision` `ae8cec61b459692fc074100386cb33a45b0665d9` · `scope_delta`(#967 머지 · 구현 #292 dev `d03baacb`)
  - target_delta · review_surface 첫 줄 = 「계약 원천 = main `ae8cec61` · v1 caveat 해소」
  - target_delta 에 [v2] 줄: WP-1 = ① 담당자 없는 「방 배정」 assignees → complete · ② 회차마다 방 넣기(카드 방 · 폴백 없음 · `task.auto_room`) · ③ KOS 담당자 = 누른 직원 · 점유 = 열린 「방 배정」 · 자동 완료 = 카드 방 같은 방만 · 방 없는 건 건너뜀 · 점유 이동 열린 것만(결정 8) · 룸 ≠ 시술실(결정 9) · ⑤ 검수 결정 / WP-2 = ④ 칸 높이 · gap 12 · 4px · 이름 null · 점유 규칙 / WP-3 = ④ 앱 ③ 내용 높이 · D-7 · OQ-A65 · 4px · 이름 null · 점유 규칙
  - acceptance: WP-1 **A5 뜻 바뀜**(v1 「완료된 「방 배정」도 점유 유지」 → 취소선 · v2 A13 으로 대체) + A10 ~ A13 · WP-2 A5 · A6 · WP-3 A5
- 계약이 v1 과 다른 이유: v1 A5 문장이 sync-7(결정 1)과 반대 · 늘어난 범위를 acceptance 에 넣으라는 지시 → plan_digest 가 바뀜.
- `--plan` 결과(exit 0 · err 빈 파일 · `delivery/wp*-plan-v2.json`): 셋 다 `planned` · `spec_baseline_state: ready` · `missing_target_specs: []` · `authorization_mode: plan-review-required` · next `review-delivery-plan`(human_gate true).

| Issue | v1 승인 plan_digest | v2 plan_digest (새 receipt 에 넣을 값) |
|---|---|---|
| #289 WP-1 BE | `sha256:45e26498ada8b309e284c3c36d5027760156f8f311f9090f0ee33adaa91a0cf5` | `sha256:bda60d475cb1dd116fc5ba9056f514e52b127797fc2d6da75c131091bf77daeb` |
| #290 WP-2 웹 | `sha256:7aece6101210614520437837556348efea1fc3aebe3a753ef58eb7f7dde1ac64` | `sha256:0fafa5cfda29c753a2b754ed60e313a183a7864484e42b3249f4d1c9866faedd` |
| #291 WP-3 앱 | `sha256:bd625268b95f48258c09a3f5c73ab8138e12a5ed95731eb68b42baa308693bf5` | `sha256:ad8b833b57c57484fd0658c0c443c26ab20d591a297dd731f9fde1ce7e567390` |

- `--apply` 는 하지 않았다(v1 receipt 의 digest 와 달라 승인 없이 지나갈 수 없음 · receipt 는 사용자 몫 · 만들지 않음).

### 고를 것 (코디 · 사용자)
- ⓐ 사용자가 v2 요청을 보고 승인 → 코디가 `delivery/wp{1-be,2-web,3-app}-approval-v2.json`(위 v2 digest) 작성 → 내가 `--apply --plan-approval-receipt` 세 번 → 3 · 4 · 5 이어감.
- ⓑ 선례(#283)처럼 계획면(target_delta · acceptance)은 v1 그대로 두고 늘어난 범위는 `scope_delta` 에만 적어 digest 를 지킴(재승인 없음). 단 v1 A5 「완료된 「방 배정」도 점유 유지」가 main 스펙과 반대라 review-delivery 에서 A5 를 pass 로 쓰기 어렵다(지금 코드 = 열린 것만 점유).

## 3 · 4 · 5 — 하지 않음 (2 결정 뒤)
- review-delivery(코드 #292 · dev `d03baacb`) · 30-work · log · 마감 댓글은 contract_digest(2 의 apply 결과)에 걸려 멈춤. 세 Issue 는 이미 CLOSED.

---

## 2차 (코디 답 ⓐ · 사용자 v2 승인 2026-11-26)

### 2. 재결속 v2 — done
- receipt 먼저 `--apply --plan-approval-receipt` → conflict `create or update the Delivery Issue before recording human plan approval`(`delivery/wp*-apply-v2-receipt-first-conflict.json`) → v1 때와 같은 두 단계로: `--apply`(scope-delta-recorded · `wp*-apply-v2.json`) → `--apply --plan-approval-receipt`(`wp*-apply-approved-v2.json`).
- 결과: 셋 다 `plan-approved` · plan_review approved(kknaksss · v2 digest) · next `implement-and-open-code-pr` · `partial: true`(v1 과 같음) · 라벨 `execution-plan:ready` · `delivery-plan:approved` · `spec-baseline:ready` · Issue CLOSED 그대로.
- contract_digest: #289 `sha256:06a0326601c6ab0672f459071e75c26c6938d1ec25d35161739e9790f9578d53` · #290 `sha256:3158b29b401d2aad52533531069a683251f7fbe96167bddb10c94bd5644b0ff2` · #291 `sha256:997a81dd990dcd0db842a17cb833b6df72464098f98b95782f196d7b53356f84`.

### 3. review-delivery — 막힘 (실물 증거 셋)
- 요청 `delivery/review-v2-merged-{289,290,291}.json`(생성기 `delivery/gen/make-review.py` · `accept` 인자면 실물 셋을 사람 수용 문장으로 pass) · code_pr 292 · head `52efe8e3` · merge `d03baacb` · per_spec none.
- 시험 증거 = merge `d03baacb` 의 시험 경로:줄(나머지 Acceptance 전부 pass).
- 증거가 모자란 셋 → `undetermined`:
  1. #291 A4 iPad 시뮬레이터 스크린샷 — 안 함(사용자 「아이패드는 나중에」 · mobile 보고 pending).
  2. #290 A4 웹 로컬 ①~④ · 쌓임 스크린샷 — 코디 화면 체크 [ ] · 근거 = 사용자 E2E 스크린샷(U1 · 박선호) · e2e-1 roomView 상태.
  3. #289 A9 — 자동 완료 실물 O(E2E 2차 E1 · OQ-110 ⓐ~ⓔ) · [귀가 대기] fix-4 뒤 실물은 PR #292 본문 한 줄뿐.
- `review-delivery --plan`(strict) 원문 셋 다(exit 2): `{"error": "conformant review requires passing evidence for every Contract Acceptance", "status": "conflict"}`.
- 참고: `accept` 판으로 `--plan` 하면 셋 다 planned · next `run-spec-sync`(파일엔 strict 판을 남김 · apply 안 함).

### 고를 것
- ⓐ 셋 다 지금 증거로 pass 수용(사용자 · 코디 명시) → `make-review.py accept` → `--apply` 셋 → 4 · 5.
- ⓑ (2)(3) 수용 · #291 은 iPad 뒤로 보류(#289 · #290 만 conformant 마감).
- ⓒ 실물 확인 뒤 다시.

## 4 · 5 — 하지 않음 (3 결정 뒤)

## 3차 — 코디 ⓑ(2026-11-26) 뒤 완료

- **결정 원천**: 코디 [답] ⓑ 2026-11-26 — #289 · #290 은 지금 증거로 pass 수용 · #291 은 A4 iPad 만 undetermined 로 두고 review 보류.
- `gen/make-review.py` 고침: `accept` = #289 A9 · #290 A4 만 사람 수용 문장(「사용자 E2E 스크린샷 · E2E 2차 E1 · PR #292 본문 · 코디 명시 2026-11-26 ⓑ」) · #291 A4 는 `hold=True` 로 늘 undetermined.
- 3단계 review-delivery: #289 · #290 `--plan` planned → `--apply` recorded(`review-v2-merged-apply-{289,290}.json`) · 라벨 `implementation:conformant` · `spec-sync:pending` · next `run-spec-sync`(선례처럼 spec-sync 안 함). apply 가 두 Issue 를 다시 열어 → 마감 댓글 뒤 다시 닫음(선례 #283). #291 = review 안 돌림(CLOSED · 라벨 그대로).
- 4단계: 브랜치 `kknaksss/day-room-board-close` 커밋 `59a35f11` → **mediness#969**(머지 안 함 · 코디). `30-work.md` Spec Coverage 네 줄(SPEC-001 · 002 · 003 · 007 — 옛 「2026-11-25 발행 · delivery-plan:review」 취소선 · 재결속 v2 · baseline `ae8cec61` · #289 · #290 conformant CLOSED · #291 A4 iPad 대기 · Code PR #292 dev `d03baacb`) · `log.md` wp-status 한 줄. lint --strict 0 error(`products/day` 줄 0).
- 5단계: #289 · #290 · #291 마감 댓글(code #292 · dev 배포 · e2e-1 · 사용자 E2E 요약 · #291 은 「A4 iPad 실물 대기 · 확인 뒤 review 다시」 한 줄).
- 남은 것: #291 A4 iPad 시뮬레이터 실물 → 그 뒤 `make-review.py` 의 `hold` 풀고 review-delivery #291 · prod 배포는 사용자 지시 때.
