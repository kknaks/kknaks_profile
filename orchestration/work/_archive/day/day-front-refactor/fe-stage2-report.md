# day-front-refactor 2단계(번들 틀 · 규칙 · 되돌려 붙이기 도구) 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리에 변경만)

- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor` · 브랜치 `kknaksss/day-front-refactor`
- **시작 sha `c8100058`**(Merge PR #368 — 1단계 머지 뒤 dev) · 시작 시 `git status` 깨끗함
- 기준선: 시작 시점 `static/day.js`(534,045B · 13,591줄) · `day.css` 를 scratchpad 에 복사해 비교

## 수행 — 바꾼 파일

| 파일 | 무엇 |
|---|---|
| `backend/day/js/index.js` (새) | 옛 `static/day.js` 글자 **그대로**(`cmp` 같음 — 고친 글자 0) |
| `scripts/frontend/build-js.mjs` (새) | Rollup 빌드 · `--check` · 지문(소스 폴더 모든 파일 sha256). 도구가 import 하는 `buildDayJs()` · `sourceHash()` 공개 |
| `scripts/build-js.sh` (새) | `build-css.sh` 와 같은 모양 — `npm --prefix scripts/frontend run build:js` |
| `scripts/frontend/port-generated-edits.mjs` (새) | 되돌려 붙이기 도구 |
| `scripts/port-js-edits.sh` (새) | 도구 셸 입구 |
| `scripts/frontend/tests/port-generated-edits.test.mjs` (새) | 도구 시험 8개 |
| `backend/day/static/day.js` | **빌드 결과로만** — 래퍼 5줄 추가 |
| `backend/day/styles/app.css` | `@source "../static/day.js"` → `@source "../js"` 한 줄 |
| `backend/day/static/day.css` | 다시 빌드 — 머리 지문 줄만 바뀜 |
| `scripts/frontend/package.json` · `package-lock.json` | `rollup` **4.68.5**(정확 고정 · 2026-11-17 배포) · 스크립트 `build`(CSS+JS) · `build:css` · `build:js` · `check` 에 JS `--check` · `lint`/`format:check` 대상 `backend/day/js` · `port-js-edits` |
| `scripts/frontend/eslint.config.mjs` | `files: ["**/day.js"]` → `["backend/day/js/**/*.js"]` · `sourceType: "module"` (규칙 그대로) |
| `scripts/build-css.sh` | `run build` → `run build:css`(`build` 가 이제 둘 다라서 CSS 스크립트는 CSS 만) |
| `scripts/devtools/verification_cases.py` · `verification_branches.py` | 돌연변이 대조군 2곳: `static/day.js` 글자 치환 → `backend/day/js/index.js` 치환 + `build_day_js()`(사본에서 `node scripts/frontend/build-js.mjs`) |
| `AGENTS.md` · `README.md` · `docs/development/medikit-htmx-design-guide.md` · `frontend-engineering.md` · `quality-gates.md` · `scripts/frontend/README.md` | 규칙 개정(계약 6) |

건드리지 않음: 템플릿 · `web.py` · `main.py` · 라우터 · `deploy/` · `medikit.*` · `htmx*` · `.github/` · `taut.toml`(Taut · `architecture.py` 는 `.py` 만 본다 — 새 JS 폴더 등록 필요 없음).

## 계약 대조 — 줄마다 증거

### 1. 생성물 = 원본 + 래퍼 — 같음

`diff <기준선 day.js> backend/day/static/day.js` 원문(전부):

```
0a1,3
> /* 생성 파일 — 손으로 고치지 않는다. 원본: day/js/ · rollup 4.68.5 · scripts/build-js.sh · source-sha256:5a571334dd09edf6d532ba03200469c4924b6a91a33292bbfa0a0a1c8b033b55 */
> (function () {
> 
13591a13595,13596
> 
> })();
```

- 옵션: `format:"iife"` · `treeshake:false` · `indent:false` · `strict:false` · `banner`(지문). 들여쓰기 · 주석 · 빈 줄 · 순서 동일(위 diff 가 전부).
- 엄격 모드: 바깥 래퍼에 `'use strict'` 없음 → 코어 IIFE 는 자기 `"use strict"`(원본 65줄 그대로) · 꼬리 IIFE 3개는 지금처럼 비엄격.
- Rollup 경고 0(경고가 있으면 빌드가 실패하게 함 — `THIS_IS_UNDEFINED` 등도 없음).
- ES 모듈 파싱을 위해 고친 글자: **없음**.
- 최상위는 원래 IIFE 4개 · 주석뿐이라 래퍼 함수 안으로 들어가도 전역에 새는 이름이 없다(동작 같음).

### 2. 재현 — 같음

- `node scripts/frontend/build-js.mjs --check` 두 번 연속 → 둘 다 exit 0(`check1 0` · `check2 0`). 다시 빌드한 바이트 sha256 `351886ee17f6b1e41634aa502c9bd7378894ef81173b5e9c2a7300fafa12a5a9`.
- 지문 = `backend/day/js/` 아래 **모든 파일**(하위 폴더 포함 · 경로순) — `상대경로\0내용\0` 을 이어 sha256. 파일 추가 · 삭제 · 이름 바꾸기도 지문이 바뀐다. 도구 판(rollup 4.68.5)도 머리 줄에.
- `--check` 는 다시 빌드 ≠ 커밋본이면 `Generated JS differs; edit backend/day/js/, run scripts/build-js.sh …` 로 실패.

### 3. 명령 — 같음

- `scripts/build-js.sh` · `npm run build`(= `build:css && build:js`) · `check` = CSS `--check` → JS `--check` → lint → format:check → test.
- `npm run lint` exit 0 · `npm run format:check` 「All matched files use Prettier code style!」. 대상은 `backend/day/js`(생성물 빠짐).
- `effect-boundary` 가 소스에 걸리는지 실측: `backend/day/js/zz-probe.js` 에 `setTimeout(() => {}, 1);` 를 넣고 lint → `day/owned-effects` 1 error(확인 뒤 지움). `--print-config backend/day/js/index.js` = `sourceType: "module"` · `day/owned-effects`; `static/day.js` 는 규칙 0.
- `setup-local.sh`(`npm ci --ignore-scripts`) · `checking.py:91`(`npm run check`) · `checks.yaml:45` 흐름 바꾸지 않음. lock 에 `@rollup/rollup-linux-x64-gnu` 등 플랫폼 바이너리 26개(선택 의존성 — `--ignore-scripts` 와 무관하게 설치됨).
- **돌리지 않은 것(브리프 지시)**: `npm run check` · `npm run test` · `scripts/check.sh` · `scripts/test.sh` — 코디 몫. 구성 단계(CSS --check · JS --check · lint · format · JS 시험)는 각각 따로 돌려 통과.

### 4. Tailwind `@source` — 같음

`@source "../js";` 로 바꾸고 `scripts/build-css.sh` → `diff <기준선 day.css> day.css` = **머리 지문 줄 1줄만**(app.css 가 바뀌었으니 `source-sha256` 이 `88b7f6…` → `6867c7…`). 본문 같음. `build.mjs --check` exit 0.

### 5. 시험 — 같음(고친 시험 0)

| 시험 | 결과 |
|---|---|
| JS 전체 1회차(중간 · 도구 전) `node --test --test-concurrency=2 tests/*.test.mjs` | **238/238** |
| JS 전체 2회차(마지막 · 도구 시험 포함) | **246/246**(238 + 새 8) |
| 파이썬 `PYTHONPATH=. uv run pytest -q -p no:xdist -m "not infra" backend/tests/architecture backend/tests/deploy` + `day.js` 를 읽는 `backend/tests/day` 파일 23개 | **408 passed**, 11 deselected(infra) — 2회(빌드 직후 · 마지막) |
| ruff check · ruff format --check · mypy(바꾼 devtools 2파일) | 통과 |

**고친 시험 표: 없음.** 조사 때 Rollup 번들(래퍼가 한 칸 들여씀)로 깨지던 파이썬 3개(`test_board_feedback.py` NOTIFY_KIND 줄 모양 · `test_day_status_fix1_screen.py` 들여쓰기 정규식 2)는 `indent:false` 로 들여쓰기가 원본과 같아서 **고칠 필요가 없어졌다**(plan §1 #4 「파이썬 3개 수정」은 0개).

돌연변이 검증(계약 5 후반):

| 파일:줄 | 전 → 후 | 이유 |
|---|---|---|
| `scripts/devtools/verification_cases.py:30` | `"backend/day/static/day.js"` → `"backend/day/js/index.js"` | 대조군은 소스 글자를 바꾼다 |
| `verification_cases.py:152-153` · 새 `build_day_js()`(157-166) | (없음) → 소스를 바꾼 변형이면 사본에서 `node scripts/frontend/build-js.mjs` | 생성물을 다시 빌드해 대조군이 실제로 실린다 |
| `scripts/devtools/verification_branches.py:681 · 687` | `static/day.js` 치환 → `js/index.js` 치환 + `build_day_js(source)` | 같음 |

실측: scratchpad 사본에서 `index.js` 의 `sse:session_expired` 줄을 지우고 `build_day_js()` → 생성물에서 그 줄이 사라짐 확인. 브라우저 검증 실행 자체(`verification_*` 전체)는 돌리지 않았다 — **pending**(로컬 스택 · 브라우저 필요 · 브리프 금지 범위).

### 6. 규칙 문서 — 같음

- `AGENTS.md`: 폴더 표에 `js/`(원본 · 진입 index.js · Rollup) · `static/day.js(생성물)` · `scripts/frontend` 에 JS 빌드 · 되돌려 붙이기. 「웹 화면」에 4줄: 원본 = `backend/day/js/` · 생성물 손으로 고치지 않음 · `scripts/build-js.sh` 후 함께 커밋 / 새 화면 · 부품 JS 는 새 모듈 파일 · `index.js` 에 덧붙이지 않음 · 옮긴 것은 다시 합치지 않음 / 생성물 충돌 = 아무 쪽이나 받고 다시 빌드 / 옛 방식 브랜치 = `scripts/port-js-edits.sh`.
- `README.md` 「웹 자산」: `build-js.sh` 명령 · 원본/생성물 · 새 모듈 파일 · 충돌 · 도구(`--dry-run` 먼저) · **생성물이 되기 전에 갈라진 브랜치**는 그 `day.js` 변경을 `index.js` 에 적용(아래 「발견 2」).
- `medikit-htmx-design-guide.md`: 원본 `day/js/` · 생성 JS 손으로 고치지 않음 · 새 모듈 파일 · 빌드 명령 · 충돌 · 도구 · 「JS·CSS 재현」.
- `frontend-engineering.md`: 시험은 생성물을 읽으므로 원본을 고친 뒤 빌드 먼저.
- `quality-gates.md`: lint 대상 = 원본 · 생성물은 lint/format 밖 · `--check` 두 개 · 지문 = 원본 폴더 전체.
- `scripts/frontend/README.md`: `build-js.sh` · `build` = 둘 다 · `port-js-edits.sh` · check 에 JS 재현.
- CSS 나누기는 쓰지 않음(아직 없음).

### 7. 되돌려 붙이기 도구 — 같음

동작: 원본에서 빌드(소스맵 `"hidden"` · 메모리에서만 · 커밋 안 함) → 지문 줄을 뺀 줄 차이(Myers) → Rollup 머리 · 꼬리 래퍼 줄(첫 원본 줄 앞 · 마지막 원본 줄 뒤)은 그대로여야 하고 차이는 그 사이에서만 → 덩어리마다 소스맵 첫 구간으로 (원본 파일 · 줄)을 찾고 **생성물 줄 글자 = 원본 줄 글자**일 때만 그 자리로 인정(소스맵이 비운 빈 줄은 위아래가 같은 파일 · 같은 간격이면 채움) → 같은 줄이 겹쳐 자리가 하나로 안 정해지는 순수 끼워 넣기 · 지우기는 위아래로 밀어 원본에 놓이는 자리를 고름 → 적용 → 다시 빌드 → 고친 생성물과 (지문 줄 말고) 바이트 같으면 원본과 새 생성물(새 지문)을 씀. 아니면 원본을 되돌리고 exit 1. 충돌 표시(`<<<<<<<`)가 있으면 바로 거부(exit 2).

못 옮김으로 내는 것: 래퍼 줄에 걸친 수정 · 래퍼 줄 사이 끼워 넣기 · 두 모듈에 걸친 덩어리 · 두 모듈 사이 끼워 넣기 · Rollup 이 바꾼 줄(import 지움 · `export` 뗌 등) · 원본 줄이 이어지지 않는 덩어리. 출력 = 생성물 줄 범위 · 이유 · 원본 후보(앞뒤 줄) · `-`/`+` 줄.

시험(`scripts/frontend/tests/port-generated-edits.test.mjs` · 8/8):

| 시험 | 확인 |
|---|---|
| 줄 고침 | 같은 원본 줄로 · 다시 빌드 = 고친 생성물 · 생성물 새 지문 |
| 새 함수 추가 | 같은 자리에 4줄 |
| 줄 삭제 | 원본에서 삭제 |
| 파일 끝 새 구획 | 원본 끝에(래퍼 `})();` 와 겹치는 모양 — 밀기로 해결) |
| 래퍼 줄 수정(`(function () {`) | `ok:false` · 이유 「Rollup wrapper」 · 원본 그대로 |
| `--dry-run` | 계획만(`index.js:9 −1`) · 원본 · 생성물 안 씀 |
| 모듈 2개(`index.js` 가 `a.js` import) | 각 수정이 자기 모듈로 |
| 두 모듈 경계에 걸친 덩어리 | 이유 「spans two source modules」 · 두 원본 그대로 |

실제 크기 시나리오(scratchpad · 지금 `index.js` 13,591줄):
- 직접 고침(줄 고침 + 함수 추가 + 끝 구획) → `3 hunk(s) ported` · 원본 diff = 그 3곳만.
- **정상 흐름 모사**: G0 = build(src0) · dev 가 src0→src1(6001줄 고침 · G1) · 옛 방식 브랜치가 G0 를 직접 고침(함수 추가 + 끝 구획) → `git merge-file G1 G0 theirs` 깨끗(exit 0) → 도구 `2 hunk(s) ported` · dev 수정은 그대로, 브랜치 수정만 원본에.

사용법 3줄:
```sh
scripts/port-js-edits.sh --dry-run   # 생성물 day.js:줄 → 원본 파일:줄 (−지움 +넣음) 목록만
scripts/port-js-edits.sh             # 원본에 적용 → 다시 빌드 → 같으면 원본 · 생성물 씀(아니면 되돌리고 실패)
git add backend/day/js backend/day/static/day.js   # 원본과 생성물을 함께 커밋
```

## 검증 — 명령과 결과 요약

- 계약 1 diff 원문(위) · `--check` 2회 연속 exit 0 · CSS `--check` exit 0 · lint/format 통과
- JS 238/238(중간) → 246/246(마지막) · 도구 8/8 · 파이썬 408 passed
- 인라인 스크립트: `grep -rn "<script>" backend/day/templates` = 0(템플릿 안 건드림) · 손 CSS: `day.css` 는 빌드로만(지문 줄 외 같음)
- 화면 TestClient 시험: 이번 단계는 화면을 바꾸지 않아 새 화면 테스트 없음 — 기존 화면 · 구조 시험 408개로 대신

## 못 한 것 · pending

- `scripts/check.sh` · `scripts/test.sh` · `npm run check`/`test` 전체 — 브리프대로 코디 몫.
- `verification_*` 브라우저 돌연변이 검증 실제 실행 — 로컬 스택 필요(금지 범위). 단위로는 사본 재빌드만 확인.
- CI(node 22.15.0)에서의 실행 — 여기서는 node 25.5(homebrew)로 돌렸다. 도구가 쓰는 `Map.groupBy` · `readdir({recursive})`·`parentPath` 는 node ≥ 21/20.12 라 `engines >=22.15` 안.

## 발견(고치지 않음 · 한 줄씩)

1. 조사가 예상한 「파이썬 3개 수정」은 0개 — `indent:false` 로 들여쓰기 정규식이 그대로 맞는다.
2. **생성물이 되기 전에 갈라진 브랜치**는 옛 `day.js`(래퍼 없음)를 고쳤으므로 git 3-way 가 파일 끝 추가에서 래퍼 꼬리 `})();` 와 충돌할 수 있다(모사로 확인). 그런 브랜치는 그 `day.js` diff 를 `backend/day/js/index.js` 에 적용하면 깨끗하게 붙는다(`index.js` = 옛 day.js 글자 · `git apply` 로 확인) — README 에 한 줄. 도구는 생성물 → 생성물 흐름(이번 머지 뒤 브랜치)용.
3. 도구는 `static/day.js` ≠ build(소스) 의 차이를 전부 「옮길 수정」으로 본다 — 브랜치를 dev 위로 올리지 않고(생성물이 dev 의 최신 변경을 빠뜨린 채) 돌리면 dev 변경을 되돌리는 수정으로 옮긴다. 문서에 「dev 위로 올린 뒤 · `--dry-run` 먼저」로 적었다. 기준 판을 받는 3-way 모드는 만들지 않았다.
4. 여러 모듈이 되면 Rollup 이 바꾸는 줄(`import` 지움 · `export` 뗌 · 이름 충돌 시 `init$1` 같은 개명)은 소스맵 글자 대조에서 빠져 그 줄의 수정은 「못 옮김」이 된다(의도한 안전 쪽).
5. `day.css` 는 파이썬 시험(`test_web_rules.py:87`)도 원본 지문을 보지만 `day.js` 지문은 `npm run check`(`--check`)만 본다 — pytest 만 돌리는 사람은 빌드 잊음을 못 잡는다. 필요하면 같은 해시를 파이썬으로 보는 시험 1개(이번 범위 밖이라 안 넣음).
6. `npm audit` 2건(cross-spawn critical · minimatch low)은 **이 변경 전 lock 에도 같은 2건** — 무관. rollup 은 새 경고 없음.
7. rollup 최신은 4.70.2(12-09)지만 배포 2주 이상 지난 4.68.5 로 고정했다.
8. 생성물 바이트가 5줄 바뀌어 `asset_v` 판이 한 번 바뀐다 — 배포 뒤 브라우저가 day.js 를 한 번 다시 받는다(정상).

---

## 추가 지시 02 반영 (검수 W1~W9)

상태: done · 커밋 없음(워크트리 변경만). 범위 · 부하 규칙 그대로(JS 시험 전체는 마지막 1회 · `--test-concurrency=2` · `check.sh` 안 돌림).

| # | 파일:줄 | 고친 것 | 시험 · 확인 |
|---|---|---|---|
| W1 | `AGENTS.md:132-146` · `README.md:286-296` · `docs/development/medikit-htmx-design-guide.md:17` | 순서로 다시 씀: ① 생성물을 손으로 고친 브랜치는 **dev 위로 올리기 전에** 그 브랜치에서 `port-js-edits.sh --dry-run` → 실행 → 원본 · 생성물 커밋 ② 그 뒤 rebase · 생성물 충돌은 아무 쪽이나 받고 다시 빌드. 「생성물이 되기 전에 갈라진 브랜치」 명령을 AGENTS · README 에(아래) | scratchpad 클론에서 실제로 돌림(아래) |
| W2 | `scripts/frontend/port-generated-edits.mjs:384-393` | 생성물 머리 `source-sha256` ≠ `sourceHash(sourceDir)`(또는 지문 없음)면 `… was not built from the current source (fingerprint …, source …); port on the branch before rebasing, or pass --force …` 로 거부 → CLI exit 2. `--force` 로만 진행. 도구 머리 주석 · `port-js-edits.sh` 사용 줄에 `--force` | 새 시험 「not built from the current source is refused unless --force」(거부 · 원본 그대로 · `--force` 면 차이 전체를 옮김) |
| W3 | `scripts/frontend/build-js.mjs:19-41` · `backend/day/styles/app.css:17` | 지문 대상 = 하위 폴더 포함 `*.js` 중 경로의 어느 부분도 점으로 시작하지 않는 것. `@source "../js/**/*.js"` | 새 시험 「dot files and non-.js files …」(`.DS_Store` · `index.js.orig` · `.index.js.swp` · `.cache/x.js` 를 넣어도 지문 · 빌드 출력 같음 · `extra.js` 는 지문이 바뀜). 지문 값은 그대로 `5a5713…`(지금은 index.js 하나) · `day.css` 는 지문 줄 말고 같음(diff 4줄 = 머리 1줄 교체) |
| W4 | `port-generated-edits.mjs:331-335` | `Map.groupBy` → 일반 반복(node 판 검사는 넣지 않음 — 지시대로) | node **20.20.0** 으로 도구 시험 11/11 통과 |
| W5 | `port-generated-edits.mjs:20-22 · 29-37 · 66-72 · 375-380` | 편집 거리 상한 2,000 · 대각선 배열 크기를 파일 길이가 아니라 상한 기준으로(최악 ≈ 8 × 2000² B = 32MB) · 넘으면 「… by more than 2000 lines; it was not built from this source …」 · `\r` 이 있으면 diff 전에 거부 | 새 시험 「CRLF … refused and a huge difference stops at the edit-distance limit」(CRLF 거부 · 4,000줄 전부 다른 입력이 23ms · RSS 증가 < 128MB 에서 멈춤) |
| W6 | `build-js.mjs:96-101` · `port-generated-edits.mjs:502-507` | `realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)` | 실측: `/tmp/…`(→ `/private/tmp`) 심볼릭 경로로 원본을 바꾼 사본의 `build-js.mjs --check` → 「Generated JS differs …」 exit 1(전엔 exit 0) |
| W7 | `backend/tests/architecture/test_web_rules.py:94-114` | `test_생성_JS_는_원본_모듈_지문을_담는다` — CSS 지문 시험 바로 옆 · W3 와 같은 대상 규칙 · `상대경로\0내용\0` sha256 | 통과 · `index.js` 끝에 한 줄 붙이면 실패(확인 뒤 되돌림) |
| W8 | `scripts/devtools/verification_cases.py:142-175` · `verification_branches.py:687` | `build_day_js(source, changes)` — 빌드 뒤 생성물에 `before` 가 없고 `after` 가 있어야 함, 아니면 `ValueError("Mutation did not reach the generated day.js")`. closed-dialog 는 두 치환 모두 단언 | 사본에서: 원본을 안 바꾸고 부르면 거부 · 바꾸고 부르면 통과 |
| W9 | `docs/development/refactoring-conventions.md:38` · `build-js.mjs:105-108` | 「화면이 싣는 프런트 진입은 생성물 `static/day.js`, 원본 진입은 `backend/day/js/index.js`다.」 · `--check` 실패 문구 끝에 `If backend/day/static/day.js was edited directly, run scripts/port-js-edits.sh --dry-run first` · 파이썬 W7 실패 문구에도 같은 안내 | — |

