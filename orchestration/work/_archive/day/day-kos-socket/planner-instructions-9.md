# planner 추가 지시 9 — #983 main 머지 충돌 풀기 (마감 · 사용자 승인 「머지하고 마감」)

워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec` 는 **지금 `git merge origin/main` 진행 중**(코디가 시작 · 태그 prerebase-spec-20261209). 충돌 5파일:
20-spec.md(2) · spec-000-data-model.md(2) · spec-002-procedure-board.md(1) · spec-007-reservation-detail.md(2) · log.md(1).

main 에 그사이 들어온 것: #984(000 ⑬ · 002 ㊵ — DB 부담 · 처방 확인 시각) · #981(007 고침 19 · 006 ㉑ · 000 ⑬ · 003 ㉖ · 008 ⑤) · #985(fix3 Delivery 마감).

할 일
1. 충돌은 **양쪽 다 살린다.** main 쪽 문장을 지우지 않는다.
2. **개정 번호 겹침**: main 에 이미 있는 번호(000 ⑬ 등 · 002 ㊵)와 우리 개정(000 ⑬ ⑭ ⑮ ⑯ · 002 ㊵ ㊶ · 007 고침 · 009 고침 4 · 010 ⑤ 등)이 겹치면 **우리 것을 main 다음 번호로** 다시 매기고, 그 번호를 가리키는 **모든 참조**(012 본문 · 다른 spec 의 「000 §2.2.3 ⑭」 류 · 20-spec.md · system.md · 30-work.md · log.md)를 전수 grep 으로 함께 바꾼다. main 안에 이미 겹친 번호(#981 ⑬ vs #984 ⑬)가 있으면 손대지 말고 보고만.
3. 번호 바꾼 표를 리포트에(옛 → 새).
4. `git add` 까지만(merge 커밋은 코디가). lint --strict ERROR 0. [worker_done].
