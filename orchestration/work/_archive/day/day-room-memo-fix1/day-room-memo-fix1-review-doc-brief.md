# [reviewer_doc] 검수 — 방 배정 임시 만들기 되돌림 SPEC(mediness #990) · Delivery #361

너는 **day `reviewer_doc` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec` (branch `kknaksss/day-room-memo-fix1-spec` · 커밋 `42d81f0e` · `a4adff5d` · draft PR #990) — **읽기만**

## 1. SSOT — 먼저 읽을 것

- **결정표**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2 2026-12-10 행(취소선 행 = 취소된 결정 — 점유는 그대로)
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ① · planner 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/planner-1-report.md`
- Delivery `gh issue view 361 -R MediSolveAIDev/CENTURION_DAY`
- 비교 기준 `git diff origin/main...HEAD -- products/day/`

기대는 개념: 해당 없음.

## 2. 볼 것

1. 결정표와 SPEC 이 맞나 — 규칙 41 갈래 하나 · [종료] 완료만 · 만드는 곳 = [점유 이동](규칙 28 ① 그대로) · 규칙 17 그대로 · **점유 판정 문장(배정됨 · X6 · OQ-111 · OQ-124 · SPEC-007 고침 12 · SPEC-011) 무변경**.
2. 되돌림 누락 — 키워드(`auto_hold|⑦|ⓐ|ⓑ|이어 쓰기|임시|개정 ㊱|hold`)로 `products/day/` 전수. 취소선 · 이력 아닌 살아 있는 「만들기」 문장이 남았나. SPEC 끼리 어긋남(000 · 001 · 002 · 007 · 011).
3. 새로 생긴 X41 · X42 · OQ-122 닫음 근거가 결정표 · 조사에 있나(근거 없는 정책 0).
4. Delivery #361 범위 · 남길 것 · 완료 조건이 SPEC 과 맞나(특히 「점유 행 고치지 않음」 · X19 시험).
5. planner 미결 2(점유 이동 = 원래 방에 둠 · 규칙 28 ①) — SPEC 이 원래 규칙 그대로인지만 확인.
6. `python3 scripts/lint-pipeline.py --strict` → `products/day/` ERROR 0.

## 5. allowed_paths

- read-only · 리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/review-doc-1-report.md`

## 7. 범위 제약

- 수정 · 커밋 · PR 조작 금지. 결정표를 다시 논의하지 마라(어긋남만 짚는다).

## 8. 검증

```
SPEC·WORK 를 DEC·baseline 에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_ad6dc454-e953-43d4-a993-c11c6862f3a0 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
