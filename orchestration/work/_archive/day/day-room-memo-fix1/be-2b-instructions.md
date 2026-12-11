# [backend] 2b — A 로컬 전체 검사(check.sh) 실패 6건: 정형 검증 source-map 드리프트

코디 `./scripts/check.sh` 결과(`.local/checks/20261210-175703-92259/tests.log`): 4310 passed · **6 failed** 전부 `backend/tests/devtools/test_verification_formal.py`(4) · `test_verification_sync.py`(1) 등 —
`ValueError: Formal storage coverage drifted: backend/day/services/write_stage.py; review ordering first`(A 에서 `drop_changes` 를 지움). 나머지(ruff · mypy · format · frontend · taut) 통과.

- 레포의 정형 검증 절차(`scripts/devtools/verification_binding.py` · `SPECS/source-map.json` · sync receipts · 관련 문서/AGENTS.md)를 따라 **지운 함수가 모델의 안전 함수 · 순서와 무관한지 검토**하고, 무관하면 절차대로 source-map · receipt 를 다시 기록해라(수동 해시 편집 말고 도구로). 관련 있으면 멈추고 [질문].
- 6건 + `./scripts/test.sh -q backend/tests/devtools` 통과 확인.
- 이 일이 **B(be-3) 보다 먼저**다. 끝나면 보고 `be-2b-report.md` 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] backend 2b 완료" --enter`
