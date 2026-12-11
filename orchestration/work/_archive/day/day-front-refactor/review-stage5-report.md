# 리뷰 리포트 — day-front-refactor 5단계(마지막) / code (2026-12-11)

검수 대상: 워크트리 `day-front-refactor` 의 미커밋 변경(base `1256237f`) — `scripts/adopt-front-refactor.sh` · `split/adopt-front.mjs` · `tests/adopt-front.test.mjs` · `missingOk`(common · split-js · split-front) · 문서 4 · 주석 3파일 · fe-stage5-report 의 코디용 절차서.
SoT: `day-front-refactor-fe5-brief.md` §3 1~6 · §5 · §7.
워크트리는 읽기만 했다(merge · 태그 · stash · checkout · 도구 실행 0 — 끝난 뒤 `git status` 시작과 같음). 찔러 보기는 전부 scratchpad 클론에서만 했다:
`…/75ba484a-e720-4d86-9bca-b0f71c90c282/scratchpad/base`(dev 역할 브랜치 `devmod` = `1256237f` + 미커밋 변경 · 태그 `front-monolith-last` = `c8100058`). 로그는 같은 폴더의 `log_*.txt`.
자체 대조 도구 `tools/cmp.mjs` = 「가짜 브랜치 통짜를 지금 설정으로 `splitJs`/`splitCss`(missingOk 끔) 한 결과」와 「도구가 쓴 작업 트리 모듈 · CSS」를 파일마다 글자로 대조한다(dev 가 태그 뒤 안 움직였을 때 같아야 한다).

## 판정: **WARN**

도구가 **코드 수정을 조용히 잃거나 틀린 자리에 넣는 것은 재현되지 않았다**(찔러 본 22경우 — 맞게 들어감 13 · 멈춤 8 · 조용히 버림 2 — 버린 둘은 「손으로 고친 생성물 `day.css`」와 「`"use strict"` 줄 끝 주석」).
절차서를 그대로 밟아 dev 수정을 잃는 길도 재현되지 않았다(가짜 dev 로 한 번 끝까지 · 머지 → 태그 → 그 태그로 들이기까지).
FAIL 이 아닌 이유와 WARN 인 이유: 조용한 손실 두 곳은 금지된 편집 · 주석 한 줄이라 작지만 도구가 알리지 않는다. rebase 해 버린 경우의 길은 문서와 도구 안내에 없다. 그리고 PR 뒤 `skip-ci` 머지로 생성물에만 수정이 들어간 dev 를 막는 장치가 레포 안에 없다(레포 밖 결정 — 아래 「코디가 사용자에게 알릴 것」).

## 1. 들이는 도구 — 찔러 본 시나리오(클론 · 각 1회)

공통: 가짜 브랜치 = `c8100058` 에서 갈라져 통짜를 고침 → `git merge --no-commit devmod` → `scripts/adopt-front-refactor.sh` → 표시 글자 grep + `cmp.mjs`.

