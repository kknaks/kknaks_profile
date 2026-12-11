# 리뷰 리포트 — day-front-refactor 2단계(번들 틀 · 규칙 문서 · 되돌려 붙이기 도구) / code (2026-12-11)

대상: 워크트리 `day-front-refactor` 미커밋 변경(base dev `c8100058`) — 수정 15 · 새 파일 6. 리포 파일은 고치지 않았다.
직접 돌린 것: `build-js.mjs --check` 1회(레포) · 도구 시험 파일 1회(8/8) · scratchpad 사본에서 도구 시나리오 7개 · 지문/심볼릭 링크/메모리 확인 각 1회.
돌리지 않은 것(브리프 금지): JS 시험 전체 · pytest · `scripts/check.sh` · `npm run check`.

## 판정: WARN

계약 1~7 은 전부 **같음**(아래 표). 동작 변경 · 범위 이탈 · 코드 쪼개기 없음. FAIL 없음.
다만 **머지 전에 고칠 것 2건**(W1 문서의 충돌 규칙이 옛 방식 브랜치의 수정을 조용히 지우게 만든다 · W2 도구가 dev 변경을 되돌리는 걸 막지 않는다)과, 로컬 · CI 에서 조용히 어긋나는 자리 몇 개가 있다.

## 계약 대조 (fe-brief §3)

| # | 결과 | 증거(직접 확인) |
|---|---|---|
| 1 생성물 = 원본 + 래퍼 | 같음 | `cmp <(git show c8100058:backend/day/static/day.js) backend/day/js/index.js` → 같음. `diff 기준선 static/day.js` = 머리 3줄(지문 · `(function () {` · 빈 줄) + 꼬리 2줄(빈 줄 · `})();`)뿐. `grep -n "use strict"` = 67줄 1곳(코어 안)뿐 · 래퍼에 없음. 최상위는 래퍼 빼면 IIFE 4개 + 주석뿐(주석 · 빈 줄 아닌 최상위 줄 grep = 래퍼 2줄) → 꼬리 3개는 화살표 IIFE 라 `this` 는 바깥 그대로(비엄격 래퍼 = globalThis), 최상위 `var` · 함수 선언 0 → 끌어올림 · 전역 이름 변화 없음 |
| 2 재현 · 지문 | 같음 | `node scripts/frontend/build-js.mjs --check` exit 0. **이 컴퓨터 기본 node 는 v20.20.0**(nvm) — 워커(node 25.5)가 만든 커밋본과 node 20 재빌드가 바이트로 같다 = node 판에 기대지 않는다는 실측 1개. 지문 = `sourceFiles()`(build-js.mjs:19-33) `readdir recursive` 로 **폴더 안 모든 파일** — 단 W3 |
| 3 명령 | 같음 | `build-js.sh` = `build-css.sh` 모양 + `"$@"` 전달. `check` = CSS `--check` → JS `--check` → lint → format → test. CI: `checks.yaml` → `scripts/check.sh` → `checking.py:91` `npm run check` → JS `--check` 가 **실제로 CI 에 들어 있다**(stg-gate 도 check.sh). lint/format 대상 `backend/day/js` · eslint `files: backend/day/js/**/*.js` · `sourceType: "module"` · `day/owned-effects` 유지 |
| 4 `@source` | 같음 | `app.css:17` `@source "../js"` · `day.css` diff = 1줄 지문뿐. 생성물에만 있는 글자 = 래퍼 5줄(클래스 이름 없음)뿐 → 놓칠 클래스 없음. 여러 모듈이 되어도 Rollup 이 바꾸는 건 식별자(`init$1`) · import/export 줄이지 문자열이 아니다 |
| 5 시험 · 돌연변이 | 같음 | 도구 시험 8/8(직접). 나머지 수치는 워커 리포트 인용(JS 246/246 · 파이썬 408). 돌연변이: `verification_cases.py:30` 대상 `backend/day/js/index.js` + `:152-153` 사본 재빌드 · `verification_branches.py:681-687` 같음. 사본은 `node_modules` 를 심볼릭 링크로 두고(`:134`) `cwd=source` · 상대 경로로 부르므로 rollup 을 찾는다 — 단 W8 |
| 6 규칙 문서 | 같음(문구 W1 · W9) | AGENTS · README · 가이드 3 · frontend README 개정. CSS 나누기 등 없는 것 미리 안 씀 |
| 7 도구 | 같음 | 아래 「도구 실측」. `--dry-run` 있음 · 소스맵 커밋 안 함(`"hidden"` · 메모리에서만) |

