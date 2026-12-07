
# [reviewer_doc] 스펙 개정 ㊱ 검수 — 규칙 41 방 점유 유지 + 배포 브랜치 prod · stg · dev

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

planner 가 이 워크트리에 미커밋 변경을 남겼다(products/day/ 6개 파일). **읽기만** — 고치지 마라.

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/_RESUME.md` §2(사용자 2026-12-05) — 검수 기준. 여기 없는 정책이 스펙에 들어갔으면 FAIL.
- planner 브리프: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/day-room-hold-stg-spec-brief.md`(§2 A 1 ~ 6 · B 1 ~ 5)
- 바뀐 것: 워크트리 `git diff`(spec-002 · 000 · 001 · 40-architecture/deployment.md · README.md · log.md)
- 코드(읽기 전용 · prod 트리 `03262824`): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg` — `backend/day/services/board_room_assign.py` · `backend/day/policies/board_rule_values.py` · `board_room_rules.py` · `board_rules.py` · `.github/workflows/*.yaml` · `scripts/deploy/day-deploy.sh`
- KOS HAR 색인: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/INDEX.md` · `API.md`(`시술강제완료.har` 의 `add-flow-tasks` · `change-tasks-room` · `cancel-flow-tasks` · `change-flow-step` 칸 확인용)

**기대는 개념** — 이 작업이 따를 판단 기준. 안 주면 워커가 매번 처음부터 정하고,
같은 결정이 작업마다 달라진다. 없으면 "해당 없음".

해당 없음.

## 2. 배경 / 무엇을 바꾸나

planner 가 결정(§2)을 스펙 · 배포 문서에 옮겼다(개정 spec-002 ㊱ · 000 ⑧ · 001 ⑲ · deployment.md). 결정과 어긋남 · 빠진 자리 · 낡은 문장 · 결정에 없는 정책 · 코드로 구현할 수 없는 문장을 찾는다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

해당 없음(화면 · API 변화 없음 — 있으면 FAIL).

## 4. 먼저 읽을 핵심 파일

- spec-002 개정 ㊱ 머리 · 규칙 17 · 41(ⓐ/ⓑ · ⑦) · U-15 · 케이스 표 [귀가 대기] 행 · KOS 쓰기 표 규칙 41 행 · §4 「개정 ㊱ 충돌 검토」 X27 ~ X37 · §5 OQ-122 ~ 124
- deployment.md 「결정 요약」 · 「브랜치 → 배포 흐름」 · stg 표 · 미결

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정·생성 금지. 산출물은 리포트 파일 1개뿐: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-doc-1-report.md`)`

## 6. 구현 단계

1. 결정 §2 각 행 → 스펙 자리 대조 표(있음 · 어긋남 · 빠짐).
2. **전수 grep**: 「방 배정」 자동 완료 · 규칙 41 · `procedure_done` · 「배정됨」 · 「사용 중」 · OQ-51 · OQ-111 · 규칙 17 · `check-promotion` · `dev 에서` · `deploy-prod` · `migrate-prod` · fast-forward · `skip-ci` · `checks` — products/day/ 전체에서 개정 뒤에도 옛 뜻으로 남은 문장(planner 가 「역사로 둠」이라 한 곳 포함 판단).
3. 코드 대조: ⑦ 이 지금 코드 구조(`board_room_assign.py` 회차 · 거름 · 시스템 토큰 · `add-flow-tasks` 쓰기 존재 여부)로 구현 가능한가 · 규칙 28 점유 정의와 ⑦ 이 충돌 없나 · `home_block` 판정 그대로인가.
4. planner 미결 ②(OQ-123 귀가 대기 방문의 남은 「방 배정」 완료 유지) · ③(OQ-124 예약 상세 「사용 중」) 기본값이 결정과 맞는지 의견. ④(migrate-prod 관문)는 사용자에게 묻는 중 — 문서가 결정 안 된 것을 단정했는지만 본다.
5. 리포트: 판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 근거 + 고칠 문장 제안.

## 7. 범위 제약 — 하지 말 것

- 파일 수정 · 커밋 · push 금지(리포트 1개만).
- 결정 §2 를 다시 논의하지 마라 — 결정과 스펙의 일치만 본다.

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
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: 개정 ㊱ 검수 <판정>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
