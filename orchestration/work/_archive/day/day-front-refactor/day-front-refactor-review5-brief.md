
# [reviewer] DAY 프론트 리팩토링 5단계(마지막) 검수 — 통짜 브랜치 들이는 도구 · PR 절차서 · 문서 마감

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리에는 frontend 워커의 **미커밋 변경**이 있다(base = 4단계 커밋 `1256237f`) — 그것이 검수 대상이다. 파일을 고치지 마라.

## 1. SSOT — 먼저 읽을 것

전부 절대경로 · 읽기만. 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `day-front-refactor-fe5-brief.md` — **계약(§3 의 1~6) · 범위(§5 · §7)의 SoT.**
- `fe-stage5-report.md` — frontend 워커가 한 일과 주장(도구 사용법 · 시험 12 · 실제 크기 시연 · **코디용 절차서** · 리눅스 바이트 · 낡은 문장 표 · 안내문 7줄 · **발견 1: git 이 통짜 수정을 생성물에 충돌 없이 섞는다**).
- `review-stage4-report.md` §6-10(앞 검수가 마지막 단계에 넘긴 위험 7개 — 반영됐는지).
- `plan.md` · `_RESUME.md` §2(결정: 2~5단계는 dev 에 머지하지 않고 끝에 PR 하나 · dev 는 통짜 그대로 · 다른 개발자가 계속 고침).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 통짜 `static/day.js`(13,591줄) · `styles/app.css`(12,397줄)를 모듈 37개 · CSS 17파일로 나누는 리팩토링이 이 브랜치에서 끝났고(스크립트 출력 · 생성물 = 통짜 + 설명되는 차이), PR 하나로 dev 에 들어가기 직전이다.
이번 단계가 더한 것: **① 통짜를 고친 다른 사람의 브랜치를 모듈 구조로 들이는 도구 `scripts/adopt-front-refactor.sh`** ② 코디가 PR 직전 · 머지 직후에 밟을 절차서 ③ 문서 · 안내문.

이 도구는 **PR 머지 뒤 다른 개발자(와 그쪽 AI 에이전트)가 자기 브랜치에서 혼자 돌린다.** 틀리면 그 사람의 프론트 수정이 사라지거나 엉뚱한 자리에 들어간 채 dev 로 간다. 절차서가 틀리면 PR 머지 순간 dev 의 최신 수정이 사라진다. 그것이 이 검수의 중심이다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

fe5-brief §3 의 1~6.

## 4. 먼저 읽을 핵심 파일

