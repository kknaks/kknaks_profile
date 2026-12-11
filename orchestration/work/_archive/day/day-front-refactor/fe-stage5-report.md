# day-front-refactor 5단계(마지막) — 통짜를 고친 브랜치 들이는 도구 · 최신 dev 다시 돌리기 예행 · 리눅스 바이트 · 문서 마감 결과 보고

## 상태: done (커밋 · push · 태그 · PR 없음 — 워크트리에 변경만)

## 시작 상태

- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor` · 브랜치 `kknaksss/day-front-refactor`
- **시작 sha `1256237f`**(`git log -5` = `1256237f` · `0f5336fa` · `016a1574` · `c8100058` · `54f65ae3`) · `git status` 깨끗
- `git fetch origin` 뒤 **`origin/dev` = `c8100058` — 움직이지 않았다.** 그래서 「진짜 최신 dev 로 다시 돌리기」는 할 것이 없었다(예행은 가짜 dev 로만).
- node: 이 컴퓨터 PATH 는 v20.20(engines `>=22.15`) — 앞 단계와 같은 환경에서 돌렸다. node 22.15 는 계약 3 의 컨테이너에서만 돌렸다.

## 바꾼 파일

| 파일 | 무엇 |
|---|---|
| `scripts/adopt-front-refactor.sh`(새) | 들이는 도구 진입(구현을 부르는 래퍼 · 사용법 주석) |
| `scripts/frontend/split/adopt-front.mjs`(새 · 560줄) | 구현 — 계획(메모리) → 적용 → 빌드 · `--check` → 세 파일 `git add` |
| `scripts/frontend/tests/adopt-front.test.mjs`(새 · 12 시험) | 임시 git 저장소 + 작은 가짜 통짜 |
| `scripts/frontend/split/common.mjs` · `split-js.mjs` · `split-front.mjs` | 새 옵션 `missingOk`(기본 false — 기존 뜻 그대로) · `split-front.mjs` 수명 주석 |
| `AGENTS.md` · `README.md` · `docs/development/medikit-htmx-design-guide.md` · `scripts/frontend/README.md` | 「통짜를 고친 브랜치 들이는 법」 · 도구 표 · 수명 문장 |
| 주석만: `backend/day/templates/ui.html:1` · `app/lib/ui/theme.dart:1` · `app/lib/ui/reservation_table.dart:14,37,50` | `styles/app.css` → 지금 파일 이름 |

`scripts/frontend/package.json` 은 고치지 않았다 — lint(`scripts/frontend/split/*.mjs` · `tests/*.mjs`) · format(`./split/*.mjs` · `./tests/*.mjs`) 대상에 새 파일이 이미 들어간다.
모듈 · CSS 원본 · 생성물 · `split.config.json` · `split.counts.json` · `outputs.json` 은 손대지 않았다.

## 계약 1 — 들이는 도구

### 사용법

```sh
git merge --no-commit origin/dev                 # static/day.js · styles/app.css · static/day.css 충돌은 그대로 둔다
scripts/adopt-front-refactor.sh --dry-run        # 어느 모듈 · CSS 파일에 무엇이 갈지 · 생길 충돌
scripts/adopt-front-refactor.sh                  # 적용 · 다시 빌드 · --check · 세 파일 git add
git diff ; npm --prefix scripts/frontend run lint ; npm --prefix scripts/frontend run format:check
git add -A && git commit
```

옵션: `--mine <ref>`(기본 `HEAD`) · `--last <ref>`(기본 태그 `front-monolith-last`) · `--base <commit>`(갈라진 자리를 직접) · `--dev <ref>`(dev 쪽 · 머지 중이면 `MERGE_HEAD`) · `--config <file>`.
머지를 이미 커밋했으면 `--mine HEAD^1 --dev HEAD^2`. exit: 0 끝 · 1 충돌이 남음/빌드 실패 · 2 멈춤(아무것도 안 씀).

### 하는 일(브리프 ⓐ~ⓖ 대응)

- ⓐ mine = `--mine`(기본 HEAD — 머지 중에도 내 브랜치) 의 통짜 `day.js` · `app.css` · ⓑ base = `git merge-base <mine> front-monolith-last` 의 통짜. base ≠ 태그(태그보다 먼저 갈라짐)면 알림 한 줄(「충돌이 많으면 먼저 `git merge front-monolith-last`」).
- ⓒ 둘을 워크트리의 `split.config.json` 으로 **메모리에서** 나눈다(`splitJs` · `splitCss` 를 직접 부름 — `outputs.json` · 수 기록을 건드리지 않는다).
  `missingOk: true` — 설정에 있는데 그 통짜에 없는 머리 · 표시 · 이름 경계 · rename · `js.order` 모듈은 건너뛴다(있는 것끼리의 순서 검사 · 새 머리 · 모호함 · 두 번 맞음은 그대로 멈춤).
  → 내 브랜치가 새 머리를 넣어 설정에 더한 뒤 다시 돌려도 base 쪽 split 이 「없어진 머리」로 멈추지 않는다(시험 ⑤ · 실제 크기 시연).
- ⓓ base 결과와 mine 결과가 다른 파일마다 `git merge-file -p -L "dev <파일>" -L base -L "yours <파일>" <지금> <base 결과> <mine 결과>`.
  새 파일 = 더함(dev 에도 같은 이름이 있으면 빈 base 로 3-way) · mine 에서 없어진 파일 = dev 가 안 고쳤으면 지움(고쳤으면 충돌) · dev 에 그 파일이 없으면 충돌(내 판 글자를 출력).
  `names.js` · 진입 `app.css` 도 같은 3-way 라 새 모듈 줄 · `@import` 줄이 들어간다. 머지 중 `app.css` 의 「지금」은 `MERGE_HEAD` 글자(워크트리는 충돌 표시 든 통짜).
- ⓔ 통짜였던 세 파일은 dev 쪽 — `app.css` = 3-way 결과(안 바뀌었으면 dev 글자) · `static/day.js` · `day.css` = dev 글자로 둔 뒤 다시 빌드.
- ⓕ 충돌이 없으면 `build-js.mjs` → `--check` → `build.mjs` → `--check`(실패하면 exit 1 · 쓴 파일은 그대로 두고 알림). 머지 중이면 그 세 파일만 `git add`(충돌 해결 표시) — 모듈 수정은 stage 하지 않아 `git diff` 가 「도구가 바꾼 것」이다.
- ⓖ 파일마다 MERGED / ADDED / DELETED / CONFLICT 출력. 충돌이 있으면 표시를 남기고 빌드 · `git add` 를 하지 않으며(세 파일은 unmerged 로 남아 커밋을 막는다) exit 1.
- mine 통짜 = base 통짜(프론트 안 고친 브랜치) → 「nothing to adopt」 · 세 파일만 dev 쪽으로.
- 멈춤(exit 2 · 아무것도 안 씀): 앞 경로(`backend/day/js` · `styles` · `static/day.js` · `day.css`)에 머지 밖 수정 · 추적 안 된 파일 · 세 파일 밖 unmerged · 태그 없음(「`git fetch --tags` · `--last` / `--base`」) · mine 이 이미 모듈 구조(「`--mine HEAD^1 --dev HEAD^2`」) · dev 쪽에 `names.js` 없음 · 내 통짜의 새 머리 · 새 CSS 접두어(split 문구 그대로 · JS · CSS 를 한 번에 모아 알림 + 「설정에 더하고 다시」).
- 「반쯤 쓴 채 죽지 않는다」: 나누기 · 3-way 를 전부 메모리(임시 폴더의 `merge-file`)에서 끝낸 뒤 쓴다. 쓰는 중 예외면 앞서 읽어 둔 원래 글자로 전부 되돌린다.

### 시험(`node --test tests/adopt-front.test.mjs` — 12/12)

임시 저장소: dev = 통짜 커밋(태그) → 나눈 모듈 커밋(`day.js` 는 생성물 모양) [→ 모듈 손 수정]. feature = 통짜에서 갈라져 통짜를 고침 → `git merge --no-commit dev` 상태에서 도구.
가짜 통짜는 `split-fixture.mjs` 의 JS(setter · rename 이 있는 모양) + `let count` 한 줄 · 작은 CSS 3구획.

| # | 경우 | 확인한 것 |
|---|---|---|
| ① | 기존 함수 고침 | `alpha.js` 만 MERGED · 결과 = 「내 통짜를 split 한 출력」과 글자 같음 · 세 파일 dev 쪽 + `git add` · unstaged 는 `alpha.js` 하나 |
| ② | 기존 구획 새 함수 + 다른 구획에서 부름 | `alpha.js` export 목록에 `gamma` · `ui/beta.js` import 에 `gamma` · `buildDayJs` 로 묶임 |
| ③ | 다른 구획 `let` 에 새 대입 | `core.js` 에 `function setCount` + export · `beta.js` `setCount(5)` + import |
| ④ | 시술실 `drag` 쓰는 새 줄 | `rooms.js` 새 줄이 `rsDrag` · `drag` 0 |
| ⑤ | 파일 끝 새 최상위 구획 | 1차 멈춤(「new top-level header … to js.top」 · 「add the entries listed for your branch to …split.config.json」 · git status 그대로) → 설정 `js.top` + `js.order` 더함 → `fresh.js` ADDED · `names.js` = dev 판 + `import "./fresh.js";` 한 줄. 같은 설정의 기본 split 은 base 에서 멈춤(= missingOk 가 필요함) |
| ⑥ | CSS 기존 규칙 · 기존 파일 새 규칙 · 새 파일 | 1차 멈춤(「new section header at app.css … 화면 나」) → 설정 더함 → `screen-a.css` · `base.css` MERGED · `screen-b.css` ADDED · `app.css` 끝 `@import "./screen-b.css";` |
| ⑦ | dev 가 나눈 뒤 같은 줄을 고침 | `alpha.js` 충돌 1 · `<<<<<<< dev backend/day/js/alpha.js` 표시 · 세 파일 중 충돌났던 `day.js` 는 unmerged 그대로(글자는 dev 쪽) · 출력 「1 file(s) with conflicts」 |
| ⑧ | 프론트 안 고친 브랜치 | changes 0 · 「nothing to adopt」 · unstaged 0 · unmerged 0 |
| + | 머지를 이미 커밋(통짜를 그대로 받음) | `--mine HEAD^1 --dev HEAD^2` → 결과 = 내 split · `day.js` dev 쪽 · stage 안 함 |
| + | `--dry-run` | git status 그대로 · 「1 file(s) would conflict; nothing was written」 |
| + | 멈춤 | 추적 안 된 `js/stray.js` · 없는 태그 · 이미 모듈 구조인 mine |
| + | `missingOk` 단위 | 없는 안 머리 · 이름 경계 · CSS 표시가 있는 설정 — 기본은 멈춤 · missingOk 는 원래 설정의 출력과 같음 · 새 머리는 missingOk 에서도 멈춤 |

### 실제 크기 시연(scratchpad 클론 `…/scratchpad/demo` · 이 레포의 진짜 통짜)

준비: 클론 브랜치 `devmod` = 이 브랜치 `1256237f` + 이번 도구(dev 역할) · 태그 `front-monolith-last` = `c8100058` ·
가짜 브랜치 `fake` = `c8100058` + 실제 `day.js` · `app.css` 에 ①~⑥(+ `day.css` 다시 빌드 — 실제 브랜치처럼 세 파일 다 고침):
① `ui/pop` `r.bottom + 6` → `+ 8` · ② `ui/tip` 에 `const tipShown = () => tip !== null;` + `board/refresh` `flushRefresh` 첫 줄 `if (tipShown()) hideTip();` · ③ `res/detail-v9` `resHintOff` 에 `rqListBusy = false;`(`res/request` 의 let · setter 없던 것) ·
④ 시술실 `rsEndDrag` 에 `if (cancel && drag === null) drag = null;` · ⑤ 파일 끝 새 최상위 IIFE `/* 시연 새 화면 — adopt 시연용 꼬리 */` · ⑥ `.day-tip` `padding 5px→6px` · 끝에 `.day-board-zones-x` 새 규칙 · 새 머리 `시연 새 화면(adopt 시연)` + `.day-demo-row`.

```
$ git merge devmod
CONFLICT (content): Merge conflict in backend/day/static/day.css
CONFLICT (content): Merge conflict in backend/day/static/day.js
CONFLICT (content): Merge conflict in backend/day/styles/app.css
$ scripts/adopt-front-refactor.sh --dry-run
adopt-front: stopped — nothing was written
  day.js of your branch (HEAD 87780659) could not be split:
    new top-level header at day.js:13597: "시연 새 화면 — adopt 시연용 꼬리" — add {"match": "시연 새 화면 — adopt 시연용 꼬리", "module": "<name>.js"} to js.top in split.config.json
  app.css of your branch (HEAD 87780659) could not be split:
    new section header at app.css:12403: "시연 새 화면(adopt 시연)" — add {"header": "시연 새 화면(adopt 시연)", "file": "<name>.css"} to css.markers (in file order)
  → add the entries listed for your branch to scripts/frontend/split/split.config.json (a new module also goes into js.order in file order · a new CSS file needs css.prefixes) and run this tool again
