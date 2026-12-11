# 리뷰 리포트 — day-front-refactor 4단계 / code (2026-12-11)

검수 대상: 워크트리 `day-front-refactor` 미커밋 변경(base `0f5336fa`). 리포 파일은 고치지 않았다. 실험은 전부 scratchpad 사본에서 했다
(`/private/tmp/claude-501/-Users-kknaks-orca-workspaces-CENTURION-DAY-day-front-refactor/7b52d713-cd2c-4213-be25-976f41cb64af/scratchpad/` —
`r/`(scripts/frontend 사본 + `node_modules` 심볼릭 링크), `v/`(가짜 통짜 21개), `o/`(나눈 출력 · 번들), `pt/`(되돌려 붙이기 사본)).
하네스 `r/scripts/frontend/h.mjs`는 통짜를 `splitJs`로 나누고 → 쓰고 → `buildDayJs` → `compareBundle` → eslint(recommended · module)까지 돈다.

돌린 것(한 번에 하나씩): `node --test --test-concurrency=2 tests/split-js.test.mjs tests/split-front.test.mjs tests/port-generated-edits.test.mjs`는 **29/29**,
`npm run format:check`는 「All matched files use Prettier code style!」, `npm run lint`는 exit 0. 사본에서는 시나리오 하네스 21회, 되돌려 붙이기 6회, Rollup 1회를 돌렸다.
기준선: 하네스로 통짜 `c8100058`을 다시 나눈 결과가 워크트리 `backend/day/js/**`와 `diff -r` 0이고, 번들은 커밋한 `static/day.js`와 `cmp` 같음, 관문 EQUAL, lint 0.

## 판정: WARN

동작이 달라지는 자리는 찾지 못했다(허용한 가드 범위 하나뿐). 오늘 dev 통짜에 다시 돌릴 때 조용히 틀리는 경로도 재현되지 않았다 — 찔러 본 21개는 전부 「맞게 변환」이거나 「멈춤(split · build · lint)」으로 끝났다.
WARN 의 이유는 두 가지다. 하나는 **마지막 PR 뒤**(통짜가 없어져 관문이 사라진 뒤) `names.js` 규칙을 지키는 장치가 없다는 것이고(W1 — 조용히 실행 순서가 바뀌는 것을 재현했다), 다른 하나는 다시 돌릴 때 시끄럽게 막히는 거친 자리 몇 개다(W2~W4).

## FAIL

없음.

## WARN

**W1. 「모듈끼리 직접 import 금지 · `names.js`는 `export * from`/`import`만 둔다」를 마지막 PR 뒤 지키는 장치가 없다 — 실행 순서가 조용히 바뀌는 것을 재현했다**
- 지금 이 규칙을 지키는 것은 `split-js.mjs:134-170 checkModules`와 생성물 대조 관문뿐이다. 둘 다 통짜가 있어야 돈다. `eslint.config.mjs`에는 import 제한 규칙이 없고, `backend/tests`에서 `names.js`를 찾으면 0건이다.
  `build-js.mjs:96-101`의 순환 경고 검사는 「뒤 모듈도 `names.js`를 import 할 때」만 걸린다(A→B→names→A 는 ids 4개라 실패한다).
- 재현(사본 `o/di`): `ui/tip.js` 맨 위에 `import { syncPick as _sp } from "../board/doctor-call.js";`를 넣었다(`doctor-call.js`는 import 가 0개인 모듈이다). 결과는 build ok · 경고 0 · lint 0 이었고, **「── 의사 호출 창」 구획이 생성물 1132줄에서 499줄(G3 툴팁 앞)로 옮겨졌다.** 리스너 등록 순서가 바뀐 것이다.
  지금 import 가 0개인 모듈은 `runtime` · `dom-helpers` · `board/doctor-call` · `ui/clear` · `shared/phone` · 꼬리 3개다.
