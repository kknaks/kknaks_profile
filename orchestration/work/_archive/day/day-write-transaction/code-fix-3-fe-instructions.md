# [frontend] 고침 3 — 「예약 요청」 목록 카드: 확정 스레드는 「확정」 배지(사용자 12-02 (가) 후속)

같은 워크트리 · 같은 규칙. 근거 `work/day-write-transaction/code-fix-11-be-report.md` §3 · 미결 1: 고침 11 로 확정 스레드(안 읽은 외부 글)가 목록에 다시 드는데, 카드 배지 `kind_badge(it.kind)` 가 마지막 버전 종류(대개 「신규」)를 보여 새 요청으로 오해된다.

- 목록 카드에서 **스레드가 확정이면 상세 창 머리와 같은 기존 `status_badge("confirmed")`(「확정」)** 을 쓴다 — 글자 · 색 재사용만, 새 글자 짓지 마라. 확정 여부 값이 목록 항목에 없으면 backend `read_list` 항목에 `status` 하나 더하는 것까지 네가 해도 된다(`services/reservation_request_reads.py` 한 줄 · 그 테스트).
- 요청됨 카드 배지는 그대로.
- 검증: 바꾼 화면 테스트 · 고침 11 테스트 · 그 뒤 **`scripts/check.sh` 전체 통과** → 커밋 · push(PR #318 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-3-fe-report.md`. 완료 보고 두 채널(subject 「frontend 완료: 고침 3 확정 배지」).