| # | 입력 | 기대 | 실제 |
|---|---|---|---|
| a | G16 `r.bottom + 6`→`+ 8` + 같은 커밋에서 `menu.py` · `templates/base.html` 고침 | 맞게 | **맞게** — `ui/pop.js:40` · 파이썬 · 템플릿은 git 머지가 그대로 둠 · cmp 같음 |
| b | 모듈 경계에 걸친 한 덩어리(G3 마지막 리스너 안 줄 + 머리 바로 위 새 줄 + G16 머리 바로 아래 줄) | 맞게 | **맞게** — `ui/tip.js:62` · `:67`(새 줄은 앞 구획) · `ui/pop.js:4` · cmp 같음 |
| b' | CSS 경계에 걸친 한 덩어리(`login.css` 끝 규칙 고침 + 새 규칙 + `res-board.css` 머리 주석 · 첫 규칙) | 맞게 | **맞게** — `login.css:190 · 193` · `res-board.css:2 · 4` · cmp 같음 |
| c | 안 머리 제목 `G13 실시간 경과`→`G13 경과 시계`(+ 그 아래 줄 고침) | 멈춤 → 안내 | **멈춤**(「new section header … add {"match": "G13 경과 시계", …} to js.inner」 · exit 2) → 안내대로 같은 모듈 이름으로 한 줄 더하고 다시 → `ui/elapsed.js` 머리 줄 · 고친 줄 **맞게** |
| d | `const pad` 를 G13 → G2 구획으로 옮김 | 맞게 | **맞게** — `ui/tabs.js:4` + `export { pad, … }` · `ui/elapsed.js` import 에 `pad` · cmp 같음 |
| e | 머리 문서 주석(5줄) 고침 | 맞게 | **맞게** — `header-comment.js:4` |
| f | 가드 줄 고침 | 멈춤 | **멈춤**(「guard statement 1 must be …」) |
| f' | 가드 바로 뒤 새 줄 | 맞게 | **맞게** — `runtime.js:1` · 생성물 70줄(가드 뒤) |
| f0 | `"use strict";` 줄 끝에 주석만 | — | **조용히 버림** — 「js: 0 file(s) differ」 · exit 0 (아래 W1) |
| f3 | `"use strict"; window.fThree = 3;`(같은 줄에 코드) | 멈춤 | **멈춤**(가드 검사에 걸림) |
| g | 꼬리 IIFE 머리 주석 줄 · 첫 줄 · 마지막 줄 고침 | 맞게 | **맞게** — `staff-settings.js:1 · 2 · 309` |
| g3 | 꼬리 `})();` 줄에 주석 | 멈춤 | **멈춤**(「IIFE tail … must be the line "})();" alone」) |
| h | setter 대상 `resInY = 0;`(5441) → `= 1` | setter 로 | **맞게** — `res/detail-stages.js:451 setResInY(1);` |
| i | 시술실 `drag = null;`(12818) 고침 | rename 으로 | **맞게** — `room-settings.js:587 rsDrag = null;` |
| j | 진입 머리 `@font-face` · CSS 구획 경계 앞뒤 | 맞게 | **맞게** — `app.css:23` · `base.css:612 · 620` |
| j0 | 진입 머리 `@source` 줄 고침 | 멈춤 | **멈춤**(「entry line … found 0 times — update css.entryReplace」) — 안내 꼬리 문구는 틀림(W4) |
| k | `day.css`(생성물)만 손으로 고침 | 알림 | **조용히 버림** — 「nothing to adopt」 · day.css 다시 빌드 · exit 0 (W1) |
| l | 브랜치가 `static/day.js` 를 지움 | 멈춤 | **멈춤**(「(mine) has no backend/day/static/day.js」) |
| l2 | 이름 바꿈 `day.js`→`day-old.js` | 멈춤 | **멈춤**(같은 문구 · git 은 dev 생성물을 `day-old.js` 에 섞어 둠 — 사용자가 `git merge --abort`) |
| m | JS 만 고치고 `git merge devmod`(커밋까지) | 조용한 머지 → 복구 | 머지가 **충돌 없이 끝남**(발견 1 재현 · 생성물 601줄에 수정 · 모듈엔 없음) → `--mine HEAD^1 --dev HEAD^2` → **맞게** `ui/pop.js:40` · 생성물 다시 빌드 · 파이썬 그대로 |
| n | 도구 두 번(①쓴 직후 그대로 ②`git add -A` 뒤) | 멈춤/멱등 | ① **멈춤**(「uncommitted change (AM) — commit, stash or remove it first」 · 아무것도 안 씀) ② **멱등** — 다시 적용 · 빌드 통과 · cmp 같음 |
| o | 빌드 전에 멈추는 코드(`const demoSelf = this;`) | 멈춤 | **멈춤**(split 의 「this in the arrow scope … rewrite it in dev」) — 안내 꼬리 문구는 틀림(W4) |
| rb | 두 커밋을 `git rebase devmod` | 문서에 길 | 1번 커밋은 **생성물에 조용히 섞이고** 2번만 충돌. 끝낸 뒤 도구 기본은 「already has the module structure … pass --mine HEAD^1 --dev HEAD^2」(rebase 에는 틀린 안내) → `--mine <rebase 전 sha> --dev devmod` 로 **복구됨**(`pop.js:40` · `setResInY(1)`) — 문서에 없음(W2) |
| after | 머지 · 태그 뒤(아래 §3 의 가짜 PR 머지 `M^1` 태그) 태그보다 먼저 갈라진 브랜치(a·b·e·g·h·i·j)가 dev 와 같은 줄을 고침 | 충돌 표시 | **충돌 4 표시 · exit 1**(note 「forked before front-monolith-last」) · 나머지 8덩어리는 맞게 · 조용한 것 없음 |

