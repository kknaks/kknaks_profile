# BE ↔ FE 계약 보충 1 (2026-11-28 · FE 알림)

- 병원 쪽 예약 요청 목록 카드의 보낸 쪽 이름(Rule 14): `services/reservation_request_reads.py` `read_list` 의 각 항목에 **새 키 `sender`**(str).
  - 에이전시 스레드 = `agency.name`
  - 아니면 지금 규칙(`client in (None, "linky")` → 「링키」 · 그 밖 = 빈 글자)
- FE 는 `templates/partials/reservations_request_list.html:23` 에서 `sender` 를 그린다. 상세 창 · 알림 제목의 보낸 쪽 이름도 같은 값(BE 몫).
