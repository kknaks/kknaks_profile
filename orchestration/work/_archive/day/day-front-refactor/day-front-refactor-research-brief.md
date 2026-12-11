
# [researcher] DAY 프론트 리팩토링 0단계 — 모듈 지도 · 이름에 묶인 곳 전수 · 브라우저 무게 실측

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 아래 「읽을 것」이 전부다. 이 워크트리(프로필 레포)는 코디네이터와 같이 쓴다 —
리포트 파일 1개 말고는 아무것도 만들거나 고치지 마라. **조사 대상 코드는 이 레포가 아니라 CENTURION_DAY 다**(아래 §1).

## 1. SSOT — 먼저 읽을 것

**조사 대상 = CENTURION_DAY `origin/dev` @ `1a3741e8eb4005e9b79c925ba92ec6b732ae31c3`** (2026-12-11 고정 — 이 sha 로만 본다).

- canonical: `/Users/kknaks/git/CENTURION_DAY` — **사용자 체크아웃이다. `fetch` · `git show` · `git grep <ref>` · `git archive` 만.**
  checkout · pull · worktree add · 파일 수정 금지.
- 파일을 돌려 봐야 하면(lint · 번들 시험 · 크기 재기) **네 scratchpad 에 꺼내서** 쓴다:
  `git -C /Users/kknaks/git/CENTURION_DAY archive 1a3741e8 | tar -x -C <scratchpad>/day-src`
  node 도구는 그 사본의 `scripts/frontend` 에서 `npm ci` 하거나, 이미 깔린
  `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1/scripts/frontend/node_modules` 를 **읽기만** 한다(그 워크트리는 남의 작업 중 — 파일 수정 금지).
- 레포 규칙: `AGENTS.md`(루트) · `docs/development/medikit-htmx-design-guide.md` · `docs/development/frontend-engineering.md` ·
  `docs/development/quality-gates.md` · `scripts/frontend/README.md` — 전부 위 sha 에서 읽는다.
- 메디킷 원천(비교용 · 읽기만): `/Users/kknaks/git/centurion` `origin/main` 의 `docs/development/medikit-htmx-kit/` · `backend/admin/styles/medikit-preset.json`.

**기대는 개념** — 해당 없음(조사).

## 2. 배경 / 무엇을 바꾸나

DAY 웹은 서버 렌더링(Jinja2) + HTMX + 바닐라 JS 다. 작성 JS 가 `backend/day/static/day.js` **한 파일(13,591줄 · 534KB)**,
CSS 원본이 `backend/day/styles/app.css` **한 파일(12,397줄 · 278KB)** 에 쌓였다. 최근 30일 dev 커밋 188개 중 이 두 파일과
생성물 `day.css` 가 각 60~69번 바뀌어 워크트리끼리 계속 부딪힌다. 사용자는 「개발도 무겁고 브라우저도 무겁다」고 했다.

**사용자가 정한 것(2026-12-11 · 다시 묻지 않는다)**

- 프론트 전체 리팩토링을 한다. **동작은 바꾸지 않는다**(구조만).
- 방식 = **소스는 ES 모듈(`import`/`export`) · 번들러가 묶는다.** 일반 스크립트 여러 개 + 전역 이름공간 방식 · 브라우저가 ES 모듈을 직접 읽는 방식은 안 쓴다.
- 목표 둘: ① 개발 무게(파일 크기 · 충돌 · 얽힘) ② 브라우저 무게(받는 양 · 뜨는 속도).
- 한 브랜치에서 한꺼번에 하지 않는다 — 단계마다 PR 을 내 dev 에 바로 머지한다(틀 → 독립 덩어리 → 공개 페이지 → 코어).

이번 발주는 그 **0단계 조사**다. 네 리포트로 코디네이터가 모듈 경계 · 단계 범위 · 끝 조건을 정한다. **너는 결정하지 않는다** —
사실과 선택지를 내고, 정해야 할 것은 「정할 것」 절에 모은다.

코디네이터가 미리 잰 값(가설이다 — **그대로 믿지 말고 다시 재서 맞는지 틀린지 적어라**):

