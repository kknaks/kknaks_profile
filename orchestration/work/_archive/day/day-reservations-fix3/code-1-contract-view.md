# code 1 — 화면 보기 값 이름(코디 확정 12-08 · frontend 제안 그대로)

backend 는 서비스 · 보기 값을 **이 이름으로** 만든다. 바꿔야 하면 멈추고 `[질문]`. 계약표(`code-1-instructions.md` §2)와 함께 고정.

## A 등록 창 `book`

- `interpreter_languages[{code, name}]` — `sort_order` 순
- `interpreter_language` — 처음 `code | None` · 바꾸기 모드 = 그 고객 값
- `discharge_at` — `'HH:MM' | None`(바꾸기 모드 = 보기)
- `desired_procedure` — `str`(바꾸기 모드 = 보기)
- 고객 찾기 `search.items[]` · `book.customer` 에 `interpreter_language`(`code | None` — 고르면 통역 칸 처음 값)
- 예약 시간 목록 `label` = `'HH:MM'`(R1)

## C 상세 `detail`

- `customer.interpreter_language` — `{code, name} | None`
- `reservation.desired_discharge_at` — `'HH:MM' | None`
- `reservation.desired_procedure_note` — `str | None`
- `editable.customer_edit` — `bool`(= `reservation.detail` edit · 단계 · 날짜 무관)

## D5 고객 정보 수정

- `GET /reservations/visits/{visit_id}/customer/edit` = detail_view 값 + `detail.customer_form{name, dial, phone, birth_date('YYYY.MM.DD'), gender, nationality, interpreter_language, dials[{code, label}], nationalities[{code, name}], interpreter_languages[{code, name}]}`
- 서비스: `reservation_detail.customer_edit_view(session, current, visit_id, now, origin)`
- 저장: `reservation_writes.save_customer(session, current, visit_id, form, now) -> outcome`(`write_status` · `write_id` 있으면 큐 · 없으면 DAY 저장 끝)
- 라우터(GET · PUT) = frontend

## B

- `columns[].past_spans[{start_min, end_min}]` 그대로
