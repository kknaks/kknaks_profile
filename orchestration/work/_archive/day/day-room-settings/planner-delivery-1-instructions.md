# [planner] SPEC-010 · 000 ⑨ · 002 ㊲ · 007 · 008 ④ → WP 나누기 · Delivery Issue 발행

SPEC 은 검수 2회 + 코디 확인 PASS · 커밋됨: 브랜치 `kknaksss/day-room-settings-spec` `3461f85d` · PR MediSolveAIDev/mediness#980(**머지하지 마라** — 최초 Delivery = pending baseline).
같은 터미널이라 앞 맥락 그대로다. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

작업 워크트리(문서): `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec`
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(origin/dev `6536b08f` · 깨끗함 · alembic head 0040)

## 할 것
1. WP 나누기 — 조사 `survey-impl-report.md` §8 과 네 보고 제안(WP-0 migration 0041 + 모델 · WP-1 KOS 쓰기 종류 + 확인 함수 + zone/room 가드 · WP-2 설정 화면 · WP-3 배정 목록 거름 4곳)을 바탕으로. 각 WP: 범위 · 계약(SPEC 인용) · 완료 조건 · migration · 되돌리기 · 의존. 완료 조건에 **로컬 스택 + KOS 데모 지점 실물 e2e**(방 추가 · 이름 · 순서 · 구역 추가 · 룸 타입 · 막힘) 넣고 OQ-RS-1 · 2 · 3 · 5 를 이 실물로 닫는다고 적어라.
2. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = origin/main `b87a2e6a` + `spec-baseline:pending` · review_surface 첫 줄 = 계약 원천 mediness#980(앞 작업과 같은 방식 — harness 는 PR sha baseline 을 거절한다). 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 적용하지 마라**(사용자 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/delivery/`
3. `30-work.md` Spec Coverage 행(Issue 번호) · `log.md` 한 줄 → **커밋 · push 해서 PR #980 에 얹어라**(lint 0 error).

## 금지
코드 수정 · SPEC 본문 계약 변경(필요하면 멈추고 보고) · PR 머지.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/delivery-1-report.md` — Issue 번호 · WP 표 · baseline · risk level · plan_digest · 막힌 것. 완료 보고는 처음 브리프 §9 두 명령(subject 「planner 완료: Delivery 1」).
