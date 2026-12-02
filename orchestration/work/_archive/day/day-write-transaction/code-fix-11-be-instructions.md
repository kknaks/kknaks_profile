# [backend] code 고침 11 — 확정 스레드에 외부 새 글이 오면 「예약 요청」 목록에 다시 띄움(사용자 12-02 (가))

같은 워크트리 · 같은 규칙. 현상: 목록(`services/reservation_request_reads.py` `read_list`)이 `status == REQUESTED` 만 담아, **확정** 스레드에 링키 · 에이전시 댓글(E6)이 와도 예약 현황에 안 뜬다(종 알림만 · dev 7일 9건).

1. 목록 = `REQUESTED` 전부 **+ `CONFIRMED` 중 안 읽은 외부 글이 있는 것**(`hospital_seen_at is null or last_partner_at > hospital_seen_at` — 카드 빨간 점과 같은 조건). 상태는 바꾸지 않는다(확정 그대로). 정렬 · 숫자(든 스레드 수) 규칙 그대로. 취소됨 · 닫힘은 그대로 뺌.
2. 직원이 스레드를 열어 읽으면(기존 읽음 처리 · SSE 신호) 다음 목록 받기에서 빠지는지 확인 — 새 신호를 짓지 말고 기존 것으로 되는지 보고, 안 되면 최소로.
3. 카드 배지(`rules.answer_kind(last.kind, state)`) · 상세 창이 확정 스레드에서 지금 무엇을 그리는지 확인 — 깨지면 기존 확정 표시를 재사용. **새 화면 글자 짓지 마라.**
4. 같은 목록을 쓰는 곳(웹 예약 현황 · 앱이 같은 목록 API 를 쓰면 그것 · 목록 숫자)을 grep 으로 전수 — 표로 report.
5. 회귀 테스트: 확정 + 안 읽은 외부 댓글 → 목록에 있음 · 읽은 뒤 → 없음 · 확정 + 새 글 없음 → 없음 · 취소됨 · 닫힘 → 없음.
`scripts/check.sh` 전체 통과 → 커밋 · push(PR #318 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-11-be-report.md`. 완료 보고 두 채널(subject 「backend 완료: code 고침 11」).
