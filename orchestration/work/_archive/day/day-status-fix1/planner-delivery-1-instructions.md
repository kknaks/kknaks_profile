# [planner] 검수 1 고침(W1 ~ W4) → Delivery 1 — WP 2개 · Delivery Issue 발행 · 승인 receipt 적용

## 0. 먼저 — 검수 1 WARN 고침(`review-doc-1-report.md` · 코디 결정 · 사용자 위임)

- **W1** OQ-HB-15 닫음: 방 상세 「시술」 섹션 [원장] 배지 = **그 직원 직무 이름**(B1 과 같은 원천 · 배지 매크로) · 「상담」 섹션 「실장」 · 「원장」 글자 = 그대로(섹션 안 역할 글자). 근거 = 사용자 12-09 「그 사람 롤을 따라야지 · 뱃지 야매로 그리냐」. `spec-011:201` · `:356` 고침.
- **W2** OQ-RS-28 닫음: 네 해석 그대로 — 「사이드만」 = 방 누르기 · 사이드바 탭 · **구역 탭은 다른 구역 도면이 필요해 도면도 바꾸되 자리 놓기 끼운 직후(번쩍임 없음) · 사이드 스크롤 유지**. 「닫음(코디 12-09 · 사용자 위임)」.
- **W3** `spec-007:1052` · `:1421` 리뷰 제안 문장대로(취소선 + 「줄 이름이 바뀜」).
- **W4** `spec-011:148` 끝에 「직무가 없는 직원이 붙으면 배지 없이 이름만(지금 간호 · 관리 동작과 같음)」.
- OQ-D95(등록 창 칸 짝 바뀜) = 네 기본값으로 닫음(A3 · A4 결과 · 범위 안).
- lint 0 error → 커밋 · push(같은 PR #987). 그다음 아래 Delivery.


같은 터미널이면 앞 맥락 그대로. Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리).
앞 작업 예시(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/_archive/day/day-reservations-fix3/delivery/` · `…/day-reservations-fix3/delivery-1-report.md` · `delivery-2-report.md`

문서 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec`(branch `kknaksss/day-status-fix1-spec` · draft PR mediness#987 · head `c321bb9d` + 검수 고침이 있으면 그 뒤)
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1`(origin/dev `4a507d0c` · 변경 없음)
SoT: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` §2 범위 표 · 검수 `review-doc-1-report.md`

## 사용자 결정(12-09 · 다시 열지 마라)

- SPEC PR #987 은 **머지하지 않는다**(최초 Delivery = pending baseline · `spec-baseline:pending`).
- **승인 = 사용자가 위임했다**(「이슈 만들고 승인 자동으로」). plan 이 나오면 승인 json(`{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":"<그 plan 의 digest>"}`)을 만들어 **receipt 까지 적용**한다. digest 가 바뀌면 새 digest 로 다시.
- Delivery Issue = **큰 묶음 2개**(한 이슈 안에 BE · 웹 · 앱 같이):
  - **A. 고객 정보 모달 셋 · 예약 일시** — A1 ~ A6(① 예약 카드 모달 전 단계 · ② 예약 등록 신규 고객 · ③ 고객 차트 기본 정보 · 공용 콤보 A2 · 앱 A4 발음 보기 · A5 시작만) · 완료 조건에 **KOS 데모 실물 1회**: 발음 쓰기(`phoneticName` 값 · 빈 값 지우기 OQ-D96) · **A2 공용 콤보를 쓰는 화면 전부 렌더 확인**
  - **B. 원내 현황 · 시술실 관리** — B1(배지 = 직무 이름) · B2(확인만) · B3(네 갈래) · B4 · 완료 조건: 신호 수 vs 실제 교체 수(같은 판 신호 = 교체 0) · 도면 번쩍임 없음(끼운 직후 자리 놓기)
- 의존: 없음(A · B 독립). migration 없음(기존 칸만) — 생기면 멈추고 보고.
- **테스트 = 건드린 부분만**(WP 완료 조건에 「바꾼 파일 · 그 테스트만」).

## 할 것

1. WP 2개(A · B) — 각 WP: 범위(범위 표 # · SPEC 절 인용) · BE ↔ 웹 · 앱 계약(SPEC 절 이름 그대로) · 완료 조건(위) · 되돌리기.
2. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1 --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply` → 승인 json → receipt 적용. baseline = 앞 작업과 같은 방식(origin/main `667bc495` + target_delta · review_surface 첫 줄 = #987 · `spec-baseline:pending`). 막히면 우회하지 말고 출력 그대로 보고. json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery/`
3. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(Issue 번호) → 커밋 · push 해서 같은 PR #987 에 얹어라(lint 0 error).

## 금지
코드 수정 · SPEC 계약 변경(필요하면 멈추고 보고) · PR 머지 · 공개(open) KOS 호출 · 화면 문구 짓기 · 이슈를 2개보다 잘게 쪼개기.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery-1-report.md` — Issue 번호 2 · 라벨 상태 · receipt 적용 결과 · WP 표 · 계약 · 막힌 것. 끝나면 두 명령 모두:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner Delivery 1 완료" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner Delivery 1 완료 — <한 줄>" --enter`
