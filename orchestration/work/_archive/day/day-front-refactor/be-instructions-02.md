# backend 추가 지시 02 — 1단계 검수 WARN 반영 (2026-12-11 코디)

검수 리포트: 같은 폴더 `review-stage1-report.md`(판정 WARN · FAIL 0). 아래 5건을 고친다. 범위 · 금지는 원 브리프 그대로(Caddy · 템플릿 · `day.js` 금지 · 시험은 한 번에 하나 · `check.sh` 전체 금지).

1. **W1** `accepts_gzip`: gzip 이 명시돼 있으면 그 q 값만 따른다. 명시되지 않았을 때만 `*` 의 q. 시험에 `("gzip;q=0, *", False)` · `("*;q=0, gzip", True)` 추가.
2. **W2** `file_response` 에서 **다시 만들지 않는다**(event loop 위 동기 I/O 금지). `lookup_path` 가 만든 것을 그대로 쓴다 — 키가 안 맞으면 만들지 말고
   그 요청은 원본 `FileResponse`(압축 없이 · ETag 는 Starlette 기본 또는 생략)로 안전하게 떨어뜨린다. 「옛 키 + 새 내용」이 캐시에 남지 않게. 재현 시험 1개.
3. **W3** 시험 추가: `base.html` 의 `htmx.min.js?v=X` 의 X 가 `htmx.min.js` 안 `version:"X"` 와 같다. `htmx-ext-sse.js?v=Y` 는 파일 안에 판 글자가 있으면 그것과, 없으면
   **파일 내용 sha256 을 시험 안에 고정값으로 적어**(파일이 바뀌면 시험이 깨져 판을 올리게) 지킨다. 템플릿은 고치지 않는다.
4. **W4** 단언 추가: 304 에 `vary` · 206 에 `vary` + `cache-control` + 원본 ETag · 404 와 416 에 `cache-control` **없음** · 약한 ETag(`W/"…-gzip"`) → 304 · 여러 값 섞인 `If-None-Match`.
5. **R1** `_asset_version` 이 stat 실패로 `"0"` 을 돌려주는 경로: `?v=0` 이 1년 immutable 이 되지 않게 한다 — 장기 캐시 조건을 「`v` 값이 있고 `"0"` 이 아님」으로.
   (`_asset_version` 의 반환값 자체는 바꾸지 않는다 — 그 값을 읽는 다른 곳이 있다.) 시험 1개.

끝나면 `be-stage1-report.md` 맨 아래에 「추가 지시 02 반영」 절을 덧붙이고(건별 파일:줄 · 시험 이름 · 결과) 원 브리프 §9 방식으로 완료 보고.
검증: `cd backend && uv run pytest -q -p no:xdist tests/day/web/test_static_assets.py` 1회 · `ruff check` · `ruff format --check` · `mypy` 는 만진 파일만.
