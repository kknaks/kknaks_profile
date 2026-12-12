
# [frontend] DAY 프론트 리팩토링 3단계 — 옮기는 스크립트(다시 돌릴 수 있게) · 꼬리 3개 JS · CSS 전부 나누기

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리 브랜치 `kknaksss/day-front-refactor` 에는 2단계(번들 틀)가 커밋돼 있다 — 시작할 때 `git log -3` · `git status` 로 깨끗한지 확인하고 sha 를 리포트에 적어라.

## 1. SSOT — 먼저 읽을 것

폴더(절대경로 · 읽기만) = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `plan.md` — 전체 계획 · 결정(§1) · 단계(§2 — **2~5단계는 dev 에 머지하지 않고 이 브랜치에 쌓아 끝에 PR 하나**).
- `research-front-map.md` — 조사. 이 단계에 필요한 절: **§1-1 · §1-2**(구획 · 모듈 후보) · **§1-5**(읽는 순간 실행 순서) · **§Q2**(꼬리 3개 — 이름 0 · DOM 이벤트 · `DOMContentLoaded` 순서) · **§Q3**(app.css 구획 17개 · `@import` 실측 · 화면 사이 선택자 결합) · **§Q8-3 · §Q10**(dev 가 바뀌는 모양 · 다시 돌릴 때) · 부록 E(분석 스크립트 원문 — 가져다 써도 된다). 줄 번호는 `1a3741e8` 기준.
- `module-map.json` — 지도(엔트리 616 · `css.sections` 17). **줄 번호 기준이라 그대로 쓰면 dev 가 바뀔 때 틀어진다** — 배정 기준을 머리 제목 · 이름으로 바꾸는 것이 이번 일이다.
- `fe-stage2-report.md` — 앞 단계가 한 것(빌드 틀 · 되돌려 붙이기 도구 · 「뒤 단계에서 다시 고칠 문장」 표 · 발견).
- 레포 규칙: 워크트리 루트 `AGENTS.md` · `docs/development/*.md` · `scripts/frontend/README.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

2단계까지: 작성 JS 의 소스가 `backend/day/js/index.js`(옛 `day.js` 글자 그대로 13,591줄) 한 파일이고 Rollup 이 `static/day.js` 를 만든다. CSS 원본은 `backend/day/styles/app.css` 한 파일(12,397줄).

**dev 는 이 작업이 끝날 때까지 옛 방식 그대로다** — 다른 개발자와 사용자 본인이 dev 의 `static/day.js`(통짜) · `styles/app.css`(통짜)를 계속 고친다(최근 30일: day.js 61커밋 중 44커밋이 새 최상위 이름을 더함 · 새 구획 머리 17개 · 줄 이동은 6건). 우리 브랜치는 끝에 PR 하나로 들어간다.
그래서 **쪼갠 결과를 손으로 만들지 않는다. 「통짜 → 모듈」을 만드는 스크립트를 만들고, 그 스크립트의 출력을 커밋한다.** 마지막 날 최신 dev 의 통짜에 스크립트를 다시 돌리면 그 사이 들어온 변경이 따라온다.

이번 단계의 산출물: ① 옮기는 스크립트(틀 + 설정) ② 그 스크립트로 만든 **꼬리 3개 JS 모듈**(직원 설정 · 시술실 관리 · 원내 현황) ③ 그 스크립트로 만든 **CSS 전부 나누기**(17구획).
코어(큰 IIFE 안)는 아직 쪼개지 않는다 — 4 · 5단계에서 같은 스크립트의 설정과 변환을 늘려 간다.

**코디가 정한 것(다시 묻지 않는다)**

- **모듈 파일을 손으로 고치지 않는다.** 모듈 = `스크립트(통짜, 설정)`. 고칠 것이 있으면 스크립트의 변환이나 설정을 고친다.
- **배정 기준 = 구획 머리 제목(주석) → 모듈.** 줄 번호 금지. 머리 사이에 있는 문장은 그 구획을 따라간다. 예외(한 구획을 둘로 가르기 · 특정 이름만 다른 모듈로)는 설정에 이름으로 적는다.
- **모르는 것이 나오면 멈춘다.** 설정에 없는 새 구획 머리 · 사라진 머리 · 배정이 안 되는 줄이 있으면 0 이 아닌 값으로 끝나고 목록을 낸다. 조용히 「나머지」로 보내지 않는다.
- **꼬리 3개는 IIFE 껍데기 그대로 모듈 파일로 옮긴다**(벗기지 않는다 · 들여쓰기 그대로). 그래야 생성물이 2단계와 **글자까지 같다.** 껍데기 벗기기는 이번 작업 범위가 아니다.
- **실행 순서를 지킨다.** ES `import` 는 가져온 모듈이 먼저 실행된다 — 진입 `index.js` 는 `import` 만 갖고(코어 → 직원 설정 → 시술실 관리 → 원내 현황 순), 코어(머리 문서 주석 + 큰 IIFE)는 `core.js` 로 간다.
- CSS: 진입 `app.css` + **같은 폴더**의 나뉜 파일을 `@import`(하위 폴더 금지 — 글꼴 `url()` 이 다시 계산된다). `@font-face` · `@import "tailwindcss…"` · `@config` · `@source` 는 진입에 남긴다. 규칙 순서는 지금 그대로(레이어 밖이라 순서가 우선순위다).
- CSS 생성물 `day.css` 는 **공백 · 줄바꿈 차이만** 허용한다(Tailwind 가 가져온 파일의 선택자 줄바꿈을 바꾼다 — 조사 §3-2). 규칙 · 선언 · 순서는 같아야 한다.

## 3. 계약 — 끝났을 때 참이어야 하는 것

1. **스크립트** `scripts/frontend/split/`(이름은 네가 정해도 된다 — 리포트에):
   - 입력: 통짜 `day.js` 글자 · 통짜 `app.css` 글자(파일 경로 인자). 출력: `backend/day/js/**` · `backend/day/styles/*.css`. 설정 파일 1개(JSON 등 — 구획 머리 → 모듈 · CSS 구획 → 파일 · 예외).
   - 입구 `scripts/split-front.sh <git-ref>`: 그 ref 의 **옛 자리**(`backend/day/static/day.js` · `backend/day/styles/app.css` — dev 는 통짜다)를 꺼내 스크립트에 넣고, 이어서 JS · CSS 빌드까지. ref 를 안 주면 실패(기본값 없음).
     통짜 `day.js` 에 Rollup 래퍼가 있으면(우리 브랜치의 생성물) 거부한다 — 입력은 늘 dev 의 통짜다.
   - **결정적**: 같은 입력 · 같은 설정 → 같은 출력 바이트. 두 번 돌려 `git status` 가 깨끗.
   - **빠짐없이**: 통짜의 모든 줄이 정확히 한 출력 파일의 한 자리로 간다(겹침 · 빠짐 0) — 스크립트가 스스로 검증하고 수를 출력한다.
   - **멈춤**: 설정에 없는 새 머리 · 없어진 머리 · 배정 안 되는 줄 → 실패 + 목록(무엇을 설정에 더하면 되는지까지).
   - 시험(`scripts/frontend/tests/`): 작은 가짜 통짜로 — 배정 · 빠짐없음 · 새 머리에서 멈춤 · 결정적 · 래퍼 있는 입력 거부. CSS 도 같은 모양으로.
2. **JS 결과**: `backend/day/js/index.js`(import 만) · `core.js` · 꼬리 3개 모듈(파일 이름은 조사 후보 `staff-settings` · `room-settings` · `hospital-board` 를 따른다).
   다시 빌드한 `static/day.js` 가 2단계 커밋의 `static/day.js` 와 **머리 지문 줄 말고 글자까지 같다**(diff 원문을 리포트에). 같지 않으면 Rollup 옵션 · 모듈 경계의 빈 줄 처리를 맞춘다.
3. **CSS 결과**: 진입 `app.css` + 구획별 파일(조사 §3-1 의 17구획 후보를 따르되, 고객 차트처럼 떨어져 있는 구획 · 머리 없이 섞인 구획의 경계는 **글자로 다시 찾을 수 있는 기준**(머리 주석 · 접두어가 바뀌는 자리)으로 설정에 적는다).
   다시 빌드한 `day.css` 를 2단계 커밋의 `day.css` 와 **구조로 대조**한다: postcss 로 둘 다 파싱해 (at-rule 문맥 · 선택자 · 선언 목록)의 순서 있는 목록이 같은지 — 대조 스크립트를 `scripts/frontend/split/` 에 두고 결과(규칙 수 · 다른 것 0)를 리포트에.
   `build.mjs` 의 지문 · `--check` 는 **나뉜 파일 전부**를 본다. `test_web_rules.py` 의 CSS 지문 시험도 같이 맞춘다. `app.css` 글자를 읽는 시험(조사 §Q4 — 파이썬 5파일 12줄)은 「styles 폴더의 원본 CSS 전체」를 읽게 최소로 고친다(뜻은 그대로) — 표로.
   Stylelint · Prettier 대상에 나뉜 파일을 넣는다.
4. **다시 돌리기 시연**(이 단계의 관문): scratchpad 사본에서
   (가) 지금 `origin/dev` 를 fetch 해 그 통짜로 `split-front.sh origin/dev` → 성공하면 출력이 무엇이 달라졌는지(dev 가 그 사이 안 바뀌었으면 「같음」).
   (나) 통짜를 일부러 고친 가짜 3벌 — ① 기존 구획 안에 새 함수 · 리스너 추가 ② 파일 끝에 **새 머리**가 달린 새 구획 추가 ③ app.css 에 새 규칙(기존 접두어 · 새 접두어 각 1) — 각각 결과: ①은 자동으로 제 모듈에 · ②는 멈추고 목록 · ③은 기존 접두어 자동 · 새 접두어는 멈춤(또는 설정한 규칙대로)을 보인다.
5. **시험 · 검사**: JS 시험 전체 통과 · 파이썬 관련 시험 통과 · JS/CSS `--check` · lint · format. 깨지는 글자 시험은 최소로 고치고 표로.
6. **문서**: `AGENTS.md` 등에 CSS 원본이 여러 파일이 됐음 · 새 화면의 CSS 는 새 파일 · 진입에 `@import` 한 줄 — 을 지금 문서 말투로. JS 쪽은 「꼬리 3개가 모듈로 나갔다」에 맞게. `scripts/frontend/README.md` 에 `split-front.sh` 사용법(이 스크립트는 마지막 PR 뒤에는 쓸 일이 없다는 것도).

## 4. 먼저 읽을 핵심 파일

- `backend/day/js/index.js` — 구획 머리 주석의 실제 모양(`  // ── … ──` 류 · 꼬리 IIFE 앞 `/* … */` 블록 주석 · 파일 머리 문서 주석 1~62줄)
- `backend/day/styles/app.css` — 구획 머리 주석 모양 · `@import`/`@config`/`@source`/`@font-face` 머리
- `scripts/frontend/build-js.mjs` · `backend/day/styles/build.mjs` — 지문 · `--check`
- `backend/tests/architecture/test_web_rules.py` · `test_screen_copy.py` · app.css 를 읽는 시험들(`git grep -n "app.css" backend/tests scripts`)
- `scripts/frontend/package.json` · `stylelint.config.mjs` · `eslint.config.mjs`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `scripts/frontend/split/`(새) · `scripts/split-front.sh`(새) · `scripts/frontend/tests/` · `scripts/frontend/package.json`(스크립트 줄 · 대상 글롭) · lint 설정(대상 글롭만)
- `backend/day/js/**` · `backend/day/styles/*.css` — **스크립트 출력으로만** · `backend/day/styles/build.mjs`(지문 대상) · 생성물 `backend/day/static/day.js` · `day.css` — **빌드 결과로만**
- `backend/tests/` · `scripts/devtools/` — 이 변경으로 깨지는 것만, 필요한 만큼
- `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md`
- **건드리지 않는다**: 템플릿 · 파이썬 앱 코드 · `deploy/` · `.github/` · `medikit.*` · `htmx*` · `port-generated-edits.mjs`(고칠 것이 보이면 리포트에)

## 6. 구현 단계

1. 시작 sha · `git status`. 기준선: 지금 `static/day.js` · `day.css` 를 scratchpad 에 복사.
2. 통짜 입력을 얻는다: `git show <이 브랜치의 merge-base 인 dev sha>:backend/day/static/day.js` · `…/styles/app.css`(= 지금 `index.js` 와 글자가 같다 · app.css 는 2단계가 `@source` 한 줄과 1단계가 글꼴 url 한 줄을 고쳤다 — **dev 통짜에는 1단계 줄만 있다. `@source` 줄은 스크립트가 진입 파일을 만들 때 새 값으로 쓴다**).
3. JS 옮기기(구획 머리 읽기 → 설정 → 출력 → 빠짐없음 검증) → 빌드 → 계약 2 대조.
4. CSS 옮기기 → 빌드 → 계약 3 구조 대조.
5. 지문 · 시험 · lint 대상 맞추기(계약 3 · 5).
6. 다시 돌리기 시연(계약 4).
7. 문서(계약 6) → 리포트.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/fe-stage3-report.md`
— 시작 sha(2단계 커밋 `016a1574`) · 바꾼 파일 표 · 계약 1~6 줄마다 증거(명령 · 수치 · diff 원문) · 설정 파일의 모양(머리 → 모듈 표 전체) · 고친 시험 표 · 다시 돌리기 시연 결과 · 4단계(코어 쪼개기)에서 스크립트에 더해야 할 변환 목록(네가 본 것 — 특히 **생성물 글자를 지키는 길**: 코어를 모듈 최상위로 내리며 2칸 내어쓰고 Rollup `output.indent: "  "` 로 다시 들여써 생성물 들여쓰기를 지금과 같게 만들 수 있는지 · 그때 꼬리 3개와 이름이 겹치는 것이 있는지를 **재 보기만** 하고 결과를 적어라) · 못 한 것 · 발견.

## 7. 범위 제약 — 하지 말 것

- **코어를 쪼개지 않는다**(`core.js` 는 큰 IIFE 통째). 꼬리 IIFE 껍데기를 벗기지 않는다. import/export 로 이름을 주고받게 하지 않는다(이번 단계 모듈은 서로 이름을 안 쓴다).
- **동작을 바꾸지 않는다.** 규칙 순서 · 선택자 · 선언을 바꾸지 않는다. 버그 · 개선할 점은 리포트 「발견」에만.
- **모듈 · 나뉜 CSS 파일을 손으로 고치지 않는다** — 스크립트를 고쳐 다시 돌린다.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  - JS 시험: `cd scripts/frontend && node --test --test-concurrency=2 tests/*.test.mjs` 만 · 전체는 최대 2회. `npm run test` · `npm run check` 금지(동시 실행 제한이 없다).
  - 파이썬: `cd backend && uv run pytest -q -p no:xdist -m "not infra" <관련 파일>` — `tests/architecture` · `tests/deploy` · `day.js` · `app.css` · `day.css` 를 읽는 시험 파일만. 전체 pytest 금지.
  - `scripts/check.sh` · `scripts/test.sh` 전체 금지 — 코디가 한다.
  - 돌리기 전 `memory_pressure | tail -1` 여유 40% 아래면 기다린다.
- 로컬 스택 · 서버 · 배포 금지. **커밋 · push 금지**(코디가 한다). canonical `/Users/kknaks/git/CENTURION_DAY` 는 읽기(fetch · show)만.
- **`scripts/devtools/verification_*.py` 를 고치지 않는다.** 그 파일들은 형식 검증 영수증(`.agents/skills/verify-day-chart/specs/source-map.json` 의 `sync_receipts` · `verification_sync.RUNNERS`)에 묶여 있어
  한 글자만 바뀌어도 `test_verification_sync.py::test_current_formal_sync_receipts_match_reviewed_source` 가 깨진다(2단계에서 실제로 깨져 되돌렸다). 돌연변이 검증은 생성물 `static/day.js` 글자를 그대로 바꾼다 —
  생성물 글자(들여쓰기 포함)가 그대로면 손댈 일이 없다. 같은 이유로 `source-map.json` 이 적은 파이썬 파일들도 건드리지 않는다.
- 새 의존성 금지(postcss 는 이미 있다). 화면 문구를 지어 넣지 않는다.

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 이 단계의 관문: 계약 2(JS 생성물 글자 같음) · 계약 3(CSS 구조 대조 다른 것 0) · 계약 1 의 결정성(두 번 돌려 깨끗) · 계약 4 시연.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_cc0eba01-8c8a-4dc5-b1d5-196eb4c21359 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
