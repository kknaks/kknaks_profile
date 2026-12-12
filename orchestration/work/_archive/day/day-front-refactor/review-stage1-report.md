# 리뷰 리포트 — day-front-refactor 1단계(정적 파일 전송) / code (2026-12-11)

대상: 워크트리 `day-front-refactor` 미커밋 변경(base `origin/dev` `1a3741e8`) —
`backend/day/web.py` · `backend/day/main.py` · `backend/day/styles/app.css` · `backend/day/static/day.css` · `backend/tests/day/web/test_static_assets.py`(신규).
대조 기준: `day-front-refactor-be-brief.md` §3(계약) · §5(범위), Starlette 1.10.0 `staticfiles.py` · `responses.py` 원문, RFC 9110 · 9111.

## 판정: WARN

머지해도 화면이 깨지거나 계약을 어기는 자리는 찾지 못했다. FAIL 0 · WARN 4 · 참고 3.
실행: `cd backend && uv run pytest -q -p no:xdist tests/day/web/test_static_assets.py` 1회 → **45 passed (0.95s)**. 의심 경로는 TestClient 한 줄 스크립트로 따로 확인했다(아래 「확인한 것」).

## FAIL

없음.

## WARN

### W1. `gzip;q=0, *` 를 받으면 압축본을 보낸다 — `backend/day/web.py:132–146` (`accepts_gzip`)
- 근거: RFC 9110 §12.5.3 — `*` 는 「헤더에 **따로 적히지 않은** 코딩」에만 해당한다. `gzip;q=0` 이 명시되어 있으면 `*` 가 있어도 gzip 은 받지 않는다는 뜻이다.
  지금 구현은 항목을 순서대로 보다가 `gzip;q=0` 은 건너뛰고 `*` 에서 `True` 를 돌려준다. 실측: `accepts_gzip("gzip;q=0, *") → True` · 응답 `content-encoding: gzip`.
- 영향: 실제 브라우저는 이런 헤더를 보내지 않는다. 이상한 클라이언트·프록시에서만 일어나는 일이다. `test_accepts_gzip` 에는 이 경우가 빠져 있다.
- 고칠 방향: gzip 의 q 값을 먼저 정한다. gzip 이 명시됐으면 그 q 를 쓰고, 명시되지 않았을 때만 `*` 의 q 를 따른다. 시험에 `("gzip;q=0, *", False)` 를 넣는다.

### W2. 파일이 바뀌는 순간의 경쟁 — event loop 에서 다시 읽고, 옛 키에 새 내용을 넣는다 — `web.py:109–126` · `web.py:175`
- 경로: 요청 A 의 `lookup_path`(worker thread · stat1 로 캐시 채움) → 파일 교체 → 요청 B 의 `lookup_path`(stat2 로 다시 만듦) → A 의 `file_response`(**event loop 위에서 동기 실행** · Starlette `get_response` 가 `file_response` 를 스레드로 보내지 않는다)가 `bodies.get(path, stat1)` 을 부른다. 키가 맞지 않으므로 **event loop 스레드에서** 읽기 · sha256 · gzip 을 다시 한다. 그 결과는 `key=stat1` · 내용=새 파일로 저장된다.
- 재현(TestClient 없이 메서드를 직접 부름): 다시 읽은 곳 = 호출한 스레드 `[True]`, A 의 본문 = 새 내용, `last-modified` = stat1, 캐시 키 = stat1.
- 영향: prod · dev 는 이미지 안의 파일이고 컨테이너 1개 · `--workers 1`(`deploy/compose.yaml:56`)이다. 프로세스가 사는 동안 파일이 바뀌지 않으므로 **서버에서는 일어나지 않는다.** 로컬 개발 중 저장하는 순간에만 생긴다. 다음 요청(stat2)에서 다시 만들어지므로 잘못된 값이 오래 남지 않는다. 다만 「event loop 에서 동기 I/O 금지」(AGENTS.md 백엔드 안전 기준)를 드물게 어긴다. 전역 `threading.Lock` 하나를 쓰므로 그 순간 다른 파일(글꼴 2MB 해시)이 만들어지는 중이면 event loop 가 그 잠금을 기다린다.
- 원래 `StaticFiles` 도 stat 과 실제 파일이 어긋날 수 있었다(같은 부류의 문제). 새로 생긴 것은 「event loop 위에서 다시 읽기」뿐이다.
- 고칠 방향: `file_response` 에서 다시 만들지 않는다. `lookup_path` 가 만든 `StaticBody` 를 그대로 쓰거나(예: `get` 이 키가 다르면 만들지 않고 캐시값을 돌려주는 `peek`), 만들 때 열린 fd 의 `fstat` 으로 키를 잡아 「옛 키 + 새 내용」을 막는다.

