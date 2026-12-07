
# [reviewer] 코드 검수 — 규칙 41 ⑦ · 귀가 대기 점유 · stg 관문(PR → stg)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

backend 가 이 워크트리(base `origin/stg` = `03262824`)에 미커밋 변경 21개 파일을 남겼다. **읽기만**. `git diff` + `git status` 의 새 파일 4개가 대상.

## 1. SSOT — 먼저 읽을 것

- 스펙: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec/products/day/20-spec/spec-002-procedure-board.md` 개정 ㊱ · 규칙 17 · 35 · 41(ⓐ/ⓑ · ⑦) · U-15 · X27 ~ X37 · `spec-007-reservation-detail.md` 고침 12 · `40-architecture/deployment.md`
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/_RESUME.md` §2 — 특히 「stg 관문 = Azure 없이 검사만 · 이미지는 prod push 때 prepare-image」 · 「vm-deploy prod 의 require_dev_history 뺌」 · 「migrate-prod · rollback · deploy-dev 안 건드림」
- backend 브리프: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/day-room-hold-stg-be-brief.md` · backend 보고(아래 §2 요약)

**기대는 개념** — 이 작업이 따를 판단 기준. 안 주면 워커가 매번 처음부터 정하고,
같은 결정이 작업마다 달라진다. 없으면 "해당 없음".

해당 없음.

## 2. 배경 / 무엇을 바꾸나

backend 보고 요약: 새 출처 `room_assign.auto_hold`(시스템 토큰) · `board_room_hold.py` 신규 · 규칙 41 회차에서 시술 대기/진행 + 카드 시술 전부 완료 → 완료 · 방 넣기 안 함 + 카드 방 열린 「방 배정」 없으면 `AddRoomAssignWriteData` → 기존 `follow_room_assign` 이 `change-tasks-room`. 거름 = 반영 대기 · 오늘 그 방문 auto_hold failed · 카드 방 없음 · 설정 id 없음 · 업체 미지원 · 시스템 계정 없음 등. `ROOM_TAKEN_STEPS` − `PROCEDURE_DONE` · `ROOM_ASSIGN_TAKEN_STEPS` 제거(하나로) · 관리실 「사용 중」 = `in_(ROOM_TAKEN_STEPS)`. 배포: `stg-gate.yaml`(push stg → checks · 손 실행 skip_checks) · deploy-prod(checks job 제거 · check-promotion = ff ∧ origin/stg 조상 · require-stg-gate(gh api 성공 실행) · prepare-image) · checks.yaml skip-ci dev·stg · vm-deploy.sh deploy prod require_dev_history 제거.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

해당 없음 — 화면 · API · 문구 · migration 변화가 있으면 FAIL.

## 4. 먼저 읽을 핵심 파일

- `backend/day/services/board_room_hold.py` · `board_room_assign.py` · `dtos/emr_writes.py` · `policies/board_rule_values.py` · `board_room_rules.py` · `queries/reservation_treatments.py`
- `.github/workflows/stg-gate.yaml` · `deploy-prod.yaml` · `checks.yaml` · `scripts/deploy/day-deploy.sh` · `vm-deploy.sh`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-1-report.md` 1개)`

## 6. 구현 단계

1. 스펙 ↔ 코드 대조(⑦ 판정 · 거름 · 토큰 · 이어 쓰기 · ⓐ 그대로 · 귀가 대기 ① 그대로 · 「배정됨」 · 「사용 중」).
2. **조용히 통과하는 자리**: ⑦ 이 만든 「방 배정」을 다음 회차 ① 이 닫지 않나(같은 회차 · 다음 회차) · 만들기 반영 대기 중 다시 만들기(두 개 생김) · `add-flow-tasks` 확인 뒤 sequence 를 못 읽으면 · 실패 하루 거름이 다른 실패(완료 · 방 넣기)와 섞이나 · 카드 방이 바뀐(점유 이동) 직후 · 시술 다시 추가 · KOS 가 「방 배정」을 취소한 방문(취소는 열린 것 아님 → 또 만드나 — KOS 모달로 귀가 대기 안 하고 「방 배정」만 취소하면 10초마다 다시 생기는지).
3. 배포: deploy-prod 가 stg 관문 없이 통과하는 길 · `require-stg-gate` 가 다른 브랜치 · 실패 · skip 실행을 어떻게 다루나 · `GITHUB_TOKEN` 권한 · stg-gate 가 PR 검사와 겹쳐 같은 SHA 를 두 번 도나 · prod 이미지 빌드 시 VM head 검사(migration 없음 전제) · 지금 prod `03262824` 위로 첫 push 가 실제로 통과할 순서(stg 머지 → stg-gate 성공 → prod push).
4. 기존 시험 · 쿼리 수 기대값 · 아키텍처 규칙에 영향(관련만 직접 돌려 봐도 됨 — 전체 check.sh 금지).
5. 리포트: FAIL / WARN / PASS · 지적마다 파일:줄 + 근거 + 고칠 방향 · 「직원이 실물에서 만날 자리」(e2e 확인 거리).

## 7. 범위 제약 — 하지 말 것

- 파일 수정 · 커밋 금지. 로컬 스택 · KOS 쓰기 · 사용자 포트 금지. 전체 `scripts/check.sh` 금지.
- 결정(§2)을 다시 논의하지 마라.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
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
  --subject "reviewer 완료: 코드 검수 <판정>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
