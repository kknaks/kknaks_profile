
# [reviewer] DAY 프론트 리팩토링 4단계 검수 — 코어 → 37모듈(스크립트 변환) · setter · rename · 가드 · 되돌려 붙이기 도구

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리에는 frontend 워커의 **미커밋 변경**이 있다(base = 3단계 커밋 `0f5336fa`) — 그것이 검수 대상이다. 파일을 고치지 마라.

## 1. SSOT — 먼저 읽을 것

전부 절대경로 · 읽기만. 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `day-front-refactor-fe4-brief.md` — **설계(§2 의 1~9 · 설명되는 차이 목록) · 계약(§3 의 1~8) · 범위(§5 · §7)의 SoT.**
- `fe-stage4-report.md` — frontend 워커가 한 일과 주장(허용한 동작 차이 · 실험 둘 · 코디 답 4건 Q1~Q4 · 모듈 표 · 차이 목록 원문 · setter 17 · rename · 고친 시험 · 시연 · 발견 6). **주장을 믿지 말고 직접 확인한다.**
- `research-front-map.md` §Q1(공유 `let` 표 · 리스너 등록 순서 의존 · 읽는 순간 실행 순서 · TDZ) · `module-map.json`.
- `review-stage3-report.md` §6(앞 검수가 4단계 설계에 낸 의견 — 반영됐는지).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 통짜 `day.js`(13,591줄 — 큰 IIFE 하나 + 꼬리 IIFE 3개)를 ES 모듈 37개로 나눴다. **손으로 나눈 것이 아니라 스크립트(`scripts/frontend/split/`)가 dev 의 통짜에서 낸 출력**이고, 마지막 날 최신 dev 통짜에 다시 돌려 PR 하나로 들어간다. dev 는 그때까지 통짜 그대로이며 다른 개발자가 계속 고친다.

동작은 안 바뀌어야 한다(허용한 차이 하나: `data-day-mounted` 가드가 꼬리 3개까지 덮음). 증명 방식 = **다시 빌드한 생성물 `static/day.js` 가 「통짜 + 설명되는 차이 목록(ⓐ~ⓖ)」과 글자까지 같다**는 자동 관문.
그러니 이 검수의 질문은 둘이다: **① 「설명되는 차이」 각각이 정말 동작을 안 바꾸는가 ② 관문과 스크립트가 마지막 날 조용히 틀릴 길이 있는가.**

코디가 이미 직접 확인한 것(시간 쓰지 마라): `split-front.sh c8100058 --check` 통과(JS 관문 · CSS different 0) · `build-js.mjs --check` exit 0 · `names.js` · 모듈 끝 export 목록 모양.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

fe4-brief §3 의 1~8 + 코디 답 Q1~Q4(fe-stage4-report 「실측으로 설계와 달라진 것」 표).

## 4. 먼저 읽을 핵심 파일

