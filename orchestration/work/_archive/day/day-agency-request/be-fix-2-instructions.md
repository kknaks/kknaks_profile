# [backend] check.sh 전체 실패 — test_ext_reads 24건 429

코디가 `scripts/check.sh`(전체 · frontend 단계 포함)를 돌렸더니 25 failed · 3358 passed. 로그: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request/.local/checks/20261128-192407-47216/tests.log`.
- **24건 = `backend/tests/day/test_ext_reads.py`** — 처음 호출부터 `429 Too Many Requests`(lookup · availability · board · rooms · payment 등). 검수 1 때(787 passed)는 이 파일이 통과했다 → **W3(로그인 잠김 · IP 버킷 선점) 또는 한도 상수 변경 뒤 생긴 회귀**로 본다. 키 버킷 · IP 버킷 키 · 테스트 픽스처(한도 패치 · Redis 비우기)를 확인하고 고쳐라. **링키 키 호출이 429 가 나는 회귀면 운영에서 그대로 터진다 — 원인을 리포트에 한 줄로.**
- 나머지 1건(`web/test_board_feedback.py`)은 FE 몫(따로 발주) — 건드리지 마라.

검증: `scripts/test.sh -q backend/tests/day/test_ext_reads.py backend/tests/day/test_agency_flow.py backend/tests/day/test_agency_rules.py backend/tests/day/test_ext_contract.py` 1회 · ruff. 커밋 금지.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — check 회귀(test_ext_reads 429) 고침. 상세는 인박스." --enter
```
