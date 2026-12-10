# [code 고침 1] review-code-1 WARN 5 반영

같은 터미널이면 앞 맥락 그대로. 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/review-code-1-report.md`.

## 코디 결정(다시 열지 마라)
- **WARN-1 = (가) 범위 안**: 고객 차트 미수납도 같은 셈. 예약 상세 이름 → 고객 차트로 바로 이어지는 화면이라 값이 갈리면 안 된다.
- **WARN-2 = 코드 그대로**(`count` null = 옛 R54). 코디가 Issue #358 · spec 에 기록한다.

## [backend]
1. WARN-1: `queries/customer_collection.py:28-38 · 59` 의 `~covered` 를 `due_task_scope()` + 산 회차 C(count 합)로 바꾸고 셈은 `_due_tasks_unpaid` 하나로(`services/customer_collection.py:68`). 고객 차트 시험(`tests/day/**/customer_collection*`)에 같은 조합(C1 L2 F1 = 108,900 · C1 L1 F1 = 0 · count null = 옛 R54) 추가.
2. WARN-3: `reservation_treatments.py:38` 새 `CLOSED_STAGES` 없애고 `reservation_detail.CUT_STAGES` 를 import(안 되면 이름 `CUT_STAGES`).
3. WARN-5: infra 흐름 시험 하나에 「예약 단계 · 오늘 · 수납필요 줄 → `detail.editable.payment_button is True`」 단언.
- 검증: 바꾼 테스트 파일만 1회 · ruff · mypy(바꾼 파일). 보고 `code-fix-1-be-report.md`.

## [frontend]
1. WARN-4: `test_screen_copy.py` 「수납하기」 · 「선불 차감」 을 HIDDEN 에서 **VISIBLE** 로(근거 글 그대로). 그 테스트 1회.
- 보고 `code-fix-1-fe-report.md`.

완료 = 브리프 §9 (2) 한 줄: `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] <층> 고침 1 완료 — <한 줄>" --enter`
