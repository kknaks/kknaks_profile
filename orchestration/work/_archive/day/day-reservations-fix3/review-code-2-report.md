# 리뷰 리포트: day-reservations-fix3 code 검수 2 (고침 1 재검수 · 2026-12-08)

대상: 워크트리 `kknaksss/day-reservations-fix3`의 커밋하지 않은 변경 가운데 고침 1이 건드린 곳.
대조 기준은 `code-fix-1-instructions.md`(정본), `review-code-1-report.md`, `code-1-be-report.md` · `code-1-fe-report.md`의 「고침 1」 절이다.

## 판정: FAIL (새로 생긴 1건 · 고치기 쉬움)

검수 1에서 나온 F1 ~ F3과 W1 ~ W9는 지시서대로 모두 닫혔다. F1은 코드를 읽고 시험을 돌려 실제로 확인했다.
그런데 F3에서 라우터와 근거 표를 나누면서 **strict mypy가 1건 실패**한다. 이 상태로는 `check.sh`를 통과하지 못하므로 FAIL로 둔다(N1). 한 줄만 고치면 된다.

## 실행한 명령과 수치

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh -q`: fix3_flow · fix3_detail · test_sync_fix3_columns · care_rules · fix3_screen · book_screen · detail_screen (7파일 · 일회용 격리 PG/Redis) | **90 passed** (18.7초) |
| `./scripts/test.sh --pure -q backend/tests/architecture` | **395 passed** |
| `node --test tests/res-fix3.test.mjs` (F2 · W2) | **2 pass** |
| `ruff check backend scripts` · `ruff format --check` | 통과 · 1013 files formatted |
| `uv run --frozen mypy` | **1 error**: `tests/architecture/test_agency_screen_copy.py:5` (N1) |

## 검수 1 지적별 닫힘 표

| # | 상태 | 확인한 자리 · 근거 |
|---|---|---|
| F1 | **닫힘** | `services/reservation_customer.py:49-118`: 연락처는 양쪽을 `normalize_phone`으로 맞춘 뒤 비교한다(`+82`와 `82`가 같고, 앞의 0도 무시한다). 국적과 성별은 대문자로 맞추고 빈 값은 None으로 본다. 목록 검사(`DIALS` · `NATIONS` · `GENDERS`)는 **값이 바뀐 칸에만** 건다. 화면 `f_select`(`reservations_detail.html:58-63`)는 지금 값이 목록에 없거나 비어 있으면 그 값(또는 빈 option)을 맨 앞에 넣고 골라 둔다. 그래서 브라우저가 첫 option을 고르는 일이 없다. 시험: `test_reservation_fix3_flow.py:305` ① 6칸 전부를 값 그대로 보내면 큐 0, `write_id` None · `:342-378` ② `+82` / 국적 TH / 성별 · 국적 null인 경우 각각 통역만 바꾸면 큐 0, DAY 통역만 바뀌고 다른 칸은 그대로 · `test_reservation_fix3_screen.py:372` 목록 밖 값과 빈 값을 골라 두는 화면. 모두 통과 |
| F2 | **닫힘** | `day.js:4400` `resDupPick`는 다시 보내기 전에 `resBookInterp(data-day-res-dup-interp)`를 부른다. `reservations_dialogs.html:103`은 `c.interpreter_language`(코드 문자열 · `reservation_detail.py:147`)를 싣는다. backend 보조로 `reservation_book.py`는 키가 없으면 값을 그대로 둔다. JS 시험 1개와 flow 시험 `:381`이 통과한다 |
| F3 | **닫힘 (N1 남음)** | `routers/reservation_detail.py` 627줄 · 새 `routers/reservation_customer.py` 123줄 · `test_screen_copy.py` 518줄 · 새 `customer_copy.py`. 기준선이나 제외는 쓰지 않았다. architecture 395 passed. 다만 mypy가 깨졌다(N1) |
| W1 | **닫힘** | `policies/reservation_detail.py:143`에서 `customer_edit = can_detail`로 바꿨다. `services/reservation_detail.py:109` `customer_pending`은 순서 키 `customer:{id}`인 열린 outbox를 보고 `{write_id}`를 준다. 화면 `:149-152`는 이때 단추를 보여 주되 disabled로 그리고 `data-day-res-cust-wait`를 단다. `day.js:3157`은 그 쓰기 결과가 오면 모달을 다시 받는다. 저장할 때는 `require_ready`가 409를 그대로 낸다. 앱 JSON은 `from_internal`이 칸을 하나씩 골라 담으므로 영향이 없다 |
| W2 | **닫힘** | `day.js:3079-3087` `resRefreshDetail`는 `[data-day-res-cust-form]`이 열려 있으면 상세를 다시 받지 않는다. [저장]이나 [취소]를 누르면 다시 그린다. JS 시험 1개 통과. 남은 작은 부작용은 N2 |
| W3 | **닫힘** | `reservation_request_settle.py:_copy_values`: 확정 순간 방문 사본이 없으면 그 요청 조작 기록에 `attachVisitId` · `desiredProcedure`를 넣어 둔다. 고객이 없을 때는 `interpreterLanguage`도 넣는다. `reservation_book_attach.attach`(`:95-131`)는 `request_create/update`도 읽는다. `attach`는 `settle()` 맨 앞에서 돈다. `settle()`은 동기화 회차 끝(`emr_sync.py:374`)에서도 불리므로, 사본이 생긴 뒤 처음 도는 회차에 값이 붙는다. 요청 조작 기록의 원래 payload에는 이 키들이 없어서 엉뚱한 기록이 잡히지 않는다. fix3_detail 시험 통과 |
| W4 | **안 함 (지시서대로)** | be 리포트에 한 줄로 적혀 있다. 2일 창 한계는 그대로 남는다 |
| W5 | **닫힘** | `verify-day-web/features/reservations.md`: RV-08(B1) · RV-11(D6) · 새 RV-13(R3 · F2) · RV-14(D5 · D1 · D4) |
| W6 | **닫힘** | 새 `tests/day/emr/test_sync_fix3_columns.py`: 고객 · 방문 동기화 upsert를 다시 돌려도 새 칸 2개는 그대로다. 통과 |
| W7 | **닫힘** | `reservations_book.html:147` 귀가희망시각 맨 앞에 「선택」(빈 값) · `:144` 바꾸기 모드에서 값이 없으면 「—」 |
| W8 | **닫힘** | F2 보조와 같다. 키가 없으면 값을 그대로 둔다(flow `:381`) |
| W9 | 그대로 (코디가 확인함) | 고정본 재생성 |

## 새 지적

### N1 (FAIL) strict mypy 실패: 근거 표를 나눈 뒤 다시 내보내는(re-export) import
- 자리: `backend/tests/architecture/test_agency_screen_copy.py:5` `from tests.architecture.test_screen_copy import CUSTOMER_COPY, HIDDEN, VISIBLE`
- 원인: F3에서 `CUSTOMER_COPY`를 `tests/architecture/customer_copy.py`로 옮겼고, `test_screen_copy.py:16`은 그것을 import만 한다. strict mypy(implicit re-export 금지)는 이 import를 `attr-defined` 오류로 본다. pytest는 import가 되므로 통과하고, mypy만 실패한다. 실제로 돌려 보니 965파일 중 1 error였다. fe 리포트에는 「mypy 통과」라고 적혀 있었고, be 리포트는 이 오류를 「frontend 진행 중」으로 미뤄 두었다.
- 근거: AGENTS.md 「strict mypy 필수 통과」 · `check.sh`.
- 고칠 층: frontend(시험). `from tests.architecture.customer_copy import CUSTOMER_COPY`와 `from tests.architecture.test_screen_copy import HIDDEN, VISIBLE`로 나눠 쓰면 된다. 기준선 추가나 `# type: ignore`는 금지다.

