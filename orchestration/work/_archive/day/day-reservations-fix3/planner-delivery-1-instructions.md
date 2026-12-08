# [planner] SPEC 커밋 · draft PR → 큰 묶음 3개 WP · Delivery Issue 발행

같은 터미널이면 앞 맥락 그대로. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

문서 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec`(branch `kknaksss/day-reservations-fix3-spec` · base `origin/main` `45a2e7e3` · 미커밋 = SPEC 1 + 고침 1 · 2 · 출처 한 줄)
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3`(origin/dev **`d855df18`** · 변경 없음 · 조사 기준 `ec663a8b` 뒤 #337 1건 — DB 부담 줄이기 · alembic head = **`0044_prescriptions_checked`**)

## 사용자 결정(12-08 · 다시 열지 마라)

- SPEC PR 은 **머지하지 않는다**(최초 Delivery = pending baseline · 승인은 사용자).
- Delivery Issue = **큰 묶음 3개**(한 이슈 안에 BE · 웹 · 앱 같이):
  - **A. 예약 등록 · 통역 데이터** — R1 · R2 · R3(희망시술 `visit.desired_procedure_note` · 귀가희망시각 KOS `desiredDischargeDateTimeUtc` · `BANNED_TOP` reserve 만 풂) · T1 ~ T5(언어 표 · `customer.interpreter_language_code` · migration · 시드 4) · W4 · 008 대행사 확정 복사(값 있을 때만 덮음) · /agency 「지정원장」
  - **B. 현황판** — B1(오늘 지난 시간 · `gray_spans` = 닫힘만 · `past_spans` · [+] · 지난 날짜 그대로 · 웹 · 앱 · 에이전시 영향 없음 시험) · B2(동행 추가 = 같은 메뉴 상자 · ‹ = 메뉴로)
  - **C. 예약 상세** — D1 · D3(「지정원장」 전부) · D4 · D5(고객 정보 수정 · `profile` + `passport` 한 행 · 연결 없음 = DAY 바로 저장 · 409 = 고객 차트 편집과 같음 · 모든 상태 · 고객 칸 28px 줄) · D6(날짜 + 시각 · 입력 중 포함) · D7 · T3 · 상세 두 줄(OQ-D80) · 웹 · 앱
- 의존: A 의 데이터 칸(migration · 언어 표 · 고객 FK · 희망시술 칸)을 C 가 읽는다 → **C 는 A 의 migration 뒤**. B 는 독립.
- **테스트 = 건드린 부분만**(각 WP 완료 조건에 「바꾼 파일 · 그 테스트만」).
- **완료 조건에 KOS 데모 실물 확인**: OQ-R50(오늘 몇 시간 전 시각 `reserve` — B) · OQ-D85(`desiredDischargeDateTimeUtc` reserve · D5 `profile` + `passport` 한 행 — A · C) · 로컬 KOS 데모 지점 실물 e2e 1회.

## 할 것

1. SPEC **커밋 · push · draft PR**(→ `main`). 제목 예 `docs(day): 예약 등록 · 현황판 · 예약 상세 · 통역 언어 — dev 실사용 피드백 (SPEC-007 고침 19 · 006 ㉑ · 000 ⑬ · 003 ㉖ · 008 ⑤)`. 본문은 지난 #974 꼴. **머지하지 마라.** pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고에 적어라.
2. WP 3개(A ~ C) — 각 WP: 범위(결정 # · SPEC 절 인용) · BE ↔ 웹 · 앱 계약(SPEC 절 이름 그대로) · 완료 조건(위) · migration(A 만 · 번호는 head `0044` 다음) · 되돌리기. 의존은 실제 순서만.
3. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3 --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = 앞 작업과 같은 방식(origin/main `45a2e7e3` + target_delta · review_surface 첫 줄 = 이번 draft PR · `spec-baseline:pending`). 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 적용하지 마라**(사용자 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/delivery/`
4. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(PR 번호) → 커밋 · push 해서 같은 PR 에 얹어라(lint 0 error).

## 금지
코드 수정 · SPEC 계약 변경(필요하면 멈추고 보고) · PR 머지 · 공개(open) KOS 호출 · 화면 문구 짓기 · 이슈를 3개보다 잘게 쪼개기.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/delivery-1-report.md` — SPEC PR 번호 · 커밋 sha · Issue 번호 3 · WP 표 · 계약 · 막힌 것. 끝나면:
`orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner Delivery 1 완료 — <한 줄>" --enter`
