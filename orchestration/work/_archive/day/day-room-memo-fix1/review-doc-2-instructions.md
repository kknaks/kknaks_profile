# [reviewer_doc] 2차 — B 스펙 검수: 예약 상세 모달 직원 메모 · 특이사항 (#990 커밋 24c9fd7a · 04499267 · 5a061f38 · Delivery CENTURION_DAY#362)

같은 워크트리(읽기만). 비교 `git diff 20a0a815..HEAD -- products/day/`.

읽을 것: `_RESUME.md` §2(2026-12-10 「예약 모달」 · 「시안 v2 승인」 · 「특이사항 = A+B」 · 「A+B 한 번에」 행) · `research-1-report.md` ② · `fix-1-report.md` · 시안 `design/review.html` · `design-1-report.md` · `design-2-report.md` · `planner-b-1-report.md` · `planner-b-2-report.md` · `gh issue view 362 -R MediSolveAIDev/CENTURION_DAY`

볼 것:
1. 결정표 ↔ SPEC: 2열 순서 · 동행 맨 아래 전체 폭 · 예약메모 152px · 직원 메모 블록 자리 · 특이사항 (가) · 공용 부품 · 웹만 · 권한 그대로 · ⋮ 숨김(D105).
2. 특이사항 원천: 고객 상세 `memo` · 1시간 회차 · 일정 사본 안 씀 · 백필 — SPEC 끼리(000 · 007 · 동기화 절) 어긋남 없나 · 일정 동기화 쪽 문장에 `customer_notes` 가 아직 원천으로 남은 곳.
3. `customer_memo` 정의(SPEC-000 ㉒)가 지금 코드 그대로인가(새 정책 0) — `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1 show 7d00fdd5:<경로>`.
4. 화면 문구 = 지금 모달 · 고객 차트에 있는 것만(지어낸 문구 0).
5. Delivery #362 범위 · 완료 조건 · 의존(A 커밋 위 같은 브랜치 · A+B 한 번에) ↔ SPEC.
6. lint `products/day/` ERROR 0.

리포트 `review-doc-2-report.md`(FAIL · WARN · PASS · 파일:줄 · 끝에 「직원이 실물에서 만날 자리」) 뒤
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] reviewer_doc 2차 완료 — <판정>" --enter`
