# code 고침 5 — backend 결과 보고(PR #311 CI 쿼리 수 2건)

## 상태: done

- 원인 = 고침 1 F2 `pending_actions` 묶음 조회 한 번(방문 있을 때 · 방문 수와 무관 고정 +1 · 방문 없으면 조회 안 함).
- 기대값 고침 + 이유 주석: `tests/day/test_reservation_queries.py` 14 → 15 · `tests/day/test_reservation_inhouse_queries.py` 오늘 17 → 18(다른 날 13 그대로).
- 검증: 두 파일 전체 `scripts/test.sh -q` → 9 passed · `bash scripts/check.sh` 1회 → All requested checks passed(evidence `.local/checks/20261130-214149-90248`).