- `names.js` · `index.js`에 주석이나 코드를 넣으면 생성물 맨 끝(`})();` 앞)으로 간다(워커 발견 1). 주석은 무해하지만 코드는 「맨 끝에 실행」으로 조용히 들어간다.
- 근거: fe4-brief §2-2(실행 순서 = 통짜 순서) · AGENTS.md 「경계는 `tests/architecture/`가 지킨다. 문서로만 두지 않는다」.
- 고칠 방향: ① eslint `backend/day/js/**`에 `no-restricted-imports` `patterns: [{ regex: "^(?!(?:\\./|(?:\\.\\./)+)names\\.js$)" }]`를 두고 `names.js` · `index.js`는 제외한다. eslint 10.15 에서 `"../names.js"` · `"./names.js"`는 통과, `"../board/doctor-call.js"` · `import "./x.js"`는 오류가 나는 것을 확인했다. ② `build-js.mjs`(또는 `test_web_rules.py`)에서 `names.js`는 `export * from "./…"`/`import "./…"` 줄만, `index.js`는 `import "./names.js";` 한 줄만 있는지 글자로 확인한다(주석도 거부). 마지막 PR 전에 넣기를 권한다.

**W2. 「대입값을 쓰는 자리」 setter 변환이 Prettier 모양이 아닌 글자를 낸다 — 다시 돌린 뒤 `format:check`가 실패한다(조용히 틀리지는 않음)**
- `split-js.mjs`의 setter 호출 변환 else 갈래(`edit(assign.range[0], …, "setX(")` + `)`)는 대입을 싸고 있던 괄호를 그대로 둔다.
- 재현(`v/b1`): `if ((resInY = Math.random())) …`는 `if ((setResInY(Math.random()))) …`가 된다. setter 는 `return (resInY = value);`로 맞게 나오고, 관문 EQUAL · lint 0 이다. 그런데 `prettier --print-width 78 --check`는 실패하고, Prettier 가 원하는 모양은 `if (setResInY(Math.random()))`이다.
  `demoZ = resInY = 5` → `demoZ = setResInY(5)`(`v/b2`)는 문제가 없다. 오늘 이런 자리는 0곳이다.
- 근거: fe4-brief §2-4(`prettier --check` 바꿀 것 0) · §2-7.
- 고칠 방향: 대입 바로 바깥이 `(`…`)`이고 그 괄호가 대입만 싸고 있으면, 화살표 갈래처럼 바깥 괄호를 호출 괄호로 쓴다(`(x = e)` → `setX(e)`). 시험 하나를 더한다.

**W3. `printWidth: 78` 설정을 편집기나 `npx prettier`가 찾지 못한다**
- `prettier.config.mjs`는 `scripts/frontend/`에 있어 `backend/day/js`의 조상 폴더가 아니다. `prettier --find-config-path backend/day/js/res/board.js` → `Can not find configure file`(exit 1). `format:check`만 `--config`로 그 파일을 쓴다.
- override 자체는 동작한다. 사본에서 80자 줄은 `--config`를 주면 경고, 안 주면 통과하는 것을 확인했다.
- 영향: 편집기의 「저장할 때 Prettier」는 80으로 고치고 `format:check`는 실패한다. 시끄럽게 막히므로 개발자가 헤맬 자리다.
- 고칠 방향: 저장소 루트에 같은 override 를 두거나 `backend/day/js/.prettierrc.json`(점 파일이라 지문 대상 밖)에 `{ "printWidth": 78 }`를 둔다. 아니면 `quality-gates.md`에 「편집기는 `scripts/frontend/prettier.config.mjs`를 지정」 한 줄을 둔다.

**W4. 코어 · 꼬리 최상위(화살표 스코프)의 `arguments`는 split 과 관문을 통과하고 lint 에서만 잡힌다**
- 래퍼가 화살표 IIFE 에서 `function` 으로 바뀌어 최상위 `this`(window → undefined)와 `arguments`(전역 참조 → 래퍼의 arguments)는 뜻이 달라진다. 지금 통짜에서는 0건이다(AST: `this` · `arguments` · `new.target`을 화살표 스코프에서 찾음).
- 재현: `v/d1`(`const demoSelf = this;`)은 Rollup `THIS_IS_UNDEFINED` 경고로 **빌드가 실패한다**(경고 = 실패라 OK). `v/d2`(`const demoArgs = () => arguments.length;`)는 split ok · 관문 EQUAL 이고, `no-undef` lint 에서만 잡힌다.
  `split-front.sh`만 보면 초록이지만 `npm run lint`가 막으므로 조용하지는 않다.