### W3. `htmx.min.js?v=2.0.4` · `htmx-ext-sse.js?v=2.2.4` 가 이제 1년 immutable 이다. 판 글자와 파일 내용이 어긋나는 것을 잡는 시험이 없다 — `backend/day/templates/base.html:16–17` · `web.py:178`
- 근거: be-brief §3 「`v` 가 붙으면 장기 캐시 · 서버가 판을 따지지 않는다」의 계약대로 동작한다. 다만 이 두 판은 `_asset_version`(내용 해시 · `web.py:58` `ASSET_NAMES` 에 htmx 없음)이 아니라 손으로 적은 글자다. 예전에는 `Cache-Control` 이 없었으므로 판이 어긋나도 Last-Modified 휴리스틱 캐시(RFC 9111 §4.2.2) 기간만큼만 남았다. 이제는 RFC 9111 §5.2.2.1 `max-age=31536000` + `immutable`(RFC 8246) 이 붙는다. 그래서 htmx 파일만 바꾸고 템플릿 판을 그대로 두면 **이미 받은 브라우저는 1년 동안 옛 htmx 를 쓴다**(강력 새로고침으로도 일부 브라우저만 풀린다).
- 현재는 맞다: `htmx.min.js` 안의 `version:"2.0.4"` 가 템플릿 판과 같다. `test_web_rules.py` 는 벤더링 · 라이선스만 보고 판 글자는 보지 않는다.
- 고칠 방향(이번 범위 밖이어도 됨): 시험 하나를 둔다 — `base.html` 의 `htmx.min.js?v=X` 의 X 가 `htmx.min.js` 의 `version:"X"` 와 같은지, `htmx-ext-sse.js` 도 같은 식으로(파일에 판이 없으면 내용 해시를 판으로 바꾼다). 글꼴은 이미 `test_글꼴_url_판은_글꼴_내용_해시다` 가 지킨다.

### W4. 시험이 헐거운 자리(조용히 통과할 수 있는 곳) — `backend/tests/day/web/test_static_assets.py`
- `:134–142` `test_If_None_Match_는_304` — 304 에 `vary: Accept-Encoding` 이 있는지 단언하지 않는다. 지금은 Starlette `NotModifiedResponse.NOT_MODIFIED_HEADERS` 가 `vary` 를 넘겨서 붙는다(실측 확인). 하지만 누가 304 를 직접 만들도록 바꾸면 빠져도 초록이다. RFC 9110 §15.4.5 는 304 가 200 이었으면 보냈을 `Vary` 를 보내라고 한다.
- `:161–172` Range 시험 — 206 에 `vary` · `cache-control` · ETag(원본)이 있는지 보지 않는다. 여러 구간(multipart)은 본문을 비교하지 않는다. 지금 동작은 맞다(206 · `vary: Accept-Encoding` · 장기 캐시 · `content-encoding` 없음 — 실측).
- 404 · 416 에 `cache-control` 이 없다는 단언이 없다. 지금은 없다(실측: 404 · 416 모두 `cache-control` 없음). 404 는 `HTTPException`, 416 은 Starlette 가 `PlainTextResponse` 를 새로 만들어 우리 머리를 버린다. 하지만 이 사실을 지키는 시험이 없다. **404 에 immutable 이 붙으면 잘못된 판 URL 이 1년 동안 막힌다** — 지킬 가치가 크다.
- W1 의 `gzip;q=0, *`, 약한 ETag(`W/"…-gzip"` → 304)·여러 값 섞임도 시험에 없다. 지금 동작은 맞다 — 아래 「확인한 것」 참고.
- 고칠 방향: 위 4가지를 단언 한 줄씩 추가한다.

## 계약 대조(be-brief §3 줄마다)

| §3 줄 | 코드 | 시험이 그 조건을 정말 보나 | 판정 |
|---|---|---|---|
| `?v=` + gzip → gzip · Vary · immutable · 풀면 같은 바이트 | `web.py:178–200` | `:60–67` 바이트 비교 · `content-length == len(body)` 까지 봄 | 같음 |
| `Accept-Encoding` 없음 → 원본 · Vary · 같은 cache-control | `web.py:183–184 · 201–209` | `:70–75` | 같음 |
| `v` 없음 → `no-cache` · 압축 같음 | `web.py:178`(`parse_qs` 는 빈 값을 버림 → `?v=` 도 no-cache) | `:83–87` 세 가지 | 같음 |
| 텍스트 정적만 압축 · woff2 · 이미지 제외 | `STATIC_COMPRESSIBLE` `web.py:87` | `:90–105` | 같음(`static/` 에 이미지 없음) |
| 글꼴 `font/woff2` · 장기 캐시 | `STATIC_MEDIA_TYPES` | `:99–105` · 판=내용 해시 `:108–114` | 같음 |
| ETag 내용 기반 · 압축본 ≠ 원본 · INM → 304 | sha256 앞 32자 · `-gzip` 꼬리 · Starlette `is_not_modified` 그대로 | `:117–148` (mtime 다른 두 폴더 → 같은 ETag) | 같음 |
| 조건부 · Range · HEAD · 404 · 경로 벗어나기 = 지금과 같음 | `get_response` 미변경 · `lookup_path` 는 `super()` 결과를 그대로 돌려줌 | `:151–211` 원래 `StaticFiles` 와 비교 | 같음(W4 의 빈칸 제외) |

