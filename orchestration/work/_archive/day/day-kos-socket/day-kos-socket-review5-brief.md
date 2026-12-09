# [reviewer] 코드 검수 5 — 소켓 확인 지연 줄이기 (kknaksss/day-kos-socket-re2 · 미커밋)

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` `git diff origin/dev` · 읽기 전용 · 스택 · dev · 공유 DB 금지.
기준: `backend-instructions-15.md` · 결과 `be-report-2.md` 「추가 지시 15」 · `measure-after-6/` · SPEC-000 ⑯(동작 불변 — 성능만).

확인: ① 잠금 뒤 다시 판정 — 확인 유실 · 옛 값 덮기 없는지(검수 4 W1 가드 유지) ② Redis 합치기 — payload 목록 순서 · 유실 0 · 키 만료 · Redis 실패 때 동작(줄서기로 후퇴하는지) · 「한 번 더」 무한 반복 없는지 · 잠금 순서(교착) ③ 계측 변경이 로그 의미만 바꾸는지 ④ 시험이 회귀를 잡는지 ⑤ 측정 수치 · 되돌아감 1(전부터 있음 주장) 판단 ⑥ check 실패 1 = 알려진 무작위.
판정 → `review-report-5.md` · 끝나면:
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[worker_done] 코드 검수 5 — <판정 한 줄>. review-report-5.md" --enter