빠진 덩어리 수: 「맞게」인 경우마다 가짜 브랜치 통짜 diff 의 모든 덩어리를 표시 글자로 넣어 셌다 — multi 13/13 · jb 4/4 · m 1/1 · rb 2/2 · after(충돌 제외) 8/8. **빠진 덩어리 0.** dev 가 안 움직인 경우는 `cmp.mjs` 로 모듈 · CSS 전부 글자 같음.
`node --test --test-concurrency=2 tests/adopt-front.test.mjs`(워크트리 · 1회): **12/12 pass**.

**도구가 스스로 대조하는가**: 아니다. 3-way 는 `git merge-file` 이라 split 결과끼리의 diff 는 믿을 만하다. 손실이 생길 수 있는 곳은 split 이 버리는 줄(지시문 · 생성물 day.css) 쪽이다 → W1 의 값싼 검사 2개를 권한다.

## 2. 발견 1(통짜 수정이 생성물에 충돌 없이 섞임)의 뒤처리

- **알려 주는 것**: `node scripts/frontend/build-js.mjs --check`(= `npm run check` → `scripts/check.sh` → PR CI `checks.yaml`)가 「Generated JS differs」로 실패한다(m · rb 에서 실측). pytest 에는 JS 지문 시험이 없다(`backend/tests` grep 0). stg 관문도 `checks.yaml` 을 부르므로 잡는다.
  단 그 실패 문구(`scripts/frontend/build-js.mjs:125`)가 권하는 것은 `port-js-edits.sh` 이다. 작은 수정은 그 길로도 옮겨진다(m 상태에서 `port-js-edits.sh --dry-run` → 「601 → ui/pop.js:40 · 1 hunk」). 그러나 setter · rename 줄은 그대로 옮겨져 lint 에서 막힌다. 통짜 브랜치의 정답 길(`adopt --mine HEAD^1 --dev HEAD^2`)은 그 문구에 없다(W3).
- **`--mine HEAD^1 --dev HEAD^2` 복구**: 실측으로 된다(m). 머지 뒤 커밋을 더 쌓았으면 `HEAD^1` 이 아니다 — 문서에 「머지 커밋^1 · ^2」로 쓰는 편이 안전하다.
- **rebase 해 버린 경우**: 문서(AGENTS · README · 가이드)에 길이 없다. 도구의 멈춤 문구도 머지만 가정한다(`adopt-front.mjs:242`). 실측으로 되는 길은 `--mine <rebase 전 끝 sha(reflog · ORIG_HEAD)> --dev origin/dev` 였다(W2).
- **PR 뒤 `skip-ci` 머지**: m 과 같은 모양의 브랜치가 GitHub 에서 충돌 없이(JS 만 고친 경우) `skip-ci` 로 머지되면 → dev 생성물에는 수정이 있고 모듈에는 없다. 배포된 화면은 그 수정을 보인다. 그 뒤 **누구든 다시 빌드하면 그 수정이 조용히 사라지고**, 그 사람의 PR 은 `--check` 를 통과한다. stg 관문은 그 사이 아무도 다시 빌드하지 않았을 때만 잡는다. 레포 안에 이것을 막는 장치는 없다 → 「코디가 사용자에게 알릴 것」 1 · 2.

## 3. 코디용 절차서 — 클론에서 그대로 밟음

가짜 dev `fdev` = `c8100058` + `ui/pop` 줄 고침 · G3 끝 새 줄(JS · 둘 다 생성물에 **자동 머지**됨) + `.day-tip` padding · `@font-face` 줄(CSS) + `menu.py` + `day.css` 다시 빌드.
`pr` = `devmod` 에서 절차서 1~6 그대로: `git merge --no-commit fdev`(충돌: `day.css` · `app.css` · `day.js` 는 자동 머지) → `git checkout --ours -- 셋` → `git add` → `split-front.sh fdev`(exit 0 · written `ui/pop.js` · `ui/tip.js` · `app.css` · `base.css` · check 목록 1 → `--write-counts`) → lint · format(내 가짜 수정의 안 쓰는 변수 · 주석 모양만 걸림 = 절차가 의도대로 잡음) → `--check` · 빌드 `--check` 통과 · 돌연변이 글자 1 → 커밋.
결과: dev 의 5수정 전부 모듈 · CSS · 생성물에(`dev-a → ui/pop.js` · `dev-b → ui/tip.js` · `dev-c → base.css` · `dev-c0 → app.css` · `dev-py → menu.py`). 직전 확인 `git merge-base --is-ancestor fdev pr` → 「머지 가능」.
머지: `dev2 = fdev` 에 `git merge --no-ff pr`(GitHub 「Create a merge commit」 모양) → `M^1 = fdev` · `git show M^1:…/day.js | head -1` = 통짜 머리 → 태그. 그 태그로 §1 「after」 들이기까지 했다.