곁들여 맞춘 문장: `quality-gates.md:53`(지문 = `*.js` 전체 · 파이썬도 대조) · `scripts/frontend/README.md:7`(dev 위로 올리기 전 · `--force`) · `build-js.mjs:7` 주석.

### W1 — 「생성물이 되기 전에 갈라진 브랜치」 명령: 실제로 돌린 결과

scratchpad 클론: `olddev`(=c8100058) → `newdev`(= 이 워크트리 변경 커밋 + 그 뒤 dev 가 `index.js` 8001줄을 고친 커밋) · `feature`(olddev 에서 옛 방식으로 `static/day.js` 중간 줄 고침 + 파일 끝 새 구획).

- 검수 리포트의 한 줄 명령(브랜치에서 rebase 전에 `git diff … | sed … | git apply -3`) → `error: backend/day/js/index.js: does not exist in index` — **안 됨**(rebase 전에는 원본이 없다).
- 그냥 rebase → `UU backend/day/static/day.js`(파일 끝 래퍼 충돌). 브랜치에 「되돌림 커밋」을 더해도 원래 커밋을 다시 적용하므로 같은 충돌 — 안 됨.
- **되는 명령**(AGENTS · README 에 적음): 패치를 먼저 떠 두고 → rebase(생성물 충돌은 아무 쪽이나) → 패치를 `index.js` 에 3-way → 빌드.
  ```sh
  base=$(git merge-base HEAD origin/dev)
  git diff "$base" HEAD -- backend/day/static/day.js > ../day-js.patch
  git rebase origin/dev        # day.js 충돌은 아무 쪽이나(git checkout --ours … · git add · git rebase --continue)
  sed 's#backend/day/static/day.js#backend/day/js/index.js#g' ../day-js.patch | git apply -3
  ./scripts/build-js.sh        # 원본과 생성물을 함께 커밋
  ```
  결과: rebase 가 day.js 한 곳 충돌 → dev 쪽을 받음 → `Applied patch to 'backend/day/js/index.js' cleanly.` → `build-js.mjs --check` 통과 · `index.js` 에 feature 중간 수정 · feature 새 구획 · dev 의 뒤 수정 **셋 다 있음**.
