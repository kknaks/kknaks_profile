
# [reviewer] DAY 프론트 리팩토링 3단계 검수 — 옮기는 스크립트 · 꼬리 3개 JS 모듈 · CSS 17파일

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리에는 frontend 워커의 **미커밋 변경**이 있다(base = 2단계 커밋 `016a1574`) — 그것이 검수 대상이다. 파일을 고치지 마라.

## 1. SSOT — 먼저 읽을 것

전부 절대경로 · 읽기만. 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `day-front-refactor-fe3-brief.md` — **계약(§3 의 1~6) · 범위(§5 · §7) · 코디 결정(§2)의 SoT.**
- `fe-stage3-report.md` — frontend 워커가 한 일과 주장(설정 표 전체 · 다시 돌리기 시연 · 발견 7 · 4단계 변환 목록). **주장을 믿지 말고 직접 확인한다.**
- `plan.md` §1 · §2 · `research-front-map.md` §Q3 · §Q8-3 · §Q10.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 통짜 `day.js`(13,591줄) · `app.css`(12,397줄)를 모듈로 나누는 리팩토링. **dev 는 끝까지 통짜 그대로이고 다른 개발자가 계속 고친다** — 우리 브랜치는 끝에 PR 하나로 들어간다.
그래서 나눈 결과를 손으로 만들지 않고 **「통짜 → 모듈」 스크립트(`scripts/frontend/split/`)의 출력을 커밋**한다. 마지막 날 최신 dev 통짜에 다시 돌린다.
이 스크립트가 **조용히 틀리면**(줄을 빠뜨림 · 순서를 바꿈 · 엉뚱한 파일로 보냄) 마지막 날 남의 코드가 사라지거나 CSS 우선순위가 바뀐 채 dev 에 들어간다. 그게 이 검수의 중심이다.

코디가 이미 직접 확인한 것(다시 해도 되지만 여기에 시간을 쓰지 마라): 생성물 `static/day.js` 가 2단계와 지문 줄만 다름 · `compare-css.mjs` 결과 `different 0` · `split-front.sh c8100058 --check` = unchanged.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

fe3-brief §3 의 1~6 그대로.

## 4. 먼저 읽을 핵심 파일

- `scripts/frontend/split/split-front.mjs` · `split.config.json` · `compare-css.mjs` · `scripts/split-front.sh` · `scripts/frontend/tests/split-front.test.mjs`
- `backend/day/styles/build.mjs`(지문 대상 변경) · `backend/tests/architecture/test_web_rules.py` · 고친 시험들(`git diff -- backend/tests`)
- `backend/day/js/index.js` · 나뉜 CSS 진입 `backend/day/styles/app.css`
- 문서 diff(`AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md`)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/review-stage3-report.md`
- 스크립트를 시험해 보려면 **scratchpad 사본**에서만(`cp -R` — 워크트리에서 `split-front.sh` 를 `--check` 없이 돌리지 마라 · git worktree · stash · checkout 금지).

## 6. 구현 단계 — 볼 것

1. **계약 1~6 대조**(짧게 — 코디가 본 것은 인용).
2. **옮기는 스크립트가 조용히 틀리는 자리** — 코드를 읽고, scratchpad 사본에서 가짜 통짜로 직접 찔러 본다(각 1회). 통짜를 이렇게 고쳤을 때 **결과가 맞는가 / 멈추는가 / 조용히 틀리는가**:
   - JS: (a) 꼬리 IIFE 사이(두 IIFE 사이 빈 자리)에 머리 주석 없이 새 최상위 문장 (b) 파일 맨 끝에 머리 없이 새 IIFE (c) 머리 주석의 **제목 글자를 조금 고침**(예: 뒤에 설명 추가 · 앞 낱말 바꿈) (d) 코어 IIFE 안 구획 머리 하나를 지움 · 두 구획의 순서를 바꿈 (e) 블록 주석 안에 `// ──` 처럼 보이는 줄 · 문자열/템플릿 안에 머리처럼 보이는 글자 (f) 파일 머리 문서 주석에 줄 추가 (g) 탭 · 끝 공백 · 파일 끝 줄바꿈 없음.
   - CSS: (h) 구획 끝이 아니라 **중간**에 다른 화면 접두어 규칙 추가 (i) `@media` · `@container` · `@keyframes` · `@supports` 안의 새 규칙(접두어 검사가 at-rule 안을 보는가) (j) 선택자 표시(`.cc-list` · `.cc-catalog-tools`)와 같은 글자로 시작하는 규칙이 **그 앞**에 새로 생김 → 경계가 당겨지는가 (k) 주석 표시 글자가 바뀜 (l) 진입 머리(`@font-face` 앞뒤)에 새 줄 (m) `@import` 가 이미 있는 줄.
   - 공통: 「빠짐없이」 검증이 정말 **줄 단위로 겹침 · 빠짐을 다 잡는가**(코드로) · 「다시 이으면 통짜와 같다」 대조가 JS 만 있고 CSS 는 없는가(있어야 하는가) · 실패할 때 정말 아무 파일도 안 쓰는가 · 옛 출력 지우기가 엉뚱한 파일(손으로 둔 파일 · `build.mjs` · 설정)을 지울 수 있는가.
   - 워커 발견 2(파일 끝에 머리 없이 붙인 새 규칙 · 새 문장이 원내 현황으로 조용히 들어감): 30일 동안 dev 가 「새 구획을 늘 파일 끝에 붙여 왔다」(새 머리 17개)는 것과 겹치는 위험이다. **머리를 안 달고 끝에 붙이는 경우**를 스크립트가 값싸게 알아챌 방법이 있는가(제안: 예를 들어 설정에 구획별 마지막으로 본 선언 이름 · 규칙 수를 적어 두고 늘면 「확인하라」 경고 — 실패가 아니라 목록) — 방향만.
