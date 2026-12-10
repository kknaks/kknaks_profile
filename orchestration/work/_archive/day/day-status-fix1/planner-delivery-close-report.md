# planner-delivery-close 결과 보고 — Delivery #352 · #353 · #355 · #357 재결속 + 닫기

## 상태: done — 넷 다 CLOSED

- 네 Issue 를 같은 key · version+1 로 재결속했다.
  - baseline = 머지된 main `e6f7191ab65fc2e1788e9c6288c67f5cf0431023`(mediness#987).
  - 「[계약 원천] 미머지 PR」 줄은 target_delta · review_surface 에서 뗐다. non_goals · dependencies 의 「#987 머지」도 「머지됨」으로 고쳤다.
- scope_delta = 구현 중 바뀐 것만(생성기 `delivery/gen_close.py`):
  - A: 콤보 한 줄 = 떠 있는 목록만 · 최대 폭이면 말줄임 + `title` · ① ③ 입력 들여쓰기 2px.
  - B: 없음(계약 그대로 · 구현 보강만 적음).
  - C: migration **0046 → 0047**(`20261209_0047_staff_work_day` · down `0046_open_initial_role_grants`). contract 안 0046 글자도 0047 로 바꿨다. 그 밖에 입력 오류 둘(같은 계정 두 이름 · 사람 칸 0 → 종료 1) · 출력 문구 · prod 절차 · 예외 코드.
  - D: 기본만 남으면 [제출] · 제목 정규화 비교 · 생년월일 범위 빨강 · 아이콘 라이선스 파일.
- **재승인 적용** — 사용자 위임 · receipt `reviewer_type human · kknaksss`.
- review-delivery(merged · code_pr 354 · head `e9f46908` · merge `62ae72a5`):
  - #352 · #357 = `--plan` → `--apply` recorded · `implementation:conformant`. Acceptance 전부 pass(시험 file:line @ `62ae72a5` · QA 1 ~ 3 로컬 실물 · A6 = backend KOS DEMO 실물). next = `run-spec-sync`.
  - #353 · #355 = `--plan` exit 2 `{"error": "delivery review requires a ready stable SPEC baseline", "status": "conflict"}`. SPEC-010 · 011 이 main 에서 draft 라 CLI 가 spec-baseline:pending 으로 둔다. 우회하지 않았다.
- 닫기: 하네스 닫기(spec-sync)는 sync 문서 PR 머지가 필요해 이번엔 하지 않았다. 코디 답 a) — 넷 다 `gh issue close` + 증거 코멘트(`delivery/close-comment-{352,353,355,357}.md`). #353 · #355 코멘트에는 review 막힘 줄과 Acceptance 증거를 그대로 실었다.

## Issue 마다

| Issue | key | version | start-delivery | plan_digest(승인) | contract_digest | review | 상태 · 라벨 |
|---|---|---|---|---|---|---|---|
| #352 | `day/day-status-fix1-a-customer-info` | 1 → **2** | plan-approved · next `implement-and-open-code-pr` | `sha256:461e26ec7be798120cadb5920f820b150e9f3dcaa3889aa45ba4d49564d3ca41` | `sha256:5b783861e74ac741f3e99c5cc8a95522523829fd0147a95314959a5209ad732a` | recorded | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |
| #353 | `day/day-status-fix1-b-hospital-board` | 1 → **2** | plan-approved · next `prepare-spec-baseline` | `sha256:cb7943fb53a30330fbef96e18f07685793fd7ec1e8640f257d84c2386db25bbc` | `sha256:6532c342252432e2e9385fa1fab44c5675d3c07253bc075da5836ac46756a7d1` | conflict(SPEC baseline) | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:pending |
| #355 | `day/day-status-fix1-c-staff-roster` | 2 → **3** | execution-updated · next `prepare-spec-baseline` | `sha256:5069790067a8a4154ec038a065e15041420c1578014d8c7bc3096217c33a9890` | `sha256:5e6aa00674c74e12d3d9e2e764bfa985d03c1c56067c18fd0d009f2553a2595a` | conflict(SPEC baseline) | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:pending |
| #357 | `day/day-status-fix1-d-questionnaire-v2` | 3 → **4** | plan-approved · next `implement-and-open-code-pr` | `sha256:bfa1f0a8d58b1068d2e1f9ec77f00773fae80b7bffb75447c735a10207dc2f6d` | `sha256:b911294a5dc761f70d184304ec58c292b58987130563b6a72fb5a4a12c418418` | recorded | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |

## 30-work 바뀐 줄 · 커밋

- 브랜치 `kknaksss/day-status-fix1-close`(origin/main `e6f7191a` 위) · push 함 · PR 은 코디.
- **Spec Coverage** — DAY-SPEC-000 · 003 · 007 · 010 · 011 줄의 day-status-fix1 꼬리:
  - 전: `… delivery-plan:approved(사용자 위임 receipt) · … 계약 원천 = mediness #987 미머지 · 머지 뒤 v2 재결속` 꼴.
  - 후: `… 재결속 contract vN · baseline main e6f7191a(#987 머지) · 재승인 적용 · (A · D) implementation:conformant / (B · C) spec-baseline:pending(review 막힘 · review 기록 없이 닫음) · CLOSED · Code PR CENTURION_DAY#354(dev 62ae72a5 · head e9f46908) · dev · prod 배포 2026-12-09`. C 는 `migration 0047(구현 번호 — SPEC 글 0046)`.
  - **구현 상태 칸은 그대로 뒀다**(000 · 003 · 007 = `in_dev` · 010 · 011 = `proposed`). 지시의 `in_prod` 는 lint enum(proposed · in_dev · done · backlog)에 없다. 칸은 SPEC 전체(다른 Delivery 포함) 몫이다. 010 · 011 은 draft 라 `in_dev` 이상이면 lint ERROR(5→6 게이트)다. 배포 사실은 꼬리 글에 적었다.
- `log.md`: wp-status 한 줄(2026-12-10 · Delivery 마감).
- 커밋 **`766832719914426043cf76ab36ccad49177cf932`** · lint `--strict` exit 0 · products/day 0.

## 남은 것

- 코디: `kknaksss/day-status-fix1-close` PR 을 만들고 머지.
- spec-sync(하네스): #352 · #357 = `spec-sync:pending` 라벨이 남아 있다. DAY-SPEC-000 글 「migration 0046」 → 0047 · 구현 중 바뀐 것(위 scope_delta)의 SPEC 반영이 그 몫이다.
- SPEC-010 · 011 stable 확정(사람 판단) 전에는 #353 · #355 review 를 기록할 수 없다.
