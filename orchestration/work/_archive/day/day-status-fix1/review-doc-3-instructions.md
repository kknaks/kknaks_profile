# [reviewer_doc] SPEC 개정 3 검수 — D 문진 /q v2

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec` (branch `kknaksss/day-status-fix1-spec` · base `origin/main` `667bc495`)
⚠ planner 가 같은 워크트리를 쓴다 — **읽기만.** 파일 수정 · 커밋 금지.

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` **§2 「D. 문진 /q v2」 + D 결정 ① ~ ⑦** ← 검수 기준. 시안 결정 기록 `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-feedback.md` F1 ~ F47(F44 · F45 · F47 최종). 사용자 12-09 확정.
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/research-day-status-fix1.md` ← 원인 · 코드 자리 · 스펙 줄
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/planner-3-report.md` ← planner 보고(개정 3 · Issue #357) · 조사 `questionnaire-research.md` · prod 약관 `prod-agreements-check.md`
- 검수 대상 = 이 워크트리 `git diff f27c4372..HEAD -- products/day/ (개정 3 만 · 앞 커밋 sha 는 git log 로 확인)`
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `4a507d0c`(`git show` 로만)

## 2. 배경

SPEC 개정 1 이 범위 표를 빠짐없이 · 정확히 · 근거 있게 담았는지 본다. 통과하면 Delivery 이슈 발행 → 코드로 간다.

## 3. 계약

해당 없음(검수).

## 4. 볼 것 (⏱ 오늘 저녁 배포 — 30분 안에 · FAIL 급만 길게)

1. D 결정 ① ~ ⑦ · F1 ~ F47 최종 · 페이지 구성이 SPEC-007 고침 22 에 같게 · 옛 문진 문장(쪽 · 동의 쪽 · 필수 0 등) 남아 어긋나지 않나.
2. 서버 계약 그대로(제출 answers = 질문 id · 이메일 = 양식 답 · region 칸) · 공개(open) KOS 경로 새로 0.
3. 약관 1개 · 2개 케이스 · 필수만 [시작] 막음.
4. Issue #357(`gh issue view 357 -R MediSolveAIDev/CENTURION_DAY`) 완료 조건 = SPEC.
5. lint --strict products/day ERROR 0.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개만: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-doc-3-report.md`

## 6. 단계

1. §1 읽기 → 2. §4 순서대로 → 3. 리포트(판정 FAIL / WARN / PASS · 지적마다 `파일:줄` + 근거 · 고칠 문장 제안)

## 7. 하지 말 것

- 파일 수정 · 커밋 · 결정 다시 열기(범위 표와 다르면 SPEC 이 틀린 것).

## 8. 검증

```
SPEC·WORK 를 DEC·baseline 에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