### N2 (WARN · 낮음) 수정 칸을 연 동안 다른 쓰기 결과가 와도 [저장] 잠김이 풀리지 않음
- 자리: `reservations_detail.html:146`(`[저장]` `{% if wait %} disabled`)과 `day.js:3079`(수정 칸이 열려 있으면 다시 받지 않음)
- 실패하는 경우: 그 방문에 다른 쓰기가 반영 대기인 상태에서 [고객 정보 수정]을 열면 [저장]이 꺼진 채로 그려진다. 그 쓰기 결과가 와도 W2 때문에 다시 받지 않으므로 [저장]이 계속 꺼져 있다. 직원은 [취소]를 눌렀다가 다시 열어야 한다. 데이터는 잃지 않는다. 다만 [고객 정보 수정] 단추 자체가 `wait`이면 disabled라서(`:152`) 이 상태에서 칸을 여는 경로는 드물다. W2의 「더 단순한 쪽」을 고른 대가로 보고 사람이 판단한다.
- 층: frontend(필요하면 결과가 왔을 때 `[data-day-res-cust-save]`의 disabled만 푼다).

### N3 (WARN · 표시) 수정 칸 국가번호 · 국적 select에 원값 option이 한 줄 더 보임
- 자리: `services/reservation_detail.py:293-297` `customer_form.dial = customer.phone_country_code`(KOS 원값 `+82` · `+00`, 고정본 `kos_questionnaire_submit_legacy.json:7`)과 `f_select`
- 내용: KOS 고객은 거의 다 `+82` 원값을 가지고 있다. 이 값이 목록 값 `82`와 달라서 맨 앞에 「+82」 option이 하나 더 생기고, 그 아래 「+82 대한민국」이 따로 보인다. 목록 밖 국적은 이름이 아닌 코드(「TH」)로 보인다. 정책에는 TH · VN · PH 이름표가 있다(`policies/reservation_detail.py:162-165`). 저장은 정규화해서 비교하므로 **값은 맞다**. 화면 시험(`fix3_screen.py:381`)은 `dial="66"`(+ 없는 값)만 넣어서 이 꼴을 잡지 못한다.
- 고칠 층: backend(`customer_form.dial`을 숫자만 남긴 값으로) · 필요하면 frontend(목록 밖 국적은 이름표로 글자 표시). 시안에 없는 글자 꼴이니 사람이 확인한다.