- 고칠 방향(값싼 것): `split-js.mjs` 1단계에서 화살표 스코프의 `ThisExpression` · `arguments`를 「멈춤」에 더한다(검수 §6-1 검사기와 같은 모양).

## 「설명되는 차이」가 동작을 안 바꾸는가 (브리프 §6-1)

| 차이 | 확인 | 결론 |
|---|---|---|
| ⓑ strict · 가드 | 생성물 62~68줄: `(function () {` 다음 줄이 `  'use strict';`이므로 래퍼 함수 몸의 첫 문장, 즉 지시문 자리다. 가드 두 줄은 그 뒤(66 · 67)이고 글자는 통짜 65 · 66과 같다(`return` · `setAttribute` 같은 뜻). 코어는 통짜에서도 `"use strict"`였다. 래퍼가 화살표 → function 으로 바뀐 것: 통짜 IIFE 4개의 화살표 스코프에서 `this` · `arguments` · `new.target`은 0건이다(사본 `thischeck.mjs`). | 같음 |
| ⓒ 꼬리가 한 스코프 + 엄격 | 표본 재확인: 선언 없는 전역 쓰기 0 · 블록 안 함수 선언 0 · `delete 이름` 0 · `with` 0 · 8진 리터럴 0(`strict.mjs`). **가려짐**: `split-js.mjs`가 `globalScope.through` 이름이 어느 모듈의 최상위 이름과 같으면 멈춘다(「global X would be captured」). `v/f2`(원내 현황 꼬리에서 `typeof openPop`)로 멈추는 것을 확인했고, 실제 통짜에서는 0건(split 통과). 통짜의 전역 참조는 49개 이름이다. | 같음 |
| ⓒ' 꼬리 머리 주석 8줄 +2칸 | 주석 줄의 앞 공백뿐이다. | 같음 |
| ⓓ rename 19줄 | 통짜 꼬리(12234~13281)에서 `drag` · `leaveAction`을 단어로 전부 찾으면 19곳이고, 앞 글자는 전부 공백이나 `(`다(`.drag` · `"drag"` · `-drag` · 키 · 줄임 속성 0). 리포트 19줄과 줄 번호까지 같다. 결과 `room-settings.js`에 옛 이름은 0이다. 스크립트는 eslint-scope 바인딩 단위로 바꾸며 줄임 속성 · `ExportSpecifier`면 멈춘다: `v/h1`(`({ drag })`)은 멈춤, `v/h2`(`{ drag: drag, k: "drag" }` · `o.drag`)는 값 쪽만 `rsDrag`이고 키 · 문자열 · 속성은 그대로다. | 같음 |
| ⓔ setter 17 · 호출 28줄 | 26자리는 전부 `ExpressionStatement`의 `x = e`다(`--list`에 「value used」 0). 나머지 2줄은 `setResDrag({ … })`의 닫는 줄과 `setResNoticeKeep(⏎ … ,⏎)`의 닫는 줄이다. 평가 순서: `x = e`(x 참조는 부작용 없음 → e → 대입)와 `setX(e)`(e → 대입)는 같다. 복합 대입 · 증감 · 구조 분해 · `for…of` · `\|\|=`는 멈춘다(`v/a1~a6`). **TDZ**: 26곳 전부 리스너나 함수 안이라 읽는 순간에 setter 가 불리지 않는다. 스크립트의 TDZ 검사는 쓰기에도 걸린다(`isWrite` 분기 앞). setter 는 함수 선언이라 끌어올려지고, 넣은 자리(선언 바로 뒤)는 둘레 문장의 뜻을 바꾸지 않는다. `let`만 대상이고(`kind !== "let"` → 멈춤) 함수 최상위 `let`이라 블록 안에 들어갈 수 없다. 가려짐: `v/c1`(매개변수 `resInY` · 지역 `let resSide`에 대입)은 바꾸지 않았다(eslint-scope 해석). | 같음 |
| ⓕ 모듈 사이 빈 줄 4 | 빈 줄 수뿐이다. | 같음 |
| ⓖ 템플릿 `${}` 식 5줄 | 통짜 2875~2879를 읽었다. 5줄 모두 바깥 템플릿 `${rows …}` 식(코드) 안에서 시작하고 앞 공백은 코드 공백이다(2877의 안쪽 템플릿은 한 줄에서 열리고 닫힌다 · 2879는 `.join(", ")}` 뒤에 글자 `)`). 판별: 중첩 템플릿 글자 줄(`v/g1`) · 여러 줄 문자열(`v/g2`)은 멈추고, 한 줄 중첩 템플릿(`v/g3`)은 ⓖ로 맞게 변환하며 관문도 EQUAL 이다. | 같음 |
| 머리 문서 · import 줄 · 배너 | 기대 생성물은 배너의 머리 문서 62줄까지 글자로 대조한다(첫 줄 지문 해시만 빼고 · `compare-js.mjs:29-31`). import 줄은 Rollup 이 지우고, 남는다면 관문이 잡는다. | 코드 차이를 만들 수 없음 |

