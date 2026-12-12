# [planner] SPEC-013 · SPEC-014(+ 개정) → WP 나누기 · Delivery Issue 발행

SPEC 은 검수 끝 · 커밋됨: 브랜치 `kknaksss/day-happycall-schedule-spec`(스케줄 `eb82f4e9` + 고침 1 `ac6d6d32` · 해피콜 `39622ae2` + 고침 1 `9d3110ce` + 고침 2 `3bbba519`). PR = **MediSolveAIDev/mediness#993** (head `3bbba519`). **PR 은 머지하지 마라** — 최초 Delivery = pending baseline.
같은 터미널이라 앞 맥락 그대로다. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

작업 워크트리(문서): `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec`
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule`(브랜치 `kknaksss/day-happycall-schedule` · origin/dev `e10ee459` · 깨끗함 · alembic head 0049)

## 할 것

1. **WP 나누기** — 두 보고의 WP 제안(`spec-schedule-1-report.md` BE3 + FE2 · `spec-happycall-1-report.md` BE4 + FE2 — 같은 폴더 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/`)을 바탕으로. **순서 = 스케줄 먼저 → 해피콜**(레일 「관리」 · 직원 팀/직급을 스케줄이 세우고 해피콜이 그 위에). 각 WP: 범위 · 계약(SPEC 인용) · 완료 조건 · migration · 되돌리기 · 의존. 프론트 WP 는 #369 모듈 구조(새 JS 모듈 + `names.js` 끝 한 줄 · 새 CSS + `app.css` @import 끝 한 줄 · 생성물은 `scripts/build-js.sh` · `build-css.sh` · PR 전 `scripts/check.sh` 전체).
   - 완료 조건에 **로컬 스택 e2e**(스케줄: 데모 근무표 → 12월 변환 → 조회 · 수정 · 등록 · 제출 · 병합 · 확정 → 원내 현황 출근 / 해피콜: 설정 · 귀가 대기 줄 생성 멱등 · 예약 생성 · 날짜 변경 · 취소 리마인드 줄 · 미래 날짜 소켓 한 건 다시 읽기 · 목록 · 사이드 · 수동 체크)를 넣는다. **배포 · dev e2e 는 범위 밖(사용자가 직접)** 이라고 적는다.
2. **Delivery Issue 발행** — 한 작업 = 한 코드 브랜치 = **한 Code PR** 이므로 Delivery **하나**(두 SPEC 을 phase 로). `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = origin/main `fa294cd7` + `spec-baseline:pending` · review_surface 첫 줄 = 계약 원천 mediness#993 `3bbba519`. 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 적용하지 마라**(코디 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery/`
3. `30-work.md` Spec Coverage 행(013 · 014 — Issue 번호 · 구현 상태 `proposed`) · `log.md` 한 줄 → **커밋 · push 해서 PR 에 얹어라**(lint 0 error).

## 금지
코드 수정 · SPEC 본문 계약 변경(필요하면 멈추고 보고) · PR 머지.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery-1-report.md` — Issue 번호 · WP 표 · baseline · risk level · plan_digest · 막힌 것. 완료 보고는 처음 브리프 §9 두 명령(subject 「planner 완료: Delivery 1」).
