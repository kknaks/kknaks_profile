# [planner] 고객 정보 모달 셋 · 예약 일시 · 원내 현황 배지 · 도면 깜빡임 — SPEC 개정 1 + draft PR

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec` (branch `kknaksss/day-status-fix1-spec`)
base 브랜치: `origin/main` `667bc495` → PR 대상 `main`

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` **§2 「수정 범위 표」(A1 ~ A6 · B1 ~ B4)** ← 계약의 SoT. 사용자 12-09 확정 — **다시 열지 마라.** 여기 없는 정책은 발명하지 마라.
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/research-day-status-fix1.md` ← 건별 원인 · 코드 자리(`파일:줄` @ CENTURION_DAY `4a507d0c`) · 스펙 줄 번호 · §8 정할 것(범위 표가 우선 — 표와 다르면 표를 따른다: Q4-1 은 「내국인도 이름/발음」, Q2-1 은 「공용 부품」, Q6 은 「배지 = 직무 이름」으로 닫힘)
- 사용자 스크린샷: 같은 폴더 `shots/01.png` ~ `09.png`(09 = 내국인 예약 단계 모달)
- 기존 SPEC(이 워크트리): `products/day/20-spec/spec-007-reservation-detail.md` · `spec-006-reservation-board.md`(예약 등록 창) · `spec-011-hospital-board.md` · `spec-010-room-settings.md` · `spec-003-mobile-app.md` · `spec-000-data-model.md` · 고객 차트 기본 정보 편집이 적힌 SPEC(grep 「고객 차트」「기본 정보」로 찾아라) · `20-spec.md` · `10-decision.md` · `log.md`
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `4a507d0c`(`git show` 로만 · checkout 금지 · `AGENTS.md` 먼저)

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자 12-09 dev 실사용 버그 → 조사 → 범위 확정. 너는 **SPEC 개정 + 커밋 · push · draft PR** 까지. Delivery 는 검수 뒤 따로 발주한다.

뒤집는 앞 결정(이력 남기고 — 「12-09 사용자」):
- SPEC-007 U-4 · 고침 19 R1 「예약 상세 예약 일시 `{시작}-{끝}` 유지」 → 시작만(A5) · 원천 비교 표(줄 1426 부근)
- SPEC-007 U-3 · D5 「성명(여권) 줄 = 외국인만」 → 모든 고객 `성명(여권)/발음`(외국인) · `이름/발음`(내국인) 두 칸 줄(A4) · D5 수정 칸 표 · 두 칸 줄 목록(줄 1040)
- SPEC-011 줄 142 붙은 직원 배지 고정 「원장」 「실장」 → 직무 이름(B1)
- SPEC-011 실시간 갱신(줄 226 · 102 · 200) 「통째 다시 받기」 → B3 네 갈래
- SPEC-010 → B4(방 누르기 · 탭 = 사이드만)

## 3. 계약

문서 단계. 웹 · 앱 JSON 짝이 바뀌는 곳(A4 발음 키 · A5 앱 글자)은 SPEC-003 과 같은 이름으로. 칸 · 키 이름은 코드에 있는 것만(`name_pronunciation` · `phoneticName`).
A2 · A3 은 공용 부품 · CSS 규칙이라 「화면 규칙」으로만 적는다(어느 화면이 영향받는지 목록 — research §2 grep 결과).

## 4. 먼저 읽을 핵심 파일

- research §0 요약 표 · §2 · §3 · §4-1 · §5 표 · §6 · §7-3 표
- SPEC-007 줄 290 · 294 · 310 · 555 · 974 · 1030-1040 · 1426 / SPEC-011 줄 102 · 142 · 200 · 226 · 227 · 298-299

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. 범위 표 번호마다 영향받는 SPEC 문서 · 절을 고른다(누락 0 — 리포트에 번호 ↔ 문장 대조표).
2. SPEC-007: A1 ~ A6(① 모달 · 전 단계) · 케이스(내국인 · 외국인 · 발음 빈 값 · 권한 없는 연락처)
3. SPEC-006: 예약 등록 창 신규 고객 입력 ② — A2 · A3 · A4 배치를 ① 과 같은 기준으로(지금 「한글 발음」 칸 위치 확인 뒤)
4. 고객 차트 기본 정보 편집 SPEC: ③ — A2 · A3 · A4(국가번호 입력 방식이 ① ② 와 다르면 **사실만 적고 OQ** — 이번에 셀렉트로 바꿀지는 범위 표에 없다)
5. SPEC-003: A4(앱 예약 상세 발음 보기) · A5(앱 예약 일시 시작만)
6. SPEC-011: B1 · B2 · B3 / SPEC-010: B4
7. OQ(남은 것만) · `20-spec.md` · `10-decision.md` · `log.md`
8. §8 검증 → **커밋 · push · draft PR(→ main) · 머지 금지**. 제목 예 `docs(day): 고객 정보 모달 셋 · 예약 일시 시작만 · 원내 현황 배지 · 도면 깜빡임 — dev 버그 (SPEC-007 · 006 · 011 · 010 · 003)`. pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고에 적어라.
9. 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/planner-1-report.md` — PR 번호 · 커밋 sha · 대조표 · OQ · 막힌 것

## 7. 범위 제약 — 하지 말 것

- 결정 다시 열기 · 화면 문구 짓기(시안 · 사용자 말에 없는 글자는 비우고 OQ) · 공개(open) KOS 경로 · KOS 키 지어내기.
- PR 머지 · WORK · Delivery 이슈(다음 단계).
- 코드 수정.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로 · 범위 표 번호 ↔ SPEC 문장 대조표 누락 0
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- 이번 브리프는 §6-8 대로 **커밋 · push · draft PR 까지 한다(머지 금지).**
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
