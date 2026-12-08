# day-reservations-fix3 code 1 결과 보고 — frontend

## 상태: done (커밋 · push 없음 — 워크트리 변경만)

## 수행 — 템플릿 · 조각 · 정적 파일

| 묶음 | 파일 | 한 것 |
|---|---|---|
| A (#340) | `templates/partials/reservations_book.html` | R2 「지정원장」(칸 · 콤보 이름 · 머리 주석) · R3 칸 순서 = 예약그룹 · 유입 경로 · 지정원장 / 귀가희망시각 · 통역필요 / 희망시술(textarea · 안내 글자 없음) / 예약 메모(자리 글 「날짜 / 지점 / 특이사항」) · 귀가희망시각 콤보 `discharge_at`(옵션 = 예약 시간과 같은 그룹 칸 · 값 `HH:MM` · 빈 값 「선택」) · 통역필요 콤보 `interpreter_language`(「통역 불필요」 + `book.interpreter_languages` · 처음 값 `book.interpreter_language`) · 바꾸기 모드 = 세 칸 보기만(OQ-D79) |
| A | `templates/partials/reservations_book_who.html` | 고객 찾기 줄에 `data-day-res-who-interp`(그 고객 통역 code) |
| A | `static/day.js` | `resBookSlots` 가 귀가희망시각 목록도 고른 그룹으로 거름(목록 밖이면 「선택」으로) · `resBookInterp` — 고객 고르면 그 고객 통역 · 새 고객 = 「통역 불필요」 |
| A | `routers/reservation_detail.py` | `BOOK_FIELDS` += `discharge_at` · `desired_procedure` · `interpreter_language` |
| C (#342) | `templates/partials/reservations_detail.html` | D1 예약 단계 바닥 [상담사 ▴] · [관리실 ▴] 뺌(접수부터 그대로) · D3 「지정원장」 줄 이름 · title 「지정원장 바꾸기」 · 콤보 이름 · D4 [여권 스캔] = 신분확인 줄 오른쪽 · [문진 QR] = 초진 문진 줄 오른쪽 · D5 이름 줄 [고객 정보 수정](`editable.customer_edit` · 결과 전 잠금) → 그 자리 수정(성명(여권 · 외국인만) · 국가번호 셀렉트 + 번호(`data-day-phone`) · 생년월일 + 성별 · 국적 + 통역 · [취소] · [저장]) · 고객 칸 6줄 = 보기 · 수정 모두 28px 줄 · D7 「{국적} / {통역 이름}」 · 비면 국적만 · OQ-D80 유입채널 아래 「귀가희망시각」 · 「희망시술」(없음 「—」) |
| C | `templates/partials/reservations_display.html` | `display_buttons` → `qr_button` · `scan_button`(조건 · 팝오버 그대로) |
| C | `routers/reservation_detail.py` | `GET /reservations/visits/{visit_id}/customer/edit`(→ `reservation_detail.customer_edit_view`) · `PUT /reservations/visits/{visit_id}/customer`(→ `reservation_writes.save_customer` · 응답 = 보기 모달 · 큐에 넣었으면 `HX-Trigger-After-Swap` `day:res-queued{action: customer, message: ""}` → 새 모달 결과까지 잠금 · 알림 글자 없음) · 알림 「지정원장 · {값}」 |
| C | `styles/app.css` | `.day-res-dt__kv.is-line`(28px 줄 · cc-ledger-heading 과 같은 규칙 — 시안이 빌려 쓴 클래스를 예약 상세용으로) · `.day-res-dt__kv.is-pre`(희망시술 줄바꿈 그대로) |
| B (#341) | `templates/partials/reservations_parts.html` | `columns[].past_spans` → `.day-res-past`(닫힘 `.day-res-gray` 와 따로) |
| B | `static/day.js` | 지난 시간 면 자리 놓기(gray 와 같은 조각) · [+] · 빈 칸 누르기 = 지난 시간 면 위도 됨 · 옮기기 놓을 자리 = 지난 시간 면 막음(OQ-R52) |
| B | `styles/app.css` | `.day-res-past` = `--ms-gray-200`(시안 B1) |
| B2 | `templates/partials/reservations_dialogs.html` · `static/day.js` · `styles/app.css` | 하위 상자 없앰 · [동행 추가] 누름 = 같은 상자 안 「‹ 동행 추가」 머리 + 구분선 + 후보 조각(같은 GET · PUT) · 머리 누름 = 세 줄 메뉴로(OQ-D84) · 호버 열기 없앰 · 길어지면 화면 안으로 다시 놓음 · `.day-res-ctx__sub` CSS 뺌 |
| 빌드 | `static/day.css` | `npm --prefix scripts/frontend run build` 1회(재현 `--check` 같음) |
| 시험 | `tests/day/web/test_reservation_fix3_screen.py`(새 · 20) · `test_reservation_book_screen.py` · `test_reservation_detail_screen.py` · `test_reservation_loop2_screen.py`(바뀐 기대값만) | |
| 고정본 | `scripts/frontend/tests/fixtures/reservations-page.html` | ⚠ allowed_paths 밖 — 우클릭 메뉴 마크업이 바뀌어 `DAY_UPDATE_FIXTURES=1` 로 다시 씀(손으로 안 고침 · 생성물). 되돌리면 `test_브라우저_시험_고정본은_지금_렌더와_같다` 가 깨진다 |

## 검증

| 명령 | 결과 |
|---|---|
| `uv run pytest -q tests/day/web/test_reservation_fix3_screen.py` + 바뀐 예약 화면 시험 8파일 | **116 passed** |
| `node --test scripts/frontend/tests/*.test.mjs` | 202 pass · 0 fail |
| `node backend/day/styles/build.mjs --check` | 같음 |
| prettier --check · eslint · stylelint(day.js · app.css) | 통과 |
| ruff format/check(라우터 · 시험 4) · mypy(라우터) | 통과 |
| 인라인 `<script` · `style=` grep(바꾼 템플릿 6) | 0 |

**FAIL (내 경로 밖 — 코디 · backend 몫)**: `tests/architecture/test_screen_copy.py::test_화면_문구는_근거_표에_있는_것만` — 새 글자 5 개를 근거 표에 넣어야 함: 「지정원장」(R2 · D3) · 「귀가희망시각」 · 「희망시술」(R3 · OQ-D80) · 「고객 정보 수정」(D5 · 시안 D1) · 「지정원장 바꾸기」(D3). 옛 글자 4개(「의사 지정 바꾸기」 · 「지정 의사」 · 「의사 지정」 · 「의사 지정 ·」)는 이제 화면에 없음(표에서 빼도 됨).

로컬 스택 · 실물 e2e = 안 함(지시서 §4 — 코디 몫).

## 계약 대조

- form 이름 `discharge_at` · `desired_procedure` · `interpreter_language` = 계약 그대로(시안의 `desired_discharge` · `desired_procedures` 이름은 따르지 않음).
- 보기 값 이름 = `code-1-contract-view.md` 그대로 · backend 서비스(현재 워크트리)와 이름 맞음 확인(`customer.interpreter_language{code,name}` · `reservation.desired_discharge_at` · `desired_procedure_note` · `editable.customer_edit` · `customer_form` · `past_spans`).
- 시안과 다름: D2 셀렉트 = `ms-input day-input--ss` 안 `<select>`(시안 고침 2 그대로) · 28px = 새 `is-line` 규칙(시안은 `cc-ledger-heading` 빌림 — 같은 규칙).

## 이슈 · 코디가 확인할 것

1. **OQ-D82**: 앞날 예약 상세 = 바닥 줄을 그리지 않음(남는 것이 없음) — 사람 확인.
2. 귀가희망시각 목록에 「선택」 되돌림 옵션 없음(시안 A1 그대로 — 한 번 고르면 빈 값으로 못 돌림). 그룹을 바꾸면 비워짐.
3. D5 저장 응답에 알림 글자 없음(SPEC 「글자 = 시안 없음」) · 400 · 409 = 공용 오류 토스트 · 수정 칸 그대로.
4. B 「verify-day-web RV-06 갱신」(`.agents/skills/verify-day-web/features/reservations.md`)은 내 경로 밖 — 안 함.
5. 「사용자가 실물에서 만날 자리」: 등록 창 칸 3개 · 상세 [고객 정보 수정] 그 자리 수정 · 상세 통역 줄 · 두 줄 · 예약 단계 바닥 [접수]만 · 현황판 지난 시간 진한 회색 + [+] · 우클릭 동행 추가가 같은 상자 안.

## 추가 — 코디 지시(경로 밖 두 곳 · 이번만 넓힘)

| 파일 | 한 것 |
|---|---|
| `backend/tests/architecture/test_screen_copy.py` | 근거 표에 새 글자 5(「지정원장」 · 「귀가희망시각」 · 「희망시술」 · 「고객 정보 수정」 · 「지정원장 바꾸기」 — 근거 = DAY-SPEC-007 고침 19 R2 · R3 · D3 · D5 · OQ-D80 · 시안 A1 · D1) · 옛 4(「의사 지정 바꾸기」 · 「지정 의사」 · 「의사 지정」 · 「의사 지정 ·」) 뺌 |
| `.agents/skills/verify-day-web/features/reservations.md` | RV-06 — 우클릭 [동행 추가] = 같은 상자 안 「‹ 동행 추가」 머리 + 후보 목록 · 후보 없음 「같은 시간 예약 없음」 · 머리 누름 = 세 줄 메뉴 · 저장 뒤 메뉴 닫힘 |

검증: `uv run pytest -q tests/architecture/test_screen_copy.py` = **2 passed** · ruff check · format 통과.
- 고침(코디): PUT …/customer 가 `ProfileRejected`(KOS 연결 있음 ∧ KOS id 없음 409 「연결된 고객 정보를 확인할 수 없어요.」)를 잡아 그 status · 글자로 공용 오류 토스트(`HX-Reswap: none` · `X-Day-Error: customer_profile_rejected` = 끼우기 표시일 뿐 · 본문 code 없음) · day.js `resWriteRefused` 가 수정 폼 거절은 모달을 다시 받지 않음(수정 칸 그대로) · 시험 1 추가 — fix3 파일 21 passed · ruff · mypy · prettier · eslint 통과.

## 고침 1 (코드 검수 1 — frontend 절)

| 지적 | 고친 파일 | 한 것 |
|---|---|---|
| F1 | `templates/partials/reservations_detail.html`(`f_select`) | 지금 값이 목록 밖(예 +66 · TH)이거나 비었으면(성별 null) 그 값 · 빈 option 을 맨 앞에 넣어 골라 둠 → 브라우저가 첫 option 을 고르지 않음 |
| F2 | `static/day.js`(`resDupPick` 새 이름 함수) · `partials/reservations_dialogs.html`(`data-day-res-dup-interp`) | [이 고객으로 예약] 때 그 고객 통역으로 `resBookInterp` 뒤 다시 보냄 |
| F3 | `routers/reservation_customer.py`(새 · 122줄) · `routers/reservation_detail.py`(701 → 627) · `routers/reservations.py`(include) · `tests/architecture/customer_copy.py`(새 · 고객 차트 근거 표) · `tests/architecture/test_screen_copy.py`(701 → 518) | 고객 정보 수정 GET · PUT 옮김 · 근거 표 나눔 · 기준선 · 제외 없음 |
| W1 | `reservations_detail.html` · `day.js`(`resSettle`) | `detail.customer_pending`(backend 이름)이면 [고객 정보 수정] = 보이고 disabled · `{write_id}` 이면 `data-day-res-cust-wait` → 그 쓰기 결과(SSE)에 모달 다시 받음 |
| W2 | `day.js`(`resRefreshDetail`) | 수정 칸(`[data-day-res-cust-form]`)을 연 동안 상세 다시 받기 안 함(입력 유지 · [저장] · [취소]가 다시 그림) |
| W5 | `.agents/skills/verify-day-web/features/reservations.md` | RV-08(B1 오늘 지난 시간 [+] · 옮기기 막음) · RV-11(D6 날짜 꼴) · 새 RV-13(R3 등록 창 새 칸 · 지정원장 · F2) · RV-14(D5 · D1 · D4) |
| W7 | `partials/reservations_book.html` | 귀가희망시각 맨 앞 「선택」(빈 값 · 늘 보임 — 그룹 없는 줄) · 바꾸기 모드 값 없음 = 「—」 |

시험: `test_reservation_fix3_screen.py` 25 passed(새 F1 · W1 · W7 반영) · 바뀐 `test_reservation_book_screen.py` 19 passed · 함께 돈 detail · 고정본 51 passed · JS `res-fix3.test.mjs`(F2 · W2 새 2) 포함 204 pass · `./scripts/test.sh --pure -q backend/tests/architecture` **395 passed** · CSS `--check` 같음 · prettier · eslint · ruff · mypy 통과.

## 고침 2 (코드 검수 2 — N1 · N2 · N3)

| 지적 | 고친 파일 | 한 것 |
|---|---|---|
| N1 | `backend/tests/architecture/test_agency_screen_copy.py` | import 를 `customer_copy`(CUSTOMER_COPY) 와 `test_screen_copy`(HIDDEN · VISIBLE) 로 나눔 · type: ignore · 기준선 없음 |
| N2 | `backend/day/static/day.js`(`resCustUnlock` · `resSettle`) · `scripts/frontend/tests/res-fix3.test.mjs` | 기다리던 쓰기 결과가 오면 수정 칸이 열려 있을 때 [저장](`data-day-res-cust-save`) disabled 만 풂(다시 받지 않음 그대로) · JS 시험 1 |
| N3 | `backend/day/templates/partials/reservations_detail.html`(`f_select` now_label) · `test_reservation_fix3_screen.py` | 목록 밖 국적 option 글자 = 보기 줄과 같은 정책 이름표(`nation_name` — TH 태국 · VN 베트남 · PH 필리핀 · 모르는 코드는 그대로). 국가번호 「+82」 두 줄은 backend(`customer_form.dial` 숫자만) 몫 |

검증: `cd backend && uv run mypy`(저장소 설정 = 루트에서 실행) **Success · 965 files · 0 error** · `test_reservation_fix3_screen.py` 23 + `test_agency_screen_copy.py` 1 = 24 passed · `res-fix3.test.mjs` 3 pass · eslint · prettier · ruff · CSS `--check` 같음.

## 고침 3 (E1 ~ E5 · Delivery v2 · 계약 이름 표 v2)

### 바꾼 파일
- `templates/partials/reservations_detail.html` — 「국적/통역」 → **「국적」**(국적만) · 연락처 아래 **「SNS」** 줄(`cu.sns` · 비면 「미입력」) · 「유입채널」 → **「유입 경로」** · 귀가희망시각 아래 **「통역」** 줄(`rv.interpreter_language.name` · 없음 「—」) · D5 수정 칸: 통역 빠짐 · **SNS 한 줄**(`sns_type` 셀렉트 「선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타」 = SnsType 값 + `sns_id` 인풋) · 두 칸 줄(연락처 · SNS · 생년월일/성별) = `kv_pair`(`is-pair`) · 국적 = 한 칸 전체
- `templates/partials/reservations_display.html` — E4: 진행 칸에서 `opened` 안 그림(「링크 복사하기」용 숨은 링크만 남김 · 배지 「입력 중」 뺌) · 「초진 문진」 줄 = `questionnaire.input_at` 있으면 「작성 필요」 · 「6개월 경과」 자리에 「입력 중 · {input_at}」 · 건강정보 「문진 전」 판정 = `questionnaire.time`(input_at 만 실린 경우 대비)
- `templates/partials/reservations_book.html` — **[예약 변경] 창 세 칸 고침**(처음 값 = `book.discharge_at` · `interpreter_language` · `desired_procedure` · 고른 열 목록 밖 귀가희망시각 = 그 「HH:MM」 한 줄 앞에) · 등록 처음 통역 = 늘 「통역 불필요」(서버 값 무시)
- `reservations_book_who.html` · `reservations_dialogs.html` · `static/day.js` — 고침 1 F2 되돌림(`data-day-res-who-interp` · `data-day-res-dup-interp` · `resBookInterp` 없앰)
- `routers/reservation_detail.py` — `SCHEDULE_FIELDS` += `discharge_at` · `desired_procedure` · `interpreter_language`(키 없음 = 서비스로 안 감 · 우클릭 옮기기 폼 = start · group_id 만 그대로)
- `routers/reservation_customer.py` — `CUSTOMER_FIELDS` = name · dial · phone · **sns_type · sns_id** · birth_date · gender · nationality(통역 = 400)
- `styles/app.css` → `day.css` — `.day-res-dt__kv.is-pair`(반반 · nowrap · 자식 flex 1 1 0)
- 시험: `test_reservation_fix3_screen.py`(26) · `test_reservation_detail_screen.py` · `test_reservation_book_screen.py` · `test_reservation_detail_display_screen.py` · `res-fix3.test.mjs`(RB-11 = 통역 안 건드림) · 고정본 `reservations-page.html` 다시 만듦
- 문구 근거 표 `test_screen_copy.py`: 더함 「기타」 · 「계정」(aria-label 「SNS 계정」 — SPEC E3 「계정 인풋」) · 「입력 중 ·」 / 뺌 「유입채널」 · 「고객이 입력 중 ·」 · 「입력 중」(배지) / 「국적」 · 「통역」 근거 갱신
- `verify-day-web/features/reservations.md` — RV-06(후보 국적 한글) · RV-13(통역 처음 값 · [예약 변경] 세 칸 · 옮기기 그대로) · RV-14(SNS · 국적 · 통역 줄 · 유입 경로 · 반반) · RV-11(입력 중 = 초진 문진 줄)

### 계약 v2 대조(화면이 읽는 이름 — backend 가 이 이름으로)
- 상세: `detail.reservation.interpreter_language{code,name}|None` · `detail.customer.sns`(글|None) · `detail.reservation.candidates[].nationality`(한글 · 화면은 그대로 그림)
- 문진(웹): **`detail.questionnaire.input_at`**(`YYYY.MM.DD HH:MM`|None · 앱 `inputAt` 의 웹 짝 — 이름 제안) · 문진 행 없음 + 열린 요청 = `questionnaire = {input_at, time: None, …}` · 행 있음 = `time` 있음
- D5: `detail.customer_form.sns_type`(SnsType 값 | "") · `sns_id` · (interpreter_language · interpreter_languages 안 읽음)
- 등록 / 변경: `book.discharge_at` · `book.interpreter_language`(바꾸기 모드 = 그 방문 값 · 등록 모드 = 안 읽음) · `book.desired_procedure`
- PUT form: `/customer` = 표 v2 그대로 · `/schedule` = 창 세 칸 같은 이름 · 옮기기 = 키 없음

### 시험 수치
- 화면 시험(fix3 · book · detail · display · loop2 · reservations) + architecture: **480 passed** · architecture 단독 395 passed
- JS `npm test` 205 중 204 · 실패 1 = `agency-form.test.mjs` 생년월일(부하 때 시간 — 단독 8/8 pass · 내 범위 밖)
- eslint · stylelint · prettier · ruff · ruff format · CSS 재현 = 통과
- mypy(루트): 2 error = `backend/tests/day/board/test_reservation_fix3_detail.py:240 · :289` `Customer.interpreter_language_code`(backend 시험 — 모델 옮기는 중 · 내 경로 밖)

### 남은 것
- `detail.questionnaire.input_at` 이름 확정 필요(backend 와 맞춤)
- backend 가 v2 보기 값을 실을 때까지 실제 화면은 통역 줄 「—」 · SNS 「미입력」(가짜 값 시험으로만 확인)

## 고침 4

- N1: `test_screen_copy.py:424` 「통역필요」 근거 = 「DAY-SPEC-007 고침 19 R3 등록 창 칸 「통역필요」 · OQ-D79 [예약 변경] 창 · 시안 A1」(옛 「국적/통역 「{국적} / 통역필요」」 근거 뺌) — `test_screen_copy.py` 2 passed · ruff 통과.

## 고침 5

- `reservations_detail.html` [상담 대기] `hx-include` += `#reservation-detail [data-day-res-today]`(「오늘」 ✓ 체크박스 `name="line_ids"` — 체크한 것만 실림 · [상담 대기]는 [시술만 진행] 끔일 때만 보이는 단추라 조건 그대로 · ✓ 없음 = 키 없음)
- `routers/reservation_detail.py` `POST …/consultation-waiting` 받는 칸 += `line_ids`(여러 개 · `many="line_ids"`) → `reservation_writes.consultation_waiting(session, current, visit_id, form, lines, now)` — **[시술 대기]와 같은 꼴(form 다음 위치 인자 `line_ids: list[str]`)로 부름 · backend 서명이 이렇게 바뀌어야 mypy 0**(지금 2 error = 이 한 곳 · backend 서명 대기)
- 시험 `test_reservation_detail_stages_screen.py`: 단추 hx-include 기대 갱신 + 새 `test_상담_대기는_오늘_체크한_시술권을_같이_보낸다`(L1 · L2 → `["L1","L2"]` · 없음 → `[]`) — 25 passed · ruff 통과

## 고침 7 (-ci 브랜치 · 미커밋)

- **F1** 상세 「지정원장」 = 보기만(글자) · 값 단추 · 고르기 목록 · day.js 여는 처리 · 라우터 `PUT …/doctor` 입구 없앰(backend `set_doctor` 지움과 맞춤) · 고치기 = [예약 변경] 창
- **F2**(시안 G1 ~ G6 · backend `detail.questionnaire_request` · `detail.scan_request`) 회색 진행 칸 없앰. 초진 문진 줄 = 배지 「대기」 + 「남은 시간 mm:ss」(G3 · 기기로 보냈으면 줄 아래 「{기기}에 표시 중」) → 「입력 중 · …」(input_at) → 「제출됨 · …」 · 시간 지남 = 처음 모양(「시간이 지났어요」 없음). 신분확인 줄 = 「{기기}에 보냈어요 · 여는 중…」 / 「{기기}에서 스캔 중 · 촬영 대기 중…」 + [취소] · 시간 지남 · 끝 = 「미확인」. 숨은 링크(링크 복사하기)는 그대로
- **F3** 고객 정보 수정 국가번호 · SNS 종류 · 성별 · 국적 = `day-combo`(28px `day-combo--ss` 한 규칙) · 목록 밖 값 앞줄 규칙(검수 F1 · N3) 그대로 · select 0
- **F4** 수정 칸 열 때 연락처 처음 값 = `phoneApply`(`resCustPhoneInit` — 수정 폼 안 번호 칸만) · JS 시험 1
- **F6** 생년월일 = 예약일과 같은 DS 달력(`birth_button` · `birth_popover` — dialogs) + 머리 「YYYY년 MM월」 → 연도 목록(1900 ~ 올해 · 지금 값 근처 스크롤) → 월 → 일 · 오늘 뒤 못 고름 · 손 입력 그대로 · 고객 정보 수정 · 등록 창 새 고객 둘 다 · JS 시험 1
- **F8** 원인: 서버 값(`book.start` = `HH:MM` · 그룹 칸 `start` = `HH:MM`)과 day.js 는 맞음 — 그 방문 시각이 그 열 그날 운영표 간격 칸에 없으면(`services/reservation_detail.py:426-443` 이 운영표로만 칸을 만듦) `reservations_book.html` 예약 시간 콤보가 고른 값을 못 찾아 「시간 선택」. 고침 = 바꾸기 모드에서 칸에 없는 그 시각 한 줄을 그 열 것으로 앞에 둠(글자 = 「HH:MM」) · 화면 시험 1(10:30 칸 위 · 10:15 칸 밖)
- **F9** 담당자 칸 = 지금처럼 회색 · 값 = `b.assignee`(_book_values = 로그인 직원) — 화면 변경 없음(form 칸 없음)
- **F10** 바닥 [상담사 ▴] 줄 = 공용 방 고르기 줄(`day-opt` · 고른 줄 = :checked 바탕) · 「선택됨」 글자 안 씀(room_picker 꼴) — 관리실 줄도 상태 글자 그대로 + 고른 방 = :checked 바탕
- 시험: web 전체 + architecture **787 passed** · JS res-fix3 5 pass · 문구 근거 「지정원장 바꾸기」 뺌 · `check.sh --static` **통과**(`.local/checks/20261208-204115-60665` — 앞 두 판은 `agency-form.test.mjs` 생년월일 부하 flaky 1 · 단독 8/8)
