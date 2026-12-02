# [reviewer] SPEC 검수 7 — 마감 전(spec-sync 3 · 개정 ③)

read-only. SPEC 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(#977). 범위 = **`git diff c0491f6c ef6138e7`**(커밋 `e8f429c2` SPEC-008 개정 ③ · `ef6138e7` spec-sync 3 · 마감). 앞 검수 6 PASS 이후 바뀐 것만.

대조 원천: 코드 = CENTURION_DAY dev 스쿼시 **`03262824`**(`git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction show 03262824:<path>`) · 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/` 의 `planner-spec-sync-3-instructions.md` · `planner-spec-sync-3-report.md` · `planner-fix-8-instructions.md` · `code-fix-6 ~ 11-be-report.md` · `code-fix-3-fe-report.md` · `toast-1-instructions.md` · `review-code-3-report.md` · `prod-call-1-report.md`.

본다: ① 바뀐 줄마다 코드 file:line 과 맞는가(코드에 없는 동작 · 지어낸 글자 = FAIL) ② 토스트 글자가 `toast-1-instructions.md` 표와 글자 하나까지 같은가 ③ 밀려남 `call_overtaken` 조건 · W1 「알고 감」이 코드와 같은가 ④ 개정 ③(확정 스레드 목록)과 「확정」 배지가 코드와 같은가 ⑤ stable 로 바꾼 문서에 열린 OQ 가 stable 규칙과 충돌하지 않는가 · prod 대기 표시 ⑥ 옛 줄이 살아 같은 뜻을 반대로 말하는 곳(grep) ⑦ `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

판정 PASS / WARN / FAIL. 보고 같은 폴더 `review-doc-7-report.md`(지적마다 파일:줄 · 근거 · 고칠 방향). 완료 보고 두 채널(subject 「reviewer 완료: SPEC 검수 7」).