- `day.js` = 큰 IIFE 1개(63~11916줄) + 독립 IIFE 3개(직원 설정 11919~12229 · 시술실 관리 12234~13281 · 원내 현황 13287~13591).
- 큰 IIFE 안 최상위 `function` 21 · `const`/`let` 421(그중 `let` 48) · `document.addEventListener` 계열 161.
- 독립 IIFE 3개는 바깥 이름을 0개 빌린다. `startAgency`(8924~, 2,681줄)는 7개, `startQuestionnaire`(7740~, 1,177줄) + `Q_*` 상수는 공용 6개를 빌린다.
- `app.css` 접두어별 규칙 수: `.day-res` 450 · `.day-ag` 228 · `.day-q` 113 · `.day-rq` 110 · `.day-settings` 90 · `.day-rs` 57 · `.day-hb` 52.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

해당 없음. 다만 이 리포트는 뒤의 frontend · reviewer 워커가 **발주서 대신 읽는 지도**가 된다 — 줄 번호 · 이름 · 파일 경로를 빠짐없이 적는다.

## 4. 먼저 읽을 핵심 파일 (전부 CENTURION_DAY @ 1a3741e8)

- `backend/day/static/day.js` — 조사 대상 1
- `backend/day/styles/app.css` · `backend/day/styles/build.mjs` · `backend/day/styles/tailwind.config.mjs` — 조사 대상 2 · CSS 빌드
- `backend/day/templates/base.html` — 스크립트 · 스타일 싣는 자리. 이 셸을 안 쓰는 템플릿이 있는지도 본다
- `backend/day/web.py` — `ASSET_NAMES` · `_asset_version` · CSP 머리
- `scripts/frontend/package.json` · `eslint.config.mjs` · `effect-boundary.mjs` · `tests/production.mjs` · `tests/res-dom.mjs` — lint · JS 시험이 `day.js` 를 읽는 방식
- `backend/tests/architecture/test_web_rules.py` · `test_screen_copy.py` · `backend/tests/day/web/` — 파이썬 시험이 `day.js` 를 글자로 읽는 자리
- `scripts/check.sh` · `scripts/test.sh` · `scripts/build-css.sh` · `deploy/` · `.github/workflows/` — 검사 · 빌드 · 배포가 정적 파일을 다루는 자리

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 브리프가 지정한 리포트 파일 1개만 생성)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/research-front-map.md` **하나.**
  분석 스크립트 · 중간 산출물은 네 scratchpad 에만 둔다(리포트에 스크립트 요지와 실행 명령을 적어 다시 돌릴 수 있게).

## 6. 구현 단계 — 질문 9개. 질문마다 답 + 근거

**Q1. 코어(큰 IIFE)의 의존 지도.** 최상위 선언 **전부**(이름 · 줄 · 종류 · `let` 이면 어디서 다시 쓰이는지)에 대해 「누가 읽고 누가 쓰나」를 기계로 뽑는다
(ESLint scope 분석 등 — 눈대중 금지). 그 위에서:
- 서로 많이 부르는 묶음(구획)을 찾아 **모듈 후보 표**로: 후보 이름 · 담는 선언 수 · 줄 수 · 다른 후보로 나가는/들어오는 참조 수.
- **여러 구획이 같이 쓰는 가변 상태(`let` · 바뀌는 `Map`/`Set`/객체)** 목록 — 모듈로 끊을 때 가장 위험한 자리다. 하나씩 누가 쓰는지.
- `document`/`window`/`body` 에 건 리스너 전부를 구획별 · 이벤트 종류별로 센다. 같은 이벤트를 여러 구획이 듣는 경우 **등록 순서에 기대는 코드**가 있는지(예: `stopPropagation` · `preventDefault` · 먼저 처리했다는 표시).
- 파일을 읽는 순간 실행되는 부작용(등록 · 타이머 · `boot()` 흐름)과 그 순서. `data-day-mounted` 가드의 뜻.
- 순환 참조가 생기는 후보 쌍.
- 마지막에 **옮기기 쉬운 순서**(빌려 쓰는 이름이 적은 것부터)를 표로. 「정하지 말고」 순서의 근거만.

**Q2. 독립 덩어리 5개 재검증.** 꼬리 IIFE 3개 · `startAgency` · `startQuestionnaire` 가 바깥에서 빌려 쓰는 이름을 다시 세고(위 가설과 대조),
반대로 **코어가 이 덩어리 안의 것을 쓰는지**, 같은 DOM · 같은 이벤트 · 같은 전역(예: `htmx` 설정)을 건드려 **실행 순서가 바뀌면 달라질 자리**가 있는지.

**Q3. `app.css` 지도.** 파일의 구획(토큰 블록 · 공용 부품 · 화면별)을 줄 범위로. 접두어별 규칙 수 · 줄 수. 화면별 규칙이 다른 화면의 클래스에 기대는 자리(선택자 결합).
이 파일의 규칙은 레이어 밖에 있어 **순서가 곧 우선순위**다 — 파일을 나눠 `@import` 로 이으면 결과 `day.css` 가 글자 단위로 같게 나올 수 있는지
(Tailwind v4 `@import` 처리 · `@source` · `build.mjs` 의 source 해시) 실제로 scratchpad 에서 한 구획을 떼어 빌드해 보고 답한다.
`day.css` 250KB 중 Tailwind 유틸리티가 차지하는 양 · 작성 규칙이 차지하는 양.

**Q4. 이름에 묶인 곳 전수.** `day.js` · `app.css` · `day.css` · `static/` 경로 · `ASSET_NAMES` 를 아는 자리를 레포 전체에서 **grep 으로 전부** 센다
(템플릿 · 파이썬 · 시험 · mjs · sh · Dockerfile · compose · workflow · 문서 · `app/` Flutter 주석까지). 표: 파일:줄 · 읽는 방식(경로만 / 글자 정규식 / 함수 이름으로 잘라 실행 / 해시) ·
소스가 여러 모듈로 나뉘고 `day.js` 가 생성물이 되면 **깨지는가 / 그대로인가 / 뜻이 달라지는가**. 목록 밖에서 FAIL 이 나지 않게 — 개수 합계를 적는다.

**Q5. 시험 묶음이 치르는 값.** `production.mjs` 가 `day.js` 에서 함수 글자를 잘라 `vm` 으로 돌리는 구조를 설명하고, JS 시험 32개 · `day.js` 를 읽는 파이썬 시험 파일 각각이
무엇을 잘라 쓰는지 표로. 두 길의 비용을 **사실로** 비교한다: ⓐ 시험이 생성물 `day.js` 를 계속 읽는다(번들 결과에서 이름 · 모양이 얼마나 보존되나 — 실제 번들을 떠서 현재 시험을 돌려 본 통과 수)
ⓑ 시험이 소스 모듈을 읽는다(고칠 파일 수 · 고치는 모양). ESLint 규칙(직접 timer · fetch 금지 등 `effect-boundary.mjs`)이 모듈로 나뉘어도 그대로 도는지.

**Q6. 번들러 사실.** esbuild · Rollup(필요하면 다른 것)을 놓고 — 같은 입력 = 같은 출력(재현 빌드 · `--check` 가능) · 읽을 수 있는 출력과 줄인 출력 · 소스맵 ·
페이지별 번들(진입점 여러 개 · 공용 조각) · `<script defer>` 일반 스크립트로 내는 형식에서의 제약 · CSP(`script-src 'self'` · eval 없음) · 라이선스 · Node ≥ 22.15.
공식 문서 URL 로 근거. scratchpad 에서 지금 `day.js` 를 그대로 진입점 하나로 묶어 **출력이 원본과 얼마나 다른지**(diff 줄 수) · 줄인 크기 · gzip · brotli 크기를 잰다.
지금 원칙 「서버 실행에 node 가 필요 없다 · 생성물을 커밋한다」(`day.css`)를 JS 에도 그대로 쓰는 경우와 이미지 빌드 때 만드는 경우 각각 `deploy/Dockerfile` · workflow 에서 바뀌는 자리.

**Q7. 브라우저 무게 실측.** 페이지 종류별(로그인 · 시술 현황판 · 예약 현황 · 고객 · 설정 3종 · 원내 현황 · 문진 `/q` · 에이전시 `/agency` · `/kit`)로:
- 싣는 정적 파일과 크기 — 원본 · gzip · brotli. 글꼴(`PretendardVariable.woff2` 2MB)이 언제 받아지는지.
- **서버가 실제로 압축해 보내는지** · 캐시 머리(`Cache-Control` · `?v=`) — `deploy/` 의 Caddy 설정과 `StaticFiles` 동작으로 답한다.
  dev 서버에 실제로 물어 확인해도 된다 — **로그인 없이 받을 수 있는 정적 파일 · 공개 페이지에 GET 만**(주소는 `deploy/` · 문서에서 찾는다. 못 찾으면 「확인 안 됨」). prod 는 건드리지 않는다.
- 그 페이지가 **실제로 쓰는 몫**: JS 는 Q1 지도 기준 줄 수, CSS 는 접두어 기준. 「문진 페이지가 534KB 중 얼마를 쓰나」 같은 표.
- 실행 무게: 파일을 읽을 때 문서에 거는 리스너 수(특히 `input` · `scroll` · `pointermove` · `mousemove` · `wheel` 처럼 잦은 이벤트) · 늘 도는 타이머 · 페이지와 무관하게 도는 초기화.
- 브라우저에서 잰 시간(파싱 · 실행)은 잴 수 있으면 재고, 못 재면 「확인 안 됨」으로 둔다 — 추정치를 사실처럼 쓰지 않는다.
- 마지막에 **줄일 수 있는 양의 상한**을 방법별로(줄이기만 · 페이지별 번들 · 압축 설정 · 글꼴) — 숫자와 근거.

**Q8. 지금 부딪힐 작업.** CENTURION_DAY 의 열린 PR · 원격 브랜치 중 `day.js` · `app.css` · `day.css` · `scripts/frontend/` 를 고치는 것 전부
(`gh pr list -R MediSolveAIDev/CENTURION_DAY --state open` · `git diff --stat origin/dev...<branch> -- <파일>`). 표: PR/브랜치 · 고친 줄 수 · 어느 구획인지.
최근 30일에 이 세 파일을 고친 커밋이 **어느 구획에 몰렸는지**(충돌이 실제로 나는 자리).

**Q9. 정할 것.** 조사하다 나온, 코디네이터 · 사용자가 정해야 하는 것만 번호로. 항목마다 선택지 · 각 선택지의 사실 근거 · 네가 본 위험. **추천은 하되 결정문으로 쓰지 않는다.**

## 리포트 모양

- 맨 위에 **한눈 요약 표**(질문 9개 × 한 줄 답 × 믿을 만한 정도: 기계로 셈 / 실행해 봄 / 읽고 판단 / 확인 안 됨).
- 그다음 질문별 절. 큰 표(선언 전부 등)는 맨 뒤 부록으로 내린다.
- 수치마다 재는 명령 또는 스크립트 이름. 줄 번호는 위 sha 기준.

## 7. 범위 제약 — 하지 말 것

- **코드 · 문서 · 설정을 고치지 않는다.** CENTURION_DAY 에 브랜치 · 워크트리 · 커밋을 만들지 않는다. 리팩토링을 시작하지 않는다(시험 삼아 떼어 보는 것은 scratchpad 사본에서만).
- 모듈 경계 · 번들러 · 폴더 이름을 **정하지 않는다** — 후보와 근거만.
- 버그 · 개선할 점을 발견하면 고치지 말고 「발견」 절에 한 줄씩만 적는다(이 작업은 동작을 안 바꾼다).
- 로컬 스택(docker · 서버)을 띄우지 않는다. 사용자 포트 · 프로세스를 건드리지 않는다. KOS · 외부 서비스 호출 금지. dev 서버에는 로그인 없는 GET 만. prod 금지.
- 다른 워크트리(`day-room-memo-fix1` · `day-design-baseline` 등)의 파일을 고치지 않는다.
- 서브에이전트에게 통째로 넘기지 않는다 — 수치는 네가 돌린 명령에서 나와야 한다.
- 키 · 토큰 · 실명을 리포트에 적지 않는다.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- Q1 의 선언 수 · Q4 의 묶인 곳 수는 **합계가 맞아야 한다**(전체 = 구획 합).
- 코디네이터 가설(§2)과 다른 값이 나오면 어느 쪽이 왜 틀렸는지 적는다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_57a25edb-e7bb-4c88-ab3c-19d71cb15b67 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
