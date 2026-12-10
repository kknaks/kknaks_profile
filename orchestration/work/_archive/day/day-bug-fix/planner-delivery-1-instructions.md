# [planner] 고침 2(N1 ~ N3) → SPEC draft PR → WP 2 · Delivery Issue 발행

같은 터미널이면 앞 맥락 그대로. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

문서 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec`(branch `kknaksss/day-bug-fix-spec` · base `origin/main` `3267a1ff` · 미커밋 = SPEC 개정 1 + 고침 1)
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix`(origin/dev **`62ae72a5`** · 변경 없음 · alembic head = **`0047_staff_work_day`**)

## 1. 고침 2 — 재검수 2 N1 ~ N3 (`review-doc-2-report.md`)

- N1 006 `:758` 「취소 카드 배지 회색」 → 결정(취소 · 노쇼 = 배지 · 경고 · 버튼 없음)대로
- N2 007 `:428` 「수납하기」 생기는 경우 목록에 W8(취소된 수납필요 줄만) · OQ-R58 더함
- N3 `20-spec.md:48` 요약에 취소 · 노쇼 제외 · 바운스 셸 화면만
- lint `--strict` products/day ERROR 0

## 2. 사용자 · 코디 결정(다시 열지 마라)

- SPEC PR 은 **머지하지 않는다**(Delivery = pending baseline).
- Delivery Issue = **2개**(한 이슈 안에 BE · 웹 같이 · 앱 범위 밖):
  - **A. 수납** — 007 고침 21 경고 · 버튼(단계 무관 · 취소 · 노쇼 없음 · 금액 0 「수납하기」) · U-8 「선불 차감」 줄 · 006 ㉒ 미수 ⓑ(R54 개정 · 옵션 가격 VAT 한 번) · 원내 현황 영향
  - **B. 예약 카드 · 바운스 · 예약자명** — 006 ㉒ 카드 배치(DTO `english_name` · `is_new` 세 값 · 유령 · 미리보기) · 002 ㊸ 바운스(셸 화면만) · 007 U-3 이름 → 고객 차트
  - A · B 는 독립(같은 파일이 겹치면 WP 에 적어라 — 예 `reservations_detail.html`).
- migration 은 필요 없을 것으로 본다(칸 추가 없음). 필요하면 번호 = head `0047` 다음 · 이유를 적어라.
- **테스트 = 건드린 부분만**(각 WP 완료 조건에 「바꾼 파일 · 그 테스트만」).
- **완료 조건**:
  - A: 홍길삼(DEMO · 12-10) 방문 같은 꼴(같은 옵션 산 count 1 · 줄 2 · 하나 수납필요)에서 경고 · [n원 수납] · 수납 필요 = 옵션 가격(VAT 한 번) · 선불 차감 줄 — **로컬 KOS 데모 실물 e2e 1회**(QA) · OQ-R53 VAT 확인(옵션 전체 비율 SELECT) · OQ-R58 실물 있는지 dev DB SELECT
  - B: 카드 표면 × 상태(초진 · 재진 · 모름 · 직원 유무 · 수납필요 · 긴 이름) 화면 캡처 · 셸 화면 끝 튕김 · 흰 바탕 안 보임(문진 · 로그인 그대로) · 예약 상세 이름 → 고객 차트 열림

## 3. 할 것

1. 고침 2 → SPEC **커밋 · push · draft PR**(→ `main`). 제목 예 `docs(day): 예약 카드 · 수납 버튼 · 선불 차감 · 예약자명 → 고객 차트 · 바운스 — dev 피드백 (006 ㉒ · 007 고침 21 · 002 ㊸)`. 본문은 지난 #974 · #981 꼴. **머지하지 마라.** pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고에 적어라.
2. WP 2개(A · B) — 범위(결정 · SPEC 절 인용) · BE ↔ 웹 계약(SPEC 절 이름 그대로) · 완료 조건(위) · 되돌리기.
3. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = 앞 작업과 같은 방식(origin/main `3267a1ff` + target_delta · review_surface 첫 줄 = 이번 draft PR · `spec-baseline:pending`). 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 만들지도 적용하지도 마라** — 코디가 사용자 위임으로 receipt 를 만들어 준다(다음 지시). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/delivery/`
4. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(PR 번호) → 커밋 · push 해서 같은 PR 에 얹어라(lint 0 error).

## 금지
코드 수정 · SPEC 계약 변경(필요하면 멈추고 보고) · PR 머지 · 화면 문구 짓기 · 이슈를 2개보다 잘게 쪼개기 · receipt.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/delivery-1-report.md` — SPEC PR 번호 · 커밋 sha · Issue 번호 2 · **각 이슈 plan_digest** · WP 표 · 막힌 것. 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] planner Delivery 1 완료 — <한 줄>" --enter`