관문의 범위 주의: 기대 생성물은 rename · setter 를 **같은 함수(`splitJs`)가 같은 편집으로** 만든다(`split-js.mjs`의 `applyEdits`를 `src`와 `exp` 둘 다에 쓴다). 그러니 관문은 「편집이 옳은가」는 보증하지 않는다 — 그 몫은 위 표의 직접 대조와 스크립트의 멈춤 검사다.
줄이 빠지는 일은 관문으로 잡히지 않지만, 모든 줄이 drop · doc · 경계 빈 줄 · 모듈 중 하나로 셈 되고 나머지는 「not assigned」로 멈추므로 막힌다.

## 실행 순서 (§6-2)

- 기대 생성물은 **통짜에서** 만든다. `expectedModules`는 통짜 줄(`lines[n-1]` + 편집)을 `order`대로 잇는데, `order`는 통짜를 위에서부터 훑은 순서다. 모듈마다 이어진 범위 하나이고 떨어지면 멈추므로 결국 통짜 줄 순서와 같다.
  번들 순서는 `names.js`를 따른다. 그래서 `names.js` 순서가 틀리거나 직접 import 로 끌려오면 관문이 다르다고 잡는다(통짜가 있는 동안).
- `names.js`의 주석 · 코드: 생성물 끝으로 간다. 통짜가 있는 동안은 관문이 잡고, 마지막 PR 뒤에는 잡지 않는다 → W1.

## 관문이 놓칠 수 있는 것 (§6-3)

- 빠진 import: 같은 이름의 최상위 선언이 다른 모듈에 있으면 Rollup 이 선언 쪽을 `$1`로 바꾼다. 이것은 관문(글자 다름)이 잡고, `checkModules`(내보낸 이름을 import 없이 씀)와 lint `no-undef`도 잡는다.
  **세 가지 모두 통과하는 틈**: 빠진 이름이 브라우저 전역 이름과 같으면 `no-undef`가 침묵한다. 지금 최상위 이름 가운데 `globals.browser`와 겹치는 것은 `staff-settings.js`의 `opener` 하나다. 마지막 PR 뒤 누군가 다른 모듈에서 import 없이 `opener`를 쓰면 `window.opener`를 읽는다(Rollup 이 이름을 다시 지어 뜻은 일관되게 유지하므로 오류가 나지 않는다). 일반 ES 모듈의 함정이라 참고로만 둔다.
- 안 쓰는 import · 가져온 이름에 대입: `checkModules`와 lint(`no-unused-vars` · `no-import-assign`)가 잡는다. 틀린 모듈에서 온 이름: `names.js`를 거치므로 「틀린 모듈」은 있을 수 없다(최상위 이름은 하나뿐 — 겹침이면 멈춤).

## 찔러 본 시나리오 (§6-4 · 사본 · 각 1회)

