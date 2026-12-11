
# [backend] DAY 프론트 리팩토링 1단계 — 정적 파일 전송 무게(압축 · 캐시 머리 · 글꼴 형식)

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 아래 「읽을 것」이 전부다. 이 워크트리는 뒤에 frontend · reviewer 워커가 이어 쓴다 — 지금은 너 혼자다.

## 1. SSOT — 먼저 읽을 것

- 레포 규칙: 워크트리 루트 `AGENTS.md` · `docs/development/quality-gates.md` · `docs/development/frontend-engineering.md` ← 구조 · 검사의 SoT.
- 조사 리포트(절대경로 · 읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/research-front-map.md`
  — **§Q7(브라우저 무게 실측) · §Q4(이름에 묶인 곳) · 「발견」 1 · 2** 만 읽으면 된다. 줄 번호는 `1a3741e8` 기준(이 워크트리 base 와 같다).
- 계획: 같은 폴더 `plan.md` §1 의 11 · 12 · 13번(단, 11번은 아래 §2 로 **바뀌었다** — 이 브리프가 이긴다).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹은 모든 페이지가 `base.html` 로 같은 정적 파일을 싣는다. dev 실측(2026-12-11):
`/static/day.js` 534,045B · `day.css` 249,817B 가 **압축 없이 · `Cache-Control` 없이** 나가고, ETag 가 파일 mtime 기반이라
**배포할 때마다 글꼴(2.06MB)까지 전부 다시 받는다.** 글꼴은 `content-type: application/octet-stream` 으로 나간다.

이번 단계는 **화면 동작은 그대로 두고 정적 파일의 전송만** 고친다. 프론트 구조 리팩토링(2단계~)과는 따로 머지된다.

**코디가 정한 것(다시 묻지 않는다)**

- **압축 · 캐시는 앱(FastAPI 정적 서빙)에서 한다. Caddy 는 건드리지 않는다.** 앞단 Caddy 는 dev · prod 가 같이 쓰고(사이트 블록 둘 · `mem_limit: 128m`)
  2026-12-10 에 메모리 한도 장애가 있었다. 앱에서 하면 dev 배포로만 바뀌고 prod 는 사용자가 prod 를 배포할 때 따라간다.
- **요청마다 압축하지 않는다.** 압축할 파일은 몇 개뿐이다 — 한 번 압축한 결과를 메모리에 두고 다시 쓴다(파일이 바뀌면 다시). 일반 `GZipMiddleware` 를 앱 전체에 걸지 않는다
  (SSE `text/event-stream` · HTML 조각 응답 동작을 바꾸지 않는다).
- gzip 만(표준 라이브러리). brotli 등 새 의존성은 넣지 않는다.
- 글꼴 글자를 빼거나 글꼴 파일을 나누지 않는다(이번 범위 아님).

## 3. 계약 — 끝났을 때 dev 에서 보여야 하는 응답

| 요청 | 응답 |
|---|---|
| `GET /static/day.js?v=<판>` · `Accept-Encoding: gzip` | `content-encoding: gzip` · `vary: Accept-Encoding` · `cache-control: public, max-age=31536000, immutable` · 본문을 풀면 파일과 바이트가 같다 |
| 같은 요청 · `Accept-Encoding` 없음 | 압축 없이 · `vary: Accept-Encoding` · 같은 `cache-control` |
| `GET /static/day.js`(`v` 없음) | 압축은 위와 같이 · `cache-control: no-cache`(매번 재확인 — 지금과 같은 결과) |
| 텍스트 정적(`.js` · `.css` · `.txt` 등) | 압축 대상. 이미 압축된 형식(`.woff2` · 이미지)은 압축하지 않는다 |
| `GET /static/PretendardVariable.woff2?v=…` | `content-type: font/woff2` · 장기 캐시 |
| ETag | **내용 기반**(같은 내용이면 배포가 달라도 같은 값) · 압축본과 원본의 ETag 가 서로 다르다 · `If-None-Match` → 304 |
| 조건부 요청 · `Range` · `HEAD` · 없는 파일 404 · 경로 벗어나기 차단 | 지금 `StaticFiles` 와 같은 결과 |

- `v` 가 붙으면 장기 캐시, 안 붙으면 재확인 — 이 한 줄 규칙만 둔다(`v` 값이 지금 판과 맞는지 서버가 따지지 않는다).
- **글꼴에 판을 붙인다**: `backend/day/styles/app.css` 의 `@font-face` `url("PretendardVariable.woff2")` 한 줄에 글꼴 파일 내용에서 나온 고정 판(`?v=<내용 해시 앞 12자리>`)을 붙이고
  `scripts/build-css.sh` 로 `backend/day/static/day.css` 를 다시 빌드해 같이 둔다. 이 두 파일은 **그 한 줄(과 빌드 결과)만** 고친다 — 다른 규칙을 건드리지 마라.
- `htmx.min.js?v=2.0.4` · `htmx-ext-sse.js?v=2.2.4` 는 이미 판이 있다 — 템플릿을 고치지 않는다.

## 4. 먼저 읽을 핵심 파일

- `backend/day/main.py:64` `static_mount()` · `backend/day/public.py:307` — 정적 마운트(공개 앱도 같은 것을 쓰는지 확인)
- `backend/day/web.py:44–70` — `ASSET_NAMES` · `_asset_version`(내용 해시 — 같은 생각을 ETag 에 쓴다)
- `backend/tests/day/web/test_board_page_board_controller.py:85–93` · `backend/tests/architecture/test_web_rules.py` — 정적 파일 · 판 시험이 있는 자리
- `scripts/devtools/verification.py:90` — 서버 정적 응답을 파일 바이트와 비교하는 검증(압축 때문에 깨지지 않는지)
- `backend/day/styles/app.css:19–24` · `backend/day/styles/build.mjs` · `scripts/build-css.sh`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/` 중 정적 서빙에 필요한 곳(`main.py` · `web.py` · 새 파일 1개 정도 — 위치는 `AGENTS.md` 구조를 따른다) · 그 시험(`backend/tests/`)
- `backend/day/styles/app.css` 의 `@font-face` url 한 줄 · 빌드 결과 `backend/day/static/day.css`
- `scripts/devtools/verification.py` — 위 변경으로 깨질 때만, 필요한 만큼
- **건드리지 않는다**: `deploy/`(Caddyfile · compose 포함) · `backend/day/static/day.js` · 템플릿 · `pyproject.toml` · `uv.lock` · `.github/`

## 6. 구현 단계

1. 지금 응답을 시험으로 고정한다(TestClient 로 §3 표의 「지금과 같은 결과」 줄부터).
2. 정적 서빙을 §3 계약대로 바꾼다. 압축 결과는 파일(경로 · 크기 · mtime 또는 내용 해시) 단위로 메모리에 한 번만 — 요청이 몰려도 같은 파일을 여러 번 압축하지 않게.
3. 글꼴 url 에 판 · `day.css` 다시 빌드 · `build.mjs --check` 통과.
4. 시험: §3 표의 줄마다 하나. 압축본을 풀어 원본과 바이트 비교 · 304 · `Range` · `HEAD` · 404.
5. 리포트를 쓴다(아래).

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/be-stage1-report.md`
— 바꾼 파일 · §3 표 줄마다 시험 이름과 결과 · 메모리에 두는 압축본 총량(바이트) · `scripts/check.sh` 가 시험을 **어떻게 병렬로 돌리는지**(명령 · 워커 수 — 코디가 전체 검사를 돌릴 때 쓴다) · 못 한 것.

## 7. 범위 제약 — 하지 말 것

- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 이 컴퓨터는 오늘 병렬 시험으로 메모리 17GB · load 50 까지 갔다. `pytest` 는 네가 만들거나 고친 시험 파일만, `-n` 병렬 옵션 없이.
  **`scripts/check.sh` · `scripts/test.sh` 전체를 돌리지 마라** — 전체 검사는 코디가 한다. JS 시험(`node --test`)은 이번 범위가 아니다(안 돌린다).
- 화면 동작 · 템플릿 · JS 를 바꾸지 않는다. 프론트 리팩토링을 시작하지 않는다.
- Caddy · compose · 배포 워크플로를 바꾸지 않는다. 서버(dev · prod)에 접속하지 않는다. 로컬 스택(docker)을 띄우지 않는다 — TestClient 로 확인한다.
- 버그 · 개선할 점을 발견하면 고치지 말고 리포트 「발견」에 한 줄씩.
- 새 의존성 추가 금지. 키 · 토큰을 리포트에 적지 않는다.

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- CSS 를 다시 빌드했으면 `node backend/day/styles/build.mjs --check` 1회.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_84b5cc76-3115-4a03-b742-4f556f40a5fc \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