- `scripts/adopt-front-refactor.sh` · `scripts/frontend/split/adopt-front.mjs`(560줄) · `scripts/frontend/tests/adopt-front.test.mjs`
- `scripts/frontend/split/common.mjs` · `split-js.mjs` · `split-front.mjs` 의 `missingOk` diff(`git diff 1256237f -- scripts/frontend/split`)
- 문서 diff: `AGENTS.md` · `README.md` · `docs/development/medikit-htmx-design-guide.md` · `scripts/frontend/README.md` · 주석 3파일
- `fe-stage5-report.md` 의 절차서 두 블록(「PR 직전」 · 「머지 버튼 직전 · 직후」)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/review-stage5-report.md`
- 도구 · 절차를 시험하려면 **scratchpad 클론**에서만(`git clone <워크트리>` + 미커밋 변경 복사 · 가짜 브랜치 · 가짜 태그 — 워크트리에서 `git merge` · 태그 · stash · checkout 금지).

## 6. 구현 단계 — 볼 것

1. **들이는 도구가 수정을 잃거나 틀린 자리에 넣는 길** — 코드를 읽고 scratchpad 클론에서 실제 통짜로 찔러 본다(각 1회). 가짜 브랜치(`c8100058` 에서 갈라짐)가 이렇게 했을 때 **맞게 들어감 / 충돌 표시 · 멈춤 / 조용히 틀림**:
   (a) 코어 구획의 함수 몸 고침 + 같은 커밋에서 파이썬 · 템플릿도 고침 (b) **모듈 경계에 걸친 수정**(한 구획의 마지막 함수 끝 + 다음 구획 머리 주석 바로 아래를 한 덩어리로) (c) 구획 머리 주석 **제목을 고침** (d) 함수를 한 구획에서 다른 구획으로 **옮김** (e) 통짜 `day.js` 의 머리 문서 주석(1~62줄) 고침 (f) 가드 줄 · `"use strict"` 줄 고침(모듈에 없는 줄) (g) 꼬리 IIFE 의 머리 · 꼬리 줄 근처 고침 (h) setter 로 바뀐 대입 줄(`resInY = …` 류 26자리 중 하나) 고침 (i) 시술실 관리의 `drag` 줄 고침 (j) `app.css` 구획 사이 경계 · 진입 머리(`@font-face` · `@source`) 고침 (k) **`day.css` 만 손으로 고친 브랜치**(생성물) (l) 브랜치가 통짜 `day.js` 를 **지움/이름 바꿈** (m) 머지 커밋이 이미 끝난 상태(`--mine HEAD^1 --dev HEAD^2`) (n) 도구를 **두 번** 돌림(멱등) (o) 도구 중간에 죽음(빌드 실패 · Ctrl-C) → 작업 트리 상태.
   도구가 「적용했다」고 한 것과 **실제 모듈 내용**을 대조한다 — 브랜치의 통짜 diff 의 모든 덩어리가 모듈 어딘가에 있는지(빠진 덩어리 0)를 직접 센다. 도구가 스스로 그 대조를 하는가(「mine 통짜를 나눈 결과 = 적용 뒤 모듈」을 dev 변화가 없는 경우에 확인할 수 있다) — 없으면 권할 만한가.
2. **발견 1(git 이 통짜 수정을 생성물에 충돌 없이 섞는다)의 뒤처리가 충분한가**:
   - 다른 개발자가 문서를 안 읽고 `git merge origin/dev`(또는 GitHub 「Update branch」 · rebase)를 해서 머지가 조용히 끝난 경우 — 무엇이 알려 주는가(pytest 의 JS 지문 시험 · `scripts/check.sh` 의 `--check` · CI) · 그 뒤 `--mine HEAD^1 --dev HEAD^2` 로 정말 복구되는가(1회 실측) · **rebase 를 해 버린 경우**의 길이 문서에 있는가.
   - PR 뒤 dev 에 그런 브랜치가 `skip-ci` 로 머지되면 dev 가 어떤 상태가 되는가(생성물 ≠ 원본) · 다음 사람이 빌드하면 그 수정이 사라지는가 — 막는 장치(브랜치 보호 · 필수 검사)가 레포 밖 설정이라면 「코디가 사용자에게 알릴 것」으로 적는다.
3. **코디용 절차서** — 그대로 밟았을 때 dev 의 수정을 잃는 길이 있는가: `git checkout --ours` 의 방향(머지에서 ours = 우리 브랜치가 맞는가) · `split-front.sh origin/dev` 가 읽는 것이 머지 뒤가 아니라 dev 의 통짜인가 · dev 가 CSS 만 · 파이썬만 고친 경우 · dev 가 `scripts/frontend/` · `test_web_rules.py` · 문서를 고친 경우(우리도 고친 파일 — 일반 충돌) · 「머지 버튼 직전」 확인 명령이 뜻하는 바가 맞는가(`merge-base --is-ancestor origin/dev <브랜치>`) · 태그를 다는 커밋(`M^1`)이 맞는가(GitHub 머지 커밋의 첫 부모 = dev 쪽인가 · 스쿼시 머지면 어떻게 되는가) · 빠진 걸음. scratchpad 클론에서 절차서를 한 번 그대로 밟아 본다(가짜 dev 가 통짜 `day.js` · `app.css` · 파이썬을 고침).
4. **`missingOk` 가 기존 동작을 바꾸지 않았는가**: 기본값에서 `split-front.sh c8100058 --check` 출력 그대로인가(1회) · `missingOk: true` 가 **멈춰야 할 것까지 건너뛰는** 자리가 있는가(코드로).
5. **문서 · 안내문**: 다른 개발자가 안내문 7줄과 `AGENTS.md` 만 읽고 자기 브랜치를 옳게 들일 수 있는가 — 빠진 전제(태그 fetch · node 판 · `npm ci` · 작업 트리 깨끗 · `--no-commit`) · 틀리기 쉬운 순서. 낡은 문장 표에 빠진 것(`git grep` 으로 통짜 시절 말 · 지워진 파일 이름 `core.js` · `prettier.config.mjs` 를 직접 찾아 본다). 주석만 고쳤다는 3파일이 정말 주석만인가.
6. **범위**: 모듈 · CSS · 생성물 글자 변화 0 인가(`git diff --stat 1256237f -- backend/day/js backend/day/styles backend/day/static`) · `scripts/devtools/` · `.agents/` · 화면 글자 안 건드렸는가.
7. 판정 **PASS / WARN / FAIL** + 지적 목록(파일:줄 · 근거 · 고칠 방향 한 줄) + **코디가 사용자에게 알릴 것** 목록(레포 밖 결정 · PR 머지 순서 · 다른 개발자 안내).
   FAIL = 도구가 수정을 조용히 잃거나 틀린 자리에 넣는 것이 재현됨 · 절차서대로 하면 dev 수정을 잃음.

## 7. 범위 제약 — 하지 말 것

- **워크트리 파일을 고치지 않는다.** 워크트리에서 `git merge` · 태그 · 커밋 · stash · checkout · `adopt-front-refactor.sh`(dry-run 포함) 실행 금지 — 전부 scratchpad 클론에서.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  돌려도 되는 것: `cd scripts/frontend && node --test --test-concurrency=2 tests/adopt-front.test.mjs` 1회 · `--check` 류 · scratchpad 클론에서 도구 · 빌드 · lint.
  **JS 시험 전체 · pytest 전체 · `scripts/check.sh` · `npm run check`/`test` · docker 는 돌리지 마라** — 코디가 한다.
- 서버 접속 · push 금지. 이 변경과 무관한 코드 품평은 하지 않는다.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 근거는 fe5-brief 번호 · 코드 줄 · 직접 돌린 명령의 출력으로 댄다. 찔러 본 시나리오는 표(입력 · 기대 · 실제)로.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_98958b24-0f99-4c9f-b2b4-2b76d0787736 \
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