| # | 입력(가짜 통짜) | 기대 | 실제 |
|---|---|---|---|
| a1 | boot 리스너 안 `resInY += 1` | 멈춤 | 멈춤 「only `resInY = value` can become a setter call」 |
| a2 | `resInY++` | 멈춤 | 멈춤 |
| a3 | `[resInY, resCatsX] = [1, 2]` | 멈춤 | 멈춤(두 이름 모두) |
| a4 | `({ y: resInY } = e)` | 멈춤 | 멈춤 |
| a5 | `for (resInY of [1])` | 멈춤 | 멈춤 |
| a6 | `resInY \|\|= 1` | 멈춤 | 멈춤 |
| b1 | `if ((resInY = Math.random()))` | setter 가 값을 돌려줌 | 맞게 변환(`return (resInY = value)`) · 관문 EQUAL · **`format:check` 실패(W2)** |
| b2 | `demoZ = resInY = 5` | 값을 돌려줌 | 맞게 변환 `demoZ = setResInY(5)` |
| c1 | 매개변수 `resInY = 3` · 지역 `let resSide; resSide = 2` | 안 바꿈 | 맞게(그대로 · setter 17개 그대로) |
| d1 | 코어 최상위 `this` | 멈춤 | 빌드 실패 `THIS_IS_UNDEFINED`(멈춤) |
| d2 | 코어 최상위 화살표 안 `arguments` | 멈춤 | split · 관문 통과, **lint `no-undef`에서만** 멈춤(W4) |
| d3 | 코어 최상위 `var` · `label:` | 맞게 | 맞게(관문 EQUAL · lint 0) |
| d4 | 최상위 `await` | 멈춤 | 통짜가 script 로 파싱되지 않아 「parse failed」(통짜 자체가 잘못된 코드) |
| e1 | 앞 모듈(`ui/tip`) 최상위에서 뒤 모듈 `let resFilter` 읽기 | 멈춤 | 멈춤 「reads resFilter of the later module … (TDZ)」 |
| e2 | 같은 것을 즉시 실행 함수 안에서 | — | 통과. 통짜에서도 같은 TDZ 오류라 동작이 같다(회귀 아님) |
| f1 | 시술실 꼬리 함수 안 지역 `const runtime` | 통과(과하게 멈추지 않음) | 맞게 |
| f2 | 원내 현황 꼬리 최상위 `typeof openPop` | 멈춤 | 멈춤 「global openPop would be captured」 |
| g1 | `${}` 안 중첩 템플릿 글자 줄 | 멈춤 | 멈춤 |
| g2 | `${}` 안 여러 줄 문자열 | 멈춤 | 멈춤 |
| g3 | `${}` 안 한 줄 중첩 템플릿 | 맞게 | 맞게(ⓖ) |
| h1 | 시술실 `({ drag })` | 멈춤 | 멈춤 「shorthand property」 |
| h2 | 시술실 `{ drag: drag, k: "drag" }` · `o.drag` | 값만 바꿈 | 맞게 |
| DI | (마지막 PR 뒤 손 편집) `ui/tip.js` → `../board/doctor-call.js` 직접 import | 멈춤이어야 함 | **조용히 순서가 바뀜**(W1) |

## Prettier `printWidth: 78` (§6-5)

- `npm run format:check` → 바꿀 것 0 이다(직접 1회). override 가 실제로 적용되는 것도 확인했다(80자 줄은 `--config`가 있으면 경고 · 없으면 통과).
- 「2칸 내어쓴 78 = 80」의 근거: Prettier 의 줄 맞춤은 들여쓰기를 포함한 열로 재고, 내어쓰기는 모든 코드 줄을 똑같이 2칸 옮긴다. 예외가 될 수 있는 것은 다시 들여쓰지 않는 줄(템플릿 · 여러 줄 문자열의 글자 줄)이다.
  그 뒤에 이어지는 코드의 남은 폭이 2 달라질 수 있다. 하지만 사본에서 「여러 줄 템플릿 마지막 줄 길이 60~78 + `, second)`」 7가지를 돌려 보니 모두 같았다(Prettier 는 여러 줄 템플릿이 있으면 인자를 어차피 깬다). 주석 · 문자열은 줄바꿈하지 않는다.
  반례가 생겨도 결과는 `format:check` 실패(시끄러움)이지 조용히 틀리는 것이 아니다.

