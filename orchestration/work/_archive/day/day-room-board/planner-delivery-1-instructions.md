# [planner] SPEC-002 ㉛ · 003 ㉑ · 001 ⑭ · 007 고침 5 → WP 나누기 · Delivery Issue 발행

SPEC 검수 r3 PASS · 커밋 · PR: 브랜치 `kknaksss/day-room-board-spec` `9154e771` · MediSolveAIDev/mediness#967 — **머지하지 마라**(코드 끝날 때까지 · 사용자).
같은 터미널이라 앞 맥락 그대로다. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

작업 워크트리(문서): `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec`
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board`(origin/dev `de0d0dab`)

## 할 것
1. WP 나누기 — **세 판**(backend · frontend · mobile):
   - **WP-1 BE** — 규칙 41(자동 완료 · [귀가 대기] 취소 → 완료 · 시스템 토큰 분기 = op 출처 · 판정 위치 · 방문 잠금) · `ROOM_TAKEN_STEPS` 두 단계 · OQ-111 귀가 대기 점유 · SPEC-007 고침 5(예약 상세 `OPEN_TASK` 두 곳 · 관리실 목록 「사용 중」 방문 단계 거름) · 규칙 42 서버 쪽(`roomView` card · pre · hold · flow_log 범위 · `sort=room` · 스트림 `sort`) · `writes.py` 표 · 시험.
   - **WP-2 웹** — U-17 방별 순 방 칸 ①~④ 그리기(웹 템플릿 · CSS 토큰 · `empty_state` · 경과 표시 기존 모양) · ② 에 방 옮기기 막음.
   - **WP-3 앱** — SPEC-003 U-23(정렬 탭 · 방별 순 · 스트림 `sort` 다시 연결 · 같은 `roomView`).
   - 각 WP: 범위 · 계약(SPEC 인용) · BE ↔ FE/앱 계약(`roomView` JSON 모양 · 칸 이름 · 스트림 파라미터 — 웹 · 앱이 같은 서버 값을 쓰게 하나로 못박음) · 완료 조건(WP-1 = 로컬 KOS DEMO 실물: 시술 대기 진입 → KOS 「방 배정」 완료 · [귀가 대기] → 완료 · OQ-110 ⓐ~ⓔ 닫음 / WP-2 · 3 = 로컬 화면 ①②③④ 확인 · 앱 = iPad 시뮬레이터) · migration 없음 · 되돌리기.
2. Delivery Issue 발행 — `mediness start-delivery --mediness-repo <문서 워크트리> --code-repo <코드 워크트리> --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`.
   - **baseline = fetch 한 origin/main 그대로(ready)** — target SPEC 이 main 에 stable 이라 pending 이 안 나온다(앞 작업 #283 선례).
   - 각 Issue 의 **review_surface 첫 줄과 target_delta 첫 줄**에: 「계약 원천 = mediness PR #967 브랜치 kknaksss/day-room-board-spec <sha> · main 판 SPEC-001 · 002 · 003 · 007 은 개정 전 · #967 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속」(사용자 2026-11-25).
   - **승인 receipt 는 만들지도 적용하지도 마라**(사용자 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/delivery/`.
3. `30-work.md` Spec Coverage 행 · `log.md` 한 줄 → **커밋 · push 해서 PR #967 에 얹어라**(lint 0 error · 머지 금지).

## 금지
코드 수정 · SPEC 본문 계약 변경(필요하면 멈추고 보고) · PR 머지 · 우회(막히면 출력 그대로 보고).

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/delivery-1-report.md` — Issue 번호 · WP 표 · BE ↔ FE/앱 계약 · baseline · plan_digest · 막힌 것. 완료 보고 두 명령(원 브리프 §9 · subject 「planner 완료: Delivery 1」 · 코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
