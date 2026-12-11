# [reviewer] 2차 — B 코드 검수: 예약 상세 모달 직원 메모 · 2열 · 특이사항 원천 (Delivery CENTURION_DAY#362 · 미커밋 변경 · base = A 커밋 34da6cb4)

같은 워크트리 · 읽기만. 대상 = `git diff 34da6cb4` + 새 파일(`git status`).

읽을 것: `gh issue view 362 -R MediSolveAIDev/CENTURION_DAY` · SPEC(#990 · `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec`) `spec-007` 고침 24(+ 고침 1) · `spec-000` ㉒ · ㉓ · 결정표 `_RESUME.md` §2 · 보고 `be-3-report.md` · `fe-1-report.md` · `fe-2-report.md` · 조사 `research-1-report.md` ② · `fix-1-report.md` · 시안 `design/M*-after.html` · `design-2-report.md`

볼 것:
1. 화면 = 시안 v2(2열 순서 · 동행 맨 아래 전체 폭 · 152px · 직원 메모 자리 · 특이사항 (가) · 「기존 고객 메모」 없음 · 문구 새로 0).
2. **고객 차트 직원 메모 회귀 0** — 공용 부품화(`memo_scope` · `pfx` · `memo_list` · `ccMemoClick` · `[data-cc-memos]` · 헤더 `X-Day-Memo-Scope`)가 차트 동작 · id · 토스트 · 권한을 바꾸지 않나. 겹쳐 열기 id · 토스트 분리.
3. 메모 쓰기 API 경로 · 칸 · 권한 · 낙관 잠금 그대로 · 헤더로 응답만 가름(헤더 위조 시 해 없나).
4. OQ-D104 처리(fe-2): 메모 칸 열림 동안 다시 그리기 미룸 · 닫힘 뒤 한 번 · 칸이 안 닫히고 모달이 닫힐 때 미뤄 둔 게 새지 않나.
5. 특이사항 원천(A · A2 · B): 일정 동기화가 notes 안 씀(만들 때 포함) · 1시간 회차 오늘 일정 고객 상세 읽기 · 실패 격리 · 중복 읽기 없음 · KOS 호출 수 · ext 단건 경로 · 생성 파일(`sync_tables` · `sync_rows`) 도구로 재생성됐나 · 기존 일정 사본 값 4명 처리.
6. 정형 검증 source-map 갱신이 의미 영향 없는 변경인지(be-3 §4).
7. 「조용히 통과하는 자리」 · 끝에 「직원이 실물에서 만날 자리」.

시험은 돌려도 된다(바뀐 파일 시험만 · 사용자 포트/프로세스 금지).
리포트 `review-2-report.md` 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] reviewer 2차 완료 — <판정>" --enter`
