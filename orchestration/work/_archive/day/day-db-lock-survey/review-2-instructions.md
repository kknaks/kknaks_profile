# [reviewer] 2차 — W-1 · W-2 고침 재검수

같은 워크트리 · 이제 커밋됨(브랜치 `kknaksss/day-db-lock-fix` · PR #337 → dev). 읽기만.
대상: be-2 변경 — `be-2-report.md`(같은 폴더). review-1 W-1 · W-2 가 닫혔는지 · 새 결함 없는지만 본다(1차에서 PASS 한 곳은 다시 안 봐도 됨).

1. W-1: 어댑터 `sales_skipped_external_ids` → `RunResult.sales_unread` → 구매 메시지 `unread` → `apply_prescriptions` 가 빠진 방문 `read_ok` NULL. 판정이 「불러오지 못했어요」로 돌아오는지 · 다시 보이면 원래 판정 · 어댑터 역할 규칙(taut) · 구매 메시지 옛 판(unread 없음)과 섞여도 안전한지(배포 순서).
2. W-2: 셈 · 경고 로그 문구에 id 만(실명 등 없음).
3. 대상 시험 직접 실행 + mypy 전체.

리포트 `review-2-report.md`(같은 폴더) · 판정 PASS/FAIL · 완료는 preamble 의 worker_done 방식(두 명령).