- 생성물 전환 **뒤** 브랜치의 정상 순서도 같은 클론에서 확인: `newdev` 에서 갈라져 생성물을 직접 고침(함수 추가 + 끝 구획) → 브랜치 자리에서 `port-js-edits.sh`(지문 같음 → 통과) → 커밋 → rebase(충돌 · 한쪽 받음) → `build-js.sh` → `--check` 통과 · 브랜치 수정 · dev 수정 모두 원본에 있음.

### 수치

- 계약 1: `diff <기준선> static/day.js` 여전히 래퍼 5줄뿐(머리 3 · 꼬리 2 — 위 원문과 같음 · 지문 `5a5713…` 그대로) · `index.js` = 기준선(`cmp` 같음)
- `build-js.mjs --check` 2회 연속 exit 0 · `build.mjs --check`(CSS) exit 0 · `npm run lint` 0 · `format:check` 통과
- JS 시험 전체(마지막 1회 · `--test-concurrency=2`): **249/249**(기존 238 + 도구 11)
- 파이썬(architecture · deploy · day.js 읽는 23파일 · `-p no:xdist -m "not infra"`): **409 passed**(+1 = W7) · ruff · ruff format · mypy(바꾼 3파일) 통과

### 발견(새로)

1. **Tailwind 는 `@source` 와 상관없이 `backend/day` 전체를 자동으로 읽는다** — `build.mjs` 가 `tailwind({ base: backend/day })` 이고 `app.css` 에 `source(none)` 이 없어서. 실측: `@source "../js/**/*.js"` 로 바꿔도 `backend/day/js/index.js.orig` 에 넣은 `mt-[1234px]` 가 `day.css` 에 생긴다. 그래서 W3 의 CSS 쪽(`.orig` 가 CSS 에 섞임)은 `@source` 만으로 못 막는다. 막으려면 `@import … source(none)` + 필요한 `@source` 를 모두 명시해야 하는데, 지금 자동 감지가 읽는 파이썬 · 기타 파일의 클래스가 빠져 CSS 가 바뀔 수 있다 → 이번 범위 밖(CSS 나누기 단계에서 판단). `@source` 글롭은 뜻을 분명히 하려고 바꿔 두었다(출력 같음).
2. **2~5단계를 PR 하나로 올리면 「생성물이 되기 전에 갈라진 브랜치」 명령이 그대로는 안 된다** — 3-way 대상인 `index.js` 에서 코드가 화면별 모듈로 빠져나간 뒤라 옮겨 간 자리의 덩어리는 적용되지 않는다. 마지막 PR 직전에 이 명령을 다시 정해야 한다(예: 패치를 2단계 판 `index.js` 에 적용해 그 판의 생성물을 만든 뒤 → 도구로 모듈에 옮김. 확인 안 됨).