3. **`compare-css.mjs` 가 믿을 만한가** — 이것이 CSS 관문이다. 놓칠 수 있는 차이: 같은 선택자의 규칙 두 개가 서로 자리를 바꿈 · 다른 `@media` 로 들어감 · 선언 순서 바뀜 · `!important` · 주석 안 값 · `@layer` 순서 · `@property` · `@keyframes` 단계 · 값의 공백/대소문자 정규화가 과해서 다른 값을 같다고 하는 경우. 코드로 답하고 의심 가는 것은 작은 입력으로 1회 찔러 본다.
4. **고친 파이썬 시험**(`styles_source()` 로 바꾼 12자리 · CSS 지문 시험): 뜻이 그대로인가 · 전에는 잡던 것을 이제 못 잡는 자리가 있는가(예: 「app.css 에 이 글자가 없다」 류의 부정 단언이 여러 파일로 퍼져도 맞는가 · `styles_source()` 가 `@import` 순서로 읽는가 · 새 CSS 파일을 진입에 `@import` 안 하면 무엇이 잡는가).
5. **지문 · `--check`**: `build.mjs` 가 `styles/*.css` 전부를 보는가 · 진입에 `@import` 안 된 CSS 파일이 폴더에 있으면(누가 파일만 만들고 import 를 잊음) 무엇이 잡는가.
6. **문서**: 다른 개발자 · 에이전트가 「새 화면의 CSS · JS 를 어디에 어떻게」를 이것만 읽고 옳게 하는가. 지금 dev 는 통짜인데 이 문서는 마지막 PR 뒤에 읽힌다 — 그 시점에 틀린 말이 되는 문장(워커 표 「뒤 단계에서 다시 고칠 문장」)이 빠짐없이 적혔는가.
7. **범위**: fe3-brief §5 · §7 밖을 건드렸는가(특히 `scripts/devtools/verification_*.py` · `source-map.json` 이 적은 파일 · 템플릿 · 파이썬 앱 코드). 코어를 쪼갰는가. 규칙 순서 · 선언을 바꿨는가.
8. **4단계 설계에 대한 의견**(워커 리포트 「4단계 변환」 4 · 5): 코어를 모듈 최상위로 내리고 Rollup 이 다시 들여써 생성물 글자를 지키는 길 — 빠진 위험이 있는가(엄격 모드: 지금 코어만 `"use strict"` · 꼬리 3개는 비엄격. 한 스코프로 합칠 때 엄격/비엄격에서 뜻이 달라지는 코드가 꼬리에 있는가 — 블록 안 함수 선언 · 선언 없는 대입 · `this` · `arguments` 등을 **실제로 찾아** 답한다 · 이름 겹침 `drag` · `leaveAction` 처리 · `data-day-mounted` 가드를 Rollup `output.intro` 로 래퍼 안 맨 앞에 두는 안).
9. 판정 **PASS / WARN / FAIL** + 지적 목록(파일:줄 · 근거 · 고칠 방향 한 줄). FAIL = 조용히 틀리는 경로가 실제로 재현됨 · 계약 위반.

## 7. 범위 제약 — 하지 말 것

- **워크트리 파일을 고치지 않는다.** 커밋 · stash · checkout 금지. 워크트리에서 `scripts/split-front.sh` 는 `--check` 로만.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  돌려도 되는 것: `cd scripts/frontend && node --test --test-concurrency=2 tests/split-front.test.mjs` 1회 · `--check` 류 · scratchpad 사본에서 스크립트 · 빌드 · `compare-css.mjs`.
  **JS 시험 전체 · pytest 전체 · `scripts/check.sh` · `npm run check`/`test` 는 돌리지 마라** — 코디가 한다.
- 로컬 스택 · 서버 접속 금지. 이 변경과 무관한 코드 품평은 하지 않는다.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 근거는 fe3-brief §3 번호 · 코드 줄 · 직접 돌린 명령의 출력으로 댄다. 찔러 본 시나리오는 표(입력 · 기대 · 실제)로.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_fe93dc44-a01e-47d8-93f1-a26e162ee5df \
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
