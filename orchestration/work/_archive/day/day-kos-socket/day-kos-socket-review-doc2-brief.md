# [reviewer] SPEC 문서 재검수 — 012 고침 7 · 000 ⑯ · 002 ㊶ (2026-12-09)

워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec` 미커밋 변경(`git diff`) 만 본다. 커밋 · 수정 금지(읽기 전용).
배경: `planner-instructions-8.md` · 근거 `dev-cases-20261209.md`(같은 폴더).

확인할 것
1. A~D 네 규칙이 지시 8 그대로인가(조용 0.3 · 상한 1.0 · 소켓 확인 즉시 / 사라짐 두 번 · 후보 실패 = 바로 지움 / 확인 = expect 칸만 · 지우기 없음 / 신호 = 실제 바뀐 행 OR 지문).
2. 기존 개정(⑬ ⑭ ⑮ · 012 고침 1~6 · KS-2)과 모순 · 낡은 문장이 남지 않았나 — 「즉시 발행」 「1초 묶음」 같은 옛 문장 grep 전수.
3. OQ-KS-13 은 코디 기본값으로 닫힌다: **후보가 생긴 병원은 1초 뒤 확인 회차 1번 발행**(KOS 에서 진짜 지운 것 ≤ 약 1.5초 반영) — 문서에 반영됐는지(planner 가 지금 고치는 중일 수 있음 — 없으면 FAIL 아닌 WARN).
4. 케이스 매트릭스 8행 · 미러(20-spec.md · system.md · 30-work.md · log.md) 일치 · lint --strict ERROR 0.

판정 PASS/WARN/FAIL + 근거(파일:줄) → `review-spec-report-2.md`(같은 폴더). 끝나면 코디에게 [worker_done] 한 줄:
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[worker_done] SPEC 재검수 — <판정 한 줄>. review-spec-report-2.md" --enter