범위(§5): 바뀐 파일 전부 allowed_paths 안. 템플릿 · `web.py` · `main.py` · 라우터 · `deploy/` · `.github/` · `taut.toml` 안 건드림. lock diff 는 추가만(rollup 4.68.5 + `@rollup/rollup-*` 플랫폼 26 · `fsevents` 선택). 동작 변경 없음.

## 도구 실측 (scratchpad 사본 · node 25.5 · 레포 index.js 13,591줄)

검사 = 도구 종료 코드 + **독립 대조**(원본이 「고친 생성물에서 래퍼 5줄을 뺀 글자」와 같은가) + `build-js.mjs --check`.

| 시나리오 | dry-run | 실행 | 원본 = 기대 | --check |
|---|---|---|---|---|
| (a) 중간 함수 줄 고침(`hbBoot`) | `day.js:13587 → index.js:13584 (−1 +1)` | exit 0 | 같음 | 0 |
| (b) 파일 끝(래퍼 꼬리 앞) 새 IIFE 구획 | `after 13594 → before 13592 (+4)` | exit 0 | 같음 | 0 |
| (c) 머리 문서 주석에 한 줄 | `after 4 → before 2 (+1)` | exit 0 | 같음 | 0 |
| (d) `  }` 만 있는 줄(수백 번 나옴) 뒤 끼워 넣기 | `after 3991 → before 3989` | exit 0 | 같음 | 0 |
| (d2) `  }` 와 주석 사이 빈 줄 지우기 | `8920 → 8917 (−1)` | exit 0 | 같음 | 0 |
| (e) 탭 줄 + CRLF 줄 끼워 넣기 | `after 13586 → before 13584 (+2)` | exit 0 | 같음(`\r` 까지 그대로 옮김 → 뒤에 Prettier 가 잡음) | 0 |
| (f) **node 20.20**(이 컴퓨터 기본)에서 (a) | dry-run 은 됨 | **exit 2 `Map.groupBy is not a function`** · 원본 안 바뀜 | — | — |
| (g) 원본은 dev 변경(13584줄), 생성물은 옛 빌드 + 브랜치 수정(8000줄) | **2 hunk** — 브랜치 수정 + **dev 변경을 되돌리는 수정**을 같은 모양으로 나열 · 경고 없음 | (실행 시 dev 변경이 지워짐) | — | — |

「틀리게 옮기고 성공」: (a)~(e) 에서 없음. 성공 조건이 「다시 빌드 = 고친 생성물(지문 줄 제외) 바이트 같음」(port-generated-edits.mjs:379-387)이라 **자리를 잘못 고른 경우는 구조적으로 성공할 수 없다**. 실패 시 `touched` 파일을 원래 글자로 되돌림(:390-391) · 생성물은 성공 뒤에만 씀(:388). 남는 구멍은 「생성물 자체가 지금 원본의 빌드가 아닌 경우」(g) — 이때 도구는 **정확하게** dev 변경의 역을 옮기고 성공한다(W2).

## FAIL

없음.

## WARN

