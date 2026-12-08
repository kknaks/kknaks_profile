- A(진행): 0045 migration · 모델 · interpreter_languages · reservation_book_attach · book 검사/저장 · writes DISCHARGE · outbox_rules discharge · 008 복사 · R1 label · agency 지정원장 — 테스트 대기
- C(구현): detail_view 통역 · 두 줄 · editable.customer_edit · consult_pick 접수만 · customer_edit_view · reservation_customer.save_customer(reservation_writes 재노출) · D6 날짜+시각 · 앱 JSON 칸 — 테스트 대기
- B(구현): policies closed_spans · past_spans · gray_spans(에이전시용 합침 유지) · 보기 past_spans · 앱 pastSpans — 테스트 대기
- 테스트: 바꾼·만든 테스트 10파일 205 passed(1회 실패=테스트 인자 중복 → 고침 → fix3_flow 8 passed) · fix3_detail 6 passed · 이웃 backend 테스트 12파일 248 passed · architecture 394 passed/1 failed(frontend test_screen_copy.py 701줄) · mypy 962 OK · KOS 실물 = 코디 답 대기
- 실물(KOS DEMO): A reserve+귀가희망시각 2xx·일치·취소 / B 오늘 지난 13:30 reserve 2xx·취소 / C 개인정보 한 행 2xx·일치·되돌림 — 로그인 해제 · 리포트 code-1-be-report.md
- 고침 1: F1 정규화 비교 · W8 키 있을 때만 · W3 미룸 attach · W6 동기화 시험 · W1 customer_pending — 38+7 passed · 이웃 204 passed
- 고침 2: N3 dial 숫자만 · N4 원값 먼저 비교 — 22 passed

## 고침 3 (2026-12-08)
- 지시서 code-fix-3 backend 절 + delivery-2 이름 표 v2 · SPEC 007 보충 2/3 읽음.
- migration 0045 visit 통역 · 등록/attach/008 복사 방문 칸 · [예약 변경] 세 칸(visit_now 바로 저장 · W4 귀가 키) · SNS 저장 · 보기 값(sns · input_at · 예약 통역 · 후보 한글 국적) · 앱 JSON.
- KOS DEMO 실물 ①~④ 완료(null 은 KOS 가 버림 → 빈 글로 비움) · 취소 · 복구 · 로그인 해제.
- 시험 1회 + 내 시험 인자 고침 재실행 · 이웃 134 passed · mypy 0 · 리포트 「## 고침 3」.

## 고침 4 (2026-12-08)
- 검수 3 F1 · W1 · W2 · W3 · N2 고침 · 시험 3파일 1회 39 passed · mypy 0 · 리포트 「## 고침 4」.

## 고침 5 실물 (2026-12-08)
- KOS DEMO [상담 대기] + 시술권 작업 순서 A · B 둘 다 2xx · 중복 없음 · 시술권 IN_USE/복구 · 두 예약 COMPLETED · 로그인 해제. 리포트 「## 고침 5 실물」. 구현은 SPEC 고침 5 대기.

## 고침 5 구현 (2026-12-08)
- [상담 대기] + line_ids 시술권 작업(실물 A 순서) · 중복 방지(CHAIN_EVENTS) · OQ-D88 귀가 · ticket_lines 모듈 분리 · 시험 7 새 + 15 · 438 passed · mypy 0 · 리포트 「## 고침 5」.
