# [planner] 고침 4 — 검수 4 FAIL(X1 ~ X4) · 가벼움(C2 ~ C6) + **dev 동기화(8f13d7ba → dbd930fb)**

같은 워크트리 · 같은 규칙(커밋 금지 · allowed_paths `products/day/`).

## A. 검수 4 — `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-4-report.md`

- **X1 ~ X4 · C2 ~ C6**: 리포트 고칠 방향 그대로(줄 긋기 · 가리키기 · 002 §4 머리 한 줄 · X4 는 000 §2.2.6 을 가리키는 한 줄). C1(규칙 31 섞인 줄 반영 시점)은 「WORK 에서 정함」 표시. **이번이 마지막 문장 정리다** — 002 · 003 · 007 · 008 · 000 전체를 「재전송」 · 「DAY 먼저」 · 「DAY 값」 · 「반영 중」 · 「다음 조회」 · 「10초」 · 「칸 보호」 · 「막지 않는다」 로 한 번 더 훑어 옛 쓰기 계약으로 살아 있는 줄을 0 으로 만들고 수를 보고.

## B. dev 동기화 — 코드 기준을 `8f13d7ba` → **`dbd930fb`**(지금 `origin/dev` · 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` · 읽기만)로 옮긴다

dev 에 #314(차티 수납 · 당일 시술권 · 고객 차트)가 들어왔다. `git -C /Users/kknaks/git/CENTURION_DAY log --oneline 8f13d7ba..dbd930fb` · `git diff 8f13d7ba dbd930fb -- backend/day`.

1. **새로 생긴 / 바뀐 KOS 호출 전수** — `emr/kos/`(`checkout_receipt.py` · `checkout_tickets.py` · `checkout_deferred.py` · `__init__.py` · `ext_reads.py` · `writes.py` · `sale_reads.py` · `ticket_tasks.py`) · `emr/outbox_*` · `emr/sync_partner_guards.py` · `services/checkout_delivery.py` · `services/consultation_checkout.py` · ext 라우터 · `schemas/ext_checkout.py`. 행마다 research-1 §1 칸(읽기/쓰기 · 경로 · 계정 · 큐 · 저장 순서 · 확인 · 실패)으로.
2. **원칙 적용** — 알려진 것: 차티 수납 · 시술권 등록(`checkout_delivery.py` — `partner_outbox` `CHECKOUT` · 직원 토큰 · 「보낸 명령은 다시 보내지 않음」)은 원칙 ②(쓰기 큐 하나)에 따라 `external_outbox` 로(계정 · 재전송 없음은 이미 원칙과 맞음 — 그대로 옮김). 그 밖 새 호출도 원칙 ① ~ ⑤ 에 대어 SPEC 에 넣어라. 2xx 뒤 다시 읽기 표 · 케이스 매트릭스 · 409 · 검사 순서 · ext OpenAPI 글(수납 경로 포함) · `partner_outbox` 없앰 목록 · 연결 없는 병원 갈래.
3. 그 사이 바뀐 outbox 규칙(`outbox_rules` · `outbox_delivery` · `outbox_confirmation` diff)이 000 §2.2 와 부딪히면 적어라(새 원칙이 이긴다 · 이력).
4. migration head — 0034 ~ 0036 이 들어왔다. 000 에 이번 작업 migration 이 그 뒤에 이어진다는 것만(번호는 WORK 몫).
5. 이 작업의 근거 기준을 SPEC 문서 · `log.md` 에 `dbd930fb` 로 적어라(`8f13d7ba` 를 가리키는 줄은 「조사 기준」으로 남겨도 됨).

lint --strict products/day ERROR 0. 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/planner-fix-4-report.md`(A grep 수 · B 새 호출 표 · 적용 자리). 완료 보고는 처음 브리프 §9 두 채널 그대로.
