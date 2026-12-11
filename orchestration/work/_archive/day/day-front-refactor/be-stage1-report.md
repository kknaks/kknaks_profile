# DAY 프론트 리팩토링 1단계 — 정적 파일 전송 무게 결과 보고

## 상태: done (커밋 · push 안 함 — 워크트리 `day-front-refactor` 에 변경만)

## 수행 — 바꾼 파일

| 파일 | 내용 |
|---|---|
| `backend/day/web.py` (+~140줄 · 총 447줄) | `StaticAssets(StaticFiles)` · `StaticBodies`(경로별 내용 지문 + gzip 압축본 메모리 캐시) · `accepts_gzip` · 상수 `STATIC_COMPRESSIBLE` · `STATIC_MEDIA_TYPES` · `STATIC_LONG_CACHE` · `STATIC_REVALIDATE` |
| `backend/day/main.py` | `static_mount()` 가 `StaticFiles` 대신 `StaticAssets` 를 돌려준다(`public.static_mount` 는 그대로 — 반환형 `StaticFiles` 의 하위형) |
| `backend/day/styles/app.css` | `@font-face` url 한 줄만: `url("PretendardVariable.woff2?v=9599f12fd42f")`(글꼴 sha256 앞 12자리) |
| `backend/day/static/day.css` | `scripts/build-css.sh` 재빌드 — 바뀐 줄은 머리 지문(`source-sha256`)과 글꼴 url 두 줄뿐 |
| `backend/tests/day/web/test_static_assets.py` (신규) | 45개 시험 |

새 파일을 `web.py` 옆에 두지 않은 이유: `taut.toml` 의 역할 표(`bootstrap`)에 파일을 등록해야 하는데 `taut.toml` 은 allowed_paths 밖이다 → 기존 `web.py`(bootstrap) 안에 둠.

### 구현 요지
- `lookup_path`(Starlette 가 worker thread 에서 부른다)를 덮어 파일이 있으면 그 자리에서 `StaticBodies.get` 으로 읽기 · sha256 · gzip(-6, `mtime=0`)을 한다 → event loop 를 막지 않는다.
- `StaticBodies`: 경로마다 항목 1개, 키 = (크기, `st_mtime_ns`). 맞으면 그대로, 다르면 `threading.Lock` 안에서 다시 확인 후 한 번만 만든다(동시 요청 8개 → 압축 1회 시험). 원본 바이트는 메모리에 두지 않는다(지문 + 압축본만).
- `file_response`: `?v=` 값이 있으면 `public, max-age=31536000, immutable`, 없거나 빈 값이면 `no-cache`. 압축 대상(`.css .js .json .map .mjs .svg .txt`)은 `Vary: Accept-Encoding`. gzip 수락 + `Range` 없음 → 메모리의 압축본(`ETag "<sha256 32자>-gzip"`), 아니면 `FileResponse`(원본 · `ETag "<sha256 32자>"`). `.woff2` → `font/woff2`. 304 판정은 Starlette `is_not_modified`·`NotModifiedResponse` 그대로.
- `Range` 요청은 압축 대상이라도 원본 `FileResponse` 로(Range 는 원본 바이트 기준). `If-Range` 는 새 내용 ETag 로 동작.
- 404 · 경로 벗어나기 · 405 는 `get_response` 를 건드리지 않아 `StaticFiles` 그대로.
- 앱 전체 `GZipMiddleware` 없음 · Caddy/compose/템플릿/`day.js` 손대지 않음 · 새 의존성 없음(gzip 표준 라이브러리).

## 계약 대조 — §3 표 줄마다 시험

