# [planner] SPEC 커밋 · draft PR → 큰 묶음 4개 WP · Delivery Issue 발행

같은 터미널이면 앞 맥락 그대로. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).

문서 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec`(branch `kknaksss/day-reservations-fix2-spec` · base `origin/main` `b24430dd` · 미커밋 변경 = SPEC 1 + 고침 1 ~ 4)
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`(origin/dev `7ed17b67` · 변경 없음)

## 사용자 결정(11-30 · 다시 열지 마라)

- SPEC PR 은 **머지하지 않는다**(최초 Delivery = pending baseline · 승인은 사용자).
- Delivery Issue = **큰 묶음 4개**(쪼개면 오래 걸림 — 사용자). 한 이슈 안에 BE · 웹 · 앱이 같이 든다:
  - **A. 예약 현황판** — 피드백 1(30분 행 · 웹 · 앱 · /agency) · 2(새 예약 · 옮기기 미리보기 카드)
  - **B. 예약 쓰기 흐름** — 3(겹침 막기 409 · `last_error`) · 8(먼저 넘김 · 동시 묶음 · 체인 자동 완료 · 일부 성공 · 보내는 중) · 10(시술권 다시 읽기) · 11(등록 창 국적 · 꺼진 이유) · 18(토스트 하나)
  - **C. 예약 상세 표시** — 6(건강 뱃지 · 고객탭 같이) · 7(신분확인 고객 단위 · 여권 스캔) · 9(이전 방문 카드) · 13(outline) · 14(표 아래 시술만 진행 · 오더 메모) · 15 · 16(방문 스냅샷 · 회차) · 17(원장 · 시스템 계정)
  - **D. 문진 /q** — 4(국가번호 셀렉트 · 자동 `-` · 빈 값 막기) · 5(메신저 아이디 · `>>` · 스크롤 · 없음 배타) · 19(DAY 제출 정본)
- **테스트 = 건드린 부분만**(각 WP 완료 조건에 「바꾼 파일 · 그 테스트만」 · 전체 스위트 반복 금지).
- 12(여권 국적)는 없다.

## 할 것

1. SPEC **커밋 · push · draft PR**(→ `main`). 제목 예 `docs(day): 예약 현황 · 상세 · 문진 dev 실사용 피드백 (SPEC-006 ⑰ · 007 고침 10 · 000 ⑥ · 002 ㉝ · 003 · 008)`. 본문은 지난 #971 꼴(한눈에 보기 · 변경 · 확인 · 체크리스트 · Delivery 추적). **머지하지 마라.** pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고에 적어라.
2. WP 4개(A ~ D) — 각 WP: 범위(피드백 # · SPEC 절 인용) · BE ↔ 웹 · 앱 계약(SPEC 절 이름 그대로 — `reservation_overlap` · `round{used, total, current}` · `previousVisits[]` · `dialOptions` 등) · 완료 조건(로컬 KOS 데모 지점 실물 e2e 1회 · 건드린 테스트만) · migration 없음 확인 · 되돌리기. 의존은 실제 순서만(예: B 의 스냅샷 경계가 C 와 겹치면 적어라).
3. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2 --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = 1 의 커밋 sha(머지 전 · `spec-baseline:pending`). 막히면 우회하지 말고 출력 그대로 보고. **승인 receipt 는 적용하지 마라**(사용자 몫). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/delivery/`
4. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(PR 번호) → 커밋 · push 해서 같은 PR 에 얹어라(lint 0 error).

## 금지
코드 수정 · SPEC 계약 변경(필요하면 멈추고 보고) · PR 머지 · 공개(open) KOS 호출 · 화면 문구 짓기 · 이슈를 4개보다 잘게 쪼개기.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/delivery-1-report.md` — SPEC PR 번호 · baseline sha · Issue 번호 4 · WP 표 · 계약 · 막힌 것. 완료 보고 두 명령(subject 「planner 완료: Delivery 1」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448` — preamble 이 다르면 preamble).
