# [reviewer] 2차 — 코드 재검수(F1 · W1 ~ W3 고침 확인)

너는 앞 태스크의 reviewer 다. 같은 워크트리 · 같은 규칙(읽기만 · 리포트 1개 · 전체 check.sh · 로컬 스택 금지).

- 앞 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-1-report.md`
- backend 2차 지시: 같은 폴더 `be-2-instructions.md` (코디 판단: F1 = (a) · W3 = 코드 없음 · 문서만 · W4 = 코드 그대로 e2e)
- 확인: F1 — `check-promotion` = origin/dev · `migrate-prod.yaml` 무변경 · deploy-prod 만 `check-stg-promotion` · 두 기준 시험. W1 X19 시험이 실제로 겨루나. W2 info 한 번 · 요약 칸. W3 문서 문장. 고치면서 새로 생긴 문제 · 조용히 통과하는 자리.
- 산출물: 같은 폴더 `review-2-report.md` · 판정 PASS / WARN / FAIL.

완료 보고는 dispatch preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