| §3 줄 | 시험 | 결과 |
|---|---|---|
| `?v=` + gzip → gzip · Vary · 장기 캐시 · 풀면 같은 바이트 | `test_판이_있고_gzip_을_받으면_압축본_장기_캐시` | 통과 |
| `Accept-Encoding` 없음 → 원본 · Vary · 같은 cache-control | `test_Accept_Encoding_이_없으면_원본_같은_캐시` · `test_gzip_q0_은_원본이다` | 통과 |
| `v` 없음 → 압축 같음 · `no-cache` | `test_판이_없으면_no_cache_압축은_같다` ×3(`?v=` 빈값 · 다른 쿼리 포함) | 통과 |
| 텍스트 정적 압축 · 이미 압축된 형식 제외 | `test_텍스트_정적은_압축한다` ×5(day.css · medikit.js · htmx.min.js · htmx-ext-sse.js · LICENSE.txt) · `test_글꼴은_font_woff2_장기_캐시_압축하지_않는다` | 통과 |
| woff2 `font/woff2` · 장기 캐시 | `test_글꼴은_font_woff2_장기_캐시_압축하지_않는다` · `test_글꼴_url_판은_글꼴_내용_해시다`(app.css · day.css 의 url 판 = 글꼴 해시) | 통과 |
| ETag 내용 기반 · 압축본/원본 다름 · `If-None-Match` 304 | `test_ETag_은_내용_기반이고_압축본과_원본이_다르다`(mtime 다른 두 폴더 → 같은 ETag) · `test_If_None_Match_는_304` ×2 · `test_압축본_ETag_으로_원본을_요청하면_200` | 통과 |
| 조건부 · Range · HEAD · 404 · 경로 벗어나기 = 지금 `StaticFiles` | `test_If_Modified_Since_는_지금과_같다` ×2 · `test_Range_는_원본_바이트_지금과_같다` ×6(단일 · 다중 · 416) · `test_Range_If_Range_는_내용_ETag_로` · `test_HEAD_는_머리만` · `test_없는_파일_경로_벗어나기_메서드는_지금과_같다` ×6(없는 파일 · `../` · `%2e%2e` · `..%2f` · POST 405 · 디렉터리) — 비교 기준은 같은 폴더의 원래 `StaticFiles` | 통과 |
| 압축 한 번 · 파일 바뀌면 다시 | `test_압축은_파일마다_한_번_바뀌면_다시`(스레드 8개 동시 → 1회 · 변경 후 2회) | 통과 |
| (기타) | `test_정적_마운트는_StaticAssets_다` · `test_메모리에_두는_압축본_총량` · `test_accepts_gzip` ×9 | 통과 |

## 검증 — 명령과 수치 (각 1회 · 병렬 없음)
- `cd backend && uv run pytest -q -p no:xdist tests/day/web/test_static_assets.py` → **45 passed**(0.95s · 포맷 정리 뒤 재실행 1회 포함 총 2회)
- `uv run ruff check` · `ruff format --check` · `mypy`(strict) — `web.py` · `main.py` · 신규 시험 → 모두 통과
- `node backend/day/styles/build.mjs --check` → 통과(재빌드 전 `npm --prefix scripts/frontend ci` 로 잠금 파일 기준 도구 설치 — 워크트리에 node_modules 가 없었다 · gitignore 대상)
- 돌리지 않음(브리프 지시): `scripts/check.sh` · `scripts/test.sh` 전체 · JS 시험 · `test_web_rules.py`(day.css 지문 검사 — `build.mjs --check` 가 같은 지문을 본다) · taut check

## 메모리에 두는 압축본 총량
`static/` 의 텍스트 정적 전부(day.js · day.css · htmx 2 · medikit 2 · LICENSE 4)를 한 번씩 읽은 뒤 **213,553 B**(프로세스당 · 정적 마운트 하나당). 글꼴(woff2)은 압축본 없음 · 지문 문자열만.

## `scripts/check.sh` 가 시험을 병렬로 돌리는 방식 (코디 전체 검사용)
- 진입: `scripts/check.sh` → `uv run --frozen python -m scripts.devtools.checking "$@"`.
- 워커 수(`checking.py:103–104`): `--workers N` 을 주면 N. 안 주면 `--pure` 이거나 `CI` env 가 있으면 **1**, 아니면 **`min(6, os.cpu_count())`**.
- 시험 명령: `python -m scripts.devtools.testing [--pure] --workers N --durations=15 --durations-min=0.5 --junitxml=.local/checks/<시각>/junit.xml -q`. 워커 1 → `pytest -p no:xdist`, 2 이상 → `scripts.devtools.parallel_testing`(xdist `-n`, 워커마다 별도 환경 · 스키마).
- 워커 > 1 이면 시험을 **mypy · 프론트 검사와 동시에** 백그라운드로 시작한다(`checking.py:139`). 메모리를 아끼려면 `./scripts/check.sh --workers 2` 처럼 상한을 준다.