### N4 (WARN · 낮음) 정규화가 안 되는 옛 연락처 고객은 통역만 바꿔도 400
- 자리: `reservation_customer.py:80-83`
- 내용: 지금 사본의 번호가 4 ~ 15자리 밖이면(앞의 0을 뺀 뒤 짧은 옛 값 등), 지금 값을 나타내는 `_phone_key`는 원값을 그대로 쓴다. 하지만 form 쪽 `normalize_phone`이 먼저 `InvalidRequest`를 던진다. 그래서 그 고객은 통역만 바꾸는 것도 400으로 막힌다. KOS 값을 보면 드물다. 원값끼리 먼저 비교하는 고객 차트 방식(`customer_profile.py:139`)으로 바꾸면 사라진다.
- 층: backend.

## 고침이 새로 깬 곳 점검 (N1 말고는 없음)

- **경로 · 순서**: `GET /reservations/visits/{id}/customer/edit` · `PUT /reservations/visits/{id}/customer`가 새 라우터에 있고 `routers/reservations.py`의 `include_router(customer_router)`로 붙는다. 화면 시험이 두 경로를 모두 지나며 통과했다.
- **권한**: GET은 `reservation` view와 `reservation.detail` edit을 본다. PUT은 `writable_session`(CSRF · 쓰기 세션)과 `reservation.detail` edit을 보고, 서비스도 한 번 더 본다. 나누기 전과 같다.
- **CSRF**: 폼은 `ui.write_attrs`로 붙이고, `_form`은 `CSRF_FIELD`를 모르는 칸에서 뺀다.
- **오류 처리**: `ProfileRejected`가 오면 rollback한 뒤 그 status로 공용 토스트를 띄운다(`X-Day-Error` · `HX-Reswap: none`). `day.js:3404`는 수정 칸이 4xx를 받으면 칸을 그대로 둔다. 400과 409는 전역 처리기가 맡는다.
- **import**: `reservation_customer` → `reservation_detail`(DETAIL_TEMPLATE · QUEUED_EVENT · render_detail_modal) 방향으로 한쪽만 가서 순환이 없다. ruff 통과.
- **앱 JSON**: `ReservationDetailResponse.from_internal`이 칸을 하나씩 골라 담으므로 새 키 `customer_pending`이 응답에 새지 않는다(forbid 설정에도 문제없음).
- **JS**: `resDupPick`가 `resBookInterp`보다 먼저 선언되지만 실행할 때만 부르므로 TDZ 문제가 없다. eslint · prettier는 fe가 통과를 보고했고, JS 시험 2개는 이번에 직접 돌려 통과했다.

## 직원이 실물에서 만날 자리 (갱신)

1. **[고객 정보 수정]에서 통역만 바꾸고 [저장]**: 이제 KOS 쓰기가 생기지 않고 DAY 통역만 바뀐다(F1 닫힘). 다만 국가번호 칸에 「+82」와 「+82 대한민국」이 두 줄로 보이고, 목록 밖 국적은 「TH」처럼 코드로 보인다(N3). 고르지 않고 그대로 저장하면 문제없다.
2. 번호가 아주 짧거나 긴 옛 연락처 고객은 통역만 바꿔도 「형식」 400 토스트가 뜬다(N4 · 드묾).
3. 중복 안내 → [이 고객으로 예약]: 그 고객에게 저장된 통역이 콤보에 들어간 채로 예약된다. 통역이 지워지지 않는다(F2 닫힘).
4. 반영 대기 중에는 [고객 정보 수정] 단추가 **보이되 꺼져 있다**. 결과가 오면 저절로 다시 켜진다(W1).
5. 수정 칸을 연 채 동기화나 다른 직원의 쓰기가 와도 입력이 그대로 남는다(W2). 그 대신 그동안 상세의 다른 줄은 새로 고쳐지지 않으므로 [취소]나 [저장] 뒤에 반영된다.
6. 예약 등록 창: 귀가희망시각을 「선택」으로 되돌릴 수 있다(W7). 008 예약 요청 [예약 생성]의 희망시술은 확정 순간 방문 사본이 없어도 다음 동기화 회차에 붙는다(W3). 2일이 지나면 붙지 않는다(W4 · 그대로).
7. 그 밖(상세 「통역필요」 추정 없음 · 문진 「제출됨 · YYYY.MM.DD HH:MM」 · 예약 단계 바닥 줄 · 오늘 지난 시간 [+] · 배포 순서 migration 0045 → 서버 → 앱)은 검수 1과 같다.

## 참고

- 검수 1에서 「같음」으로 본 부분 가운데 고침이 건드리지 않은 곳(migration 0045 · BANNED_TOP · B1 · D1/D3/D4/D6/D7 · 앱)은 다시 보지 않았다.
- 실패 가운데 이번 변경과 무관한 것은 없다. N1도 고침 1의 F3 분리 때문에 생겼다.