## 「조용히 틀리는 자리」 — 코드 경로로 답

- **압축본이 잘못 나가는 경로**: `Accept-Encoding` 없음 · `identity` → 원본(`web.py:184–186`). `Range` 가 있으면 무조건 원본 `FileResponse`(`:185`) → 206/416 은 원본 바이트 기준이다. `HEAD` → 본문 `b""` 에 `content-length` = 압축본 길이(Starlette `init_headers` 는 이미 있는 `content-length` 를 덮지 않는다). 304 → `NotModifiedResponse` 가 `content-encoding` · `content-length` 를 버린다(RFC 9110 §15.4.5 에 맞다). 예외는 **W1 하나**뿐이다.
- **Vary**: 압축 대상이면 원본 · 압축본 · 206 · 304 모두에 붙는다(`:181–182` 를 분기 전에 둠 · 304 는 `NOT_MODIFIED_HEADERS` 에 `vary` 포함). woff2 에는 없다 — 표현이 하나뿐이므로 맞다.
- **ETag**: `"<h>"` / `"<h>-gzip"` 는 강한 값이고 서로 다르다(RFC 9110 §8.8.3 — 코딩이 다른 표현은 다른 ETag). INM 은 Starlette 가 `W/` 를 떼고 비교한다 = 약한 비교(§13.1.2 · INM 에 맞음). 여러 값이 섞여 오면 그 응답 표현의 값이 목록에 있을 때만 304 이다. 실측: gzip 요청에 원본 태그 → 200 gzip, `W/"…-gzip"` → 304. `If-Range` 는 Starlette `_should_use_range` 가 `W/` 를 거부하고 원본 ETag 와 강한 비교를 한다(§13.1.5 에 맞음).
- **immutable 범위**: `file_response` 는 존재하는 정규 파일에만 불린다. 404(`HTTPException`) · 405 · 401 · 400/416(`PlainTextResponse` 새로 만듦)에는 붙지 않는다(실측). `html=False` 이므로 HTML 경로도 없다. 206 에는 붙는데, 같은 내용의 일부이므로 맞다.
- **메모리 캐시 경쟁**: W2. 잠금 안에서 예외(`read_bytes` 실패)가 나면 `with` 가 잠금을 풀고 캐시는 그대로 둔다. `lookup_path` 가 `OSError` 를 던지면 Starlette `get_response` 가 다시 던져 500 이 된다. 원래도 `FileResponse` 열기가 실패하면 500 이었다. 같은 키(크기 · mtime_ns)인데 내용이 다른 경우는 프로세스가 사는 동안 파일이 바뀌어야만 생긴다. 서버(이미지 고정)에서는 없다.
- **event loop**: 첫 읽기 · 해시 · 압축은 `lookup_path` 안에서 하므로 anyio worker thread 에서 돈다(Starlette `get_response` 의 `to_thread.run_sync(self.lookup_path)`). 캐시가 맞으면 `file_response` 는 dict 조회뿐이다. 글꼴 2MB 는 키가 바뀔 때만 다시 읽는다. 원본 바이트는 들고 있지 않고 다이제스트만 둔다. 예외는 W2.
- **symlink · 디렉터리 · 없는 파일 · 경로 벗어나기**: `lookup_path` 는 `super()` 결과를 그대로 돌려준다. `S_ISREG` 일 때만 캐시를 만든다. `follow_symlink` 기본 False 의 `realpath` · `commonpath` 검사도 원래대로다. 시험이 `../` · `%2e%2e` · `..%2f` · 디렉터리 · POST 를 원래 `StaticFiles` 와 비교한다.
- **프로세스 여럿**: 압축본 약 214KB × 프로세스. 지금은 `--workers 1`(`deploy/compose.yaml:56`)이다. 첫 요청 지연은 파일당 한 번(day.js 534KB gzip-6 · 글꼴 2MB sha256)으로 수십 ms 수준이고 thread 에서 돈다.
- **`scripts/devtools/verification.py:90`**: `urllib`(`build_opener`)는 `Accept-Encoding: identity` 를 보낸다 → `accepts_gzip` False → 원본 바이트 → 비교는 깨지지 않는다(실측: `identity` → `content-encoding` 없음).
- **판 어긋남**: `_asset_version`(`web.py:62–80`)과 템플릿 `?v={{ asset_v() }}` 는 바뀌지 않았다. `day.css` 안의 글꼴 url 은 css 기준 상대 경로라 `/static/PretendardVariable.woff2?v=9599f12fd42f` 로 풀린다. `medikit.css` 에는 `data:` url 뿐이다. htmx 고정 판의 위험은 **W3**.
- **앞단**: `deploy/caddy/Caddyfile` 에 `encode` 가 없다 → 두 번 압축되지 않고, Caddy 가 ETag 를 약하게 바꾸지도 않는다.

