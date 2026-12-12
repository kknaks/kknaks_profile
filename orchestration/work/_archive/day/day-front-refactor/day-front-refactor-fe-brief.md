
# [frontend] DAY 프론트 리팩토링 2단계 — 번들 틀 · 규칙 개정 · 생성물 수정 되돌려 붙이기 도구

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리는 1단계(정적 파일 전송)가 dev 에 머지된 뒤의 dev 최신이다 — 시작할 때 `git log -1` · `git status` 로 깨끗한지 확인하고 sha 를 리포트에 적어라.

## 1. SSOT — 먼저 읽을 것

폴더(절대경로 · 읽기만) = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `plan.md` — 전체 계획 · 코디 결정 16개(**§1 표가 이 단계의 결정 SoT**).
- `research-front-map.md` — 조사 리포트. 이 단계에 필요한 절: **§Q4**(이름에 묶인 곳 408줄 — 깨지는 56줄 표) · **§Q5**(시험이 `day.js` 를 읽는 방식 · 번들별 통과 수) · **§Q6**(번들러 사실) · **§1-5**(읽는 순간 실행 순서) · **부록 C**. 줄 번호는 `1a3741e8` 기준 — 지금 워크트리와 다를 수 있으니 이름으로 다시 찾는다.
- `module-map.json` — 지도(이번 단계에서는 읽기만. 옮기기는 3단계부터).
- 레포 규칙: 워크트리 루트 `AGENTS.md` · `docs/development/medikit-htmx-design-guide.md` · `frontend-engineering.md` · `quality-gates.md` · `scripts/frontend/README.md` · `README.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 작성 JS 가 `backend/day/static/day.js` 한 파일(13,591줄)이다. 이것을 ES 모듈 소스 + 번들로 바꾸는 리팩토링의 **틀**을 세운다.
이번 단계에서 코드는 **쪼개지 않는다** — 지금 `day.js` 글자를 그대로 소스 한 파일로 옮기고, 번들러가 다시 `static/day.js` 를 만들게 한다. 화면 동작은 한 글자도 안 바뀐다.

dev 는 이 작업 중에도 계속 바뀐다(다른 개발자 · 사용자 본인이 새 페이지를 만드는 중). 그래서 이번 단계의 핵심 산출물은 셋이다:
① 빌드 틀 ② 규칙 문서(다른 개발자와 그쪽 에이전트가 새 자리에 쓰게) ③ **옛 방식으로 `static/day.js` 를 고친 브랜치를 살려 주는 도구**.

**코디가 정한 것(다시 묻지 않는다 — plan.md §1)**

- 번들러 = **Rollup** · `format: "iife"` · **`treeshake: false`** · 줄이지 않는다(읽을 수 있는 출력) · 주석 유지.
- 생성물 `backend/day/static/day.js` 는 **지금 이름 · 자리 그대로 커밋한다**(`day.css` 와 같은 방식). 서버 · 이미지 빌드에 node 가 필요 없다는 원칙 유지. `--check`(다시 빌드 = 커밋본)로 지킨다.
- 시험은 **생성물 `static/day.js` 를 계속 읽는다** — JS 시험(`production.mjs` 등) · 파이썬 글자 시험의 경로를 바꾸지 않는다.
- lint · format 은 **소스**에 건다. 생성물은 lint · format 대상에서 뺀다.
- 소스 자리 = **`backend/day/js/`** · 진입 `backend/day/js/index.js`. (이번 단계에는 이 파일 하나.)

## 3. 계약 — 끝났을 때 참이어야 하는 것

1. **생성물이 원본과 같다.** 새로 빌드한 `static/day.js` 와 이 단계 시작 시점의 `static/day.js` 의 차이가 **Rollup 래퍼 줄(머리 · 꼬리 몇 줄)뿐**이다.
   들여쓰기 · 주석 · 빈 줄 · 문장 순서가 같아야 한다(`output.indent: false` 등). 코어 IIFE 의 `"use strict"` 는 그대로이고 **꼬리 IIFE 3개는 지금처럼 비엄격**이어야 한다
   (`output.strict: false` 등 — Rollup 이 바깥에 `'use strict'` 를 올리면 꼬리가 엄격 모드로 바뀐다. 그건 동작 변경이다). 차이 줄을 리포트에 전부 붙인다.
2. **빌드가 재현된다.** 같은 입력 → 같은 바이트. 생성물 머리에 `day.css` 처럼 지문(소스 전체 sha256 · 도구 판) 한 줄. `--check` 는 다시 빌드한 결과가 커밋본과 다르면 실패.
   지문 · 검사는 **소스 폴더의 모든 파일**을 본다(3단계부터 파일이 늘어난다).
3. **명령.** `scripts/build-js.sh`(= `build-css.sh` 와 같은 모양) · `scripts/frontend/package.json` 의 `build` 는 CSS + JS 둘 다 · `check` 는 JS `--check` 포함 ·
   `lint` · `format:check` 대상은 `backend/day/js/**`(ESLint `sourceType: "module"` · `effect-boundary` 규칙 그대로 적용)이고 `static/day.js` 는 빠진다.
   `scripts/setup-local.sh` · `scripts/devtools/checking.py` · CI 워크플로가 지금 `npm run check` 를 부르는 흐름은 그대로 통과해야 한다.
4. **Tailwind `@source`.** `app.css` 의 `@source "../static/day.js"` 를 소스 폴더로 바꾼다. 다시 빌드한 `day.css` 는 **머리 지문 줄 말고 같아야 한다**(다르면 원인을 리포트에).
5. **시험.** JS 시험 전부 통과(조사 때 238개) · 파이썬 시험 전부 통과. 생성물 모양 때문에 깨지는 글자 시험이 있으면 **시험 쪽을 최소로** 고친다(뜻은 그대로) — 무엇을 왜 고쳤는지 표로.
   돌연변이 검증(`scripts/devtools/verification_cases.py` · `verification_branches.py` — `day.js` 글자를 바꿔 대조군을 만든다)이 깨지면 「소스 글자를 바꾸고 다시 빌드」로 맞춘다.
6. **규칙 문서.** `AGENTS.md`(「JS 는 `static/day.js` 하나」 · 폴더 표) · `medikit-htmx-design-guide.md` · `frontend-engineering.md` · `quality-gates.md` · `scripts/frontend/README.md` · `README.md` 를 고친다. 담을 것:
   - 작성 JS 의 소스는 `backend/day/js/` · `static/day.js` 는 **생성물 — 손으로 고치지 않는다** · 고친 뒤 `scripts/build-js.sh` · 생성물을 함께 커밋.
   - 새 화면 · 새 부품의 JS 는 **새 모듈 파일**로 쓴다(`index.js` 에 덧붙이지 않는다). 기존 코드는 화면별 모듈로 옮기는 중 — 옮긴 것은 다시 합치지 않는다.
   - 생성물 충돌은 손으로 합치지 않는다 — 아무 쪽이나 받고 다시 빌드.
   - 옛 방식으로 `static/day.js` 를 고친 브랜치는 아래 7의 도구로 소스에 되돌려 붙인다.
   - 문구는 지금 문서의 말투 · 길이를 따른다. 이번 단계에 실제로 있는 것만 쓴다(CSS 나누기는 아직 — 쓰지 않는다).
7. **되돌려 붙이기 도구** `scripts/frontend/port-generated-edits.mjs`(+ `scripts/port-js-edits.sh`).
   - 상황: 누군가 옛 방식으로 `static/day.js`(생성물)를 직접 고친 브랜치를 dev 위로 올렸다. 워크트리의 `static/day.js` ≠ 소스에서 다시 빌드한 결과.
   - 하는 일: 소스에서 새로 빌드(소스맵 포함 · 임시 폴더) → 워크트리 `static/day.js` 와의 차이(덩어리)를 구함 → 덩어리마다 **소스맵으로 소스 파일 · 줄을 찾아** 같은 수정을 소스에 적용
     → 다시 빌드 → 결과가 워크트리의 고친 `static/day.js` 와 **바이트로 같으면 성공**. 같지 않으면 못 옮긴 덩어리(생성물 줄 · 소스 후보)를 내고 0 이 아닌 값으로 끝난다(소스는 원래대로 되돌림).
   - 소스가 한 파일일 때만이 아니라 **여러 모듈일 때도** 되게 짓는다(소스맵 기준). 래퍼 줄만 걸친 수정 · 두 모듈 경계에 걸친 덩어리는 「못 옮김」으로 보고.
   - 시험: `scripts/frontend/tests/` 에 — 줄 고침 · 새 함수 추가 · 줄 삭제 · 파일 끝에 새 구획 추가 · 못 옮기는 경우(래퍼) 각 1개. 모듈 2개짜리 작은 가짜 소스로도 1개.
   - `--dry-run`(무엇을 어디에 옮길지만 출력).
   - 소스맵은 커밋하지 않는다(도구가 그때 만든다).

## 4. 먼저 읽을 핵심 파일

- `backend/day/static/day.js`(머리 주석 1~62줄 · 큰 IIFE · 꼬리 IIFE 3개) — 소스로 옮길 글자
- `backend/day/styles/build.mjs` · `tailwind.config.mjs` · `app.css:1~25` — CSS 빌드가 하는 방식(지문 · `--check` · 도구 찾는 법 `DAY_CSS_TOOLS`)을 그대로 본뜬다
- `scripts/frontend/package.json` · `eslint.config.mjs` · `effect-boundary.mjs` · `tests/production.mjs` · `tests/res-dom.mjs` · `bombadil/`
- `scripts/build-css.sh` · `scripts/setup-local.sh` · `scripts/devtools/checking.py` · `verification*.py` · `.github/workflows/checks.yaml`
- `backend/tests/architecture/test_web_rules.py` · `test_screen_copy.py` · `backend/tests/deploy/test_check_workflow.py` — 정적 파일 · 빌드 명령을 아는 시험
- `taut.toml` — 새 폴더 · 파일을 역할 표에 올려야 하는지

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/js/`(새 폴더) · `backend/day/static/day.js`(**빌드 결과로만** — 손으로 고치지 않는다) · `backend/day/styles/app.css` 의 `@source` 한 줄 · 그 빌드 결과 `backend/day/static/day.css`
- `scripts/frontend/`(package.json · lock · eslint 설정 · 새 도구 · 시험) · `scripts/build-js.sh` · `scripts/port-js-edits.sh` · `scripts/build-css.sh` · `scripts/setup-local.sh`(필요한 만큼)
- `scripts/devtools/` · `backend/tests/` — **이 변경으로 깨지는 것만, 필요한 만큼**
- `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md` · `taut.toml`(새 자리 등록이 필요할 때만)
- **건드리지 않는다**: 템플릿 · `backend/day/web.py` · `main.py` · 라우터 · `deploy/` · `medikit.*` · `htmx*` · `.github/`(꼭 필요하면 고치지 말고 리포트에 적어라)

## 6. 구현 단계

1. 시작 sha · `git status` 확인. **기준선**: 지금 `static/day.js` 를 scratchpad 에 복사해 둔다(계약 1 의 비교 기준).
2. Rollup 을 `scripts/frontend` devDependency 로 추가(정확한 판 고정 · lock 갱신). `backend/day/js/build.mjs`(또는 `scripts/frontend/` 안 — CSS 빌드와 같은 자리 규칙을 따른다) 작성: 빌드 · `--check` · 지문.
3. `static/day.js` 글자를 `backend/day/js/index.js` 로 옮긴다. **글자를 고치지 않는다**(ES 모듈로 파싱되기 위해 꼭 필요한 것이 있으면 그 줄과 이유를 리포트에).
4. 빌드 → 기준선과 diff → 계약 1 이 될 때까지 Rollup 옵션을 맞춘다.
5. lint · format · `@source` · 명령 · 설치 스크립트 · 검사 흐름(계약 3 · 4).
6. 시험을 돌려 깨지는 것만 고친다(계약 5).
7. 되돌려 붙이기 도구 + 시험(계약 7).
8. 규칙 문서(계약 6).
9. 리포트.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/fe-stage2-report.md`
— 시작 sha · 바꾼 파일 표 · **계약 1~7 줄마다 증거**(명령 · 수치 · 생성물 diff 원문) · 고친 시험 표(파일:줄 · 전 → 후 · 이유) · 도구 사용법 3줄 · 못 한 것 · 발견.

## 7. 범위 제약 — 하지 말 것

- **코드를 쪼개지 않는다.** 모듈 분리 · import/export 추가 · 함수 이동은 3단계다. `index.js` 는 옛 `day.js` 글자 그대로.
- **동작을 바꾸지 않는다.** 버그 · 개선할 점은 고치지 말고 리포트 「발견」에 한 줄씩.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  - JS 시험: `cd scripts/frontend && node --test --test-concurrency=2 tests/*.test.mjs` **만**(`npm run test` · `npm run check` 는 동시 실행 제한이 없다 — 돌리지 마라). 전체는 **최대 2회**(중간 1 · 마지막 1), 그 사이에는 관련 파일만.
  - 파이썬: `cd backend && uv run pytest -q -p no:xdist <관련 파일>` — `day.js` 글자를 읽는 시험 파일들(조사 §5-3 의 13개)과 `tests/architecture` · `tests/deploy` 만. 전체 pytest 는 돌리지 마라.
  - **`scripts/check.sh` · `scripts/test.sh` 전체를 돌리지 마라** — 코디가 한다.
  - 시험을 돌리기 전에 `memory_pressure | tail -1` 로 여유가 40% 아래면 기다린다.
- 로컬 스택(docker) · 서버 접속 · 배포 금지. 사용자 포트 · 프로세스를 건드리지 않는다.
- 새 의존성은 Rollup(과 소스맵을 읽는 데 꼭 필요하면 1개)만. 그 밖은 추가하지 말고 리포트에 적는다.
- 화면 문구를 지어 넣지 않는다(이번 단계는 화면을 안 건드린다).

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 이 단계의 관문: 계약 1(diff 원문) · 계약 2(`--check` 두 번 연속 같은 결과) · JS 시험 전체 1회 통과 수 · 도구 시험.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_99bd51a1-8e90-4e24-8b49-1eb273922af0 \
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
