# frontend 추가 지시 02 — 5단계 검수 WARN 반영 (2026-12-11 코디)

검수 리포트: 같은 폴더 `review-stage5-report.md`(판정 WARN · FAIL 0 · 조용한 코드 손실 0 · 절차서 예행 통과). **W1 · W2 · W3 · W4 · W6 을 고친다**(W5 는 리포트 안 절차서라 코디가 밟을 때 바로잡는다 — 다만 `fe-stage5-report.md` 의 절차서 글자는 W5 ①~④대로 고쳐 둬라).
범위 · 금지 · 부하 규칙은 원 브리프 그대로. **모듈 · CSS · 생성물 글자는 바꾸지 않는다.**

- **W1**: 도구가 버리는 수정을 알린다 — ① 통짜가 바뀌었는데 그 종류(JS/CSS)의 모듈로 갈 변경이 0 이면 경고(무엇이 바뀌었는지 줄까지 · exit 는 0 이 아니라 **1**: 사람이 확인해야 한다) ② base→mine 사이 `static/day.css` 가 바뀌었는데 그 변화가 `app.css` 변화에서 나온 것이 아니면(= mine 의 day.css ≠ mine 의 app.css 로 빌드한 것 — 빌드 비교가 비싸면 「app.css 는 안 바뀌었는데 day.css 만 바뀜」만) 경고 + exit 1. 시험 각 1개.
- **W2**: `AGENTS.md` · `README.md` 통짜 절에 ⓐ 판별(「내 `static/day.js` 첫 줄에 `source-sha256` 이 없으면 이 절」) ⓑ 머지가 이미 끝났으면 `--mine <머지 커밋>^1 --dev <머지 커밋>^2` · rebase 해 버렸으면 `--mine <rebase 전 끝 sha(git reflog)> --dev origin/dev` ⓒ 충돌을 손으로 풀었으면 `scripts/build-js.sh && scripts/build-css.sh` ⓓ **이 절의 브랜치에는 「생성물 충돌은 아무 쪽이나 받고 다시 빌드」를 쓰지 않는다 — JS 수정이 사라진다** 한 줄. 도구의 「already has the module structure」 문구에도 rebase 경우 한 마디.
  rebase 복구 길은 scratchpad 클론에서 1회 돌려 보고 적는다.
- **W3**: `scripts/frontend/build-js.mjs` 의 `--check` 실패 문구 · `test_web_rules.py` 의 JS 지문 시험 실패 문구에 「모듈로 나누기 전(통짜) 브랜치를 머지한 것이면 `scripts/adopt-front-refactor.sh --mine <머지>^1 --dev <머지>^2`」 한 줄(이번에는 이 두 파일을 고쳐도 된다 — 문구만).
- **W4**: 멈춤 꼬리 안내를 가른다 — split 의 멈춤이 「새 머리 · 새 접두어」(설정으로 푸는 것)일 때만 「`split.config.json` 에 더하라」, 그 밖(가드 줄 · `this`/`arguments` · 진입 `@source` 줄 · 교차 `+=` 등)은 「내 브랜치에서 그 줄을 고쳐 커밋하고 다시」. 시험 1개.
- **W6**: 「uncommitted change」 멈춤 문구에서 stash 권유를 빼고 「이 도구를 이미 돌렸으면 `git add -A` 뒤 다시(멱등) · 처음부터면 `git checkout MERGE_HEAD -- backend/day/js backend/day/styles`」로.
- 안내문 7줄(리포트 §6)의 3번에 「GitHub 「Update branch」 · rebase 금지 · 이미 했으면 AGENTS.md 통짜 절」을 더한다.
- 리포트 「발견 1」 아래에 검수 §2 의 사실 하나를 바로잡아 적는다: pytest 에도 JS 지문 시험이 **있다**(`test_web_rules.py` `test_생성_JS_는_원본_모듈_지문을_담는다` — 2단계 W7). 그 시험이 「통짜 수정이 생성물에 섞인 상태」에서 실제로 실패하는지 scratchpad 클론에서 1회 확인해 결과를 적는다(실패하면 `scripts/test.sh` 만 돌리는 사람도 잡힌다는 뜻이다).

끝나면: `adopt-front.test.mjs` · `test_web_rules.py` · `build-js.mjs --check` · lint · format · `split-front.sh c8100058 --check` · `git diff --stat 1256237f -- backend/day/js backend/day/styles backend/day/static`(= 0) · JS 전체 1회(`--test-concurrency=2`)를 확인하고,
`fe-stage5-report.md` 맨 아래에 「추가 지시 02 반영」 절을 덧붙여 원 브리프 §9 방식으로 완료 보고.