- `scripts/frontend/split/split-js.mjs`(908줄 — 변환 전부) · `common.mjs` · `split-front.mjs` · `compare-js.mjs` · `split.config.json` · `scripts/split-front.sh`
- `scripts/frontend/build-js.mjs`(indent · strict · intro · banner · 순환 경고 처리) · `prettier.config.mjs` · `eslint.config.mjs`
- `scripts/frontend/port-generated-edits.mjs` · 시험 `tests/split-js.test.mjs` · `split-front.test.mjs` · `port-generated-edits.test.mjs`
- 출력: `backend/day/js/names.js` · `boot.js` · `ui/sort.js` · `board/refresh.js` · `res/board.js` · `res/detail.js` · `res/detail-stages.js` · `res/request.js` · `room-settings.js`(setter · rename 이 몰린 곳)
- 통짜: `git show c8100058:backend/day/static/day.js` · 생성물 `backend/day/static/day.js`
- 고친 시험: `git diff -- scripts/frontend/tests`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/review-stage4-report.md`
- 스크립트를 시험해 보려면 **scratchpad 사본**에서만(`cp -R` — 워크트리에서 `split-front.sh` 는 `--check` 로만 · git worktree · stash · checkout 금지).

## 6. 구현 단계 — 볼 것

1. **「설명되는 차이」가 동작을 안 바꾸는가 — 하나씩 답한다.**
   - ⓑ `"use strict"` · 가드: 생성물 머리에서 `'use strict'` 가 래퍼 함수의 지시문 자리에 있는가 · 가드 두 줄이 그 바로 뒤이고 통짜와 같은 뜻인가. 래퍼가 화살표 IIFE → `function` 으로 바뀌며 `this` · `arguments` 를 쓰는 최상위 코드가 있는가.
   - ⓒ 꼬리 IIFE 3개가 한 스코프로 올라옴 + 엄격 모드: 앞 검수(§6-1)가 「뜻이 달라지는 코드 0건」을 실측했다 — 통짜 꼬리가 그 뒤 안 바뀌었으니 재확인은 표본만. 대신 **꼬리의 최상위 이름이 코어 이름을 가리게 되는 경우**(같은 이름을 꼬리가 선언 없이 읽고 있었고 코어가 그 이름을 선언 — 통짜에서는 전역을 읽었는데 이제 코어 것을 읽음)가 있는가를 AST 로.
   - ⓓ rename(`drag` → `rsDrag` · `leaveAction` → `rsLeaveAction` · 19줄): 그 모듈 스코프의 그 바인딩 **전부**이고 그것**만**인가(속성 이름 `obj.drag` · 객체 리터럴 키 `{ drag: … }` · 줄임 속성 `{ drag }` · 문자열 · `data-*` 는 안 바뀌어야 한다 — 줄임 속성은 뜻이 바뀐다). 19줄을 하나씩.
   - ⓔ setter 17개 · 호출 28줄: **대입의 뜻이 그대로인가** — 대입 순서(오른쪽 식 평가 → 대입)가 호출로 바뀌어도 같은가 · 복합 대입(`+=` · `||=` · `??=` · `++`)이 있었는가와 그 변환 · 선언 **앞**에서 setter 가 불릴 수 있는 경로(TDZ — setter 는 함수 선언이라 끌어올려지지만 그 안의 `let` 은 아니다: 읽는 순간 다른 모듈 최상위 문장이 setter 를 부르는가) · setter 를 넣은 자리(선언 바로 뒤)가 그 사이 문장의 뜻을 바꾸는가. 26자리(리포트 차이 목록)를 통짜 줄과 하나씩 대조.
   - ⓒ' · ⓖ(공백만 달라지는 주석 8줄 · 템플릿 `${}` 식 5줄): ⓖ 의 5줄이 **정말 식 코드**이고 템플릿 글자가 아닌가(통짜 2876~2880 을 읽고) · 스크립트의 판별(AST)이 중첩 템플릿 · 여러 줄 문자열에서 틀릴 길이 있는가(작은 입력으로 1~2회).
   - 그 밖: 모듈 사이 빈 줄 · `header-comment.js` 배너 · import 줄이 사라진 자리 — 생성물에 코드 차이를 만들 수 없는가.
2. **실행 순서**: 생성물의 문장 순서 = 통짜의 문장 순서라는 것을 관문(글자 대조)이 보증하는가 — 「기대 생성물」을 스크립트가 **통짜에서** 만드는가, 아니면 **나눈 모듈에서** 만드는가(후자면 순서가 바뀌어도 같이 바뀌어 통과한다 — 코드로 확인). `names.js` 에 주석 · 코드가 들어가면 어떻게 되는가(워커 발견 1).
3. **관문이 놓칠 수 있는 것**: 관문은 생성물 글자만 본다. **원본 모듈이 유효한 ES 모듈인가**는 별도다 — `import` 목록에서 빠진 이름(통짜 스코프에서는 보였지만 모듈에서는 안 보이는 이름)이 있으면 번들은 같은 글자라도… Rollup 이 미해결 이름을 전역으로 두고 **선언 쪽을 `$1` 로 바꿀 수 있다**(앞 검수 F1 의 뿌리). 그러면 관문이 잡는가(잡는다면 어떻게) · lint `no-undef` 가 잡는가 · 둘 다 통과하는 틈이 있는가. 반대로 안 쓰는 import · 틀린 모듈에서 온 이름.
4. **스크립트가 마지막 날 조용히 틀릴 길** — scratchpad 사본에서 가짜 통짜로(각 1회): (a) 다른 구획의 `let` 에 **복합 대입 · 증감 · 구조 분해 대입**을 새로 넣음 (b) 대입식의 값을 쓰는 자리(`if ((x = f()))`) (c) 함수 **매개변수 · 지역 변수가 교차 `let` 과 같은 이름**(가려짐 — setter 로 바꾸면 안 되는 대입) (d) 코어 구획에 `this` · 최상위 `await` · `label:` · `var` 를 새로 넣음 (e) 구획 사이에서 **읽는 순간** 뒤 구획의 `const` 를 읽는 최상위 문장(TDZ 검사가 잡는가) (f) 꼬리 안에서 코어 이름과 같은 **지역**(함수 안) 이름 — 겹침 검사가 과하게 멈추는가 (g) 템플릿 안에 중첩 템플릿 글자 줄이 있는 `${}`.
   각각 「맞게 변환 / 멈춤 / 조용히 틀림」으로 표.
5. **Prettier `printWidth: 78`**: 원본에 `format:check` 가 바꿀 것 0 인가(직접 1회) · 78 이 정말 「2칸 내어쓴 80」과 같은 줄바꿈을 내는가(반례가 될 수 있는 모양: 주석 · 문자열 · 템플릿 · JSX 없음 — 근거로).
6. **되돌려 붙이기 도구**: 워커가 「rename 줄 · setter 호출 줄도 그대로 옮긴다(막아야 하면 말해 달라)」고 했다 — 막아야 하는가(옮긴 뒤 「다시 빌드 = 고친 생성물」이 보증하는 범위로 충분한가). 사본에서 (a) 모듈 중간 줄 고침 (b) 두 모듈 경계 바로 위 · 아래에 새 줄 (c) 가드 줄 고침 (d) 머리 문서 주석 고침 (e) setter 정의 줄 고침 — 각 1회.
7. **고친 시험**(JS 5파일): setter 를 `globals` 에 넣은 모양이 원래 시험의 뜻을 지키는가(예: 전에는 `globals.drag` 가 `null` 이 되는지를 봤는데 이제 setter 가 불렸는지만 보게 되지는 않았는가). 파이썬 시험 고친 것 0 — 정말 0 인가(`git diff --stat -- backend/tests`).
8. **문서**: 다른 개발자 · 에이전트가 이것만 읽고 「새 화면 JS 를 어디에 · 다른 모듈의 함수를 어떻게 가져오고 · 다른 모듈의 `let` 을 어떻게 바꾸는지」를 옳게 하는가. `names.js` 규칙(직접 import 금지 · 줄 순서 = 실행 순서 · 주석 금지)을 **어기면 무엇이 잡는가**(lint 규칙이 있는가 — 없으면 값싼 방법 제안).
9. **범위**: fe4-brief §5 · §7 밖을 건드렸는가(`scripts/devtools/` · `.agents/` · 템플릿 · CSS · 파이썬 앱 코드 · `backend/tests`). 함수를 고치거나 합쳤는가.
10. **마지막 단계에 넘길 위험 목록**: 최신 dev 에 다시 돌릴 때 · 갈라진 브랜치를 올릴 때 사람이 겪을 일. 워커 「마지막 단계에서 할 것」 4개에 빠진 것.
11. 판정 **PASS / WARN / FAIL** + 지적 목록(파일:줄 · 근거 · 고칠 방향 한 줄). FAIL = 동작이 달라지는 자리가 실제로 있음 · 조용히 틀리는 경로 재현 · 계약 위반.

## 7. 범위 제약 — 하지 말 것

- **워크트리 파일을 고치지 않는다.** 커밋 · stash · checkout 금지. 워크트리에서 `scripts/split-front.sh` 는 `--check` 로만.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  돌려도 되는 것: `cd scripts/frontend && node --test --test-concurrency=2 tests/split-js.test.mjs tests/split-front.test.mjs tests/port-generated-edits.test.mjs` 1회 · `--check` 류 · `npm run lint` · `format:check` 각 1회 · scratchpad 사본에서 스크립트 · 빌드 · 도구.
  **JS 시험 전체 · pytest 전체 · `scripts/check.sh` · `npm run check`/`test` 는 돌리지 마라** — 코디가 한다.
- 로컬 스택 · 서버 접속 금지. 이 변경과 무관한 코드 품평은 하지 않는다(모듈 경계가 「더 예쁠 수 있다」 류 금지 — 동작과 재실행 안전만).

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 근거는 fe4-brief 번호 · 코드 줄 · 통짜 줄 · 직접 돌린 명령의 출력으로 댄다. 찔러 본 시나리오는 표(입력 · 기대 · 실제)로.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_1b879ab3-c61e-4689-898a-5024f80ae48f \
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