**W1 (머지 전) 문서의 충돌 규칙이 옛 방식 브랜치의 JS 수정을 조용히 지우게 만든다** — `AGENTS.md:132-133` · `README.md:286-287` · `docs/development/medikit-htmx-design-guide.md:17`
- 근거: 세 문서 모두 「생성물 충돌은 아무 쪽이나 받고 다시 빌드」를 먼저 말하고, 그 다음 「옛 방식 브랜치는 (dev 위로 올린 뒤) port」. 옛 방식 브랜치를 dev 위로 올리다 `static/day.js` 가 충돌하면(발견 2 — 파일 끝 추가는 래퍼 꼬리와 반드시 겹친다) 에이전트는 첫 규칙대로 한쪽을 받고 다시 빌드 → 다시 빌드는 원본에서 하므로 **브랜치의 JS 수정이 사라지고** `--check` 는 통과 → 그 뒤 port 는 「nothing to port」. 아무 검사도 못 잡는다(기능 시험이 없으면).
- `AGENTS.md`(에이전트 단일 진입점)에는 「dev 위로 올린 뒤 · `--dry-run` 먼저」와 「생성물이 되기 전에 갈라진 브랜치」 처리 둘 다 없다(README 에만).
- 고칠 방향: 규칙을 순서로 — ① 브랜치에 `static/day.js` 를 손으로 고친 커밋이 있으면 **dev 위로 올리기 전에**(그 브랜치 자리에서 — 원본과 생성물이 짝이 맞는 상태) `port-js-edits.sh` 로 원본에 옮겨 커밋 ② 그 뒤 rebase · 생성물 충돌은 아무 쪽이나 받고 다시 빌드. 이 PR 머지 **전**에 갈라진 브랜치는 `git diff $(git merge-base HEAD origin/dev) HEAD -- backend/day/static/day.js | sed 's#backend/day/static/day.js#backend/day/js/index.js#g' | git apply -3` 로 원본에 적용(옛 day.js 블롭 = index.js 의 첫 블롭이라 3-way 가 된다 — 확인 안 됨, 코디가 사본에서 1회) 후 빌드. 이 명령을 AGENTS.md 에도.

**W2 (머지 전 권장) 도구가 「생성물이 지금 원본의 빌드가 아님」을 막지 않는다** — `scripts/frontend/port-generated-edits.mjs:361-366`
- 근거: 시나리오 (g) — dev 변경을 되돌리는 수정이 dry-run 에 보통 줄처럼 섞여 나온다(워커 발견 3 그대로 재현). 문서 지시(「dev 위로 올린 뒤」)는 사람 주의에 기댄다.
- 값싼 막기: 고친 생성물 머리 지문 `source-sha256:<h>` 를 읽어 `sourceHash(sourceDir)` 와 다르면 거부(exit 2 · 「생성물이 지금 원본에서 빌드된 것이 아니다 — merge 에서 생성물 한쪽만 받았나?」). 정상 흐름(브랜치 자리 · 깨끗한 rebase 뒤 = dev 쪽 지문을 받음)에서는 같으므로 오탐 없음. (g) 에서는 `5a5713…` ≠ 바뀐 원본 지문이라 잡힌다. 꼭 필요하면 `--force`.

**W3 지문이 추적 안 되는 파일까지 본다 → 로컬과 CI 가 조용히 어긋난다** — `scripts/frontend/build-js.mjs:19-33`
- 근거: 사본 `backend/day/js/.DS_Store` 에 1바이트 → `--check` 「Generated JS differs」 exit 1(실측). 레포 `.gitignore` 에 `.DS_Store` · `*.orig` · `*.swp` 없음(`git check-ignore` 결과 없음 — 사용자 전역 무시 목록에 있으면 `git status` 에도 안 보인다). macOS Finder · mergetool(`index.js.orig`) · vim swap 으로 로컬 빌드 지문이 달라지고, 그 생성물을 커밋하면 **CI 에서만** `--check` 가 깨진다(이유가 안 보이는 실패). Tailwind `@source "../js"` 도 같은 폴더의 `.orig` 를 읽을 수 있다.
- 고칠 방향: 지문 대상을 `*.js`(· `*.mjs`) · 점으로 시작하지 않는 파일로 한정하거나 `git ls-files backend/day/js` 기준. 「폴더 전체」 계약(§3-2)의 뜻 = 원본 모듈 전체이므로 계약 위반 아님.

