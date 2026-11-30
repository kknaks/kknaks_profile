
# [reviewer_doc] DAY-SPEC-008 개정 ①(에이전시) + SPEC-000 ⑤ · 001 ⑯ · 006 · 007 보충 1차 검수

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 워크트리에는 planner 가 남긴 **미커밋 변경**이 있다 — 그게 검수 대상이다. 파일을 고치지 마라(stash · checkout · reset 금지). planner 터미널이 같은 워크트리에 살아 있지만 쉬고 있다.

## 1. SSOT — 대조 기준

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-28-agency-request/agency-request-decisions.md` ← **사용자 결정 AQ1 ~ AQ19(정본)**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/planner-answer-1.md` ← 코디 답(정본에 준함 · ① 직원 목록은 사용자 확인 OQ)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/research-1-report.md` ← 조사(코드 `7af15621` 파일:줄)
- 확정 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/design/20261127_에이전시요청_v6.html`(base64 빼서 grep) · `agency-design-2-report.md` ~ `agency-design-6-report.md`(지은 문구 · 기본값)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/day-agency-request-spec-brief.md` ← planner 가 받은 브리프(범위 · 금지)
- 링키 안내서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-26-reservation-request/linky-ext-reservation-request-guide.md`
- 코드: `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:<path>` (fetch 하지 마라 · `7af15621`)

**기대는 개념** — 해당 없음.

## 2. 배경

planner 가 SPEC-008 개정 ①(+436 · 에이전시 페이지 · 계정 · 토큰 · 새 경로 A1 ~ A7 · 한도) · SPEC-000 ⑤ · SPEC-001 ⑯ · SPEC-006 · 007 보충 · `20-spec.md` · `10-decision.md` · `log.md` 를 고쳤다(`git status` · `git diff`). 구현자가 **이것만 보고** 짤 수 있어야 한다. 결정 · 시안 · 조사 · 코드에 대조해 판정한다.

## 3. 계약

해당 없음.

## 4. 볼 것 (판정 축)

1. **결정 반영**: AQ1 ~ AQ19 + 코디 답 ①~④ 가 빠짐 · 틀림 없이(AQ 대조 표를 리포트에)
2. **기존 ext 계약을 깨지 않았나**: E1 ~ E8 본문 · 상태 · 오류 · 링키 키 동작이 그대로인지(바뀐 것 = 인증 · 한도 · 에이전시 범위 · 키는 에이전시 스레드 안 봄만). 링키에 보이는 변화가 있으면 FAIL
3. **인증 · 토큰**: `partner` 의존성 전수(`git -C /Users/kknaks/git/CENTURION_DAY grep -n partner origin/dev -- backend`)와 SPEC 표 한 줄씩 · 토큰 발급 · 폐기 · 실패 한도 · 오류 순서 · 에이전시 범위 밖 접근(남의 스레드 · 고객 정보 경로) 구멍
4. **새 경로 A1 ~ A7**: 본문 · 응답 · 오류가 기존 ext 관례(`schemas/ext*.py` camelCase · `ExtErrorResponse`)와 맞나 · **판정 조회가 고객 정보를 새게 하지 않나**(AQ10) · 시간 표가 `read_day` 집계와 같은 숫자인가(AQ11)
5. **금액(AQ13 ~ AQ15)**: 범위(예약 유입 채널) · 날짜(내원일) · coalesce(adjusted, price) · 취소선 · `product_option` 만 · 결제 수단 · 할인 · 환불 줄 · 실입금 셈이 **들어가 있으면 FAIL** · DAY 표 · 칸 이름이 코드(`models/purchase.py`)와 맞나
6. **데이터(SPEC-000 ⑤)**: 표 · 칸 · FK · 유일키(에이전시 ↔ funnel 하나) · 마이그레이션 번호(0033 근처) · 기존 표 관례
7. **한도(AQ7)**: SPEC 안 「분당 60」 줄이 남은 곳 없나 · 링키 안내서 고칠 줄(planner 보고: §2 :34 · §11 :263)
8. **지어낸 정책 · 문구**: 근거 없는 규칙 · 「임시」 표시 없이 정한 화면 문구
9. **문서끼리 어긋남**: 008 ↔ 000 ⑤ ↔ 001 ⑯ ↔ 006 ↔ 007 ↔ 20-spec · 10-decision · log
10. **OQ 품질**: Q24 ~ Q36 이 정말 열린 것인가 · **사용자 질문 / 코디 기본값 / 구현 때 실물 확인**으로 분류 제안(특히 Q33 외부 노출 · Q34 A5 · A6 토큰만)
11. `python3 scripts/lint-pipeline.py --strict` 다시 돌려 products/day 범위 0 error 확인

## 5. allowed_paths

- (read-only — 리포 파일 수정 · 생성 금지. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-1-report.md`)

## 6. 리포트

맨 위: 판정(PASS / WARN / FAIL) · FAIL n · WARN n 표(번호 · 파일:줄 · 무엇이 · 근거 · 고칠 방향). 그 아래 AQ 대조 표 · partner 전수 대조 표 · OQ 분류 표.

## 7. 하지 말 것

- 파일 수정 · 커밋 · stash 금지. 결정을 새로 만들지 마라(제안은 「고칠 방향」으로만).

## 8. 검증

```
FAIL · WARN 마다 파일:줄 + 근거(AQ# · 조사 Q# · 코드 ref). 근거 없는 지적 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_f891b6f7-7ee1-401a-a098-dc27fa3b74f7 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: SPEC-008 개정 ① 1차 검수" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer_doc 완료 — SPEC-008 개정 ① 1차 검수. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
