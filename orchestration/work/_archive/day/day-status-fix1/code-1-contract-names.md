# code 1 계약 이름 고정 (코디 12-09 · frontend 질문 답)

1. A4 — 보기 `detail.customer.name_pronunciation`(str|None) · 수정 `customer_form.name_pronunciation` · 저장 form `name_pronunciation` — **backend 가 이미 이 이름으로 넣음**(services/reservation_detail.py). 확정.
2. B1 — 방 상세 시술 줄 원장 직무 = 시술 줄 dict 키 **`doctor_badge`**(str · 빈 글 = 직무 없음) · 붙은 직원 `badge` 빈 글이면 템플릿에서 배지 생략. **backend 가 policies/hospital_board.py(또는 그 dto)에서 이 이름으로 채운다.**
3. B3 ② 판 번호(`routers/hospital_board.py` → 조각 `data-day-hb-version` = `board_events.current_version`) · B3 ④(`routers/reservations_streams.py` `reservation_stream_events(..., board_only=True)` 로 원내 현황 스트림은 type=reservation 안 보냄) = **frontend 가 한다**(routers 는 frontend 경로). backend 는 이 두 파일을 건드리지 마라.
4. B3 ③ 칸 서명 = 서버 값 없음 · **day.js 가 새/옛 방 칸 HTML 을 n분 글자 빼고 견줌**. backend 는 서명 값을 만들지 않는다.
