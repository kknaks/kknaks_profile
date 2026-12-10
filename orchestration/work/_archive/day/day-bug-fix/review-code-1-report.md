# 리뷰 리포트 — day-bug-fix / code 1 (2026-12-10)

대상: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix` 미커밋 변경 31 + 새 1(`backend/tests/day/web/test_reservation_bugfix_screen.py`) · base `origin/dev` `62ae72a5`
대조: code-1-instructions §2 · Issue #358 · #359 · SPEC draft(mediness#988) 006 개정 ㉒ · 007 고침 23(+고침 1) · 002 개정 ㊸ · `_RESUME.md` §2 · be/fe 보고

## 판정: WARN

FAIL 0 · WARN 5. 계약 이름은 backend 와 frontend 가 똑같이 쓴다. 미수 R54 개정 · 경고 · 버튼 · 선불 차감 · 카드 · 바운스 · 예약자명도 SPEC 과 같다.
WARN-1(고객 차트 미수납만 예전 R54)과 WARN-2(`count` 빈 값 가지)는 코디가 정해야 한다.

### 직접 실행 (1회 · 로컬 격리 인프라만)
- `scripts/test.sh -q` 바꾼 테스트 11파일(amounts · care_rules · detail_rules · reservation_rules · display_rules · board/pronunciation_flow(infra) · inhouse_queries(infra) · web/bugfix(새) · web/reservations_screen · web/detail_screen · architecture/screen_copy) → **187 passed**(15.9s)
- `ruff check` · `ruff format --check`: 바꾼 Python 23파일 모두 통과
- `node backend/day/styles/build.mjs --check` → exit 0(`day.css` 가 `app.css` 빌드 결과와 같음) · 워크트리 변화 없음
- `app/` 변경 0 · `backend/migrations` 변경 0

---

## 항목별 대조 (§2 1 ~ 10)

| # | 항목 | 결과 | 근거(파일:줄) |
|---|---|---|---|
| 1 | 계약 이름 `payment.{product_total, prepaid, discount, total, received, unpaid, warn, payment_required, settled, button}` | 같음 | `policies/reservation_treatments.py:266-279` · 템플릿 `reservations_detail.html:337-361` |
| 1 | `editable.payment_button` | 같음 | `policies/reservation_detail.py:144-146` · 서비스 전달 `services/reservation_detail.py:216` |
| 1 | 카드 `is_new: bool\|None`(null 안 접음) · `english_name` | 같음 | `dtos/reservation.py:149,160` · `policies/reservations.py:320,332` · `presentation/reservations.py:50` |
| 1 | 앱 JSON `isNew`(뜻 그대로) · `englishName` 추가 · `payment.prepaid` 추가만 · `visitType` 없음 | 같음 | `schemas/reservations.py:61-64,251-253` · `schemas/reservation_detail.py:156-158,381` |
| 1 | `detail.customer.customer_id` | 같음(BE 가 내고 FE 가 같은 이름으로 씀) | `services/reservation_detail.py:256` ↔ `reservations_detail.html:164` |
| 2 | ⓑ C · L · F · 회차 환산(R50) · 셀 회차 = C≥L→0 / min(F, L−C) · 취소 줄 L·F 제외 · 한 회 값 VAT 한 번 | 같음 | `policies/reservation_amounts.py:45-76` · `queries/reservation_inhouse.py:68-87`(`due_task_scope` — 취소 제외 · 같은 옵션 줄 L) · OQ-R53 실측(price = 공급가 17/17)으로 `price + VAT` 가 「한 번」임을 확인(be 보고) |
| 2 | 같은 셈을 쓰는 표면 | 예약 상세 · 원내 현황 탭 · 원내 현황 화면(hospital_board 가 같은 `inhouse_rows`)은 같은 값 · **고객 차트 미수납은 다름 → WARN-1** | 호출처 전수: `policies/reservation_inhouse.py:106` · `policies/reservation_treatments.py:252,258` · `queries/reservation_detail.py:279`(received 만 · 영향 없음) · `services/customer_collection.py:68` |
| 3 | 경고 = 수납필요 ∧ 취소·노쇼 아님(단계 무관) | 같음 | `reservation_treatments.py:275` · 007 L401 고침 1 |
| 3 | 버튼 자리 = 오늘 ∧ 취소·노쇼 아님 ∧ (PAY_STAGES ∨ 수납필요) · 오더 메모 PAY_STAGES 그대로 | 같음 | `reservation_detail.py:141-146` · 007 L407 |
| 3 | 템플릿 단계 필터 · `due > 0` 전용 조건 제거 · 미수 0 ∧ 수납필요 = 「수납하기」 · 예약/접수 가지에도 버튼(단계 버튼 앞) | 같음 | `reservations_detail.html:359-371,387-411` · 바닥 줄 바깥 `not past and not cut` 이중 보호(`:378`) |
| 4 | 선불 차감 = 상품 합계 아래 · 할인 위 · 0 = 「0 원」 · D51 비움에도 값 · 재무 권한 없음 = None + 칸 자체 안 그림 | 같음 | `reservations_detail.html:338` · `services/reservation_detail.py:196` · `prepaid_amount` 상태·수단 규칙 = R49 가 빼는 몫(`reservation_amounts.py:93-105`) |
| 5 | 카드 3줄 · 이름만 말줄임 · 초진/재진/없음 · 영어 이름 같으면 없음 · 직원 왼쪽 · 수납 필요 오른쪽 · 귀가 뱃지 회색 | 같음 | `reservations_parts.html:81-99` · `app.css` `.day-res-card__top/__en/__foot/__new.is-re` · 006 L283-310 |
| 5 | 취소·노쇼 [수납 필요] 없음 | 같음(정책 그대로 `policies/reservations.py:322-324`) | — |
| 5 | 유령 = 카드 복제 · 미리보기 틀 · null = 뱃지 없음 · 새 고객/고른 고객 없음 = 초진 | 같음 | `day.js:4076-4094,4151-4173` · `reservations.html:33` · `reservations_dialogs.html:111`(국적 = `nation_name` — 카드와 같은 글자) |
| 6 | 바운스 = `.day-app` 셸만 · 바탕 `--day-secondary` · 로그인/약관/문진/에이전시는 `block body` 를 덮어써 `.day-app` 없음 · `.day-card__scroll` 안 건드림 · 빌드 일치 | 같음 | `app.css:272-278` · `base.html:23-27` · build `--check` 0 |
| 7 | 예약자명 = 요청 창과 같은 hx(`hx-get` · `#customer-chart-root` · `hx-sync replace` · `hx-push-url=false` · `data-cc-open`) · 「준비중입니다」 제거 | 같음 | `reservations_detail.html:165` · `day.js`(4660 줄 삭제 · 저장소 전체에서 그 글자 0건) |
| 7 | `test_screen_copy.py` | 「준비중입니다」 삭제 타당. 새 글자 둘은 등록한 표가 틀림 → WARN-4 | — |
| 8 | 앱 무변경 · migration 없음 · 고정본 재생성 | 맞음. 고정본 diff 는 카드 마크업과 Jinja `{#- -#}` 공백 정리뿐 | `scripts/frontend/tests/fixtures/reservations-{page,fragment}.html` |
| 10 | 테스트 · ruff | 187 passed · 통과 | 위 「직접 실행」 |

