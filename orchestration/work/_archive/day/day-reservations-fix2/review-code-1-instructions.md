# [reviewer · 코드 검수 1] Delivery #306 ~ #309 code 1루프(backend · 웹 · 앱)

너는 **day `reviewer` 워커**다. **앞 맥락이 없다.** 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/reviewer/role.md`. 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` **read-only** — 미커밋 변경(`git diff` vs `origin/dev` `48f224c3`)이 검수 대상.

## 기준
- 범위 · 계약: Delivery Issue #306 ~ #309 본문(`gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`) · SPEC `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec/products/day/20-spec/`(006 ⑰ · 007 고침 10 + 보충 2 · 000 ⑥ · 002 ㉝ · 003 · 008)
- 같은 폴더: `code-1-instructions.md` · `code-1-contract-c-web.md`(코디 확정 키 · 회차 셈) · `delivery-1-report.md`(계약 이름) · `research-1-report.md`(**닿는 표면 전수** — 목록 밖 빠짐을 봐라) · `be-probe-1-report.md`(KOS 순서 제약 · 8-R1 두 쌍)
- 워커 보고: `code-1-be-report.md` · `code-1-fe-report.md` · `code-1-app-report.md`

## 볼 것
1. 피드백 18건(12 제외) × 층 — 빠진 표면(웹 · 앱 · /agency · 고객 차트 · ext 범위 밖 표시)
2. 계약 이름 · 셈이 세 층에서 같은가(`round` · `previousVisits` · `health` · `risks` · `dialOptions` · 409 · `last_error`)
3. **B ⑧**: KOS 순서 두 쌍(시술 작업 → `PROCEDURE_WAITING` · 작업 → 방 지정) 지킴 · 동시 op = 오더 메모 · 방 배정 추가만 · 메모 실패가 뒤 op 안 막음 · 자동 완료 = 단계 2xx ∧ 방 배정 추가 2xx · 일부 성공 → [다시 시도] 남은 op 만 · 보내는 중 버튼 꺼짐
4. 7 신분확인 판정 한 곳(상세 · 상담/시술 대기 막기 · 고객 차트) · 15 스냅샷 경계 · 19 KOS 문진 읽기 = DAY 행 없는 고객만
5. 금지 위반: 문구 짓기(SPEC 글자 밖) · 공개 KOS 경로 · migration · 12 · 다른 층 경로 · 인라인 스크립트 · 손 CSS
6. 「조용히 통과하는 자리」(테스트가 못 보는 것)와 「사용자가 실물에서 만날 자리」
7. 관문: `cd backend && uv run pytest -q <be 리포트의 pure 목록>` 1회 · `uv run ruff check day tests` 1회(코디가 108 passed · ruff OK 확인함 — 다시 돌려도 됨). **infra(DB) 테스트는 로컬 Docker 무응답으로 못 돎 — 돌리지 마라**(코디가 Docker 살린 뒤 따로).

## 리포트
`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/review-code-1-report.md` — 판정 PASS/WARN/FAIL · 지적 표(심각도 · 파일:줄 · 근거 SPEC 절 · 고칠 층 · 고칠 방향) · 「조용히 통과」 · 「실물에서 만날 자리」. 완료 보고 = 브리프 §9 두 명령(subject 「reviewer 완료: 코드 검수 1」).