## 되돌려 붙이기 도구 (§6-6)

| # | 생성물 손 편집 | 결과 |
|---|---|---|
| a | 모듈 중간 줄(`r.bottom + 6` → `+ 8`) | `ui/pop.js:40`으로 옮김 · 다시 빌드 = 고친 생성물 |
| b1 | 모듈 경계 바로 위(툴팁 끝 `);` 뒤) 새 줄 | `ui/tip.js` 끝으로 |
| b2 | 경계 바로 아래(G16 머리 줄 뒤) 새 줄 | `ui/pop.js` 머리 주석 뒤로 |
| c | 가드 줄 고침 | 「generated-only line (Rollup wrapper)」 거부 · 원본 안 바뀜 |
| d | 머리 문서 주석 고침 | `header-comment.js:1`으로 |
| e | setter 정의 줄(`resInY = value` → `?? 0`) | `res/board.js:93`으로 · 다시 빌드 = 고친 생성물 |

**rename 줄 · setter 호출 줄을 막을 필요는 없다.** 「다시 빌드 = 고친 생성물(지문 말고 바이트)」이 보증하는 범위로 충분하다.
뜻이 틀어지는 편집은 다시 빌드가 다르게 나와 거부되거나(예: 시술실 줄을 `drag`로 되돌리면 → 전역 `drag` → Rollup 이 `ui/sort`의 `drag`를 `drag$1`로 바꿔 바이트가 다름), Rollup 오류(가져온 이름에 대입)나 lint 로 막힌다.
단, 마지막 날 전까지 원본은 「스크립트 출력」이므로, 이 브랜치에서 원본으로 옮긴 손 편집은 다음 `split-front.sh` 때 지워진다. 이것은 setter 줄만의 문제가 아니라 규칙 일반이다(마지막 PR 뒤에는 해당 없음).

## 고친 시험 (§6-7)

- `vm.runInNewContext`의 globals 가 곧 전역이라(`tests/production.mjs:48`), 가짜 setter `(v) => (globals.x = v)`는 함수가 읽는 같은 `x`를 바꾼다.
  원래 단언 `assert.equal(globals.drag, null)`(`layout-lifecycle.test.mjs:352`)은 그대로 남아 setter 를 통해 값이 null 이 되는지를 본다. 「불렸는가」만 보는 것으로 약해지지 않았다. res-order · res-debounce 도 같은 모양이다.
- 시험 쪽 setter 는 값을 돌려주지 않는다. 진짜 setter 17개도 전부 돌려주지 않는 판이라 일치한다.
- `room-settings.test.mjs`는 rename 을 따라 키만 바꿨다(`rsDrag: drag` · `scope.rsLeaveAction()`).
- `git diff --stat -- backend/tests` → 0. 파이썬 시험을 고친 것은 정말 0이다. 돌연변이 대상(`closed-dialog`)은 생성물에 1번 · 통짜에 1번 나온다(직접 셈). rename · setter 줄의 글자를 읽는 파이썬 시험 · devtools · `.agents`는 grep 0이다.

## 문서 (§6-8)

- AGENTS.md 「웹 화면」 · README · 가이드 · `refactoring-conventions` · `frontend-engineering`(시험 globals 에 setter)만 읽어도 「새 화면 JS = 새 모듈 + `names.js` 맨 끝 한 줄 · 다른 모듈 이름은 `names.js`에서 · 다른 모듈 `let`은 setter(선언 바로 뒤 · 내보냄)」를 옳게 할 수 있다. 직접 import 가 왜 안 되는지도 한 줄 있다(내 재현과 맞음).
- 어기면 무엇이 잡는가: 직접 import(뒤 모듈도 `names.js`를 가져올 때)는 빌드의 순환 경고가 잡는다. import 가 없는 모듈의 직접 import · `names.js` 주석/코드 · `names.js` 순서는 **아무것도 잡지 않는다**(마지막 PR 뒤) → W1 의 값싼 방법 두 가지.
- 편집기 Prettier 설정 → W3.