exit=2
$ (설정에 더함) js.top + {"match": "시연 새 화면", "module": "demo-screen.js"} · js.order 끝 + demo-screen.js · css.markers 끝 + {"header": "시연 새 화면", "file": "demo-screen.css"} · css.prefixes["demo-screen.css"] = ["day-demo"]
$ scripts/adopt-front-refactor.sh
adopt-front: mine HEAD 87780659 · base c8100058 · dev MERGE_HEAD f77d2591
js: 8 file(s) differ between the base split and your split
css: 4 file(s) differ between the base split and your split
  MERGED   backend/day/js/board/refresh.js
  ADDED    backend/day/js/demo-screen.js (4 lines)
  MERGED   backend/day/js/names.js
  MERGED   backend/day/js/res/detail-v9.js
  MERGED   backend/day/js/res/request.js
  MERGED   backend/day/js/room-settings.js
  MERGED   backend/day/js/ui/pop.js
  MERGED   backend/day/js/ui/tip.js
  MERGED   backend/day/styles/app.css
  MERGED   backend/day/styles/base.css
  ADDED    backend/day/styles/demo-screen.css (6 lines)
  MERGED   backend/day/styles/hospital-board.css
monolith files → dev side: backend/day/static/day.js · backend/day/static/day.css rebuilt · backend/day/styles/app.css = 3-way result
ok   build-js
ok   build-js --check
ok   build-css
ok   build-css --check
done — staged backend/day/static/day.js · backend/day/styles/app.css · backend/day/static/day.css (conflict resolved); module changes are unstaged: review git diff, then git add -A && git commit. …
exit=0
```

`git diff`(도구가 바꾼 것 · 발췌): `board/refresh.js` import 에 `hideTip` · `tipShown` + `if (tipShown()) hideTip();` · `names.js` 끝 `import "./demo-screen.js";` ·
`res/detail-v9.js` import `setRqListBusy` + `setRqListBusy(false);` · `res/request.js` `function setRqListBusy(value) { rqListBusy = value; }` + export · `room-settings.js` `if (cancel && rsDrag === null) rsDrag = null;` ·
`ui/pop.js` `+ 8` · `ui/tip.js` `const tipShown …` + export 목록 · `base.css` `padding: 6px 8px` · `hospital-board.css` `.day-board-zones-x` · `app.css` 끝 `@import "./demo-screen.css";`(staged).

확인:

| 무엇 | 결과 |
|---|---|
| `npm run lint` · `format:check` | exit 0 · 「All matched files use Prettier code style!」 |
| `build-js.mjs --check` · `build.mjs --check` | exit 0 |
| 「가짜 브랜치 통짜를 같은 설정으로 `split-front.mjs` 한 출력」 vs 지금 모듈(dev 가 안 움직였으니 같아야 함) | JS 모듈 `diff -r` 같음 · CSS 18파일 전부 같음 |
| `compare-js.mjs <가짜 통짜> <새 생성물>` | 「generated day.js = monolith + explained differences (13655 lines)」 = 수정이 전부 생성물에 있음 |
| `compare-css.mjs <가짜 day.css> <새 day.css>` | `entries 9711 → 9711 · rules 2184 → 2184 · different 0` |
| 수정 글자 grep(생성물) | ①~⑤ 각 1번 · CSS ⑥ 셋 다 있음 |
| `pytest tests/architecture/test_web_rules.py`(클론 · 워크트리 `.venv`) | 26 passed(`names.js` · `@import` 집합 규칙이 도구 결과에서 통과) |

**dev 가 움직인 뒤 같은 가짜 브랜치(실제 크기 충돌)** — 아래 계약 2 예행의 결과(`rerun` = 모듈 + dev2 ⓐ~ⓓ)를 dev 로 삼아 다시:
12 파일 중 `ui/tip.js` 만 CONFLICT 2(dev2 ⓑ `tipOwnerIs` 와 가짜 ② `tipShown` 이 같은 자리 · export 목록 같은 줄) · exit 1 · 세 파일 unmerged 유지.
```
<<<<<<< dev backend/day/js/ui/tip.js
const tipOwnerIs = (el) => tipOwner === el;
=======
const tipShown = () => tip !== null;
>>>>>>> yours backend/day/js/ui/tip.js
```
손으로 둘 다 남기고 → `build-js.sh` · `build-css.sh` → `--check` · lint · format 통과 · 생성물에 dev2 ⓐⓑ + 가짜 ①~⑥ 전부 1번씩.
최종 도구(`--dev` 더한 판)로 처음 시연을 한 번 더: 같은 12 파일 · 빌드 · `--check` 통과 · lint · format 통과 · unmerged 0.

원문 기록: `…/scratchpad/demo-log.txt` · `demo-diff.txt` · `demo2-log.txt` · `demo-final-log.txt`(scratchpad = `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-CENTURION-DAY-day-front-refactor/bd65a2e2-e463-4a37-b924-cb929412f1cf/scratchpad`).

## 계약 2 — 최신 dev 에 다시 돌리기: 예행 + 코디용 절차서

### 예행(scratchpad 클론 · 가짜 dev `dev2` = `c8100058` + ⓐ `ui/pop` `r.top - 6` → `- 8` · ⓑ `ui/tip` 새 함수 `tipOwnerIs` + `res/detail-v9` 에서 부름 · ⓒ `.day-tip--wide` 새 규칙 · ⓓ `backend/day/menu.py` 주석 한 줄 · `day.css` 다시 빌드)

```
$ git merge dev2
CONFLICT (content): Merge conflict in backend/day/static/day.css
CONFLICT (content): Merge conflict in backend/day/styles/app.css
Automatic merge failed; fix conflicts and then commit the result.
        ← day.js 는 충돌 없이 「자동 머지」됐다(아래 발견 1)