**W4 node 20 에서 도구가 실행 단계에서 죽는다(이 컴퓨터 기본 node 가 20.20.0)** — `port-generated-edits.mjs:321`(`Map.groupBy` · node 21+)
- 근거: (f) 실측. dry-run 은 성공해 계획을 보여 주고 실제 실행만 `Map.groupBy is not a function` — 원본은 안 바뀜(쓰기 전). `package.json` `engines >=22.15` 는 `engine-strict` 없이 강제되지 않는다. 빌드 · `--check` 자체는 node 20 에서도 같은 바이트(위 계약 2).
- 고칠 방향: `Map.groupBy` 를 일반 반복으로 바꾸거나, 도구 · `build-js.mjs` 첫머리에서 `process.versions.node` < 22.15 면 분명한 문구로 멈춘다. 안내문에 「node 22.15 이상(`node -v`)」.

**W5 큰 차이에서 메모리 폭주** — `port-generated-edits.mjs:19,29-34`
- 근거: Myers 추적이 단계마다 `Int32Array(2·(n+m)+3)`(≈217KB) 사본을 쌓는다 → 메모리 ≈ d × 217KB. 실측: 500줄 고친 차이 → RSS 298MB. `MAX_EDIT_DISTANCE = 20000` 이라 파일 전체가 CRLF 로 바뀌었거나 dev 에서 멀리 떨어진 생성물이면 「differs too much」 전에 **≈4.3GB** 까지 간다(외삽 — 실행 안 함). 이 컴퓨터는 오늘 메모리 17GB 를 겪었다.
- 고칠 방향: 상한을 ~2,000 으로 낮추고 문구로 안내, 또는 `\r` 이 섞인 생성물 · W2 지문 불일치를 diff 전에 거부(둘 다 diff 전에 끝난다).

**W6 심볼릭 링크 경로로 부르면 빌드 · `--check` 가 아무 일 없이 exit 0** — `build-js.mjs:89` · `port-generated-edits.mjs:464`
- 근거: `process.argv[1] === fileURLToPath(import.meta.url)` — node 는 진입 모듈 URL 을 실제 경로로 풀지만 `argv[1]` 은 안 푼다. scratchpad(`/tmp` → `/private/tmp`)에서 원본을 바꾼 뒤 `node /tmp/…/build-js.mjs --check` → **출력 없이 exit 0**(실측) · 같은 파일을 실제 경로로 → exit 1. npm(`npm run check`)·`build-js.sh`·CI·`verification_cases.build_day_js`(cwd 상대 경로)는 cwd 가 실제 경로라 안전 — 「조용히 통과」는 직접 절대 경로 호출에서만.
- 고칠 방향: `realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)` 또는 CLI 를 따로 두기(CSS `build.mjs` 처럼 가드 없이).

**W7 pytest 만 돌리면 생성물 낡음을 못 잡고, JS 시험은 옛 코드를 시험한다** — (워커 발견 5 확인)
- 근거: `day.css` 는 `backend/tests/architecture/test_web_rules.py:87-89` 가 지문을 보지만 `day.js` 지문은 `npm run check` 의 `--check` 뿐. 원본만 고치고 빌드를 잊으면 `scripts/test.sh`(pytest + 생성물을 읽는 글자 시험)·`node --test` 가 **옛 생성물로 초록**. 관문은 있다 — `scripts/check.sh` → `checking.py:91` → `--check`, CI `checks.yaml` · `stg-gate.yaml` 가 check.sh 를 부름 → 머지 전엔 잡힌다. 위험 = 「로컬에서 시험 통과를 보고 고친 줄 앎」 수준(중간).
- 고칠 방향: `test_web_rules.py` 에 같은 지문(경로 `\0` 내용 `\0` sha256)을 파이썬으로 보는 시험 1개 — CSS 와 대칭.

**W8 (낮음) 돌연변이 대조군이 생성물에 실렸는지 확인하지 않는다** — `scripts/devtools/verification_cases.py:157-166` · `verification_branches.py:687`
- 근거: 원본 치환 횟수(`count == 1`)는 보지만, 빌드 뒤 `static/day.js` 에 `after` 가 있는지(·`before` 가 없는지)는 안 본다. 지금 호출 모양으로는 W6 이 안 걸려 실제로 실리지만(워커 실측 · 경로 분석), 빌드가 조용히 안 쓰는 경우 대조군이 무효인데 검증은 통과한다.
- 고칠 방향: `build_day_js` 뒤 `assert before not in (source/"backend/day/static/day.js").read_text()` 한 줄.

