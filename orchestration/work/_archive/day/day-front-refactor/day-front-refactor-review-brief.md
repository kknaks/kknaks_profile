
# [reviewer] DAY 프론트 리팩토링 1단계 검수 — 정적 파일 전송(압축 · 캐시 · ETag · 글꼴)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 워크트리에는 backend 워커의 **미커밋 변경**이 있다 — 그것이 검수 대상이다. 파일을 고치지 마라.

## 1. SSOT — 먼저 읽을 것

전부 절대경로 · 읽기만. 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/`

- `day-front-refactor-be-brief.md` — **계약(§3 표) · 범위(§5 · §7)의 SoT.** 이것에 대조한다.
- `be-stage1-report.md` — backend 워커가 한 일과 주장. **주장을 믿지 말고 코드로 확인한다.**
- `research-front-map.md` §Q7 · 「발견」 1 · 2 — 왜 하는지(dev 실측).
- 레포 규칙: 워크트리 루트 `AGENTS.md` · `docs/development/quality-gates.md`.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹 정적 파일이 압축 · 캐시 머리 없이 나가고 배포마다 전부 다시 받던 것을, 앱의 정적 서빙(`StaticFiles` 하위형)에서 고쳤다.
화면 동작은 안 바뀌어야 한다. 검수 대상 = `git status` · `git diff`(base `origin/dev` `1a3741e8`) 의 변경 5파일:
`backend/day/web.py` · `backend/day/main.py` · `backend/day/styles/app.css` · `backend/day/static/day.css` · `backend/tests/day/web/test_static_assets.py`.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

be-brief §3 표 그대로. 이 변경은 **dev · prod 서버의 모든 페이지 첫 요청**에 닿는다 — 틀리면 화면이 통째로 안 뜬다(스크립트 · 스타일이 깨진 채 장기 캐시됨).

## 4. 먼저 읽을 핵심 파일

- `backend/day/web.py` 의 `StaticAssets` · `StaticBodies` · `accepts_gzip` 와 상수
- `backend/day/main.py` `static_mount()` · `backend/day/public.py:307`(공개 앱 마운트가 같은 것을 받는지)
- 설치된 Starlette 의 `StaticFiles` · `FileResponse` · `NotModifiedResponse` 원문(`.venv` 안) — 덮어쓴 메서드가 원래 흐름과 어긋나지 않는지
- `backend/tests/day/web/test_static_assets.py`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/review-stage1-report.md`

## 6. 구현 단계 — 볼 것

1. **계약 대조**: be-brief §3 표 줄마다 코드가 그렇게 하는지 · 시험이 정말 그 줄을 검증하는지(이름만 맞고 조건이 헐거운 시험).
2. **조용히 틀리는 자리**(이 검수의 핵심 — 하나씩 코드 경로로 답한다):
   - 압축본을 `Accept-Encoding: gzip` 없는 클라이언트 · `HEAD` · `Range` · 304 응답에 잘못 내는 경로가 있는가. `content-length` 가 압축본 길이와 맞는가.
   - `Vary: Accept-Encoding` 이 압축 대상의 **모든** 응답(원본 · 304 포함)에 붙는가 — 빠지면 중간 캐시가 압축본을 못 푸는 쪽에 준다.
   - ETag: 압축본/원본 구분 · `If-None-Match` 에 `-gzip` 값과 원본 값이 섞여 올 때 · 약한 비교(`W/`) · 여러 값.
   - 장기 캐시(`immutable`)가 **`v` 가 붙은 요청에만** 붙는가. 404 · 오류 응답 · HTML 에 붙을 수 있는 경로가 있는가.
   - 메모리 캐시: 파일이 바뀌는 순간(배포 중 교체 · 개발 중 저장)의 경쟁 — 옛 압축본이 새 ETag 로 나가거나 그 반대. 키 (크기, mtime_ns) 가 같은데 내용이 다른 경우. 잠금 범위 · 예외가 났을 때 잠금 · 캐시 상태.
   - 큰 파일(글꼴 2MB) 을 통째로 읽어 해시할 때 event loop 를 막는가(어느 스레드에서 도는가) · 요청마다 다시 읽는가.
   - 심볼릭 링크 · `follow_symlink` · 디렉터리 · 없는 파일 · 경로 벗어나기가 원래 `StaticFiles` 와 같은가.
   - 프로세스가 여럿(워커 수)일 때 메모리 총량 · 첫 요청 지연.
   - `scripts/devtools/verification.py:90` 의 「서버 정적 = 파일 바이트」 검증이 이 변경으로 깨지는가(요청이 gzip 을 받는가).
   - `_asset_version`(판 해시) · 템플릿의 `?v=` 와 어긋나는 자리가 생겼는가. htmx 의 `?v=2.0.4` 고정 판이 장기 캐시가 되는 것이 안전한가(파일 내용이 바뀌는데 판 글자가 그대로일 위험 — 그걸 잡는 시험이 있는가).
3. **범위**: `git diff --stat` 로 be-brief §5 밖을 건드렸는지. `app.css` · `day.css` 가 글꼴 url 한 줄(과 지문)만 바뀌었는지.
4. **사용자가 실물에서 만날 자리**: 배포 뒤 브라우저에서 무엇을 확인해야 하는지 목록(예: 강력 새로고침 없이 새 판이 실리는가 · 글꼴이 다시 안 받아지는가 · 태블릿 사파리).
5. 판정 **PASS / WARN / FAIL** 과 지적 목록(파일:줄 · 근거 · 고칠 방향 한 줄). FAIL = 머지하면 화면이 깨지거나 계약 위반. WARN = 머지는 되지만 적어 둘 것.

## 7. 범위 제약 — 하지 말 것

- **파일을 고치지 않는다.** 커밋 · stash · checkout 금지.
- **시험 · 빌드는 한 번에 하나. 병렬 금지.** 돌려도 되는 것: `cd backend && uv run pytest -q -p no:xdist tests/day/web/test_static_assets.py` 1회 ·
  의심 가는 경로를 확인하는 한 줄짜리 파이썬(TestClient). **`scripts/check.sh` · `scripts/test.sh` 전체 · JS 시험은 돌리지 마라** — 코디가 한다.
- 로컬 스택 · 서버 접속 · Caddy 금지. 이 변경과 무관한 코드 품평은 하지 않는다.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 근거는 be-brief §3 줄 · Starlette 원문 · HTTP 캐시 규칙(RFC 9110 · 9111 절 번호)으로 댄다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_c40f7a3b-b0b7-4449-962a-38f5607b1290 \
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
