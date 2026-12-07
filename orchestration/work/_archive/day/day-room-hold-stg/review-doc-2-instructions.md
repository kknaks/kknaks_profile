# [reviewer_doc] 2차 — 개정 ㊱ 재검수(W1 ~ W7 고침 확인)

너는 앞 태스크의 reviewer_doc 이다. 같은 워크트리 · 같은 규칙(읽기만 · 리포트 1개).

- 앞 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-doc-1-report.md`
- planner 2차 지시: 같은 폴더 `spec-2-instructions.md` (코디 판단: OQ-123 닫음 = ① 그대로 완료 · OQ-124 닫음 = 예약 상세 「사용 중」도 귀가 대기 뺌 · migrate-prod dev 조건 = 사용자 답 대기라 미결 유지 + 코디 추천 표기)
- 확인: W1 ~ W7 · 실물 자리 1 · 6 · 기존 부채 취소선이 고쳐졌나 / 고치면서 새로 낡은 문장 · 결정에 없는 정책 · 단정이 생겼나(특히 spec-007 고침 12 와 다른 스펙의 「사용 중」 · `room_takers` 가리킴 전수 grep).
- lint `--strict` products/day ERROR 0 · WARN 0.
- 산출물: 같은 폴더 `review-doc-2-report.md` · 판정 PASS / WARN / FAIL.

완료 보고는 dispatch preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
