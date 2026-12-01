# 2루프 1 L2 계약 (frontend 제안 · 코디 확정 12-01)

- `GET /reservations/visits/{visit_id}/companions` → **HTML 조각** `partials/reservations_ctx_companions.html`(frontend 가 만듦)
- backend 가 넘기는 값: `visit_id`(str) · `candidates` = `services/reservation_detail.py` `_companions` 후보 list 그대로 `{visit_id, name, nationality, group_id, checked}`
- 권한 = 동행 edit(`reservation.companion`) · 없으면 지금처럼 403
- 저장 = 기존 `PUT /reservations/companions/group` 그대로(웹 `hx-swap none` → 표 다시 받기)
- 라우트(`routers/reservation_detail.py`) = frontend · service `reservation_detail.companion_candidates(session, current, visit_text, now) -> {visit_id, candidates}` = backend(12-01 코디 답)