## 이슈 · 코디가 확인할 것 / 발견(고치지 않음)
1. 글꼴을 바꾸면 `app.css` 의 `?v=` 를 손으로 고쳐야 한다 — `test_글꼴_url_판은_글꼴_내용_해시다` 가 잊으면 실패로 잡는다(자동 주입은 이번 범위 밖).
2. `?v=<판>` 은 서버가 판을 따지지 않으므로, 예전 판 URL 로 새 내용이 장기 캐시될 수 있다(계약대로 · 판은 내용 해시라 실제로는 HTML 이 새 판을 싣는다).
3. 이미지 등 다른 정적이 생기면 `STATIC_COMPRESSIBLE`(텍스트)·`STATIC_MEDIA_TYPES` 만 보면 된다. 현재 `static/` 에 이미지 없음.
4. dev 에서 `font/woff2` 가 `application/octet-stream` 으로 나갔던 건 컨테이너의 mimetypes 표 차이로 보인다(로컬 3.13 은 `font/woff2` 를 돌려준다) — 이제 명시 표로 고정.
5. dev 실측(배포 후 curl)은 하지 않았다(서버 접속 금지) — 코디가 dev 배포 뒤 §3 표대로 확인 필요.

## 추가 지시 02 반영 (검수 WARN 5건)

| 건 | 바꾼 곳 | 시험 | 결과 |
|---|---|---|---|
| **W1** gzip 명시 q 우선 · 없을 때만 `*` | `backend/day/web.py:148` `_quality` · `:159` `accepts_gzip` | `test_accepts_gzip`(`tests/day/web/test_static_assets.py:303`) — `("gzip;q=0, *", False)` · `("*;q=0, gzip", True)` · `("gzip; q=0.5", True)` · `("gzip;q=abc", False)` 추가 | 통과 |
| **W2** `file_response` 에서 만들지 않음 | `web.py:109` `StaticBodies.load`(worker thread 전용 · 읽은 뒤 다시 stat 해서 크기 · mtime_ns 가 다르면 캐시에 두지 않고 `None`) · `:137` `peek`(찾기만) · `:190` `lookup_path` 가 `load` · `:203` `file_response` 는 `peek` 만 — 없으면 원본 `FileResponse`(압축 없음 · Starlette 기본 ETag) · `:230` | `test_파일이_바뀐_사이에는_캐시에_두지_않고_원본으로`(`:307`) — 옛 stat 으로 `load` → `None` · 캐시 0B / `file_response` → `FileResponse` · `content-encoding` 없음 · gzip 호출 0회 | 통과 |
| **W3** htmx 판 | 템플릿 손대지 않음 | `test_htmx_판은_파일_내용과_같다`(`:343`) — `base.html` `htmx.min.js?v=` = 파일 안 `version:"2.0.4"` · `htmx-ext-sse.js` 는 판 글자가 없어 `?v=2.2.4` + 내용 sha256 고정값 `HTMX_SSE_SHA256`(`:28`) | 통과 |
| **W4** 단언 보강 | (시험만) | 304 `vary` · 여러 값 섞인 `If-None-Match`(`"a", W/<etag> , "b"`) → 304: `test_If_None_Match_는_304`(`:145`) · 약한 `W/"…-gzip"` → 304: `test_약한_gzip_ETag_도_304`(`:158`) · 206 `vary` + `cache-control` + 원본 ETag · 416 `cache-control` 없음: `test_Range_는_원본_바이트_지금과_같다`(`:183`) · 404/405 `cache-control` 없음: `test_없는_파일_경로_벗어나기_메서드는_지금과_같다`(`:232`) | 통과 |
| **R1** `v=0` 은 장기 캐시 아님 | `web.py:206` `versioned = any(version != "0" …)` · docstring. `_asset_version` 은 그대로 | `test_판이_없으면_no_cache_압축은_같다`(`:93`)에 `/static/day.js?v=0` 추가 | 통과 |

부수: `vary: Accept-Encoding` 을 압축본 유무가 아니라 **확장자(압축 대상)** 로 정한다 — W2 의 원본 떨어뜨림에서도 Vary 가 같다.

검증(병렬 없음): `cd backend && uv run pytest -q -p no:xdist tests/day/web/test_static_assets.py` → **53 passed**(2회 실행 — 첫 회 통과 뒤 mypy 지적 `func-returns-value` 를 고치고 1회 더) · `ruff check` · `ruff format --check` · `mypy`(web.py · main.py · 시험) 통과. 변경 파일은 원 보고와 같다(`web.py` · 시험 파일).

## 추가 지시 03 반영
- TEST002: `test_static_assets.py` 의 `_client` 가 `starlette.testclient.TestClient` 대신 승인된 `tests.http_clients.sync_client` 를 쓴다(형 표기만 `fastapi.testclient.TestClient` — 다른 화면 시험과 같은 방식) → pytest 53 passed(1회) · ruff/format/mypy 통과 · taut check(`checking.py` 와 같이 snapshot 미러 + `--daemon never --no-cache --format json`) exit 0 · assurance complete · diagnostics 0.