| 확인 항목 | 결과 |
|---|---|
| `git checkout --ours` 방향 | 머지에서 ours = 지금 브랜치(리팩토링) — 맞다. **단 자동 머지된 `day.js` 에는 아무 일도 안 한다**(충돌 경로가 아니면 index = 섞인 글자를 다시 꺼냄 · 실측 `dev-a` 1건 남음). 바로 뒤 `split-front.sh` 가 세 파일을 다시 쓰므로 결과는 맞다. `git checkout HEAD -- 셋` 이 충돌 · 자동 머지 둘 다에 맞다(W5) |
| `split-front.sh origin/dev` 가 읽는 것 | `git show <ref>:…/day.js` · `app.css` · `day.css`(`scripts/split-front.sh:25-27`) = **dev 의 통짜**. 머지 뒤 작업 트리가 아니다 — 맞다 |
| dev 가 CSS 만 · 파이썬만 고친 경우 | CSS 만: 위 예행의 CSS 쪽이 그 길. 파이썬만: 통짜 셋 변화 없음 → split 출력이 같아 「written」 0 → 그대로 커밋. 잃는 길 없음 |
| dev 가 `scripts/frontend/**` · `test_web_rules.py` · `build.mjs` · 문서를 고친 경우 | 일반 충돌이다. 절차서에 한 줄도 없다 — 충돌 표시가 남은 채 `split-front.sh` 를 돌리면 스크립트가 깨진다(W5) |
| 「머지 버튼 직전」 `merge-base --is-ancestor origin/dev <브랜치>` | 「dev 끝이 우리 브랜치 안에 있다 = 다시 나눈 뒤 dev 가 안 움직였다」 — 뜻이 맞다(push 뒤 `origin/<브랜치>` 로 보는 것도 맞음) |
| 태그 `M^1` | merge commit 이면 첫 부모 = 머지 순간 dev 끝 — 맞다(실측). **squash 여도 `M^1` = 직전 dev 끝이라 맞다.** rebase-merge 이면 틀린다 → 절차서의 `head -1` 확인이 잡는다. 결정 표 「PR 머지 = 일반 머지」와 맞다 |
| 빠진 걸음 | ① 첫 줄 주석 「1~8 은 건너뛰어도」 — 걸음은 1~6(오타) ② 통짜 밖 충돌 처리 ③ 태그 push 뒤 다른 개발자 `git fetch --tags`(안내문 2에 있음) ④ PR 머지 방식 「Create a merge commit」을 명시 |

## 4. `missingOk` 가 기존 동작을 바꾸지 않았는가

- 기본값 출력: 클론에서 `split-front.sh c8100058 --check` 를 `1256237f` 판(별도 worktree)과 이번 판으로 각 1회 → **142줄 글자까지 같음 · 둘 다 exit 0**.
- 코드: 모든 건너뜀은 `missingOk &&`(기본 false) 조건 뒤에 있다 — `common.mjs:121-127` · `split-front.mjs:142` · `split-js.mjs:278 · 489-491 · 501 · 557-559 · 658`. 「새 머리 · 두 번 맞음 · 모호함 · 순서」는 그대로 멈춘다(c · f · g3 · j0 · o 실측).
- `missingOk` 가 mine 쪽에도 걸린다. 그래서 「멈춰야 할 것을 건너뛰는」 자리가 있는지 봤다. 내 브랜치가 구획 머리를 **지우거나** 경계 이름(`openedPayments` 등)을 바꾸면 그 범위는 앞 모듈로 흘러간다. 이때 도구는 「DELETED 모듈 + 앞 모듈 MERGED」를 출력한다. dev 가 그 모듈을 고쳤으면 충돌이 된다(`adopt-front.mjs:295-304`). 코드는 남고 출력에 드러나므로 조용한 손실은 아니다. 다만 모듈 하나가 사라지는 큰 변화라 `--dry-run` 을 보라는 안내가 필요하다 — 참고로만 둔다.

