# [planner] 해피콜 고침 3 — 해피콜 생성 = 귀가(completed) 때만 (사용자 결정 12-12)

사용자: 「귀가 처리된 사람으로 이벤트 트리거 · 귀가하면 무조건 해피콜 탐색 · 강제 귀가는 시술이 다 취소돼 로직에서 빠진다」.

- spec-014 에서 해피콜 생성 시점을 **`completed`(귀가 완료)로 처음 들어올 때만**으로 바꾼다. 「귀가 대기(`procedure_done`)」 · 「귀가 단계(procedure_done · completed)」 표현을 **grep `procedure_done` · `귀가 대기` · `귀가 단계` 전수**로 찾아 고친다(규칙 · 판정 · 되돌림 · 케이스 · OQ-HC-7). OQ-HC-7 은 닫힘(「귀가 대기 없이 completed」 질문 자체가 사라짐).
- 되돌림 = `completed` 에서 다른 단계로 돌아가면 체크 안 된 줄 소프트 딜리트(지금 「귀가 되돌림」 규칙을 completed 기준으로).
- 판정 원천 그대로 = 그날 `status='done'` 시술만 → 강제 귀가(시술 취소)는 줄 없음 — 한 줄로 적는다.
- 리마인드 규칙 · 스케줄(spec-013) 건드리지 않음. 다른 스펙이 「귀가 대기 때 해피콜」을 적고 있으면 그 줄만.
- 개정 기록 한 줄 · `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0 · 이 브랜치에 커밋(push · PR 금지).
- 끝나면 §9 방식 worker_done(subject 「planner 완료: 해피콜 고침 3」).