### 뒤 단계에서 다시 고칠 문장(2단계 시점에만 맞는 말)

| 파일:줄 | 문장 | 왜 |
|---|---|---|
| `AGENTS.md:131` | 「기존 코드는 화면별 모듈로 옮기는 중이다 — 옮긴 것을 다시 합치지 않는다.」 | 5단계가 끝나면 「옮기는 중」이 아니다 |
| `docs/development/medikit-htmx-design-guide.md:8` | 「화면별 모듈로 옮긴 코드는 다시 합치지 않는다.」 | 같음 |
| `AGENTS.md:137-146` · `README.md:288-296` | 「`index.js` 의 첫 판 = 옛 `day.js` 글자」와 그 3-way 명령 | 발견 2 — 모듈로 나눈 뒤에는 그대로 안 된다 |
| `AGENTS.md:65` · `README.md:282` · 가이드 `:8` | 「진입 `index.js`」 | 진입 모듈 이름 · 역할이 3~5단계에서 바뀌면(예: mount · boot) 다시 |
| `scripts/frontend/README.md:5` · `build-js.mjs` 머리 주석 | 「읽을 수 있는 iife · 한 파일」 | 6단계에서 페이지별 번들을 정하면 다시 |
| `test_web_rules.py:94-114` · `build-js.mjs:19-41` | 지문 대상 규칙(`*.js`) | 모듈에 `.mjs` · JSON 등을 들이면 두 곳을 같이 |
