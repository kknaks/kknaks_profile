# frontend 추가 지시 02 — 3단계 검수 FAIL 1 · WARN 8 반영 (2026-12-11 코디)

검수 리포트: 같은 폴더 `review-stage3-report.md`. **F1 · W1~W8 전부 고친다.** 고칠 방향은 리포트 그대로 — 아래는 코디가 정한 것만. 범위 · 금지 · 부하 규칙은 원 브리프 그대로.
**모듈 · 나뉜 CSS 는 손으로 고치지 않는다** — 스크립트 · 설정을 고쳐 `scripts/split-front.sh c8100058` 로 다시 낸다.

- **F1 — 둘 다 한다.**
  1. `splitJs`: 최상위 문장은 모두 「머리 달린 IIFE」여야 한다. 아니면 멈춤(무엇이 · 몇 줄에).
  2. `split-front.sh`: 빌드 뒤 **생성물 = 래퍼 + 통짜** 대조(JS). 다르면 exit 1 · 다른 첫 자리를 낸다. 리뷰어의 재현 입력(직원 설정 IIFE 뒤 최상위 `function daySharedHelper` + 원내 현황에서 호출)을 시험으로.
- **W1 · W2**: `split-front.sh` 끝에 CSS 관문도 자동으로 — `compare-css.mjs` 를 `git show <ref>:backend/day/static/day.css`(통짜 빌드)와 지금 `day.css` 로. 다르면 exit 1.
  CSS 파일 끝에 머리 없이 붙는 규칙: 설정에 파일별 **규칙 수**를 적어 두고(스크립트가 `--write-counts` 같은 명시적 옵션으로만 갱신), 다시 돌릴 때 수가 달라진 파일을 「확인하라」 목록으로 출력(실패 아님 · 무엇이 늘었는지 선택자까지). JS 구획도 같은 식으로(구획별 최상위 문장 수 · 늘어난 선언 이름).
- **W3**: `compare-css.mjs` — 따옴표 안(문자열 · 속성 선택자 값 · `url("…")`)은 글자 그대로 비교. 중첩 규칙과 선언의 섞인 순서도 지킨다. 리뷰어 표의 「같다고 함」 3줄이 「다름」이 되는 시험.
- **W4**: `test_web_rules.py` 에 「`styles/*.css` 중 진입 밖 파일 집합 == 진입이 `@import "./…"` 하는 집합(각 1번)」 시험.
- **W5**: 문서에 「새 화면 CSS 의 `@import` 는 기본으로 맨 끝에 한 줄(앞에 넣으면 우선순위가 바뀐다)」. 진입 `app.css` 머리 주석의 낡은 두 문장(「아래 `:root` 토큰 블록」 · 「이 파일」)은 설정 `entryReplace` 로 지금 구조에 맞게 바꿔 쓴다(주석이다 — 화면 글자 아님).
  `ui.html:1` · `kit_page.html:19` · `app/lib/ui/*.dart` 의 `styles/app.css` 언급은 **고치지 않는다**(범위 밖) — 리포트 「뒤 단계에서 다시 고칠 문장」 표에 더하기만 한다.
- **W6**: 머리 제목 = 주석의 첫 비어 있지 않은 글자 줄 · 빈 `match` 는 설정 읽을 때 거부.
- **W7**: 선택자 표시는 완전 일치.
- **W8**: 지우는 대상 = 「이전 실행이 쓴 출력 목록」(스크립트가 출력 폴더 밖 한 곳 — 예: `scripts/frontend/split/outputs.json` — 에 적어 둔다)에 있고 이번 출력에 없는 것만. 목록에 없는 파일이 출력 폴더에 있으면 지우지 말고 알린다.
- **4단계 대비(검수 §6-5)**: 안 머리(`js.inner`) **순서** 검사 — 설정의 순서와 통짜의 순서가 다르면 멈춤. 지금 넣어 둔다.

끝나면: `scripts/split-front.sh c8100058` 재실행 → 생성물 `static/day.js` 가 2단계 커밋(`git show HEAD:backend/day/static/day.js`)과 **지문 줄만** 다른지 · `compare-css` different 0 · `--check` unchanged · 시험(스크립트 시험 파일 · `test_web_rules.py` · JS 전체 1회 `--test-concurrency=2`)을 다시 확인하고,
`fe-stage3-report.md` 맨 아래에 「추가 지시 02 반영」 절(건별 파일:줄 · 시험 · 결과)을 덧붙여 원 브리프 §9 방식으로 완료 보고.