## 5. 문서 · 안내문

- 안내문 7줄 + `AGENTS.md` 만으로 들이는 데 빠진 전제:
  ① 태그 — 안내문 2 「`git fetch --tags`」 있음 · AGENTS 에는 없다(도구가 멈추며 알려 주므로 막히지는 않음).
  ② `npm ci` · node 22.15 — 안내문 2 에 있음 · AGENTS 3단계에는 없다. 도구는 빌드를 부르므로 node_modules 가 필요하다.
  ③ 작업 트리 깨끗 — `git merge` 가 막고, 도구가 앞 경로를 본다(충분).
  ④ `--no-commit` — 있음. 이미 끝난 경우의 `--mine HEAD^1 --dev HEAD^2` 는 README 에만 있고 **AGENTS 에는 없다**(W2).
  ⑤ **충돌을 손으로 푼 뒤 다시 빌드** — AGENTS 3단계(`AGENTS.md:153`)와 README 명령 블록(`README.md:293-299`)에 `scripts/build-js.sh && scripts/build-css.sh` 가 없다. 도구 출력에만 있다(W2).
  ⑥ **rebase 해 버린 경우** — 없음(W2).
  ⑦ 「내 브랜치가 어느 쪽인가」 판별 — `AGENTS.md:144-148`(생성물을 고친 브랜치: 「아무 쪽이나 받고 다시 빌드」) 바로 아래에 통짜 절이 붙어 있다. **통짜 브랜치가 앞 절을 따르면 JS 수정이 전부 사라진다.** 가르는 한 줄이 없다(예: 「내 브랜치의 `static/day.js` 첫 줄에 `source-sha256` 이 없으면 통짜 브랜치」)(W2).
- 낡은 문장: `git grep -E "core\.js|prettier\.config"` → 시험 고정본(`tests/split-fixture.mjs` · `split-js.test.mjs` — 가짜 모듈 이름)뿐 · `prettier.config.mjs` 파일 없음 · 0건. `static/day.js|styles/app.css` 를 문서 · `.agents` 에서 「생성물 · 통짜 · 진입 · 싣는」 뜻 밖으로 쓰는 곳 0. 워커의 표에 빠진 것 없음.
- 주석만 고쳤다는 3파일: `git diff` 로 확인 — `ui.html:1` 은 `{#- … #}` Jinja 주석 안 · `theme.dart:1` `//` · `reservation_table.dart:14 · 37 · 50` `///`·`//`. **주석만이 맞다.**

## 6. 범위

- `git diff --stat 1256237f -- backend/day/js backend/day/styles backend/day/static` = **비어 있음**(모듈 · CSS · 생성물 글자 변화 0).
- 바뀐 파일 13개 모두 fe5-brief §5 allowed_paths 안. `scripts/devtools/` · `.agents/` · `.github/` · `deploy/` · 파이썬 앱 코드 · 화면 글자 변화 0. `kit_page.html:19` 그대로(브리프대로).
- review-stage4 §6-10 위험 7개: 1 W1 장치(`eslint.config.mjs:30` · `test_web_rules.py:127`) 있음 · 2 · 3 · 4 절차서 3~5에 있음 · 5 adopt 가 setter · rename 을 자동으로 함(h · i 실측) · 6 `backend/day/js/.prettierrc.json` 있음 · 7 리눅스 arm64 + `--check` 두 번(x86_64 는 PR CI). **전부 반영됨.**

## FAIL

없음.

## WARN

**W1. 도구가 알리지 않고 버리는 수정 두 가지 — 「적용할 것 0」인데 통짜는 바뀌었다**
- (k) 브랜치가 생성물 `static/day.css` 만 손으로 고쳤으면 「nothing to adopt — your branch did not change day.js or app.css」 · exit 0 이다. day.css 는 다시 빌드되어 그 수정이 사라진다(`adopt-front.mjs:259-261` · `:458-461`).
- (f0) `"use strict";` 줄 끝의 주석은 지시문 줄째 drop 된다(`split-js.mjs:366-374` — AST span 만 보고 줄 글자는 안 본다). 그래서 「js: 0 file(s) differ」 · exit 0 이다. 같은 줄의 코드는 멈추므로(f3) 주석만이다.
- 근거: fe5-brief §3-1 ⓖ(「무엇을 어느 파일에 적용했는지」 출력) · 검수 체크리스트 「조용히 통과하는 자리」.
- 고칠 방향: ① `touched[kind]` 인데 그 kind 의 changes 가 0 이면 「통짜가 바뀌었는데 모듈로 갈 것이 없음 — split 이 버리는 줄(지시문 · 래퍼)만 고쳤다」 경고 ② base→mine 사이 `static/day.css` 가 바뀌었는데 `app.css` 는 안 바뀌었으면 「day.css 손 수정은 버려진다 — app.css 쪽으로 옮겨라」 경고. 둘 다 몇 줄이다.

