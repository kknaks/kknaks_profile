# [planner] SPEC-008 개정 ① → WP 나누기 · Delivery Issue 1개 발행

SPEC 은 검수 끝(열린 지적 0) · 커밋됨: 브랜치 `kknaksss/day-agency-request-spec` `273763a9` · PR MediSolveAIDev/mediness#973(draft · 최초 Delivery = pending baseline · **머지하지 마라**). 사용자: 「머지 없이 승인하고 코드 작업까지」.
같은 터미널이면 앞 맥락 그대로. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

작업 워크트리(문서): `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec`
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`(origin/dev `7af15621` · 깨끗 · alembic head `20261127_0032`)
참고(앞 작업 같은 절차): `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/_archive/day/day-reservation3/planner-delivery-1-instructions.md` · `delivery-1-report.md` · `delivery/`

## 할 것

1. **WP 나누기** — **Delivery 1개**(WP 여러 개 · 사용자 「이슈 하나로」). backend · frontend **병렬**이 되게(의존은 실제 순서만). 예:
   - BE 바닥: migration 0033(`agency` · `agency_session` · `reservation_request.agency_id` · 인덱스 · 유일키) · 에이전시 인증 의존성(키 또는 토큰 · `add_routes(app, partner)` 자리) · 비밀번호 scrypt · 토큰 발급/폐기 · 실패 한도 · 한도 10000/500(`ext.py:130`) · Idempotency 호출자 범위 · 데모 계정 넣는 길(관리 화면 없음 — 스크립트 또는 SQL · 비밀값 레포 금지)
   - BE ext: E1 ~ E8 토큰 갈래(자기 스레드 · funnelId · client · 글쓴이 · customerId) · 키는 에이전시 스레드 안 봄 · A1 ~ A7 · 병원 화면 「링키」 자리 = 보낸 쪽 이름(Rule 14)
   - FE: 에이전시 화면(같은 도메인 · 반응형 · 시안 v6 · 로그인 · 요청 현황 · 폼 + 판정 + 시간 표 · 요청 목록 표 + 모달 + 엑셀) — 화면을 내주는 방식은 조사 Q3 근거로 WP 에 정함(이름 제안)
   - 각 WP: 범위 · BE ↔ FE 계약(경로 · 본문 · 응답 — SPEC-008 인용) · 완료 조건(**로컬 KOS 데모 지점 실물 e2e 1회** — 에이전시 로그인 → 요청 → 병원 생성 → 스레드 확인 · 요청 목록 금액) · migration 되돌리기 · **착수 전 실물 확인** OQ-Q35 · Q38(BE 첫 단계)
2. **Delivery Issue 발행** — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = `273763a9`(머지 전 · spec-baseline:pending). 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 적용하지 마라**(코디 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery/`
3. `30-work.md` Spec Coverage 행 · `log.md` 한 줄 → **커밋 · push 해서 PR #973 에 얹어라**(lint 0 error)

## 금지
코드 수정 · SPEC 본문 계약 변경(필요하면 멈추고 보고) · PR 머지 · 승인 receipt 적용.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery-1-report.md` — Issue 번호 · WP 표 · BE ↔ FE 계약 · baseline · 승인 receipt 적용 명령(코디가 돌릴 것) · 막힌 것.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — Delivery 1(WP · 이슈). 상세는 인박스." --enter
```
