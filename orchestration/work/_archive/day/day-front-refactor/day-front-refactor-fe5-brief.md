
# [frontend] DAY 프론트 리팩토링 5단계(마지막) — 갈라진 브랜치 들이는 도구 · 최신 dev 다시 돌리기 예행 · 리눅스 바이트 확인 · 문서 마감

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리 브랜치 `kknaksss/day-front-refactor` 에는 2 · 3 · 4단계가 커밋돼 있다 — 시작할 때 `git log -5` · `git status` 로 깨끗한지 확인하고 sha 를 리포트에 적어라.

## 1. SSOT — 먼저 읽을 것

폴더(절대경로 · 읽기만) = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `plan.md` · `_RESUME.md`(§1 의 [!] 목록 · §2 결정 표) — 전체 흐름. **2~5단계는 dev 에 머지하지 않고 이 브랜치에 쌓아 끝에 PR 하나.**
- `fe-stage4-report.md` — 4단계 결과(모듈 37 · `names.js` · 차이 목록 ⓐ~ⓖ · setter · rename · 「마지막 단계에서 할 것」 · 「추가 지시 02 반영」).
- `review-stage4-report.md` — **§6-10 「마지막 단계에 넘길 위험 목록」 7개** · 되돌려 붙이기 도구 실측.
- `fe-stage3-report.md` · `review-stage3-report.md` — 옮기는 스크립트(`scripts/frontend/split/`)의 설정 · 멈춤 · 수 기록.
- `fe-stage2-report.md` — 「생성물이 되기 전에 갈라진 브랜치」를 처음 다룬 기록(발견 2 · W1 실측).
- 레포 규칙: 워크트리 루트 `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 통짜 `backend/day/static/day.js`(13,591줄) · `backend/day/styles/app.css`(12,397줄)를 모듈 37개 · CSS 17파일로 나누는 리팩토링이 이 브랜치에서 끝났다. 모듈은 손으로 만든 것이 아니라 `scripts/split-front.sh <ref>` 가 dev 의 통짜에서 낸 출력이고, 생성물은 「통짜 + 설명되는 차이」와 글자까지 같다.

**dev 는 아직 통짜다.** 다른 개발자와 사용자 본인이 지금도 dev 의 통짜를 고치는 브랜치를 갖고 있다. 이 PR 이 dev 에 들어가는 순간 그 브랜치들은 「없어진 통짜를 고친 브랜치」가 된다.
이번 단계는 그 순간을 준비한다: ① **그런 브랜치를 모듈 구조로 들이는 도구** ② PR 직전에 코디가 할 「최신 dev 에 다시 돌리기」의 예행과 절차 ③ CI 환경(리눅스 · node 22.15)에서의 바이트 확인 ④ 문서 마감.

**코디가 정한 것(다시 묻지 않는다)**

- `scripts/frontend/split/` 과 `scripts/split-front.sh` 는 **PR 에 남긴다** — 갈라진 브랜치를 들이는 데 쓴다. (지우는 것은 나중 일이다.)
- 갈라진 브랜치를 들이는 길 = **「그 브랜치의 통짜를 나눈 결과」와 「갈라진 자리(base)의 통짜를 나눈 결과」의 모듈 diff 를 지금 모듈에 3-way 로 적용**한다. 사람이 2칸 내어쓰기 · setter · rename 을 손으로 맞추지 않는다.
- PR 이 머지되기 직전의 dev 커밋에 태그를 단다(이름 **`front-monolith-last`** — 코디가 머지 때 단다). 도구는 이 태그를 기본 base 로 쓴다.
- 화면 글자는 고치지 않는다(`partials/kit_page.html:19` 의 `styles/app.css` 는 화면에 보이는 글자다 — 그대로 두고 리포트에 적는다).

## 3. 계약 — 끝났을 때 참이어야 하는 것

1. **들이는 도구** `scripts/adopt-front-refactor.sh`(+ `scripts/frontend/split/` 안의 구현 · 이름은 바꿔도 된다):
   - 쓰는 자리: 통짜를 고친 브랜치에서 `git merge origin/dev`(모듈 구조의 dev)를 하면 `static/day.js` · `styles/app.css` · `static/day.css` 가 충돌한다. **그 충돌 상태에서**(또는 그 셋을 dev 쪽으로 받은 직후) 이 도구를 돌린다.
   - 하는 일: ⓐ `mine` = 머지 전 내 브랜치 끝(`HEAD` — 머지 중에도 HEAD 는 내 브랜치다)의 통짜 `day.js` · `app.css` ⓑ `base` = `git merge-base HEAD front-monolith-last`(인자로 바꿀 수 있음)의 통짜 ⓒ 둘을 각각 임시 폴더에 `split`(같은 설정) ⓓ 모듈 · CSS 파일마다 `git merge-file`(지금 작업 트리의 파일 ← base 결과 → mine 결과)로 3-way 적용 · 새로 생긴 파일은 더하고(`names.js` · `app.css` 의 `@import` 줄 포함 — 이 두 파일도 3-way) ⓔ 통짜였던 세 파일은 dev 쪽으로 정리(`static/day.js` · `day.css` 는 다시 빌드 · `app.css` 는 3-way 결과) ⓕ JS · CSS 빌드 → `--check` ⓖ 무엇을 어느 파일에 적용했는지 · 충돌이 남은 파일(충돌 표시)을 출력. 충돌이 남으면 0 이 아닌 값.
   - `mine` 과 `base` 의 통짜가 같으면(프론트를 안 고친 브랜치) 「할 일 없음」 + 세 파일을 dev 쪽으로 받는 것만.
   - 내 브랜치가 **새 구획 머리 · 새 CSS 접두어**를 넣었으면 split 이 멈춘다 — 그때 무엇을 `split.config.json` 에 더하고 다시 돌리면 되는지 안내가 나와야 한다(split 의 멈춤 문구 그대로면 된다). 설정을 더한 채 도구를 다시 돌릴 수 있어야 한다(base 쪽 split 은 그 머리가 없어도 멈추지 않게 — 「없어진 머리」 검사가 base 에서 걸리지 않는 길을 만든다).
   - `--dry-run`(어느 파일에 무엇이 갈지만).
   - 작업 트리가 더럽거나(머지 충돌 셋 말고) base 를 못 찾으면 분명한 문구로 멈춘다. 원본을 반쯤 쓴 채 죽지 않는다(임시 폴더에서 다 만든 뒤 적용).
   - **시험**(`scripts/frontend/tests/` · 작은 가짜 통짜 + 임시 git 저장소): ① 기존 함수 고침 ② 기존 구획에 새 함수 + 다른 구획에서 부름(export/import 자동) ③ 다른 구획 `let` 에 새 대입(setter 자동) ④ 시술실 관리의 `drag` 를 쓰는 새 줄(rename 자동) ⑤ 파일 끝 새 구획(멈춤 → 설정 더하고 다시 → 새 모듈 + `names.js` 한 줄) ⑥ CSS 기존 파일 새 규칙 · 새 파일 ⑦ dev 가 같은 줄을 고쳐 3-way 충돌이 남는 경우(충돌 표시 · exit ≠ 0) ⑧ 프론트를 안 고친 브랜치.
   - **실제 크기 시연**(scratchpad 클론 · 이 레포의 진짜 통짜): `c8100058` 에서 갈라진 가짜 브랜치(①~⑥을 실제 `day.js` · `app.css` 에) → 이 브랜치(모듈 구조)를 dev 로 삼아 머지 → 도구 → 빌드 · `--check` · lint · format 통과 · 그 브랜치의 수정이 전부 모듈에 있는지 대조. 결과를 리포트에.
2. **최신 dev 에 다시 돌리기 — 절차서 + 예행**: 코디가 PR 직전에 할 일을 명령 순서로 `scripts/frontend/README.md` 가 아니라 **리포트에**(레포 문서 아님) 적는다:
   `git fetch` → 이 브랜치에 `git merge origin/dev`(통짜 셋 충돌 → 우리 쪽으로) → `scripts/split-front.sh origin/dev`(멈추면 설정 · 수 기록 갱신) → `npm run lint` · `format:check` → `--check` 두 번 → 돌연변이 대상 글자 1번 → 커밋.
   **예행**(scratchpad 클론): dev 가 그 사이 ⓐ 기존 구획 고침 ⓑ 새 함수 ⓒ CSS 새 규칙 ⓓ (프론트와 무관한 파이썬 파일) 을 넣었다고 치고 위 절차를 실제로 밟아 본다. 걸린 자리 · 손이 간 자리를 전부 적는다.
   `origin/dev` 가 지금 `c8100058` 에서 실제로 움직였으면 그 진짜 dev 로도 한 번(사본에서 — 워크트리는 건드리지 않는다).
3. **리눅스 · node 22.15 바이트 확인**: scratchpad 사본에서 `docker run --rm -v <사본>:/w -w /w node:22.15.0 sh -c '…'` 로 `npm --prefix scripts/frontend ci --ignore-scripts` → `node scripts/frontend/build-js.mjs --check` → `node backend/day/styles/build.mjs --check` → (git 이 있어야 하면 사본을 git 저장소로) `scripts/split-front.sh c8100058 --check`. 컨테이너 **하나 · 한 번**. 다르면 무엇이 다른지(바이트 diff 첫 자리).
   docker 가 안 되면 「확인 안 됨」으로 두고 코디가 PR 의 CI 로 확인한다(그렇게 적어라).
4. **문서 마감**:
   - `AGENTS.md` · `README.md` 에 「통짜를 고친 브랜치를 들이는 법」 절을 다시 넣는다: `git merge origin/dev` → `scripts/adopt-front-refactor.sh --dry-run` → 실행 → 확인 → 커밋 — 5줄 안. `rebase` 대신 `merge` 를 쓰는 이유 한 줄(커밋마다 충돌).
   - 4단계 리포트 「남는 것」 · 3단계 「뒤 단계에서 다시 고칠 문장」 중 남은 것 처리: `backend/day/templates/ui.html:1`(주석) · `app/lib/ui/theme.dart:1` · `app/lib/ui/reservation_table.dart:14,37,50`(주석)의 `styles/app.css` 언급을 지금 파일 이름으로 — **주석만.** `kit_page.html:19` 는 화면 글자라 그대로(리포트에).
   - `scripts/frontend/README.md`: split · adopt · port 세 도구가 각각 언제 쓰는 것인지 표 하나. split-front 의 수명 문장을 「갈라진 브랜치가 다 들어올 때까지」로.
   - 낡은 문장 전수: `git grep -n -E "day\.js 하나|static/day\.js\`? 하나|app\.css 한 파일|core\.js"` 등으로 레포 문서 · 주석에서 통짜 시절 말을 찾아 표로(고친 것 / 뜻이 맞아 둔 것).
5. **검사**: JS 시험 전체 통과 · 관련 파이썬 통과 · JS/CSS `--check` · lint · format · `split-front.sh c8100058 --check` 관문 · 돌연변이 대상 글자 1번. 모듈 · 생성물 글자는 이번 단계에서 **바뀌지 않는다**(`git diff --stat -- backend/day/js backend/day/static` = 0 — 주석을 고친 템플릿 말고).
6. **PR 본문에 쓸 재료**(리포트 끝에): 다른 개발자에게 전할 안내문 7줄 안(무엇이 바뀌었나 · 처음 한 번 할 일 · 통짜를 고친 브랜치는 어떻게 · 새 화면은 어디에 · 다른 모듈 이름 · `let` · 막히면 볼 문서).

## 4. 먼저 읽을 핵심 파일

- `scripts/frontend/split/split-front.mjs` · `split-js.mjs` · `common.mjs` · `split.config.json` · `split.counts.json` · `outputs.json` · `compare-js.mjs` · `compare-css.mjs` · `scripts/split-front.sh`
- `scripts/frontend/port-generated-edits.mjs`(임시 폴더에서 만들고 적용 · 되돌리기 방식 — 본으로)
- `backend/day/js/names.js` · `backend/day/styles/app.css`(3-way 대상이 되는 두 진입)
- `backend/tests/architecture/test_web_rules.py`(names.js · @import 집합 시험 — 도구가 낸 결과가 통과해야 한다)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `scripts/adopt-front-refactor.sh`(새) · `scripts/frontend/split/**`(도구 구현 · base 쪽 split 을 위한 옵션) · `scripts/frontend/tests/` · `scripts/frontend/package.json`(lint · format 대상에 새 파일)
- `AGENTS.md` · `README.md` · `docs/development/*.md` · `scripts/frontend/README.md`
- 주석만: `backend/day/templates/ui.html:1` · `app/lib/ui/theme.dart` · `app/lib/ui/reservation_table.dart`
- **건드리지 않는다**: `backend/day/js/**` · `backend/day/styles/**` · `backend/day/static/**`(이번 단계에서 글자 변화 0) · `scripts/devtools/` · `.agents/` · 파이썬 앱 코드 · `deploy/` · `.github/` · 화면 글자

## 6. 구현 단계

1. 시작 sha · `git status` · `git fetch`(canonical `/Users/kknaks/git/CENTURION_DAY` 는 fetch · show 만) — `origin/dev` 가 `c8100058` 에서 움직였는지 적는다.
2. 들이는 도구: 설계 → 작은 가짜 통짜 시험 → 구현 → 실제 크기 시연(계약 1).
3. 다시 돌리기 예행 + 절차서(계약 2).
4. 리눅스 바이트 확인(계약 3).
5. 문서 마감(계약 4) → 검사(계약 5) → 리포트.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/fe-stage5-report.md`
— 시작 sha · dev 가 움직였는지 · 계약 1~6 증거 · 도구 사용법 · 시연 원문(명령과 출력) · **코디용 절차서**(PR 직전 명령 순서 · 머지 직후 태그) · 리눅스 결과 · 낡은 문장 표 · 안내문 · 못 한 것 · 발견.

## 7. 범위 제약 — 하지 말 것

- **모듈 · CSS · 생성물을 바꾸지 않는다.** 스크립트 설정(`split.config.json`)의 기존 항목 뜻을 바꾸지 않는다(도구를 위한 새 옵션은 된다 — `split-front.sh c8100058` 출력이 그대로여야 한다).
- **동작을 바꾸지 않는다.** 화면 글자를 고치지 않는다. 버그 · 개선할 점은 「발견」에만.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다.
  - JS 시험: `cd scripts/frontend && node --test --test-concurrency=2 tests/*.test.mjs` 만 · 전체는 최대 2회. `npm run test` · `npm run check` 금지.
  - 파이썬: `cd backend && PYTHONPATH=.. uv run pytest -q -p no:xdist -m "not infra" tests/architecture tests/deploy tests/devtools/test_verification_sync.py` 정도만. 전체 pytest 금지.
  - `scripts/check.sh` · `scripts/test.sh` 전체 금지 — 코디가 한다.
  - docker 는 계약 3 의 컨테이너 **하나 · 한 번**만(로컬 스택 금지 · 끝나면 컨테이너가 남지 않게 `--rm`). 돌리기 전 `memory_pressure | tail -1` 여유 40% 아래면 기다린다.
- 서버 · 배포 금지. **커밋 · push · 태그 금지**(코디가 한다). 워크트리에서 `git merge` 를 하지 않는다 — 머지 · 다시 돌리기 예행은 전부 scratchpad 클론에서.
- 새 의존성 금지. 막히면 30분 넘게 혼자 돌지 말고 `[질문]`.

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 이 단계의 관문: 계약 1 의 실제 크기 시연(수정 전부 모듈에 · 검사 통과) · 계약 2 예행이 절차서대로 끝까지 감 · 계약 5(모듈 · 생성물 글자 변화 0).
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_1ad542f7-8783-4d4c-8af8-acc4562b8148 \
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