$ git checkout --ours -- backend/day/static/day.js backend/day/styles/app.css backend/day/static/day.css && git add (셋)
$ scripts/split-front.sh dev2
  written: ~ res/detail-v9.js · ~ ui/pop.js · ~ ui/tip.js     /  written: ~ base.css
check — 2 section(s) changed in size since the count record (not a failure; …):
  js ui/tip.js§inner:G3 툴팁: statements 10 → 11 (+ tipOwnerIs)
  css base.css: rules 398 → 399 (+ .day-tip--wide)
generated day.js = monolith + explained differences (13644 lines)   (ⓐ~ⓖ 목록 그대로 · setter 17 · rename 19)
entries 9708 → 9708 · rules 2183 → 2183 · declarations 7427 → 7427 · different 0
$ scripts/split-front.sh dev2 --write-counts      # check 목록이 예상한 두 개라 기록 갱신
count record written
$ npm --prefix scripts/frontend run lint          → exit=0
$ npm --prefix scripts/frontend run format:check  → All matched files use Prettier code style!
$ scripts/split-front.sh dev2 --check  (#1 · #2)  → outputs unchanged · explained differences · different 0 · exit=0
$ build-js.mjs --check · build.mjs --check (#1 · #2) → exit=0
$ 돌연변이 대상 글자(closed-dialog) 수 → 1
$ git add -A && git commit   → 8 files: res/detail-v9.js · ui/pop.js · ui/tip.js · base.css · menu.py · day.css · day.js · split.counts.json
```

걸린 자리 · 손이 간 자리: ① 세 파일을 우리 쪽으로 받기(`day.js` 는 충돌 표시조차 없었음 — 발견 1) ② 「check」 목록 확인 → `--write-counts` 한 번. 그 밖에 멈춤 · 손 수정 없음.
dev2 는 새 머리 · 교차 `+=` · `{ drag }` 를 넣지 않았으므로 「멈춤 → 설정」 길은 예행에서 안 탔다(그 길은 계약 1 의 ⑤⑥ · 실제 크기 시연에서 탔다 — 설정 더하는 방식은 같다). 원문 `…/scratchpad/rerun-log.txt`.

### 코디용 절차서 — PR 직전(워크트리 `kknaksss/day-front-refactor` · 커밋된 깨끗한 상태에서)

```sh
git fetch origin
git log --oneline -1 origin/dev                              # c8100058 그대로면 1~6 은 건너뛰어도 된다(지금 그렇다)
# 1. 머지 — 통짜 셋은 충돌하든 「자동 머지」되든 무조건 우리 쪽(HEAD). --ours 는 자동 머지된 day.js 에는 아무 일도 안 하므로 HEAD 에서 꺼낸다(W5 ①)
git merge --no-commit origin/dev
git checkout HEAD -- backend/day/static/day.js backend/day/styles/app.css backend/day/static/day.css
#    통짜 셋 밖 충돌(dev 가 scripts/frontend/** · test_web_rules.py · build.mjs · AGENTS.md 등을 고침)은 여기서 먼저 푼다 — 구조는 우리 쪽 기준(W5 ②)
git diff --name-only --diff-filter=U                     # 비어 있어야 2 로 간다
# 2. 최신 dev 통짜로 다시 나누기 + 빌드 + 관문
scripts/split-front.sh origin/dev
#    멈추면: 출력대로 scripts/frontend/split/split.config.json 에 더함(새 머리 → js.inner/js.top + js.order · 새 CSS 머리 → css.markers + css.prefixes)
#            「dev 에서 고쳐라」(교차 += · ++ · 구조 분해 · 시술실 { drag } · 템플릿 ${} 안 여러 줄 · 화살표 스코프 this/arguments)면 dev PR 이 하나 더 필요 — 머지 중단
#    「check —」 목록(머리 없이 붙은 것 · 새 setter): 하나씩 보고 맞으면
scripts/split-front.sh origin/dev --write-counts
# 3. lint · format(값 쓰는 대입 · 78 반례 · arguments 는 여기서만 드러난다)
npm --prefix scripts/frontend run lint
npm --prefix scripts/frontend run format:check
# 4. 결정성 — 두 번
scripts/split-front.sh origin/dev --check ; scripts/split-front.sh origin/dev --check
node scripts/frontend/build-js.mjs --check && node backend/day/styles/build.mjs --check
node scripts/frontend/build-js.mjs --check && node backend/day/styles/build.mjs --check
# 5. 돌연변이 대상 글자 1번
python3 -c 'print(open("backend/day/static/day.js").read().count("    !dialog._dayChartDiscard &&\n    chartUnsaved(dialog);"))'   # → 1
# 6. 커밋(머지 커밋) → 전체 검사(gentle_check) → push → PR(머지 방식은 「Create a merge commit」 — squash · rebase 금지 · W5 ④)
git add -A && git commit
```

**머지 버튼 직전 · 직후**

```sh
# 직전 — dev 가 다시 돌린 뒤 움직이지 않았는가(움직였으면 위 1~6 을 다시: 발견 1 때문에 GitHub 머지가 dev 의 통짜 수정을 생성물에 조용히 섞을 수 있고, skip-ci 라 막는 것이 없다)
git fetch origin && git merge-base --is-ancestor origin/dev origin/kknaksss/day-front-refactor && echo "dev 그대로 — 머지 가능"
# 직후 — 태그 = 머지 커밋의 첫 부모(통짜가 있던 마지막 dev 커밋 = 우리가 다시 나눈 그 dev)
git fetch origin
M=<PR 머지 커밋 sha>
git rev-parse "$M^1"                                     # = 위에서 다시 나눈 origin/dev 인지 확인
git show "$M^1:backend/day/static/day.js" | head -1      # 생성물 지문 줄이 아니라 통짜 머리여야 한다
git tag -a front-monolith-last "$M^1" -m "마지막 통짜 dev — scripts/adopt-front-refactor.sh 의 기본 base"
git push origin front-monolith-last
```
태그가 없으면 들이는 도구는 「front-monolith-last not found — git fetch --tags …」로 멈춘다(시험). 다른 개발자는 `git fetch --tags` 가 필요할 수 있다(안내문에 넣음).

## 계약 3 — 리눅스 · node 22.15 바이트 확인

scratchpad 사본 `…/scratchpad/linux`(git 클론 · `c8100058` 있음 · 워크트리 변경 그대로) · `memory_pressure` 여유 54% 확인 뒤 컨테이너 **하나 · 한 번**(`--rm` · 끝난 뒤 남은 컨테이너 0):

```
docker run --rm -v <사본>:/w -w /w node:22.15.0 sh -c '…'
node v22.15.0 · npm 10.9.2 · Linux aarch64 · git version 2.39.5
npm --prefix scripts/frontend ci --ignore-scripts           (성공)
build-js --check #1 exit=0     build.mjs --check #1 exit=0
build-js --check #2 exit=0     build.mjs --check #2 exit=0
split-front.sh c8100058 --check exit=0
  outputs unchanged · outputs unchanged
  generated day.js = monolith + explained differences (13643 lines)
  entries 9706 → 9706 · rules 2182 → 2182 · declarations 7426 → 7426 · different 0
f9ea4576bcca049011985551e0c91b2bd7802be602e59ff5e25f22340a2a5542  linux-day.js   (컨테이너에서 새로 묶은 것)
f9ea4576bcca049011985551e0c91b2bd7802be602e59ff5e25f22340a2a5542  backend/day/static/day.js
736cb74fb270bf2348ee84de5c0da72dbd0d821252e836626ad63f933449609f  linux-day.css  (컨테이너에서 새로 빌드한 것)
736cb74fb270bf2348ee84de5c0da72dbd0d821252e836626ad63f933449609f  backend/day/static/day.css
```
워크트리(macOS) 커밋본 sha256 도 같은 두 값. **다른 바이트 0.** 단 아키텍처는 arm64 리눅스다 — CI(x86_64 ubuntu)는 PR 의 CI 로 확인하면 된다(tailwind oxide 바이너리가 아키텍처별로 다르다 · 결과 글자에 영향이 있을 가능성은 낮지만 실측은 arm64 만). 원문 `…/scratchpad/linux-log.txt`.

## 계약 4 — 문서 마감

- `AGENTS.md` 「웹 화면」: 생성물 손 편집 절 바로 아래에 「통짜를 고친 브랜치는 rebase 말고 merge(커밋마다 충돌)」 + 3단계(`git merge --no-commit origin/dev` → `--dry-run` → 실행(멈추면 설정에 더하고 다시) → 충돌 · `git diff` · lint · format → `git add -A` · 커밋) — 5줄. 구조 표 `frontend/` 줄에 「통짜를 고친 브랜치 들이기」.
- `README.md`: 새 절 「통짜를 고친 브랜치 들이기」 — merge 이유 한 줄 · 명령 5줄 · 도구가 하는 일 · `--no-commit` 이유(이미 끝났으면 `--mine HEAD^1 --dev HEAD^2`).
- `docs/development/medikit-htmx-design-guide.md:17`: 한 문장(→ `AGENTS.md`).
- `scripts/frontend/README.md`: `adopt-front-refactor.sh` 항목 · **세 도구 표**(split / adopt / port — 쓰는 때 · 입력 → 출력 · 수명) · split-front 수명 문장 = 「`split-front.sh` 로 dev 를 다시 나눌 일은 PR 뒤 없음 · 나누는 구현은 adopt 가 쓰므로 통짜를 고친 갈라진 브랜치가 다 들어올 때까지 둔다」. `split-front.mjs` 머리 주석도 같은 뜻으로.
- 주석: `ui.html:1` `styles/app.css 토큰` → `styles/tokens.css 토큰` · `theme.dart:1` → `backend/day/styles/tokens.css`(`--ms-*` · `--day-*` 정의 자리 — `tokens.css` 확인) · `reservation_table.dart:14` → `res-board.css .day-res-c--*` · `:37` → `res-detail.css .day-res-dt__head--*` · `:50` → `tokens.css --day-res-*`(각 선택자 · 토큰이 그 파일에 있는 것을 grep 으로 확인). 이 셋은 `scripts/devtools` · `backend/tests` · `.agents` · `*.json` 에서 읽는 곳 0.
- **`partials/kit_page.html:19` 의 `styles/app.css` 는 화면 글자라 그대로 뒀다**(브리프대로 · 지금 그 토큰 블록은 `tokens.css` 에 있으니 글자를 고칠지는 사용자 결정).

### 낡은 문장 전수(`git grep` — `day\.js 하나 · static/day.js 하나 · app\.css 한 파일 · core\.js · styles/app\.css · 통짜 · 옛 방식 · day.js:N` 등)

| 자리 | 처리 | 까닭 |
|---|---|---|
| `backend/day/templates/ui.html:1` | 고침 → `tokens.css` | 토큰은 `tokens.css` |
| `app/lib/ui/theme.dart:1` | 고침 → `tokens.css` | 같음 |
| `app/lib/ui/reservation_table.dart:14 · 37 · 50` | 고침 → `res-board.css` · `res-detail.css` · `tokens.css` | 그 선택자 · 토큰이 있는 파일 |
| `scripts/frontend/README.md` split 수명 문장 · `split/split-front.mjs:13` | 고침 | 구현은 adopt 가 계속 씀 |
| `backend/day/templates/partials/kit_page.html:19` | **둠(화면 글자)** | 브리프 — 사용자 결정 |
| `AGENTS.md:127` 「JS 는 화면이 싣는 `static/day.js` 하나」 | 둠 | 화면이 싣는 파일은 지금도 하나(생성물) |
| `docs/development/medikit-htmx-design-guide.md:10` · `quality-gates.md:53` · `backend/tests/day/web/board_page_fixtures.py:46` · `test_static_assets.py:123` 의 `styles/app.css` | 둠 | 진입 `app.css` 를 가리킴 — 맞음 |
| `scripts/split-front.sh:2 · 4 · 12`(「이 스크립트는 쓸 일이 없다」) | 둠(브리프 allowed_paths 밖) | 뜻도 맞다 — `.sh` 는 dev 를 다시 나누는 진입이라 PR 뒤 쓸 일 없음 · adopt 는 `.mjs` 를 직접 부른다 |
| `scripts/frontend/build-js.mjs:4` 「옛 통짜(IIFE 몸 2칸)」 · `port-generated-edits.mjs:1` 「옛 방식으로 생성물을 직접 고친」 | 둠 | 설계 근거 · 「생성물 직접 고침」을 가리킴 — 맞음 |
| 백엔드 라우터 · 템플릿 · 앱 주석의 `day.js`(48파일 143곳 — 예: `routers/board.py:51` 「`day.js` 가 `X-Day-Error` …」) | 둠 | 화면 JS(싣는 파일)의 이름으로 씀 — 뜻 맞음. 원본 모듈 자리를 가리키는 문장은 없음 |
| `README.md:287` · `AGENTS.md:144-148` · 가이드 `:17` 의 rebase · 「아무 쪽이나 받고 다시 빌드」 | 둠 | 「생성물을 손으로 고친 브랜치」(모듈 구조 뒤) 절차 — 이번 「통짜를 고친 브랜치」와 다른 경우라 따로 둠 |
| `core.js` · `day.js 하나` · `app.css 한 파일` | 0건 | — |

## 계약 5 — 검사(워크트리 · 직렬)

| 무엇 | 결과 |
|---|---|
| JS 시험 전체 1회 `node --test --test-concurrency=2 tests/*.test.mjs` | **281/281**(270 + 새 11) · 82초. 그 뒤 `--dev` 시험을 더해 `adopt-front.test.mjs` 만 다시 1회 **12/12**(전체는 1회만 돌림) |
| 파이썬 `PYTHONPATH=.. uv run pytest -q -p no:xdist -m "not infra" tests/architecture tests/deploy tests/devtools/test_verification_sync.py` | **529 passed** |
| `build-js.mjs --check` · `build.mjs --check` | exit 0 · exit 0 |
| `npm run lint` · `format:check` | exit 0 · 「All matched files use Prettier code style!」 |
| `scripts/split-front.sh c8100058 --check`(관문) | exit 0 · JS · CSS `outputs unchanged` · 「generated day.js = monolith + explained differences (13643 lines)」 · CSS `different 0` — **`missingOk` 를 더해도 출력 그대로** |
| 돌연변이 대상 글자(`closed-dialog`) — 생성물 | 1 |
| `git diff --stat -- backend/day/js backend/day/styles backend/day/static` | **비어 있음(0)** — 모듈 · CSS · 생성물 글자 변화 0 |
| `bash -n scripts/adopt-front-refactor.sh` | exit 0 |
| 화면 pytest(브리프 §8) | 해당 없음 — 화면 · 템플릿 렌더 변화 없음(`ui.html` 은 Jinja 주석 `{#- … #}` 한 줄 · 렌더되지 않음 · `test_web_rules` 26 passed 가 `ui.html` 규칙을 봄). 인라인 스크립트 · 손 CSS 추가 0 |
| `scripts/check.sh` · `test.sh` 전체 · dart format | 돌리지 않음(브리프 — 코디 몫). dart 파일은 주석 글자만 바꿈 |

## 6 — PR 본문 재료: 다른 개발자에게 전할 안내문(7줄)

1. 웹 JS · CSS 원본이 통짜에서 모듈로 바뀌었습니다 — JS 는 `backend/day/js/**`(`static/day.js` 는 Rollup 생성물) · CSS 는 `backend/day/styles/*.css`(진입 `app.css` 는 `@import` 목록).
2. 처음 한 번: `git fetch --tags` · `npm --prefix scripts/frontend ci --ignore-scripts`(node 22.15 이상).
3. 옛 `static/day.js` · `styles/app.css` 를 고친 브랜치는 `git merge --no-commit origin/dev` → `scripts/adopt-front-refactor.sh --dry-run` → `scripts/adopt-front-refactor.sh` 로 들입니다(수정을 모듈에 3-way 로 옮겨 줍니다). GitHub 「Update branch」 · rebase 는 쓰지 마세요 — 이미 했으면 `AGENTS.md` 통짜 절(`--mine … --dev …`)을 보세요.
4. 새 화면 JS 는 `backend/day/js/` 에 새 모듈 + `names.js` 맨 끝 한 줄, 새 CSS 는 `styles/` 에 새 파일 + `app.css` `@import` 맨 끝 한 줄입니다.
5. 다른 모듈의 이름은 `names.js` 에서만 가져오고(직접 import 는 lint 가 막습니다), 다른 모듈의 `let` 은 그 모듈의 `setX(value)` 로 바꿉니다.
6. 원본을 고치면 `scripts/build-js.sh` · `scripts/build-css.sh` 로 생성물을 다시 만들어 함께 커밋합니다(생성물은 손으로 고치지 않습니다 — 고쳤으면 `scripts/port-js-edits.sh`).
7. 막히면 `AGENTS.md` 「웹 화면」 · `README.md` 「통짜를 고친 브랜치 들이기」 · `scripts/frontend/README.md`(도구 표)를 보세요.

## 못 한 것 · pending

- 진짜 최신 dev 로 다시 돌리기: `origin/dev` 가 `c8100058` 에서 안 움직여 할 것이 없었다(움직이면 위 절차서 1~6).
- x86_64 리눅스 바이트: arm64 리눅스(node 22.15)만 확인 — PR CI 로.
- `scripts/check.sh` 전체 · dart format: 코디 몫.

## 발견(고치지 않은 것 · 판단 필요)

1. **git 은 통짜 `day.js` 의 작은 수정을 생성물 `day.js` 에 충돌 없이 섞는다.** 예행에서 `git merge dev2` 가 `day.js` 를 충돌 없이 「자동 머지」했다 — `git merge-file <생성물> <c8100058 통짜> <dev2 통짜>` = 충돌 0, 결과에 dev2 의 `tipOwnerIs` · `r.top - 8` 이 2칸 들여쓰기 그대로 들어감(모듈에는 없음 · 지문 낡음). 영향:
   - 통짜를 고친 브랜치가 그냥 `git merge origin/dev` 하면 세 파일이 다 자동 머지돼 **머지가 끝나 버릴 수 있다** → 문서는 `--no-commit` 으로 썼고, 끝나 버린 경우를 위해 도구에 `--dev` 를 더했다(`--mine HEAD^1 --dev HEAD^2` · 시험).
   - **PR 머지 순간 dev 가 다시 돌린 뒤 움직였으면, GitHub 머지가 dev 의 통짜 수정을 생성물에 조용히 섞을 수 있다**(skip-ci 라 `build-js --check` 도 안 돈다) → 절차서 「머지 버튼 직전」의 `merge-base --is-ancestor` 확인을 꼭.
   - 같은 이유로 PR 뒤에도 dev 에 「통짜를 고친 브랜치」가 일반 머지로 들어오면 생성물만 바뀌고 모듈은 안 바뀐 채 들어올 수 있다 — CI 의 `build-js --check`(skip-ci 가 아닐 때)가 잡는다.
   - **바로잡음(검수 §2)**: pytest 에도 JS 지문 시험이 **있다** — `backend/tests/architecture/test_web_rules.py` `test_생성_JS_는_원본_모듈_지문을_담는다`(2단계 W7). 그러나 그 시험은 생성물 첫 줄의 지문과 모듈 지문만 비교한다.
     scratchpad 클론에서 섞인 상태(`git merge-file <devmod 생성물> <c8100058 통짜> <dev2 통짜>` → 충돌 0 · 생성물 본문만 3줄 바뀜 · 모듈 · 첫 줄 그대로)를 만들어 1회 돌린 결과 **`1 passed` — 잡지 못한다.**
     같은 상태에서 `build-js.mjs --check` 는 「Generated JS differs …」로 실패했다. 즉 `scripts/test.sh` 만 돌리는 사람에게는 안 잡히고, `npm run check` · `scripts/check.sh` · PR CI(`checks.yaml`)에서만 잡힌다. 원문 `…/scratchpad/mixed-log.txt`.
2. 도구 출력의 「→ add the entries … to split.config.json」 대로 사용자가 설정에 더한 항목(새 모듈 · 새 CSS 파일)은 그 머지 커밋에 같이 들어간다 — 그 뒤 split 을 쓸 일이 줄어들수록 설정은 「들이기 전용 기록」이 된다. 지울 때는 `split/` 폴더와 같이.
3. dev 가 나눈 뒤 모듈을 옮기거나 지웠는데 내 브랜치가 그 범위를 고쳤으면 「dev has no such file」 충돌로 내 판 파일 글자 전체를 출력한다(큰 모듈이면 길다) — 드문 경우라 그대로 둠.
4. 내 브랜치가 태그보다 먼저 갈라졌으면 dev 가 그 뒤 더한 머리는 양쪽에서 건너뛰어 그 범위 수정이 「앞 모듈 diff」로 나오고, dev 에서는 다른 모듈에 있어 충돌로 드러난다(조용히 틀리지는 않음). 알림 문구가 「먼저 `git merge front-monolith-last`(통짜끼리 머지)」를 권한다.
5. `split-js.mjs` 가 약 1,000줄(파이썬 1000줄 규칙 대상 아님) — 이번에 `missingOk` 로 +12줄. 갈라진 브랜치가 다 들어온 뒤 `split/` 째 지울 도구라 나누지 않았다.

---

## 추가 지시 02 반영 (검수 WARN W1 · W2 · W3 · W4 · W6 + 절차서 W5 글자)

상태: done · 커밋 없음. 모듈 · CSS · 생성물 글자 변화 0(`git diff --stat 1256237f -- backend/day/js backend/day/styles backend/day/static` 비어 있음).

| # | 파일 | 고친 것 | 확인 |
|---|---|---|---|
| W1 ① | `split/adopt-front.mjs` | 통짜(JS/CSS)가 바뀌었는데 그 종류의 모듈로 갈 변경이 0 이면 `WARNING  <통짜> changed on your branch, but nothing of it reaches <폴더> — the split drops those lines (directive · guard · IIFE wrapper · head comment line) …` + 그 줄들(`git diff --no-index -U0` 의 `@@`/`+`/`-` · 최대 40줄). 적용은 하고 exit **1** | 시험 「W1 ①」: `"use strict"; // 엄격 모드` → changes 0 · WARNING · `+  "use strict"; // 엄격 모드` 줄 · 「redo them by hand (exit 1 …)」 |
| W1 ② | 같음 | base→mine `static/day.css` 가 바뀌었는데 `app.css` 는 안 바뀌었으면 `WARNING  backend/day/static/day.css changed on your branch but backend/day/styles/app.css did not — a hand edit of the generated CSS is lost when it is rebuilt …` + 줄들 · exit 1(값싼 쪽 — 빌드 비교는 안 함) | 시험 「W1 ②」: day.css 만 고친 브랜치 → 「nothing to adopt」 + WARNING + `+.day-x { gap: 1px; }` |
| W2 | `AGENTS.md` 통짜 절 · `README.md` 통짜 절 · `scripts/frontend/README.md` · `scripts/adopt-front-refactor.sh` 주석 · 도구 문구 | ⓐ 판별 「`static/day.js` 첫 줄에 `source-sha256` 이 없으면」 ⓑ 끝난 머지 `--mine <머지 커밋>^1 --dev <머지 커밋>^2` · rebase `--mine <rebase 전 끝 sha(git reflog)> --dev origin/dev` ⓒ 충돌을 손으로 풀었으면 `scripts/build-js.sh && scripts/build-css.sh` ⓓ **「생성물 충돌은 아무 쪽이나 받고 다시 빌드」를 이 브랜치에 쓰지 않는다 — JS 수정이 사라진다** · rebase · GitHub 「Update branch」 금지. 「already has the module structure」 문구에 머지 커밋 · rebase 두 경우 | rebase 복구 실측(아래) |
| W3 | `scripts/frontend/build-js.mjs`(문구만) · `backend/tests/architecture/test_web_rules.py`(문구만) | `--check` 실패 · 지문 시험 실패 문구에 「모듈로 나누기 전(통짜) 브랜치를 머지한 것이면 `scripts/adopt-front-refactor.sh --mine <머지>^1 --dev <머지>^2`」 | 클론의 섞인 상태에서 `build-js --check` 실패 문구에 새 줄이 나옴 · prettier · ruff · `test_web_rules` 26 passed |
| W4 | `split/adopt-front.mjs` | 멈춤 꼬리를 가름 — split 문제가 「new top-level header / new section header / has prefix … not listed」면 「→ new header / prefix lines: add the entries … to split.config.json …」, 그 밖(mine)은 「→ the other lines of your branch cannot be carried into modules as written: fix those lines on your branch (git merge --abort, edit, commit), then merge and run this tool again — do not change split.config.json for them」, base 쪽이 멈추면 「check --last / --base」. 섞여 있으면 둘 다 | 시험 「W4」: 코어에 `const self = this;` → 「this in the arrow scope」 + 「fix those lines on your branch」 · 「add the entries listed」 없음. 기존 ⑤⑥ 시험(새 머리)은 설정 안내 그대로 통과 |
| W6 | `split/adopt-front.mjs` | 「uncommitted change」 문구: stash 권유 뺌 → 「if you already ran this tool, git add -A and run it again (it is idempotent); to start over, git checkout MERGE_HEAD -- backend/day/js backend/day/styles」 | lint · 시험(기존 「stops before writing」 통과) |
| W5 | 이 리포트 「코디용 절차서」 | ① `git checkout --ours` → `git checkout HEAD -- 셋` ② 통짜 셋 밖 충돌을 먼저 푸는 줄 + `git diff --name-only --diff-filter=U` ③ 「1~8」 → 「1~6」 ④ PR 머지 방식 「Create a merge commit」 | 글자만 |
| 안내문 3 | 이 리포트 §6 | 「GitHub 「Update branch」 · rebase 금지 · 이미 했으면 AGENTS.md 통짜 절」 | — |
| 발견 1 | 이 리포트 | pytest 지문 시험이 있다는 사실을 바로잡음 + 섞인 상태에서 **잡지 못함(1 passed)** 실측 | 위 발견 1 |
| 덤 | `split/adopt-front.mjs` | 머지 중이 아닐 때(`--mine … --dev …`)도 끝 줄에 「review git diff, then git add -A && git commit」 | rebase 복구 출력 |

### rebase 복구 실측(scratchpad 클론)

```
$ git rebase devmod    # 통짜를 고친 브랜치(fake 87780659 · 커밋 2개)를 그냥 rebase
CONFLICT (content): Merge conflict in backend/day/static/day.js
CONFLICT (content): Merge conflict in backend/day/styles/app.css
  (충돌 1: 사람이 흔히 하듯 통짜 셋을 upstream 쪽으로 받고 continue)
CONFLICT (content): Merge conflict in backend/day/static/day.css
  (충돌 2: 같음)
Successfully rebased and updated refs/heads/rb.
$ scripts/adopt-front-refactor.sh   # 기본(HEAD)
adopt-front: stopped — nothing was written
  HEAD (9303a241) already has the module structure (its day.js is generated) — nothing to adopt; if you already committed the merge, pass --mine <merge commit>^1 --dev <merge commit>^2; if you rebased onto the module-structure dev, pass --mine <your tip before the rebase (git reflog)> --dev origin/dev
$ git reflog | head -3
9303a241 HEAD@{0}: rebase (finish): returning to refs/heads/rb
9303a241 HEAD@{1}: rebase (start): checkout devmod
87780659 HEAD@{2}: checkout: moving from devmod to rb          ← rebase 전 끝
$ (설정 4항목) ; scripts/adopt-front-refactor.sh --mine 87780659 --dev devmod
  … 12 파일 MERGED/ADDED(처음 시연과 같음) · ok build-js · build-js --check · build-css · build-css --check
done: review git diff, then git add -A && git commit. …
exit=0 · lint exit=0 · format 통과 · 생성물에 가짜 ①~⑥ 전부 1번씩
```
원문 `…/scratchpad/rebase-log.txt`.

### 확인(끝)

| 무엇 | 결과 |
|---|---|
| `adopt-front.test.mjs` | 15/15(12 + W1 ① · W1 ② · W4) |
| JS 전체 1회 `node --test --test-concurrency=2 tests/*.test.mjs` | **285/285** |
| `test_web_rules.py` | 26 passed · ruff check · format 통과 |
| `build-js.mjs --check` · `build.mjs --check` | exit 0 |
| `npm run lint` · `format:check` | exit 0 · 「All matched files use Prettier code style!」 |
| `scripts/split-front.sh c8100058 --check` | exit 0 |
| `git diff --stat 1256237f -- backend/day/js backend/day/styles backend/day/static` | 비어 있음(0) |

이번에 바꾼 파일: `scripts/frontend/split/adopt-front.mjs` · `scripts/frontend/tests/adopt-front.test.mjs` · `scripts/adopt-front-refactor.sh` · `scripts/frontend/build-js.mjs`(문구) · `backend/tests/architecture/test_web_rules.py`(문구) · `AGENTS.md` · `README.md` · `scripts/frontend/README.md` · 이 리포트.

남는 것(코디 · 사용자 판단 — 검수 「알릴 것」 그대로): PR 뒤 `skip-ci` 머지로 통짜 브랜치가 들어오면 생성물에만 수정이 들어가고, pytest 지문 시험으로는 안 잡힌다(위 실측). dev 필수 검사 또는 프론트 PR 에 `skip-ci` 를 쓰지 않는 것은 레포 밖 결정이다.

---

## 추가 지시 03 반영 (생성물 몸 지문 `output-sha256` — node 없이 잡는 장치)

상태: done · 커밋 없음. 원본(모듈 · CSS `*.css`) 글자 변화 0 · 생성물 `static/day.js` · `static/day.css` 는 **첫 줄만** 바뀜(`git diff -U0 1256237f -- backend/day/static` = `@@ -1 +1 @@` 두 개).

| 파일 | 고친 것 |
|---|---|
| `scripts/frontend/build-js.mjs` | `withOutputHash(code)` — Rollup 출력의 첫 줄(배너)을 뺀 나머지 바이트의 sha256 을 배너 끝 ` · output-sha256:<hex> */` 로 붙임. `buildDayJs` 가 돌려주는 `code` 에 적용(첫 줄에는 소스맵 매핑이 없어 길이가 바뀌어도 맵은 그대로). 머리 주석 한 줄 |
| `backend/day/styles/build.mjs` | 배너에 ` · output-sha256:<sha256(result.css)>`(첫 줄 뒤 바이트 = `result.css`) |
| `scripts/frontend/split/compare-js.mjs` | 배너 정규식이 `output-sha256` 을 견디게(`(?: · output-sha256:[0-9a-f]{64})?`) |
| `backend/tests/architecture/test_web_rules.py` | `test_생성물_몸은_빌드_뒤에_바뀌지_않았다[day.js · day.css]` — 첫 줄 뒤 바이트 sha256 == 배너의 `output-sha256`. 실패 문구 「static/<파일> 가 빌드 뒤에 바뀌었다(손 수정 · git 이 통짜 수정을 섞음) — 원본을 고치고 scripts/build-js.sh(build-css.sh), 모듈로 나누기 전(통짜) 브랜치를 머지한 것이면 scripts/adopt-front-refactor.sh --mine <머지>^1 --dev <머지>^2 (AGENTS.md 통짜 절)」. ruff · format · mypy 통과 |
| `docs/development/quality-gates.md` | 지문 설명에 한 문장(몸 지문 — 빌드 뒤 손 수정 · 머지로 섞인 글자를 `test_web_rules.py` 가 node 없이 잡음) |
| `backend/day/static/day.js` · `day.css` | 다시 빌드 — 첫 줄만 |

첫 줄을 다루는 곳 확인: `port-generated-edits.mjs`(배너 줄은 비교에서 뺌 · 원본 지문은 `source-sha256:` 정규식 — 그대로 맞음 · 시험 통과) · `adopt-front.mjs` · `split-js.mjs`(`source-sha256:` 가 있으면 생성물로 봄 — 그대로) · `compare-js.mjs`(고침) · `compare-css.mjs`(주석을 안 봄) · `build-js --check` · `build.mjs --check`(바이트 비교 — 결정적). 고칠 것은 `compare-js` 하나였다.

### 섞인 상태 실측(scratchpad 클론 · 이 판의 도구 · 생성물)

```
$ pytest -k "지문 or 몸" (깨끗한 상태)
3 passed, 25 deselected
# 섞인 상태: git merge-file <생성물 day.js> <c8100058 통짜> <dev2 통짜> → 충돌 0 · 첫 줄 · 모듈 그대로
# 그리고 day.css 몸에 손 수정 한 줄(.day-x{gap:1px})
$ pytest -k "지문 or 몸" (섞인 상태)
E  AssertionError: static/day.js 가 빌드 뒤에 바뀌었다(손 수정 · git 이 통짜 수정을 섞음) — 원본을 고치고 scripts/build-js.sh, 모듈로 나누기 전(통짜) 브랜치를 머지한 것이면 scripts/adopt-front-refactor.sh --mine <머지>^1 --dev <머지>^2 (AGENTS.md 통짜 절)
E  AssertionError: static/day.css 가 빌드 뒤에 바뀌었다(…) — 원본을 고치고 scripts/build-css.sh, …
2 failed, 1 passed           ← 원본 지문 시험(1 passed)은 여전히 못 잡고, 새 몸 지문 시험 둘이 잡는다
```
→ `scripts/test.sh`(pytest)만 돌리는 사람 · 에이전트도 이제 잡힌다. 원문 `…/scratchpad/mixed2-log.txt`.

### 확인

| 무엇 | 결과 |
|---|---|
| `build-js.mjs --check` · `build.mjs --check` 각 2회 | 전부 exit 0 |
| `test_web_rules.py` | 28 passed(26 + 몸 지문 2) |
| `pytest -m "not infra" tests/architecture tests/devtools/test_verification_sync.py` | 416 passed(형식 검증 영수증 그대로) |
| `adopt-front` · `port-generated-edits` · `split-js` · `split-front` 시험 파일 | 47/47 |
| JS 전체 1회(`--test-concurrency=2`) | 285/285 |
| lint · format:check | exit 0 · 「All matched files use Prettier code style!」(`build-js.mjs` 는 prettier 로 다시 씀) |
| `scripts/split-front.sh c8100058 --check` | exit 0 · outputs unchanged · explained differences · CSS different 0 |
| 돌연변이 대상 글자(`closed-dialog`) | 1 |
| `git diff --stat 1256237f -- backend/day/js 'backend/day/styles/*.css'` | 비어 있음 |
| 생성물 diff | 첫 줄만(`@@ -1 +1 @@` × 2) |

주의:
- 계약 3 의 리눅스 sha256(파일 전체)은 첫 줄이 바뀌어 옛 값이 됐다. 몸 바이트는 그대로라(첫 줄 뒤가 같음) 리눅스에서도 같은 `output-sha256` 이 나올 것이지만 컨테이너를 다시 돌리지는 않았다 — PR CI 의 `build-js --check` · `build.mjs --check` 로 확인.
- 두 브랜치가 각자 다시 빌드하면 생성물 첫 줄이 늘 충돌한다(전에도 `source-sha256` 으로 그랬다 — 새 문제 아님). 규칙은 그대로 「생성물 충돌은 다시 빌드」(통짜 브랜치는 adopt).