**W2. 문서에 없는 길 — rebase 해 버린 경우 · 이미 끝난 머지(AGENTS) · 충돌 뒤 다시 빌드 · 두 절의 판별**
- `AGENTS.md:149-153` · `README.md:289-301` · 도구 멈춤 문구 `adopt-front.mjs:242`.
- 실측: rebase 를 하면 커밋 일부가 생성물에 조용히 섞인다(rb). 복구는 `--mine <rebase 전 끝> --dev origin/dev` 로 된다. 그런데 문서와 도구 문구는 `HEAD^1/HEAD^2` 만 말한다.
- 고칠 방향: AGENTS 통짜 절에 세 줄을 더한다. ⓐ 판별: 「내 `static/day.js` 첫 줄에 `source-sha256` 이 없으면 이 절」 ⓑ 「머지가 이미 끝났으면 `--mine <머지>^1 --dev <머지>^2` · rebase 했으면 `--mine <rebase 전 sha(git reflog)> --dev origin/dev`」 ⓒ 3단계에 「충돌을 풀었으면 `scripts/build-js.sh && scripts/build-css.sh`」. 도구의 「already has the module structure」 문구에도 rebase 경우를 한 마디 더한다.

**W3. `build-js --check` 실패 문구가 통짜 브랜치를 `port-js-edits` 로 보낸다**
- `scripts/frontend/build-js.mjs:125`. 조용히 머지된 통짜 브랜치(m · rb)가 CI 에서 처음 보는 문구다. port 로도 작은 수정은 옮겨지지만, setter · rename 줄과 새 구획은 못 옮긴다.
- 이 파일은 이번 단계 allowed_paths 밖이다 → 코디 판단. 고칠 방향: 「모듈로 나누기 전 브랜치면 `scripts/adopt-front-refactor.sh --mine <머지>^1 --dev <머지>^2`」 한 줄.

**W4. 도구 멈춤의 꼬리 안내가 늘 「split.config.json 에 더하라」다**
- `adopt-front.mjs:273-277`. 설정으로 풀 수 없는 멈춤에도 같은 문구가 붙는다 — 가드 줄(f) · `this`(o — split 문구는 「rewrite it in dev」라 들이는 사람에게는 「내 브랜치에서」) · 진입 `@source` 줄(j0 — `entryReplace` 를 고치면 base 쪽 split 이 깨진다). 사람과 AI 가 설정을 엉뚱하게 고칠 수 있다.
- 고칠 방향: 멈춤 문구에 「new … header / prefix」가 있을 때만 설정 안내를 붙이고, 나머지에는 「내 브랜치에서 그 줄을 고쳐 커밋하고 다시」를 붙인다.

**W5. 절차서(fe-stage5-report 「PR 직전」)의 작은 틈**
- ① `git checkout --ours` 는 자동 머지된 `day.js` 에는 아무 일도 안 한다(실측). 지금은 `split-front.sh` 가 덮어서 결과가 맞지만, 그 걸음을 건너뛰는 갈래(멈춤 → 중단 판단 전)에서는 섞인 글자가 남는다. `git checkout HEAD -- 셋` 으로 바꾸기를 권한다.
- ② 통짜 셋 밖 충돌(dev 가 `scripts/frontend/**` · `test_web_rules.py` · `build.mjs` · `AGENTS.md` 를 고침)을 다루는 줄이 없다. 「그 충돌을 먼저 풀고(구조는 우리 쪽 기준) 그 뒤 `split-front.sh`」 한 줄을 더한다.
- ③ 「1~8」 → 「1~6」.
- ④ PR 머지 방식 「Create a merge commit」을 명시한다.
- 레포 문서가 아니라 리포트 안의 절차서라 코디가 밟을 때 바로잡으면 된다.

