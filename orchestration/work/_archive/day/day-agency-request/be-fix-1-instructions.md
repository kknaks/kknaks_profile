# [backend] 코드 검수 1 고침 — W2 · W3 · W4

같은 워크트리(`/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`) · 미커밋 변경 위. 커밋 · push 금지. FE 워커가 같은 워크트리에서 `routers/agency.py` · `presentation/` · `static/day.js` 를 고치는 중 — 건드리지 마라.
지적 원문: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-code-1-report.md` W2 · W3 · W4.

- **W2** migration 0033 downgrade 첫 줄: `reservation_request.agency_id IS NOT NULL` 행이 있으면 `RuntimeError`(선례 `0031_reservation_request.py:85-95` 꼴) + `test_alembic` 거부 시험 1건.
- **W3** 로그인 잠김: 비교 **전에** `INCR`(+ 첫 회 `EXPIRE`)로 자리 잡고 5 넘으면 429(비교 안 함) → 성공하면 `DEL`. IP 버킷도 같은 꼴. 단위 시험 + 동시 6건 시험 1건.
- **W4** E2 `change` 키 호출 + `funnelId` 없음 = 400 `invalid_request` 시험 1건.
- W7(A5 전체 로드)은 이번에 하지 않는다(다음 판).

검증: 고친 시험 파일 + `test_agency_flow` · `test_agency_rules` · `tests/migrations` 를 `scripts/test.sh -q` 로 1회 · ruff.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — 코드 검수 1 고침(W2 · W3 · W4). 상세는 인박스." --enter
```
