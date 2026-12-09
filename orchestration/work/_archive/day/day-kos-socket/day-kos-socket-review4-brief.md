# [reviewer] 코드 검수 4 — dev 회귀 수정 (kknaksss/day-kos-socket-re1 · 미커밋)

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` — `git diff origin/dev`(미커밋 9파일 + 새 파일). 읽기 전용 · 수정 · 커밋 금지 · 로컬 스택 · dev · 공유 DB 금지.
기준: SPEC-000 개정 ⑯ · 002 ㊶(`/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec` 커밋 508715dd + 미커밋 C 보충 — `git diff`) · `backend-instructions-13.md` · 결과 `be-report-2.md` 「추가 지시 13」 · 근거 `dev-cases-20261209.md` · 측정 `measure-after-5/` (모두 이 폴더).

확인할 것
1. **ⓐ** 옛 스냅샷 가드로 그 회차에서 뺀 방문이 **어떤 사라짐 판정에도** 안 들어가나 — 방문 · 시술 · 상담 · 점유 · 원장 · 담당 연결 · 동행 · 지문 기억 · 병원 단계 · 규칙 41 후보 등 visit_ids / visits 를 쓰는 곳 전수 grep. 빠진 곳 = FAIL.
2. **C** 소켓 확인 = KOS 상세 1번 다시 읽기 → save_visit_snapshot 같은 반영 · 확인과 같은 commit · payload 는 판정에만(B7 빈 중첩 키로 안 덮음) · 흐름 로그 생김 · 고객 행 처리 · 옛 스냅샷 가드 유지.
3. **교착** 소켓 확인 ↔ 회차 잠금 순서 — 새 경로 포함 PG advisory / Redis 잠금 순서 전수(병원 → 순서 키 → 방문 규칙) · 재현 시험이 순서를 되돌리면 실패하는지.
4. **D** 「실제 바꾼 행」 판정이 정말 실제 행인가(같은 값 upsert 0 · #337) · 아무것도 안 바뀐 회차 신호 0 · 기존 counts 의미 그대로.
5. 시험이 회귀를 잡나(고치기 전 코드에서 실패) · 측정 표 숫자가 기준 충족(비었다 생김 0 · 되돌아감 0 · 새로고침 필요 0 · 최대 ≤1.5초) — 원장 호출 1600ms(교착 전 빌드) 판단.
6. check.sh 실패 1 = `test_고침7_F2…`(origin/dev 그대로 · 무작위) 주장 확인 — 이번 diff 와 무관한지.

판정 PASS/WARN/FAIL + 근거(파일:줄) + 「직원이 실물에서 만날 자리」 → `review-report-4.md`(이 폴더). 끝나면:
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[worker_done] 코드 검수 4 — <판정 한 줄>. review-report-4.md" --enter