## 범위(be-brief §5)

`git diff --stat`: `main.py`(+7/-5) · `web.py`(+142) · `app.css`(1줄) · `day.css`(2줄 = 머리 `source-sha256` 지문 + 글꼴 url) · 신규 시험 1개. `deploy/` · `day.js` · 템플릿 · `pyproject.toml` · `uv.lock` · `.github/` · `verification.py` 는 건드리지 않았다. **범위 이탈 없음.**
`public.static_mount()`(`public.py:307`)는 반환형이 `StaticFiles` 이고 `StaticAssets` 는 그 하위형이다 → runtime(`runtime/main.py:89`)도 같은 것을 받는다. 앱 전체 `GZipMiddleware` 없음 · 새 의존성 없음(표준 `gzip`).

## 직원이 실물에서 만날 자리(dev 배포 뒤 확인 목록)

1. 강력 새로고침 없이 평소처럼 들어가서 화면 · 버튼 · HTMX 조각 · SSE(현황판 실시간 갱신)가 그대로 동작하는지.
2. 다음 배포 뒤 같은 탭에서 새 판이 실리는지(`day.js?v=` 가 바뀌어 새로 받는지 · `data-day-asset-v` 새로 읽기가 그대로 동작하는지).
3. 두 번째 방문부터 DevTools Network 에서 `day.js` · `day.css` · `medikit.*` · htmx · 글꼴이 `(memory/disk cache)` 로 뜨는지. 배포를 해도 글꼴(2MB)은 다시 받지 않는지(판 `9599f12fd42f` 가 그대로이므로).
4. 글꼴이 Pretendard 로 보이는지(`content-type: font/woff2`) — 특히 **태블릿 사파리(iPad)**. 사파리는 `Vary` · `immutable` 처리가 크롬과 달라서 실기기에서 한 번 본다.
5. curl: `curl -sI -H 'Accept-Encoding: gzip' https://<dev>/static/day.js?v=<판>` → `content-encoding: gzip` · `vary` · `cache-control: …immutable`. 같은 명령에서 `Accept-Encoding` 을 빼면 압축 없음. `v` 를 빼면 `no-cache`.
6. 없는 정적 파일(`/static/nope.js?v=1`)이 404 이고 `cache-control` 이 없는지.

## 참고(기존 부채 · 이번 변경과 따로)

- R1. `_asset_version` 이 stat 에 실패하면 `"0"` 을 돌려준다(`web.py:73–74`). 이제 `?v=0` 도 immutable 이다. 그 상태로 페이지가 나가면 `?v=0` URL 로 받은 내용이 1년 동안 캐시된다. 복구되면 판이 바뀌므로 실제로는 넘어가지만, 실패했을 때 판을 비워(`no-cache` 로 떨어지게) 두는 편이 안전하다.
- R2. 글꼴 판은 손으로 적은 값이다(be 리포트 「발견」 1). 시험이 지키므로 문제는 없다.
- R3. 새로 들어온 `static/` 형식(이미지 등)은 `STATIC_COMPRESSIBLE` · `STATIC_MEDIA_TYPES` 에서만 정한다. 지금 이미지는 없다.

## 확인한 것(TestClient 한 줄 스크립트 · 1회씩)

- 304(약한 INM `W/"…-gzip"`) → 304 · 머리 `{cache-control: immutable, vary: Accept-Encoding, etag: "…-gzip"}`
- gzip 요청 + 원본 ETag INM → 200 gzip
- `/static/nope.js?v=1` → 404 · `cache-control` 없음 · `vary` 없음
- gzip + `Range: bytes=0-9` → 206 · `vary` 있음 · immutable · `content-encoding` 없음
- `Range: bytes=999999999-` → 416 · `cache-control` 없음
- `gzip;q=0, *` → `content-encoding: gzip` (W1)
- `identity` → 압축 없음(verification.py 경로)
- 경쟁 재현(W2): 다시 읽기가 호출 스레드에서 일어남 · 캐시 키 stat1 ↔ 새 내용