**W6(작음). 중단 · 재실행 안내**
- 도구는 신호 처리가 없다. 빌드 중 Ctrl-C 나 빌드 실패 뒤에는 모듈이 쓰인 채 unstaged 로 남는다. 다시 돌리면 「uncommitted change — commit, **stash** or remove it first」로 멈춘다(n①). 머지 중 stash 는 권할 길이 아니다.
- 실측: `git add -A` 뒤 다시 돌리면 멱등이다(n②). 고칠 방향: 문구를 「이 도구를 이미 돌렸으면 `git add -A` 뒤 다시(멱등) · 처음부터면 `git checkout MERGE_HEAD -- backend/day/js backend/day/styles`」로.

## 코디가 사용자에게 알릴 것

1. **dev 브랜치 보호 · `skip-ci`**: PR 뒤 통짜를 고친 브랜치가 `skip-ci` 로 머지되면(GitHub 에서 JS 만 고친 브랜치는 충돌 없이 머지 가능 — 발견 1 · 실측 m) 생성물에만 수정이 들어간다. 다음에 누가 다시 빌드하면 그 수정은 조용히 사라진다. 막는 것은 레포 밖 설정뿐이다. ⓐ dev 대상 PR 에 「DAY checks」 필수 검사 ⓑ 리팩토링 뒤 한동안 `skip-ci` 라벨을 프론트(`backend/day/static` · `styles` · `js`)를 건드린 PR 에 쓰지 않기 — 둘 중 무엇을 할지는 사용자 결정. (보조 장치로 `deploy-dev` 에 `build-js --check` 한 줄을 두는 길도 있다 — 레포 변경이라 별도 발주.)
2. **다른 개발자(taewoo · 사용자 본인 · 그쪽 AI 에이전트)에게**: 「`git merge origin/dev` 를 그냥 하지 말고 `--no-commit`. GitHub 「Update branch」 · rebase 금지. 이미 했으면 `adopt-front-refactor.sh --mine … --dev …`」 — 안내문 3 에 rebase 금지 · 이미 했을 때를 한 마디 더한다. 「생성물 충돌은 아무 쪽이나 받고 다시 빌드」(AGENTS 의 다른 절)를 통짜 브랜치에 쓰면 JS 수정이 전부 사라진다는 것도.
3. **PR 머지 방식**: 「Create a merge commit」(결정 표대로). squash 도 태그 `M^1` 은 맞지만, rebase-merge 는 태그 자리가 틀린다. 머지 직후 태그 push 를 잊으면 모든 들이기가 「tag not found」로 멈춘다.
4. **PR 직전 dev 가 움직였으면** 절차서를 W5 ①②를 반영해 밟는다. 「머지 버튼 직전」 확인은 꼭 한다(움직였는데 머지하면 dev 의 통짜 수정이 생성물에만 섞인다 — 2의 모양).
5. `split.config.json` 은 PR 뒤 들이는 사람들이 항목을 더하는 공유 파일이 된다. 서로 다른 브랜치가 끝에 항목을 더하면 일반 JSON 충돌이 난다(조용하지 않음). CI 는 이 파일을 읽지 않는다(`split-front --check` 는 CI 밖) — 지울 때는 `split/` 째.

## 직원이 실물에서 만날 자리

없음 — 이번 단계는 도구 · 문서 · 주석만이고 모듈 · CSS · 생성물 글자 변화가 0 이다.
간접 위험은 「알릴 것」1 하나다: 다른 개발자의 화면 수정이 배포된 뒤 다음 빌드에서 조용히 사라져, 직원 화면에서 고쳐졌던 동작이 되돌아가는 것.

## 참고(기존 부채 · 범위 밖)

- review-stage4 W2(값 쓰는 대입의 괄호)는 이번 검수 범위가 아니어서 다시 보지 않았다.
- 리눅스 x86_64 바이트 확인은 PR CI 로 한다(워커 리포트대로 arm64 만 실측).
- 이 검수에서 돌린 것: 클론에서 도구 22회 · `split-front --check` 2회 · lint · format 각 1회 · 빌드 `--check`. 워크트리에서는 `adopt-front.test.mjs` 1회. 전부 한 번에 하나씩 돌렸다. JS 시험 전체 · pytest · `check.sh` · docker 는 돌리지 않았다.
