
# [backend] 규칙 41 ⑦(시술 다 끝난 방문 방 점유 유지) · 귀가 대기 점유 안 셈 · 배포 stg 관문

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg`
base 브랜치: **`origin/prod` = `origin/stg` `03262824`**(워크트리 HEAD 확인) → 최종 PR 대상 **`stg`** (PR 은 코디네이터가 올린다). dev 기준 아님 — dev 의 21개 커밋은 이 작업에 없다.

이 워크트리는 너 혼자 쓴다(reviewer 는 끝난 뒤 읽기만).

## 1. SSOT — 먼저 읽을 것

- **스펙(정본)**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec/products/day/20-spec/spec-002-procedure-board.md` — 개정 ㊱ 머리 · 규칙 17 · 35 · **41(ⓐ/ⓑ · ⑦)** · U-15 · KOS 쓰기 표 규칙 41 행(`add-flow-tasks` → `change-tasks-room`) · 케이스 표 [귀가 대기] 행 · §4 「개정 ㊱ 충돌 검토」 X27 ~ X37. `spec-000-data-model.md` ⑧ · `spec-001-login-session.md` ⑲(시스템 계정 자동 조작) · `spec-007-reservation-detail.md` 고침 12(관리실 「사용 중」). 배포 = `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec/products/day/40-architecture/deployment.md` 「브랜치 → 배포 흐름」 · stg 표.
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/_RESUME.md` §2 · 문서 검수 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-doc-1-report.md` §2(코드 대조 — 구현 자리 힌트) · 「직원이 실물에서 만날 자리」.
- KOS 근거: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/API.md`(`add-flow-tasks` · `change-tasks-room`) · HAR `시술강제완료.har`(개인정보 — 값 옮기지 마라).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

**A. 방 점유(스펙 ㊱ 그대로)** — 시술이 다 끝나면 KOS 가 빈 방으로 보인다(고객은 방에 있음).
1. 규칙 41 ⓑ: **시술 대기 · 시술 진행 방문의 카드 시술(「방 배정」 · KOS 취소 뺀 것 — `board_rules.tasks` · `all_done` 과 같은 판정)이 전부 완료**면 → 카드 방 「방 배정」을 완료하지 않는다 + **카드 방에 열린 「방 배정」이 없으면 하나 만든다**(⑦): `add-flow-tasks`(ETCETERA 「방 배정」 — 점유 이동이 쓰는 본문 그대로) → 상세 다시 읽기 → `change-tasks-room`(카드 방). 담당자 · 완료 쓰기 없음. 시스템 계정 토큰(새 출처 이름을 시스템 토큰 목록 · `ROOM_ASSIGN_ORIGIN_EVENTS` 에 — 이름은 네가 정하고 보고). 거름 = 반영 대기 건너뜀 · **그 방문의 만들기가 오늘 failed 면 다시 안 만듦**(방문 단위 — `add-flow-tasks` 는 sequence 가 없다) · 카드 방 없음 · KOS 연결 / 업체 미지원 · 「방 배정」 id 설정 비었음 · 시스템 계정 없음 → 안 만듦. 귀가 대기(`procedure_done`) 방문은 ① 그대로(남은 「방 배정」 완료 · ⑦ 없음).
2. ⓐ 안 끝난 시술이 있으면 지금 그대로(완료 + 방 넣기) — 시술이 다시 추가되면 ⑦ 이 만든 것도 자연히 완료.
3. `ROOM_TAKEN_STEPS` 에서 `PROCEDURE_DONE` 뺌(「배정됨」) · `ROOM_ASSIGN_TAKEN_STEPS` 와 같아짐 — 정리 방식은 네가(X37). 예약 상세 관리실 「사용 중」(`queries/reservation_treatments.py` 근처 · 카드 방 쪽 단계 범위) = 접수 ~ 시술 진행(귀가 대기 뺌 · spec-007 고침 12).
4. DAY 점유 · 판 카드 판정은 지금 기준 그대로 — ⑦ 의 「방 배정」으로 새 판정을 넣지 않는다. [귀가 대기](규칙 17) · `home_block` 그대로.
5. 화면 · 문구 · API · migration 변화 없음(있으면 멈추고 질문).

**B. 배포 — 브랜치 prod · stg · dev(stg = 브랜치만 · 서버 없음)** — 결정: 전체 검사는 stg push 관문 한 번, prod 는 다시 검사 안 함.
- **제약(코디 확인)**: Azure OIDC federated credential 은 `environment:dev` · `environment:prod` 둘뿐이다 — stg 워크플로가 Azure(ACR)에 닿으려면 Azure 설정 추가가 필요하고 사용자 계정엔 그 권한이 없다. 그래서 **stg 관문 = Azure 없이 검사만**, 이미지는 prod push 때 만든다(스펙 문장 「stg 가 이미지 만듦」은 코디가 나중에 스펙 맞춤).
1. 새 워크플로(예: `stg-gate.yaml`): `push: branches: [stg]` → `checks.yaml` workflow_call. `workflow_dispatch` 입력 `skip_checks`(boolean · 긴급 우회) — 켜면 검사를 건너뛰고 성공으로 끝나되 Step Summary 에 「검사 건너뜀」을 남긴다. Azure · Environment 쓰지 않음.
2. `deploy-prod.yaml`: `checks` job 제거. 대신 **그 SHA 에 stg 관문 워크플로의 성공 실행이 있는지** GitHub API(`actions: read`)로 확인 → 없으면 중지. `check-promotion` = ff ∧ **`origin/stg` 조상**(지금 `origin/dev`). `require-image` → **`prepare-image`**(있으면 재사용 · 없으면 빌드 — deploy-dev 와 같은 함수). 나머지(VM 배포 · 헬스 · 기록) 그대로.
3. `checks.yaml`: `skip-ci` 라벨 조건을 base `dev` · `stg` 둘 다로.
4. `migrate-prod.yaml` · `rollback.yaml` · `deploy-dev.yaml` **건드리지 마라**(사용자 2026-12-05 — migrate-prod 는 DB 변경이 처음 생길 때 정함).
5. `scripts/deploy/day-deploy.sh` `check_promotion` 의 기준 브랜치 · 오류 문구 · 파일 머리 주석 · 관련 운영 문서(`docs/development/deployment.md` 의 브랜치 흐름 부분 · AGENTS.md 배포 절)를 사실대로 갱신.

## 3. 계약

해당 없음(화면 · API 계약 변화 없음).

## 4. 먼저 읽을 핵심 파일

- `backend/day/services/board_room_assign.py`(규칙 41 회차 · `_candidates` · `_failed_today` · 쓰기 쌓기) · `backend/day/services/board_rooms.py:269` 근처 `follow_room_assign`(「방 배정」 만들기 → 방 넣기 이어 쓰기 — 재사용) · `backend/day/emr/kos/writes.py`(만들기 본문) · `backend/day/dtos/emr_writes.py`(출처 · 이벤트 이름 · 시스템 토큰 목록) · `backend/day/policies/board_rule_values.py` · `board_room_rules.py` · `board_rules.py` · `backend/day/queries/reservation_treatments.py`
- 기존 규칙 41 시험(같은 이름 grep) — 같은 모양으로 ⓑ · ⑦ 시험을 더한다.
- `.github/workflows/*.yaml` · `scripts/deploy/day-deploy.sh` · `docs/development/deployment.md`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/ (frontend 몫 — backend/day/routers/(api 제외) · templates/ · static/ · styles/ — 제외) 중 브리프가 지정한 곳`
- `pyproject.toml · uv.lock (의존성 추가가 브리프에 있을 때만)`
- `scripts/deploy/day-deploy.sh` · `.github/workflows/`(deploy-prod · checks · 새 stg 관문만) · `docs/development/deployment.md` · `AGENTS.md`(배포 절만) · 관련 테스트

## 6. 구현 단계

1. **쓰는 곳 전수 grep 먼저**(목록 아님): `ROOM_TAKEN_STEPS` · `ROOM_ASSIGN_TAKEN_STEPS` · `ROOM_ASSIGN_AUTO_COMPLETE_STEPS` · `PROCEDURE_DONE` 과 방 · `room_takers` · `사용 중` · `origin/dev`(배포 스크립트 · 워크플로) · `require-image` · `skip-ci` — 표로 보고.
2. A 구현 + 시험: ⓑ 판정 · ⑦ 만들기 두 쓰기 · 시스템 토큰 · 거름 각각 · ⓐ 그대로 · **⑦ 이 만든 「방 배정」을 다음 회차가 닫지 않음** · 시술 다시 추가 → 완료 · 귀가 대기 방문 ① 그대로 · 「배정됨」 · 「사용 중」 귀가 대기 뺌.
3. B 구현: 워크플로 · 스크립트 · 문서. `check_promotion` 은 git 시험 저장소로 시험(ff ∧ stg 조상 / 아님 / 강제 push). 워크플로 문법은 `actionlint` 가 있으면 돌리고 없으면 pending.
4. 보고: 변경 파일 · grep 표 · 시험 결과(수치) · 새 출처 이름 · 스펙과 다르게 한 곳(있으면 이유).

## 7. 범위 제약 — 하지 말 것

- 커밋 · push · PR 금지. migration 금지. 화면 · 문구 · API 변경 금지.
- `migrate-prod.yaml` · `rollback.yaml` · `deploy-dev.yaml` 금지. Azure · GitHub 설정(Environment · secret · 브랜치 보호) 변경 금지.
- 로컬 스택을 띄우거나 KOS 에 실제 쓰기 금지(e2e 는 코디가 따로) · 사용자 포트 · 프로세스 금지.
- 전체 `scripts/check.sh` 금지(전체 검사는 stg 관문이 한다 — 관련 시험만).

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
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
  --subject "backend 완료: 규칙 41 ⑦ · 점유 · stg 관문" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
