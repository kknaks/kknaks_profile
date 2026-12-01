# [backend · 고침 3] Docker 복구 — 고침 1 · 2 쿼리의 infra(DB) 테스트

같은 터미널 맥락 그대로. Docker 살아남(코디 11-30 · `scripts/test.sh` 앞 9 파일 **67 passed** 확인 — 다시 돌리지 마라).

- 고침 1 · 2 에서 「pending(infra)」로 남긴 쿼리를 실제 PostgreSQL 로 확인하는 테스트를 **기존 infra 파일에 더해** 써라(새 파일이면 `board/test_reservation_chain_fix10.py` · `board/test_reservation_detail_fix10.py` 안에):
  - W2 · N2 판정(`chain_made` · `room_assign_made` — JSON 경로 `procedures` 키 없음 = NULL 거름 포함)
  - F2 표 조회 `pending_actions`(열린 단계 쓰기 action · 확인 / 실패 뒤 빠짐)
- `bash scripts/test.sh -q <그 파일들>` 1회(격리 스택 · 사용자 포트 안 건드림). 실패하면 코드 고치고 그 파일만 다시.
- 보고: `code-fix-3-be-report.md` · 완료 보고 두 명령(subject 「backend 완료: code 고침 3 infra」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