## 범위 (§6-9)

- 바뀐 파일 28 + 새 파일은 전부 fe4-brief §5 안이다. `git diff --stat -- backend/tests scripts/devtools .agents backend/day/templates backend/day/styles backend/day/static/day.css deploy .github` → 0.
- 함수를 고치거나 합친 것은 없다 — 생성물 = 통짜 + ⓐ~ⓖ(관문 EQUAL)이고, ⓓ ⓔ는 위 표에서 한 줄씩 확인했다.
- 검수 3단계 §6 반영: §6-1 · §6-2(`strict: true` · 지시문은 래퍼 첫 문장 — 확인) · §6-4(「벗길 IIFE 목록 = 설정」) · §6-5(안 머리 순서 검사) 모두 반영됐다. §6-3은 「dev 에 rename 손 커밋」 대신 설정 `rename`으로 했다. 19줄이 정확하고 그 줄을 읽는 시험 · 돌연변이가 0이라 받아들일 만하다. F1(머리 없는 최상위 문장)은 이제 「not an IIFE」로 멈춘다.

## 마지막 단계에 넘길 위험 목록 (§6-10 · 워커 「마지막 단계에서 할 것」 4개에 더할 것)

1. **W1 장치(lint `no-restricted-imports` + `names.js`/`index.js` 모양 검사)를 마지막 PR 안에 넣는다.** 통짜가 없어지는 순간 관문과 `checkModules`도 같이 없어진다.
2. 다시 돌린 뒤 `split-front.sh` exit 0 만 보지 말고 **`npm run lint` · `format:check`도 돌린다** — W2(값 쓰는 대입) · W4(`arguments`) · 78 반례는 거기서만 드러난다.
3. dev 에 새로 생긴 교차 `+=` · `++` · 구조 분해 대입, 시술실의 `{ drag }` 줄임 속성, 템플릿 `${}` 안 여러 줄 글자는 「dev 에서 고쳐라」로 멈춘다. **dev PR 이 하나 더 필요할 수 있으니** 마지막 날 전에 `--check`로 미리 한 번 돌려 본다.
4. 다시 돌린 생성물에서 `verification_cases.py` `MUTATIONS`의 `static/day.js` 대상 글자가 1번 나오는지 다시 센다(워커 목록에 없음).
5. 갈라진 브랜치(옛 통짜를 고친 브랜치) 절차를 정할 때: 그 브랜치가 교차 `let` 대입을 새로 넣었거나 시술실 `drag` · `leaveAction` 줄을 고쳤으면, 손으로 옮길 때 setter · rename 을 사람이 적용해야 한다.
   더 안전한 길은 「브랜치를 옛 통짜에 적용 → 그 통짜에 `split-front.mjs` → 같은 base 통짜의 split 결과와 모듈 diff → 그 diff 를 적용」이다. 사람이 setter · rename · 2칸을 맞출 일이 없다. 마지막 날 전에 머지시키는 것이 가장 싸다.
6. 편집기 Prettier(W3) — 모듈 상태에서 처음 개발하는 사람이 가장 먼저 부딪힌다.
7. node 22.15 · 리눅스 바이트 확인(워커 3번)과 함께 `--check` 두 번(결정성).

## 직원이 실물에서 만날 자리

- 지금 커밋될 결과물: 없음(생성물 = 통짜 + 설명되는 차이, 동작 차이는 「같은 문서에서 두 번 실행」 때의 가드 범위뿐).
- 마지막 PR 뒤: W1 — 누군가 모듈 사이를 직접 import 하면 리스너 등록 순서가 조용히 바뀌어, 같은 이벤트에 걸린 두 리스너의 순서에 기대는 화면(예약 · 판 다시 받기 · 끌기)이 어긋날 수 있다.

## 참고(기존 부채 · 범위 밖)

- `staff-settings.js`의 최상위 `opener`가 브라우저 전역 이름과 같다(위 §6-3 참고 — 동작 문제 아님).
- 워커 발견 2 · 4(`resJson` 자리 · S23 머리 주석 자리)는 이어진 범위 규칙의 결과다. 동작은 같다. 동의.