AGENTS 계층 규칙: router 가 DB 를 만지는 곳 0 · 인라인 script/style 0 · CDN 0 · 손으로 고친 CSS 0(빌드 일치) · 새 모델 노출 0. 범위 이탈 없음: test_screen_copy 는 코디 허용, 고정본은 생성물이다.

---

## FAIL

없음.

## WARN

### WARN-1 고객 차트 「미수납」만 옛 R54 그대로 → 같은 방문인데 표면마다 값이 다르다 (be · 코디 결정)
- 위치: `backend/day/queries/customer_collection.py:28-38`(`covered` = 같은 방문 살아 있는 수납 건에 같은 옵션 항목이 **하나라도** 있으면) · `:59`(`~covered`) → `services/customer_collection.py:68` `due_tasks_amount((), rows)`
- 무엇이 다른가: `due_tasks_amount` 함수는 바뀌었지만 조회가 같은 옵션을 산 줄을 먼저 다 걸러 낸다. 이번 버그 방문(C1 L2 F1)에서 예약 상세 · 원내 현황 탭 · 원내 현황 화면은 미수 108,900 을 보이고, 고객 차트 미수납은 그 옵션 줄을 **아예 그리지 않는다**(0). 그런데 이번 고침으로 예약 상세 이름을 누르면 바로 그 고객 차트가 열린다(B4). 같은 화면 흐름에서 두 값이 나란히 보인다.
- 근거: 브리프 §2-2(「고객 차트 미수납 … 가 같은 값을 내나」) · Issue #358 「원내 현황 영향」(`customer_collection.py:68` … 「시그니처가 바뀌면 같이 맞춤(뜻 그대로)」) · 006 ㉒ ⑥ 은 세 표면만 적고 고객 차트는 적지 않는다. 이슈 글자대로면 범위 밖으로 읽을 수 있다(시그니처 그대로라 「뜻 그대로」). be 보고의 「안 고침 — 뜻 그대로」는 함수에 대해서만 맞다. 조회 필터는 옛 R54 그대로다.
- 고칠 방향: (가) 범위 안으로 본다면 be 가 `unpurchased_due_tasks` 의 `~covered` 를 `due_task_scope()` + 산 회차 C(count 합)로 바꾼다. 셈은 `_due_tasks_unpaid` 하나로 모은다. 고객 차트 시험(`tests/day/**/customer_collection*`)도 같은 조합 표로 맞춘다. (나) 범위 밖으로 둔다면 Issue #358 · spec-sync 에 「고객 차트 미수납 = 옛 R54(알려진 차이)」를 적고 2루프로 넘긴다. **코디 결정 필요.** 리뷰어 의견은 (가)다. 버그가 난 바로 그 방문에서 값이 갈린다.

