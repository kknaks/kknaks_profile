# [code 1루프] Delivery #358 · #359 구현 — backend · frontend(웹) 공통 지시

너는 이 지시서를 받은 **한 층의 워커**다(브리프 제목의 `[backend]` · `[frontend]`). **앞 맥락이 없다.** 이 파일 + 네 브리프 §5 · §8 · §9 만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/<네 역할>/role.md`(+ 같은 폴더)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix` — branch `kknaksss/day-bug-fix` = `origin/dev` **`62ae72a5`**(alembic head `0047_staff_work_day`). `AGENTS.md` 먼저. **두 워커가 같은 워크트리를 나눠 쓴다** — 네 allowed_paths 밖은 절대 건드리지 마라. 남의 변경을 되돌리지 마라.
- **커밋 · push · PR 금지**(코디 몫). **앱(`app/`) 은 범위 밖**(사용자) — 건드리지 마라.

## 1. 계약 · 범위 SoT

- **Delivery Issue 2개 본문** — `gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`: **#358 A 수납 · #359 B 예약 카드 · 바운스 · 예약자명**. 각 본문의 target_delta · 계약 · acceptance · code surface · non_goals 가 범위다.
- SPEC(계약 원천 = mediness draft PR **#988** `238c5287`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec/products/day/20-spec/` — **spec-007 고침 23**(검수 리포트의 「고침 21 · OQ-D89 ~ D91」 = 고침 23 · OQ-D101 ~ D103) · **spec-006 개정 ㉒**(+ 고침 1 · 2) · **spec-002 개정 ㊸**. SPEC 과 이슈가 다르면 멈추고 `[질문]`.
- 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-day-bug-fix.md`(1차 · 2차 KOS 원문 · 닿는 표면 **전수** — 목록 밖에서 FAIL 이 난다) · `delivery-1-report.md`(WP 표 · 계약 · 완료 조건) · `_RESUME.md` §2(결정 표)

## 2. 계약 이름(고정 — delivery-1-report 「BE ↔ 웹 계약」)

- **A**: 서버 `payment.{product_total, prepaid, discount, total, received, unpaid, warn, payment_required, settled, button}` — `prepaid` 새 칸(살아 있는 수납 건 거래 중 `payment_type = prepaid_card` 합 · R49 · R53 부호 · 상태 규칙). `warn` = 살아 있는 작업 중 `payment_required` ∧ 예약 취소 · 노쇼 아님(단계 무관). 버튼 자리 = 오늘 ∧ 취소 · 노쇼 아님 ∧ (시술 대기 ~ 귀가 대기 ∨ `payment_required`). 미수 ⓑ = 006 ㉒ 「ⓑ 세부」(C · L · F · 셀 회차 상한 · 한 회 값 = 옵션 가격 **VAT 한 번**). 금액 0 ∧ 수납필요 → 버튼 글자 「수납하기」. 선불 차감 줄 = 할인 금액 **위** · 0 이면 「0 원」. 앱 JSON = `payment.prepaid` 추가만(앱 코드는 안 고침).
- **B**: 카드 DTO `is_new: bool | null`(null 을 false 로 접지 않음) · `english_name: str | null` · 앱 JSON `isNew`(bool 그대로 — 뜻 · 값 유지) + `englishName` 추가만 · `visitType` 없음. 예약 상세 이름 버튼 → `/customers/{customer_id}/chart` 를 `#customer-chart-root` 로(예약 요청 창 `reservations_request_window.html:30-31` 과 같은 방식) · `day.js:4660` 「준비중입니다」 제거. 바운스 = **직원 셸(`.day-app`) 화면만** 루트 overscroll 막기 + 루트 바탕 = 셸 색 · 로그인 · 약관 · 문진 `/q` · 에이전시 그대로 · `.day-card__scroll` 「판으로 넘김」 유지.

backend 가 계약을 바꿔야 하면 멈추고 `[질문]`(frontend 가 같은 이름으로 짓고 있다).

## 3. 순서 (네 층 안에서)

- backend: **A → B**. A = `policies/reservation_amounts.py`(R54 개정 · VAT) · `queries/reservation_treatments.py` `payment_rows`(`count` · 줄 상태 · 거래 수단) · `policies/reservation_treatments.py`(`WARN_STAGES` → 단계 무관 · 취소 · 노쇼 제외 · `prepaid`) · `policies/reservation_detail.py`(`PAY_STAGES` · `payment_button` · `CUT_STAGES`) · 같은 함수를 쓰는 **원내 현황**(`policies/reservation_inhouse.py`) · **고객 차트 미수납**(`services/customer_collection.py:68`) 같이 · 스키마(웹 · 앱 JSON). B = `dtos/reservation.py` 카드 · `policies/reservations.py:316-330` · `queries/reservations.py` · 스키마.
- frontend: **A → B**(backend 계약 이름으로 먼저 지어도 된다). A = `templates/partials/reservations_detail.html`(경고 · 금액 칸 · 선불 차감 줄 · 버튼 `:353 · 357-361 · 392-399`). B = `reservations_parts.html:73-97` 카드 · `reservations.html:34` 미리보기 틀 · `static/day.js`(유령 복제 · 미리보기 `:4075-4080 · 4144-4147` · `:4660`) · `styles/app.css`(카드 `.day-res-card*` · 루트 바운스 · 바탕) — CSS 빌드가 있으면 빌드.
- 한 묶음을 끝내면 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/code-1-<층>-progress.md` 에 한 줄씩(묶음 · 바꾼 파일 · 테스트 수치) 적고 다음 묶음으로 — 터미널이 죽어도 이어 가게.

## 4. 검증 — **건드린 부분만**

- 네 브리프 §8 verify 그대로, 단 **네가 만들거나 고친 테스트 파일만** 각 1회. 전체 스위트 반복 금지.
- backend 실물 확인(완료 조건): dev DB **SELECT 만**(`ssh day-db` 터널 · 비밀값 `~/.config/day/` · 컬럼 · enum 먼저 확인) — **OQ-R53**(라라필 옵션 `price_amount` · `supplied_amount` · `vat_amount` vs 구매 108,900 · 옵션 전체 `price_amount = supplied + vat (+ tax_free)` 성립 비율 → VAT 한 번 구현의 근거) · **OQ-R58**(`count` > 1 항목 + 같은 옵션 수납필요 줄 실물 유무). 결과를 리포트에 · 결과가 SPEC 과 다르면 멈추고 `[질문]`.
- 로컬 스택 · 사용자 포트 · 프로세스 금지 · KOS 호출 금지(전체 e2e 는 QA 가 따로).
- 테스트에 새 화면 글자를 지어 넣지 마라(SPEC 글자만 — 「선불 차감」 · 「수납하기」 · 「재진」 · 「초진」).

## 5. 하지 말 것

앱 · 문구 짓기 · migration(필요하면 멈추고 `[질문]`) · DB 쓰기 · 커밋 · push · PR · 배포 · 다른 층 파일.

## 6. 보고

`/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/code-1-<층>-report.md`(`<층>` = be · fe) — 묶음별 바꾼 파일 · 계약 준수 · 테스트 수치 · 실물 SELECT(backend) · 「사용자가 실물에서 만날 자리」 · 미결. 완료 보고 = 브리프 §9 두 명령(subject 「<층> 완료: code 1」).