**W9 (낮음) 남은 옛 문장 · 안내** 
- `docs/development/refactoring-conventions.md:38` 「프런트 진입점은 `day.js`다」 — AGENTS 가 「구조·파일·네이밍」으로 연결하는 문서. 「화면이 싣는 진입은 생성물 `static/day.js` · 원본 진입은 `backend/day/js/index.js`」로.
- `build-js.mjs:93-95` `--check` 실패 문구가 「원본을 고치고 빌드」만 말한다 — 옛 방식으로 생성물을 고친 사람이 가장 먼저 보는 문구이므로 「생성물을 직접 고쳤다면 `scripts/port-js-edits.sh --dry-run`」을 덧붙이면 길을 찾는다.
- 그 밖의 `day.js` 언급(라우터 docstring · 템플릿 주석 · app.css 주석 수백 줄)은 「화면이 싣는 실행 파일」 뜻이라 그대로 맞다.

참고(고칠 것 아님)
- 도구는 원본 파일을 하나씩 쓰고 마지막에 빌드 확인 — 중간에 프로세스가 죽으면(Ctrl-C) 되돌림이 안 돈다. 한 모듈인 지금은 쓰기 1회라 영향 작음.
- CRLF 체크아웃(Windows `autocrlf=true`)이면 JS · CSS 둘 다 `--check` 가 깨진다 — `.gitattributes` 없음 · 기존 CSS 와 같은 부채.
- Docker: `COPY backend` 로 `backend/day/js/`(534KB)가 이미지에 들어가지만 정적 마운트는 `STATIC_DIR = day/static`(web.py:43 · runtime/main.py:89-90)뿐 → 밖으로 새지 않음. 생성물이 커밋돼 있으니 이미지에 node 필요 없음. `asset_v` 는 `static/day.js` 바이트 기준(web.py:58-80) — 래퍼 5줄로 판이 한 번 바뀜(정상).

## CI · 다른 컴퓨터에서 같은 바이트가 나오나

- **확인됨**: macOS arm64 에서 node 20.20.0(나) = node 25.5.0(워커 · 커밋본) 바이트 같음.
- **근거(코드)**: 출력 글자는 Rollup 이 원본 글자 위에 래퍼를 붙여 만든다(treeshake · indent · strict 끔 → 원본 줄 그대로). 플랫폼 바이너리(`@rollup/rollup-<os>-<cpu>`)는 파싱(AST)만 하고 글자를 내지 않는다. 머리 줄에 경로 · 시각 · OS 없음(판 = `rollup VERSION` · 지문 = 상대 경로 `/` 로 맞춤 · build-js.mjs:26-30). 소스맵(절대 경로)은 일반 빌드에서 안 만든다.
- **설치**: lock 에 `@rollup/rollup-linux-x64-gnu` · `darwin-arm64` 포함(선택 의존성 26개). 선택 의존성은 `--ignore-scripts` 와 무관하게 OS/CPU 맞는 것만 설치된다(postinstall 불필요) — 이 워크트리 `node_modules/@rollup/` = `rollup-darwin-arm64` 하나(실측).
- **확인 안 됨**: 리눅스 x64 · node 22.15.0 에서의 실제 바이트. 코디 확인법: 이 브랜치 PR 의 `checks` 워크플로(check.sh → `build-js.mjs --check`) 1회 — 또는 사본에서 `docker run --rm -v <사본>:/w -w /w node:22.15.0 sh -c 'npm --prefix scripts/frontend ci --ignore-scripts && node scripts/frontend/build-js.mjs --check'`(레포 `node_modules` 를 리눅스 것으로 덮어쓰지 않게 **사본에서**).
- 깨질 수 있는 자리 = W3(추적 안 되는 파일) · CRLF. node 판 · OS 는 근거상 무관.

## 사람이 실물에서 만날 자리 (머지 뒤 다른 개발자 순서)