### WARN-2 `purchase_item.count` 빈 값 가지 = 옛 R54(산 적 있으면 뺌) — dev 에 실재 (코디 · SPEC 결정)
- 위치: `policies/reservation_amounts.py:67`(`option in bought and bought[option] is None` → 건너뜀) · `:80-90` `_bought`
- 사실: be 의 dev SELECT 결과 null 132/1070(그중 `option_type = group` 99)이다. 같은 방문 · 같은 옵션 수납필요 줄이 있는 것도 5건 있다. 이런 방문에서는 이번 버그 꼴(추가 회차 미수 0)이 그대로 남는다. 화면에는 경고와 「수납하기」(금액 0)가 뜬다. 006 ㉒ 는 OQ-R54 를 「정하지 않음」으로 열어 두었다. 회차를 지어내지 않은 선택은 SPEC 과 충돌하지 않는다.
- 고칠 방향: 코드는 그대로 두고, 「null = 옛 R54」를 Issue #358 · spec-sync(OQ-R54)에 적는다. 이걸로 바꿀지(예: null = 1)는 사람이 정한다. 시험은 `count null` 1줄이 지키고 있다(be 보고).

### WARN-3 `CLOSED_STAGES` 이름이 두 파일에서 뜻이 다르다 (be · 낮음)
- `policies/reservation_treatments.py:38` `CLOSED_STAGES = {canceled, no_show}`(새로 만듦)
- `policies/reservation_detail.py:17` `CLOSED_STAGES = {canceled, no_show, completed}`(기존 · 뜻 다름)
- `policies/reservation_detail.py:90` `CUT_STAGES = {canceled, no_show}`(새 값과 똑같음)
- 지금 동작은 맞다. 그러나 경고와 버튼이 같은 「취소 · 노쇼」 판정을 서로 다른 상수 둘에 따로 두고 있다. 게다가 한쪽은 이름이 같은데 뜻이 다르다. 나중에 import 를 바꾸면 귀가 단계의 경고가 조용히 꺼질 수 있다.
- 고칠 방향: `reservation_treatments.py` 가 `reservation_detail.CUT_STAGES` 를 import 한다(policies 사이 import 는 허용 범위다). 그게 안 되면 이름을 `CUT_STAGES` 로 맞춘다. 근거: 007 고침 1 W2 「취소 · 노쇼(`CUT_STAGES`)는 정책에서 명시적으로 뺌」.

### WARN-4 화면 글자 표 — 「수납하기」 · 「선불 차감」을 보이지 않는 글자 표(HIDDEN)에 넣음 (fe · 낮음 · 조용히 통과)
- 위치: `backend/tests/architecture/test_screen_copy.py:478-479`(HIDDEN = aria-label · title 표 — `:394` 주석)
- 두 글자는 화면에 보이는 버튼 글자와 수납 정보 줄 글자다. 검사는 VISIBLE ∪ HIDDEN 합집합이라 어느 표에 넣어도 초록이 된다. fe 보고(「VISIBLE 에 추가」)와 실제 코드도 다르다.
- 고칠 방향: 두 줄을 `VISIBLE` 로 옮긴다(근거 글은 그대로).

### WARN-5 「수납필요 → 버튼 자리」의 서비스 연결은 끝에서 끝까지 지키는 시험이 없다 (be · 낮음 · 조용히 통과)
- `services/reservation_detail.py:216` `payment_required=bool(payment["payment_required"])` 는 맞게 들어가 있다. 다만 정책 시험(`test_reservation_detail_rules`)은 `editable()` 을 직접 부른다. 화면 시험(`test_reservation_bugfix_screen`)은 `editable.payment_button` 을 가짜 값으로 넣는다. 그래서 이 한 줄이 빠져도 187개가 다 초록이다.
- 고칠 방향: 기존 infra 흐름 시험(`board/test_reservation_pronunciation_flow.py` 꼴) 하나에 「예약 단계 · 오늘 · 수납필요 줄」을 넣고 `detail.editable.payment_button is True` 를 단언한다. 아니면 QA 실물 확인(아래 Q2)으로 대신한다.

