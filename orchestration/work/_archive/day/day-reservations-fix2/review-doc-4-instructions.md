# [reviewer_doc · 검수 4] spec-sync 1 검수 (mediness#974 `5231c56a`)

같은 SPEC 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec`(읽기만 · 고치지 마라). 대상 = 커밋 `5231c56a` 한 개(`git show 5231c56a`). 지시 = 같은 폴더 `planner-spec-sync-1-instructions.md` · 결과 보고 = `planner-spec-sync-1-report.md`.

확인할 것:
1. 지시 1 ~ 5 가 빠짐없이 들어갔나. 특히 L2(`loop2-feedback.md` L2 · `code-loop2-1-contract.md`) · L3 · 핫픽스 #310 · OQ-D72 ~ D76.
2. SPEC 문장이 **코드와 맞나** — 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`(origin/dev `eeca5301` · 읽기만)에서 보고의 file:line 을 직접 열어 대조. 지어낸 동작 · 화면 글자 0.
3. 뒤집은 규칙(「원내 현황 카드 누르기 = 동작 없음」 · 우클릭 [동행 추가] = 모달)의 옛 문장이 취소선 밖에 남은 곳 — **products/day 전체 grep**.
4. `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

판정 PASS / WARN / FAIL. 보고 같은 폴더 `review-doc-4-report.md`(항목 · 근거 file:line). 완료 보고 두 명령(subject 「reviewer_doc 완료: 검수 4」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448` — preamble 우선).
