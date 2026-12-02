# 고침 3 (frontend) — 「예약 요청」 목록 카드: 확정 스레드는 「확정」 배지

근거: `code-fix-11-be-report.md` §3 · 미결 1 — 고침 11 로 확정 스레드(안 읽은 외부 글)가 목록에 다시 드는데
카드 배지 `kind_badge(it.kind)` 가 마지막 버전 종류(대개 「신규」)라 새 요청으로 오해됨.

## 변경
- `backend/day/templates/partials/reservations_request_list.html`
  - `it.status == "confirmed"` → `status_badge("confirmed")`(상세 창 머리 · 스레드 머리와 같은 매크로 — 글자 「확정」 · 색 `going-wait` 재사용, 새 글자 없음)
  - 그 밖(요청됨) → 기존 `kind_badge(it.kind)` 그대로
  - 머리 주석의 값 목록에 `status` 추가
- backend 변경 없음 — `read_list` 항목에 `status` 가 고침 11(28f5a10e)에서 이미 들어 있음.
- `backend/tests/day/web/test_reservation_requests_screen.py`
  - 목록 고정값에 `status: "requested"` 추가
  - 새 테스트 `test_확정_스레드_카드는_확정_배지_요청됨은_종류_배지` — 확정 카드 = 「확정」 + `day-badge--going-wait` · 「신규」 없음 / 요청됨 카드 = 「취소」 종류 배지 그대로

## 검증
- 화면 테스트 + 고침 11 테스트(`test_reservation_request_confirmed_list.py`) + `test_reservations_screen.py`: 41 passed · 2 skipped(infra — check.sh 에서 실행)
- `scripts/check.sh` 전체 통과 — 구조 · ruff · format · mypy · taut-audit · taut-check · frontend(node 178 pass / 0 fail) · tests 3651 passed
  (evidence `.local/checks/20261202-151535-16385`)

## 커밋
- `3e773f94` fix(day): 「예약 요청」 목록 — 확정 스레드 카드는 「확정」 배지 — `kknaksss/day-write-transaction` push(PR #318 · 머지 안 함)

## 계약 · 주의
- API · 응답 · 라우터 · day.js 동작 변경 없음 — 템플릿 배지 분기만.
- 앱(`app/`)은 예약 요청 스레드 목록을 그리지 않음(`copy.dart` 「앱은 받지 않음」) — 앱 변경 불필요.