## 조용히 통과하는 자리 (모음)
1. WARN-4 — 글자 표 합집합 검사라 어느 표에 넣어도 초록이다.
2. WARN-5 — 서비스 → `editable(payment_required=)` 연결은 가짜 값 화면 시험 때문에 빠져도 초록이다.
3. `InhousePurchaseItemRowData.count` 기본값 = 1(`dtos/reservation_inhouse.py:59`). 그런데 infra factory(`test_reservation_inhouse_queries` `Clinic.item`)는 count 를 넣지 않아 DB 에서 null 이 된다. 옛 R52 · R54 사례는 「null = 옛 R54」 가지로 값이 그대로 통과한다(be 보고 4). 새 셈의 C 를 infra 에서 지키는 것은 새 사례 1건뿐이다. 정책 시험(DB 없음)이 조합 표를 다 지키고 있으니 FAIL 은 아니다.
4. 바운스 시험(`test_루트_바운스는_…`)은 CSS 글자 grep 이다. 실제로 튕기지 않는지는 실기(B3)로만 확인된다.
5. 취소 · 노쇼 화면 시험은 서버 `editable.payment_button=True` 를 넣는다. 그래도 버튼이 없는 것은 템플릿 `not cut` 가드 덕분이다. 정책 쪽 제외는 `test_reservation_detail_rules` 가 따로 지킨다. 두 겹 다 있어 괜찮다.

## 직원이 실물에서 만날 자리 (QA 에 넘길 실물 확인 목록)
- **Q1 버그 방문 꼴**(홍길삼 DEMO 꼴: 같은 옵션 산 count 1 · 같은 옵션 줄 2 · 하나 수납필요 · 선불카드 결제)
  - 예약 상세: 경고 · [108,900원 수납] · 수납 필요 108,900 · 선불 차감 273,900 · 수납 완료 0
  - 원내 현황 탭 카드와 원내 현황 화면(`/hospital-board`) 금액이 예약 상세와 같은지
  - **고객 차트 미수납: 지금은 그 줄이 안 보임(WARN-1)** — 차이를 캡처한다
- **Q2 단계 × 수납필요**: 예약 · 접수 · 상담 대기 · 상담 진행 · 귀가에서 수납필요 줄이 있으면 경고와 수납 버튼이 보이는지(단계 버튼 **앞**) · 미수 0 이면 「수납하기」 · 수납 중이면 「KOS에서 수납 중」 · 취소 · 노쇼 · 지난 날은 버튼 없음(지난 날은 경고만 남음). 이 확인이 WARN-5 를 대신한다.
- **Q3 선불 차감 0 원 줄**: 선불카드 거래가 없는 방문에서도 「선불 차감 0 원」이 늘 보인다(SPEC 대로 · 직원이 낯설어할 수 있음). 재무 권한이 없는 계정은 칸이 통째로 숨는다.
- **Q4 예약 카드**
  - 「이름 | 국적」 + 초진/재진(KOS is_new 빈 고객 = 뱃지 없음) · 2줄 영어 이름 · 3줄 담당자 ↔ 수납 필요
  - 긴 이름은 이름만 말줄임(국적 · 뱃지는 보임)
  - **15분 짧은 카드는 2 · 3줄이 잘림**(OQ-R56)
  - 귀가 카드 재진 뱃지 회색
  - 끌기 유령
  - 등록 미리보기: 고른 고객 is_new 모름 = 뱃지 없음(전엔 초진)
- **Q5 예약자명**: 예약 상세 이름 → 고객 차트가 상세 **위에** 뜨는지(top layer 순서 · 상세는 `<dialog>` showModal) · 닫으면 상세와 포커스가 돌아오는지 · 「준비중입니다」가 없는지
- **Q6 바운스**(맥 Chrome 트랙패드)
  - 예약 현황 · 시술 현황 · 원내 현황 · 고객 차트 · 설정에서 끝 튕김과 흰 바탕이 없는지
  - medikit 쪽 `body` 배경 규칙이 이기지 않는지
  - `.day-card__scroll` 안에서 판으로 넘김이 그대로인지
  - 로그인 · `/q` · 약관 · `/agency` 는 그대로 튕기는지

## 참고 (기존 부채 · 이번 범위 밖)
- 미수 금액 원천(취소 줄 제외)과 플래그 원천(`reservation_detail_care.py:103-113` — 취소 줄 포함)이 갈린다. 그래서 「취소된 수납필요 줄만 있음」이면 경고 + 「수납하기」(금액 0)가 뜬다. SPEC 007 L428 · #358 non_goals 에 적힌 의도라 지적하지 않는다.
- OQ-R55(다른 날 시술권 + 플래그 늦게)는 F 상한으로 한 회차를 셀 수 있다. 열린 채 둔다.
