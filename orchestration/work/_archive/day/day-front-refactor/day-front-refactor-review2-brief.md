
# [reviewer] DAY 프론트 리팩토링 2단계 검수 — 번들 틀 · 규칙 문서 · 되돌려 붙이기 도구

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리에는 frontend 워커의 **미커밋 변경**이 있다(base = dev `c8100058`) — 그것이 검수 대상이다. 파일을 고치지 마라.

## 1. SSOT — 먼저 읽을 것

전부 절대경로 · 읽기만. 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `day-front-refactor-fe-brief.md` — **계약(§3 의 1~7) · 범위(§5 · §7)의 SoT.**
- `fe-stage2-report.md` — frontend 워커가 한 일과 주장. **주장을 믿지 말고 직접 확인한다.**
- `plan.md` §1(결정) · `research-front-map.md` §Q4 · §Q5 · §Q6(왜 이렇게 정했나).
- 레포 규칙: 워크트리 루트 `AGENTS.md`(이번에 고쳐진 것 — `git diff` 로 전후를 본다) · `docs/development/quality-gates.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

작성 JS 한 파일(`static/day.js` 13,591줄)을 ES 모듈 소스 + Rollup 번들로 바꾸는 리팩토링의 틀. 이번 단계는 코드를 쪼개지 않는다 —
글자를 그대로 `backend/day/js/index.js` 로 옮기고 `static/day.js` 는 생성물이 된다. **이 PR 이 dev 에 들어가면 다른 개발자 전원의 작업 방식이 바뀐다**
(소스를 고치고 빌드 · 생성물은 손으로 안 고침). dev 는 계속 바뀌고 있어서, 옛 방식으로 `static/day.js` 를 고친 브랜치를 살리는 도구(`port-generated-edits.mjs`)가 같이 들어간다.

검수 대상 = `git status` · `git diff`(base `c8100058`) 전부(수정 15 · 새 파일 6).

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

fe-brief §3 의 1~7 그대로.

## 4. 먼저 읽을 핵심 파일

- `scripts/frontend/build-js.mjs` · `scripts/frontend/port-generated-edits.mjs` · 그 시험 · `scripts/build-js.sh` · `scripts/port-js-edits.sh`
- `scripts/frontend/package.json` · `eslint.config.mjs` · `scripts/build-css.sh`
- `scripts/devtools/verification_cases.py` · `verification_branches.py`(돌연변이 대조군)
- `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md` 의 diff
- `scripts/devtools/checking.py` · `scripts/setup-local.sh` · `.github/workflows/checks.yaml` · `deploy/Dockerfile`(안 바뀐 파일 — 새 흐름이 여기서 깨지지 않는지)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/review-stage2-report.md`
- 도구를 시험해 보려면 **scratchpad 사본**에서만(`git worktree` · stash · checkout 금지 — `cp -R` 또는 `git archive` + 미커밋 변경 복사).

## 6. 구현 단계 — 볼 것

1. **계약 1~7 대조** — 직접 확인한다:
   - `git show c8100058:backend/day/static/day.js` 와 지금 `static/day.js` 의 diff 가 래퍼 줄뿐인가. `backend/day/js/index.js` 가 옛 `day.js` 와 바이트로 같은가.
   - 꼬리 IIFE 3개가 여전히 비엄격으로 도는가(래퍼에 `'use strict'` 가 없는가 · 래퍼 함수 안으로 들어가며 `this` · 전역 선언 · 함수 선언 끌어올림이 달라지는 자리가 있는가).
   - `node scripts/frontend/build-js.mjs --check` 1회. 지문이 소스 폴더 전체를 보는가(코드로).
