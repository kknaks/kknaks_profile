# [reviewer_doc] SPEC 개정 1 검수 — 고객 정보 모달 셋 · 예약 일시 · 원내 현황 배지 · 도면 깜빡임

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec` (branch `kknaksss/day-status-fix1-spec` · base `origin/main` `667bc495`)
⚠ planner 가 같은 워크트리를 쓴다 — **읽기만.** 파일 수정 · 커밋 금지.

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` **§2 「수정 범위 표」(A1 ~ A6 · B1 ~ B4)** ← 검수 기준. 사용자 12-09 확정.
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/research-day-status-fix1.md` ← 원인 · 코드 자리 · 스펙 줄
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/planner-1-report.md` ← planner 보고 · 대조표 · PR 번호
- 검수 대상 = 이 워크트리 `git diff origin/main...HEAD -- products/day/`
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `4a507d0c`(`git show` 로만)

## 2. 배경

SPEC 개정 1 이 범위 표를 빠짐없이 · 정확히 · 근거 있게 담았는지 본다. 통과하면 Delivery 이슈 발행 → 코드로 간다.

## 3. 계약

해당 없음(검수).

## 4. 볼 것

1. 범위 표 A1 ~ A6 · B1 ~ B4 각 번호가 SPEC 문장으로 있나(누락 · 다르게 쓴 것) — 특히 A4 「내국인도 이름/발음」 · A2 「공용 부품」 · A5 「앱 포함 · 서버 end · ext end 그대로」 · B1 「직무 이름」.
2. 뒤집은 앞 결정(SPEC-007 U-4 · 고침 19 R1 · U-3 · D5 · 1040 · 1426 / SPEC-011 142 · 102 · 200 · 226)의 옛 문장이 **다른 곳에 남아 서로 어긋나지 않나**(grep 전수).
3. 세 모달(① 예약 카드 · ② 예약 등록 신규 고객 · ③ 고객 차트 편집)이 같은 기준으로 적혔나 · ③ 국가번호 입력 방식은 사실 + OQ 로만인지.
4. 근거 없는 정책 · 지어낸 화면 문구 · 지어낸 KOS 키.
5. 앱(SPEC-003)과 웹 키 이름 짝.
6. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개만: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-doc-1-report.md`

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
