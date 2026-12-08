# code-1 frontend 진행
- A 등록 창 · 통역 — reservations_book.html · reservations_book_who.html · routers/reservation_detail.py(BOOK_FIELDS 3칸) · day.js(resBookSlots 귀가희망시각 · resBookInterp) — fix3 시험 6
- C 예약 상세 — reservations_detail.html(D1 · D3 · D4 · D5 · D7 · OQ-D80) · reservations_display.html(qr_button · scan_button) · routers(GET customer/edit · PUT customer · 「지정원장 ·」 알림) · app.css(is-line 28px · is-pre) — fix3 시험 13
- B 현황판 · B2 — reservations_parts.html(past_spans → .day-res-past) · day.js(자리 놓기 · 옮기기 놓기 막음) · reservations_dialogs.html + day.js(같은 상자 동행) · app.css(.day-res-past · ctx__sub 뺌) — fix3 시험 1 · loop2 시험 고침
- 검증: 화면 시험 9파일 116 passed · JS 202 pass · CSS 빌드 --check 같음 · prettier · eslint · stylelint · ruff · mypy(라우터) 통과 · 인라인 script/style 0