2. **조용히 틀리는 자리**(이 검수의 핵심):
   - **CI · 다른 사람 컴퓨터에서 빌드가 같은 바이트를 내는가.** Rollup 출력이 node 판(CI 22.15 ↔ 로컬 25) · OS(리눅스 CI ↔ macOS) · 경로 · 줄바꿈에 기대는 자리가 있는가. 다르면 `--check` 가 CI 에서만 깨진다 — 근거(코드 · Rollup 문서)로 답하고, 확인 못 하면 「확인 안 됨」과 코디가 확인할 방법을 적는다.
   - `npm ci --ignore-scripts`(setup-local.sh · CI)로 Rollup 의 플랫폼 바이너리가 설치되는가. lock 이 리눅스 x64 · macOS arm64 둘 다 담는가.
   - `deploy/Dockerfile` 은 `COPY backend` 뿐이다 — 생성물이 커밋돼 있으면 되는가 · `backend/day/js/` 가 이미지에 들어가 `/static` 밖에서 새지 않는가(정적 마운트는 `static/` 만인가).
   - `@source "../js"` 로 바뀐 뒤 Tailwind 가 클래스를 놓치는 경우(지금은 `day.css` 가 같지만, 생성물에만 있고 소스에 없는 글자가 생길 수 있는가).
   - lint · format 대상에서 생성물이 빠지면서 **아무 검사도 안 받게 된 것**이 있는가(예: 누가 생성물만 고치고 소스를 안 고쳤을 때 무엇이 잡는가 — `--check` 가 `scripts/check.sh` · CI 흐름에 실제로 들어 있는가. pytest 만 돌리면 못 잡는다는 워커 발견 5 가 맞는가 · 위험한가).
   - 돌연변이 검증 수정(`verification_*.py`)이 대조군을 **정말** 만드는가(소스만 바꾸고 생성물을 안 바꾸면 대조군이 조용히 무효가 된다 — 거짓 통과).
   - `asset_v`(판 해시)가 생성물 기준 그대로인가.
3. **되돌려 붙이기 도구** — 코드를 읽고, scratchpad 사본에서 직접 돌려 본다(각 1회):
   - (a) 생성물 중간의 함수 하나를 고침 (b) 새 최상위 구획을 **파일 끝**(래퍼 꼬리 바로 앞)에 추가 (c) 머리 주석(1~62줄 문서 주석)에 한 줄 추가 (d) 같은 줄이 여러 번 나오는 곳(빈 줄 · `}` 만 있는 줄 근처) 고침 (e) 탭/CRLF 가 섞인 수정.
   - **틀리게 옮기고 성공이라고 하는 경우**가 있는가 — 「다시 빌드 = 고친 생성물」 확인이 그걸 다 막는가. 실패 시 소스를 정말 원래대로 되돌리는가(중간에 죽으면).
   - 워커 발견 2(생성물이 되기 전에 갈라진 브랜치 — 파일 끝 추가가 래퍼 꼬리와 충돌) · 발견 3(dev 위로 안 올리고 돌리면 dev 변경을 되돌림)이 문서에 **실수하지 않게** 적혀 있는가. 발견 3 을 도구가 스스로 막을 값싼 방법이 있는가(제안만).
4. **규칙 문서** — 다른 개발자와 그쪽 AI 에이전트가 이것만 읽고 옳게 일할 수 있는가. `AGENTS.md` 의 문장이 실제 명령 · 경로와 맞는가. 없는 것(CSS 나누기 등)을 미리 쓰지 않았는가. 남아 있는 옛 문장(「`day.js` 하나」 류)이 레포 문서 · 주석 어디에 있는가(`git grep`).
5. **범위** — fe-brief §5 밖을 건드렸는가 · 코드를 쪼갰는가 · 동작을 바꿨는가.
6. **사람이 실물에서 만날 자리** — 머지 뒤 다른 개발자가 처음 겪을 일(브랜치를 dev 위로 올릴 때 · 처음 빌드할 때)을 순서대로. 코디가 사용자에게 전할 안내문 초안 5줄.
7. 판정 **PASS / WARN / FAIL** + 지적 목록(파일:줄 · 근거 · 고칠 방향 한 줄).

## 7. 범위 제약 — 하지 말 것

- **워크트리 파일을 고치지 않는다.** 커밋 · stash · checkout 금지.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  돌려도 되는 것: `node scripts/frontend/build-js.mjs --check` 1회 · `cd scripts/frontend && node --test --test-concurrency=2 tests/port-generated-edits.test.mjs` 1회 · scratchpad 사본에서 도구 실행.
  **JS 시험 전체 · pytest 전체 · `scripts/check.sh` · `npm run check`/`test` 는 돌리지 마라** — 코디가 한다.
- 로컬 스택 · 서버 접속 금지. 이 변경과 무관한 코드 품평은 하지 않는다.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 근거는 fe-brief §3 번호 · 코드 줄 · 직접 돌린 명령의 출력으로 댄다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_d4fe5c61-c993-47ae-b7dd-2047573b32f1 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