1. `git pull` 뒤 처음 `npm run check` · `scripts/check.sh` → `rollup` 이 없어 실패 → `npm --prefix scripts/frontend ci --ignore-scripts`(또는 `scripts/setup-local.sh`) 필요. 기본 node 가 20 이면 빌드는 되지만 도구는 죽는다(W4).
2. JS 를 고치던 브랜치를 dev 위로 올린다 → `static/day.js` 가 대부분 깨끗이 합쳐지지만 **파일 끝에 추가한 브랜치는 래퍼 꼬리 `})();` 와 충돌**(발견 2). 여기서 AGENTS 규칙대로 「아무 쪽이나 받고 다시 빌드」하면 자기 JS 수정이 사라진다(W1).
3. 깨끗이 합쳐졌다면 `scripts/check.sh` 가 「Generated JS differs」로 실패 → 문구는 「원본을 고치고 빌드」만 말한다 → 빌드를 돌리면 역시 자기 수정이 사라진다(W9 문구). 올바른 길은 `scripts/port-js-edits.sh --dry-run` → 실행 → 원본 · 생성물 함께 커밋.
4. 원본만 고치고 빌드를 잊으면 pytest · `node --test` 는 초록, check.sh · CI 에서만 빨강(W7).
5. Finder 를 열었던 macOS 에선 `backend/day/js/.DS_Store` 하나로 로컬 지문이 달라져, 그대로 커밋하면 CI 에서만 깨진다(W3).

### 코디가 사용자 · 팀에 전할 안내문 초안 (5줄)

```
[DAY 웹 JS 바뀜] 이제 JS 원본은 backend/day/js/ 이고, backend/day/static/day.js 는 빌드 결과물입니다 — day.js 를 직접 고치지 마세요.
고친 뒤 ./scripts/build-js.sh 로 다시 만들고 원본과 day.js 를 같이 커밋하세요(처음 한 번 npm --prefix scripts/frontend ci --ignore-scripts · node 22.15 이상).
static/day.js 를 직접 고친 브랜치가 있다면: dev 위로 올리기 전에 ./scripts/port-js-edits.sh --dry-run → ./scripts/port-js-edits.sh 로 원본에 옮겨 커밋하세요.
이 변경 전에 갈라진 브랜치는 그 day.js 변경을 backend/day/js/index.js 에 그대로 적용하면 됩니다(글자가 같습니다) — 충돌 시 「아무 쪽이나 받고 다시 빌드」는 내 수정을 지웁니다.
새 화면 · 부품 JS 는 backend/day/js/ 에 새 파일로 쓰고 index.js 에 덧붙이지 마세요. 머지 전 ./scripts/check.sh 가 빌드 누락을 잡습니다.
```

## 고칠 방향 요약 (코디 → frontend)

| # | 파일:줄 | 한 줄 |
|---|---|---|
| W1 | AGENTS.md:132-133 · README.md:286-287 · medikit-htmx-design-guide.md:17 | 「생성물 수정이 있는 브랜치는 rebase **전에** port」 순서 + 머지 전 갈라진 브랜치 명령을 AGENTS.md 에 |
| W2 | port-generated-edits.mjs:361 | 생성물 지문 ≠ 원본 지문이면 거부 |
| W3 | build-js.mjs:19-33 | 지문 대상 = `*.js` · 점 파일 제외(또는 git 추적 파일) |
| W4 | port-generated-edits.mjs:321 | `Map.groupBy` 제거 또는 node 판 검사 |
| W5 | port-generated-edits.mjs:19 | 편집 거리 상한 낮추기 · CRLF 미리 거부 |
| W6 | build-js.mjs:89 · port-generated-edits.mjs:464 | `realpathSync(argv[1])` 비교 |
| W7 | backend/tests/architecture/test_web_rules.py(새 시험) | JS 지문도 파이썬에서 |
| W8 | verification_cases.py:166 | 빌드 뒤 생성물에 변형이 실렸는지 단언 |
| W9 | refactoring-conventions.md:38 · build-js.mjs:94 | 옛 문장 · 실패 문구에 port 안내 |
