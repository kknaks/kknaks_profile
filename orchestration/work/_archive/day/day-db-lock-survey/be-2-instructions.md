# [backend] 2차 — 검수 review-1 W-1 · W-2 고침

같은 워크트리 · 미커밋(커밋 금지). 근거 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/review-1-report.md` W-1 · W-2.

1. **W-1 = 안 (a)로 고친다**(사용자 결정 「처방 3상태 판정은 지금과 같다」를 지키는 쪽): 구매 회차에서 일정 행 매핑에 실패해 `sales` 에서 빠진 오늘 방문은 그 방문의 `prescriptions_read_ok` 를 NULL(또는 「모름」)로 바꿔 병원 시각이 신선해도 **「불러오지 못했어요」** 로 나오게 한다(바뀔 때만 쓰기 유지). 빠진 방문 id 를 넘기는 길(`emr/kos/__init__.py:337~341` `sales_skipped` → `apply_prescriptions`)은 네가 정하되 어댑터 역할 규칙(taut) 지킬 것. 시험: 빠진 방문 = unavailable · 다시 보이면 원래 판정.
2. **W-2**: 300방문 초과로 방문 잠금을 생략하면 셈 한 칸(예: `counts.missing["visit_lock_skipped"]`) + WARNING 로그 한 줄(`hospital=` · 방문 수 · id 만).
3. W-3 은 그대로 둔다(코디 판단 · 다음 회차가 바로잡음).

검증: 새/고친 시험 + `tests/day/emr` · mypy 전체 · ruff · format · taut-check(모듈 · import 바뀌면) · 정형검증 hash 가 다시 drift 나면 같은 방식으로 갱신(허락 유지). 보고 `be-2-report.md` · 완료는 preamble 의 worker_done 방식(두 명령).
