# [planner · 마감 1] spec-sync 3 — #318 뒤 커밋이 계약에 더한 것 · 마감 상태(PR mediness#977)

같은 SPEC 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(#977 draft). 사용자 12-02 「이제 마감 처리하자 · prod 는 저녁에」. **먼저 `origin/main` 위로 rebase**(1 커밋 뒤), 고친 뒤 커밋 · push(머지 · draft 해제는 코디).

코드 정본 = CENTURION_DAY **dev 스쿼시 `03262824`**(PR #318 · 읽기만 — `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction show`). spec-sync 1 은 `1561f183` 까지. 그 뒤 커밋(브랜치 히스토리 `1561f183..3e773f94`)을 반영:

근거 폴더 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/` — `code-fix-6 ~ 11-be-report.md` · `code-fix-2 · 3-fe-report.md` · `code-fix-2-app-report.md` · `qa-2-report.md` · `prod-call-1-report.md` · `review-code-3-report.md`(W1 · W2) · `toast-1-instructions.md` · `_RESUME.md` §2(12-02 행들).

1. **고침 8** 2xx 뒤 다시 읽기가 읽을 일정을 알게 — §2.2 다시 읽기 표에 맞춰(코드 file:line).
2. **고침 9** 시스템 계정 경로는 공유 토큰만(sign-in 새로 안 만듦 · 동시 401 다시 받기 1회) — 계정 절.
3. **고침 10** 원장 호출 확인 「밀려남」(`call_overtaken` — KOS 먼저 수락 READY · DONE + 호출 전에 없던 집도의 = confirmed) — §2.2 밀려남 목록(검수 3 **W2**) · 남은 틈 W1(호출 전부터 붙은 원장의 선수락 = unknown 180초) 은 **알고 감** 한 줄.
4. **토스트 글자**(OQ-W-5 닫음 · 사용자 12-02) — `toast-1-instructions.md` 표 그대로 글자 행. P6 등 남은 글자 OQ 가 이걸로 닫히는지 확인.
5. 고침 6 · 7(P3 키 · 귀가 500 · 방 배정 이름) 중 계약에 닿는 것 · 고침 11 + fe 고침 3(확정 스레드 목록 · 「확정」 배지 — 개정 ③ 과 맞는지).
6. **status**: 이번 SPEC(000 §2.2 · 009 · 개정 행)을 dev 머지 기준으로 마감 상태(앞 작업 마감 방식 — `draft → stable` 여부는 지난 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-reservations-fix2/planner-spec-sync-*-report.md` 따라). prod 는 미배포(저녁) — 「prod 대기」 표시.
7. 남은 OQ 는 열린 채 근거 경로 붙여. log 한 줄 · `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

금지: 결정 다시 열기 · 화면 문구 짓기 · 코드 · 머지.
보고 같은 폴더 `planner-spec-sync-3-report.md`(고친 줄 · 남긴 OQ · 커밋 sha · lint). 완료 보고 두 채널(subject 「planner 완료: spec-sync 3」).
