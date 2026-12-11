# DAY 프론트 리팩토링 0단계 — 모듈 지도 · 이름에 묶인 곳 · 브라우저 무게

- 조사 대상: CENTURION_DAY `origin/dev` @ `1a3741e8eb4005e9b79c925ba92ec6b732ae31c3`(2026-12-11 고정). 줄 번호는 전부 이 sha 기준.
- 작성: day `researcher` 워커 · 2026-12-11 · 브리프 `day-front-refactor-research-brief.md` + 추가 지시 02.
- 산출물 2개: 이 리포트 + 기계가 읽는 지도 `orchestration/work/day-front-refactor/module-map.json`(추가 지시 02 ①).
- 결정하지 않는다. 모듈 이름 · 경계 · 번들러는 **후보**이고, 정해야 할 것은 §Q9 에 모았다.
- 수치마다 명령 또는 스크립트 이름을 붙였다. 스크립트 원문과 다시 돌리는 명령은 부록 E.
- 시험 · 빌드는 코디 지시(11:27) 뒤로 **한 번에 하나 · `--test-concurrency=2`** 로만 돌렸다. 그 전에 병렬로 돌린 결과는 버리고 다시 쟀다.

## 한눈 요약

| # | 질문 | 한 줄 답 | 믿을 만한 정도 |
|---|---|---|---|
| Q1 | 코어 의존 지도 | 코어 IIFE(63–11916)의 최상위 선언 **442개**(function 21 · const 373 · let 48), 문장 611개. 구획 머리 주석 기준 28구획을 **모듈 후보 33개**(+꼬리 IIFE 3 = 36)로 나눴다. 후보 12개가 **순환 묶음(SCC) 하나**를 이룬다(ui/pop · ui/sort · board 3 · res 5 · shared/phone · mount). 다른 모듈이 **다시 대입하는 `let` 17개(26자리)** 가 손이 필요한 곳의 핵심. 읽는 순간 거는 document/window 리스너 코어 162개(+runtime.listen 3 · forEach 2) | 기계로 셈(ESLint scope) |
| Q2 | 독립 덩어리 5개 | 가설 맞음 — 꼬리 IIFE 3개는 코어 이름 **0개**, `startAgency` **7개**, `startQuestionnaire`+`Q_*` **6개**. 코어는 이 덩어리에서 `startAgency` · `startQuestionnaire` 이름 2개만 쓴다(boot 11852 · 11854). 이름 대신 **DOM 이벤트로 묶인 곳** 3갈래(`day:adopt` · `day:sorted` · `day:tab`)와 `DOMContentLoaded` 순서 의존이 있다 | 기계로 셈 + 읽고 판단 |
| Q3 | app.css 지도 | 17구획(줄 범위 → 파일 후보, module-map.json `css.sections`). 가장 큰 화면은 **`.cc-` 고객 차트 573규칙**(가설 목록에 없음). `day.css` 249,817B 중 Tailwind 몫은 약 **8KB**(theme 311 · utilities 2,900 · properties 1,338 · `@property` 2,495B), 나머지 ≈ 241KB 가 작성 규칙. scratchpad 에서 한 구획을 떼어 `@import` 로 빌드 — **공백을 빼면 같은 결과**, 단 ① 줄바꿈 모양이 달라지고(글자 단위로는 다름) ② 하위 폴더로 옮기면 글꼴 `url()` 이 `./parts/…` 로 다시 계산돼 깨진다 | 실행해 봄 |
| Q4 | 이름에 묶인 곳 | **408줄 · 128파일**(합계 맞음). 생성물 전환 · CSS 분할로 **깨지거나 뜻이 달라지는 곳 56줄**(day.js 글자 읽기 28 · app.css 글자 읽기 12 · 돌연변이 시험 2 · lint/format 대상 3 · Tailwind `@source` 1 · 원본 지문 2 · 빌드 입출력 2 · 빌드 · 검사 · 설치 · CI 명령 6), 나머지 352줄은 그대로(주석 · 문서 278줄 포함) | 기계 분류 + 표본 확인 |
| Q5 | 시험 묶음 비용 | JS 시험 32파일 238개 — 이름으로 잘라 `vm` 19파일 · jsdom 통째 10파일 · day.js 안 읽음 3파일. **읽을 수 있는 번들(esbuild · Rollup)이면 238/238 통과**, 줄인 번들은 111/223. 파이썬 시험(infra 빼고 2,979개): Rollup 읽을 수 있는 번들 **3개 실패**, esbuild **12개 실패**(주석 · 모양 의존). ESLint 효과 경계 규칙은 **모듈로 나눠도 그대로 돈다**(일부러 넣은 `setTimeout` 을 잡음) | 실행해 봄 |
| Q6 | 번들러 사실 | 둘 다 재현 빌드(같은 입력 → 같은 바이트) · eval 없음 · MIT. esbuild 읽을 수 있는 출력은 **주석을 다 지운다**(460,158B), Rollup 은 주석 유지(트리 셰이킹을 켜면 코드 몇 줄을 바꾸고, 끄면 원본 대비 **감싸는 5줄만** 다름). 줄인 크기 250KB · gzip 77KB · brotli 64~67KB(원본 534KB · 146KB · 117KB). `<script defer>`(IIFE)로 내면 **공용 조각 나누기(code splitting)는 둘 다 안 된다**(esm 출력에서만) | 실행해 봄 + 문서 |
| Q7 | 브라우저 무게 | 모든 페이지가 `base.html` 하나로 JS 4 · CSS 2 를 싣는다 — 첫 방문 원본 **2.92MB**(글꼴 2.06MB 포함). dev 는 **압축 없이 · `Cache-Control` 없이** 보낸다(실제 GET 으로 확인), ETag 는 파일 mtime 기반이라 **배포마다 글꼴까지 다시 받는다**. 문진 /q 가 실제로 쓰는 JS 는 선언 폐포로 **1,601줄(코어의 13%)**, /agency 3,142줄. 실행 시간은 dev 공개 페이지 실측 /login ≈3ms · /agency 13~15ms(데스크톱 headless) | 실행해 봄(일부 읽고 판단) |
| Q8 | 부딪힐 작업 | 지금 열린 PR 중 이 파일을 고치는 것 **0개**(#324 는 문서), 원격 · 로컬 브랜치도 전부 머지된 옛 것. 30일 동안 day.js 는 **920줄 → 13,591줄**, app.css 622 → 12,397줄. 변경은 **새 이름 추가가 대부분**(61커밋 중 44커밋이 새 최상위 이름 1개 이상 · 이동은 6건), 몰린 곳은 고객 차트(28커밋) · 예약 상세 · 팝오버 · mount(조각 들어올 때) | 기계로 셈 |
| Q9 | 정할 것 | 16개(번들러 · 생성물 커밋 · 출력 모양 · 시험이 읽을 것 · 페이지별 번들 형식 · 순환 처리 · 공유 let · 등록 순서 · CSS 나누는 법 · 압축 · 캐시 · 글꼴 · …) | 읽고 판단 |
| Q10 | 스크립트로 옮길 몫 | 엔트리 616개(코어 613 + 꼬리 3) 중 **손이 필요한 엔트리 30개**(교차 let 대입 17 · 순서 의존 핸들러 6 · 꼬리 IIFE 3 · 가드 2 · 등록 순서 2), 순환 경계를 끊는 결정까지 넣으면 76개. 나머지 586개(95%)는 지도대로 글자 그대로 옮기면 된다. dev 가 바뀐 뒤 다시 돌리면 **기존 구획 안의 새 이름은 자동**, 새 구획 머리(30일에 17개 생김) · 새 공유 `let` · 새 교차 대입은 사람 손 | 기계로 셈 + 읽고 판단 |

### 코디 가설과 다른 값

| 가설(§2) | 잰 값 | 어느 쪽이 왜 |
|---|---|---|
| 큰 IIFE 63~11916 + 꼬리 3개(11919~12229 · 12234~13281 · 13287~13591) | 같음(espree AST, `top.mjs`) | 맞음. 꼬리 줄 범위는 IIFE 문장 시작 기준이고, 앞 주석 줄을 붙이면 11917 · 12230 · 13282 부터 |
| 최상위 `function` 21 · `const`/`let` 421(let 48) | 21 · 421(const 373 · let 48) · 선언 이름 442 | 맞음 |
| `document.addEventListener` 계열 161 | 글자 `document.addEventListener` 161(코어) | 맞음. 다만 **읽는 순간 등록되는 것**은 document 155 + window 7 = 162(6개는 함수 안이라 나중), runtime.listen 3 · forEach 2 를 더하면 167 |
| 독립 IIFE 바깥 이름 0 · startAgency 7 · startQuestionnaire+Q_* 6 | 0 · 7 · 6 | 맞음(`range.mjs`) |
| app.css 접두어 규칙 수 `.day-res` 450 · `.day-ag` 228 · `.day-q` 113 · `.day-rq` 110 · `.day-settings` 90 · `.day-rs` 57 · `.day-hb` 52 | postcss 잎 규칙(첫 클래스 접두어) 421 · 214 · 106 · 106 · 86 · 53 · 48 / 접두어가 나오는 줄 수 458 · 229 · 115 · 117 · 93 · 64 · 61 | 크기 · 순위는 맞음. 어느 셈법으로도 가설 수가 그대로 나오지 않아 셈법이 다른 것으로 본다. **`.cc-`(고객 차트) 573규칙이 가설 목록에 빠졌다** — 가장 큰 화면이다 |
| 최근 30일 dev 커밋 188 | `--since=2026-11-11` 186 | 창(시작 시각) 차이로 본다. 세 파일 변경 수 day.js 62 · app.css 68 · day.css 69 는 가설(60~69)과 맞음 |
| `day-room-memo-fix1` 워크트리 node_modules | 그 워크트리는 이제 없다(`ls /Users/kknaks/orca/workspaces/CENTURION_DAY/` = `day-design-baseline` 만) | scratchpad 사본에서 `npm ci --ignore-scripts` 로 대신했다 |

---

## Q1. 코어(큰 IIFE)의 의존 지도

**방법(기계).** `analyze.mjs` — espree 로 파싱 · eslint-scope 로 코어 IIFE 함수 스코프의 변수 442개를 얻고, 각 참조를 「그 참조를 담은 최상위 문장」(소유자)에 붙였다. 읽기 / 다시 대입(`isWrite`) / 내용 바꾸기(`.set()` `.add()` `.delete()` `.clear()` `.push()` … · 속성 대입 · `delete`)를 나눴다. 구획 = 코어 안 `  // ── ` 머리 주석(인접 2줄 이내는 하나로) 28개.

### 1-1. 구획(머리 주석) 28개

| 구획 | 줄 | 줄 수 | 선언 | let | 최상위 실행문 | 나가는 이름/참조 | 들어오는 이름/참조 | 제목 |
|---|---|---|---|---|---|---|---|---|
| S00 | 63–496 | 434 | 19 | 0 | 13 | 1/1 | 4/239 | (머리) 런타임 · 결제 복귀 · 진행 표시 · `$el` `each` |
| S01 | 497–561 | 65 | 5 | 2 | 5 | 2/5 | 3/6 | G3 툴팁 |
| S02 | 562–753 | 192 | 9 | 1 | 5 | 5/6 | 7/60 | G16 팝오버 |
| S03 | 754–789 | 36 | 3 | 0 | 0 | 1/5 | 1/3 | G11 전체 선택 · G14 액션 바 |
| S04 | 790–921 | 132 | 5 | 0 | 0 | 1/1 | 2/7 | G13 실시간 경과 |
| S05 | 922–942 | 21 | 1 | 0 | 0 | 1/2 | 1/4 | G2 탭 |
| S06 | 943–1008 | 66 | 7 | 0 | 0 | 2/4 | 5/10 | 움직임(FLIP) |
| S07 | 1009–1126 | 118 | 9 | 1 | 4 | 8/11 | 4/7 | G9 끌어서 순서 |
| S08 | 1127–1181 | 55 | 2 | 0 | 0 | 0/0 | 2/4 | 의사 호출 창 |
| S09 | 1182–1599 | 418 | 17 | 3 | 7 | 13/36 | 2/6 | 판 다시 받기(SSE) |
| S10 | 1600–1619 | 20 | 2 | 0 | 0 | 1/1 | 2/5 | 카드 고르기 |
| S11 | 1620–1695 | 76 | 5 | 0 | 1 | 2/7 | 3/5 | 찾기(시술 완료 탭) |
| S12 | 1696–2060 | 365 | 26 | 0 | 14 | 7/18 | 9/21 | 차트 탭 저장 |
| S13 | 2061–2235 | 175 | 11 | 0 | 4 | 10/14 | 3/4 | 쓰기 반영 대기 |
| S14 | 2236–2241 | 6 | 1 | 0 | 0 | 0/0 | 1/2 | 입력 지우기 X |
| S15 | 2242–2291 | 50 | 3 | 0 | 0 | 2/5 | 1/9 | 토스트 |
| S16 | 2292–2980 | 689 | 60 | 9 | 0 | 4/15 | 44/123 | 예약 현황 |
| S17 | 2981–3364 | 384 | 27 | 8 | 7 | 14/26 | 22/104 | 예약 상세 · 등록 창 · 우클릭 · 옮기기 |
| S18 | 3365–3577 | 213 | 11 | 0 | 7 | 10/16 | 4/14 | 연락처 번호 칸 |
| S19 | 3578–4903 | 1326 | 78 | 12 | 29 | 40/142 | 9/13 | 예약 요청 스레드 |
| S20 | 4904–5051 | 148 | 7 | 2 | 4 | 18/30 | 3/5 | 시안 v9 대조 보강 |
| S21 | 5052–5624 | 573 | 23 | 0 | 18 | 53/109 | 8/9 | 예약 상세 2~4판 |
| S22 | 5625–6045 | 421 | 6 | 1 | 6 | 28/78 | 3/6 | 조각이 들어올 때 · 처음(G10 메모 · `init` · 전역 click/change/input/keydown) |
| S23 | 6046–6057 | 12 | 0 | 0 | 0 | 0/0 | 0/0 | 웹 원장 호출 OS 알림(주석만 — 코드는 11605~) |
| S24 | 6058–7626 | 1569 | 73 | 4 | 34 | 9/52 | **0/0** | 고객 차트 |
| S25 | 7627–8917 | 1291 | 18 | 0 | 0 | 6/20 | 1/1 | 고객 문진 웹(`Q_*` + `startQuestionnaire`) |
| S26 | 8918–11752 | 2835 | 6 | 2 | 3 | 9/28 | 3/4 | 에이전시(`startAgency` 8924–11604) + **알림(11605–11714) + 조각 끼움(11716–11752)** |
| S27 | 11753–11916 | 164 | 8 | 3 | 8 | 20/39 | 0/0 | 예약 상세 띄우기 진행(11753–11844) + **boot(11846–11916)** |
| 합계 | 63–11916 | **11,854** | **442** | **48** | **169** | | | |

머리 주석 제목과 내용이 어긋나는 곳이 셋이다: S00(런타임 뒤에 결제 복귀 303–450 · 요청 진행 452–489 가 같이 있음), S26(에이전시 뒤에 알림 · 끼움), S27(뒤에 boot). 모듈 후보는 이 셋을 줄 범위로 더 나눴다.

### 1-2. 모듈 후보 표(module-map.json `modules`)

배정 기준 = 최상위 문장의 시작 줄(`modmap.mjs` 의 `RULES`). 엔트리 하나 = 최상위 문장 1개 + 그 앞 주석 · 빈 줄. **전체 13,591줄이 616개 엔트리에 빠짐없이 들어간다**(`checks.js_covered_lines = 13591` · `js_contiguous = true` · 선언 442 = 엔트리 안 선언 442).

| 모듈 후보 | 묶음 | 줄 | 선언 | let | 빌려 쓰는 이름 | 빌려 주는 이름 | 줄 범위 |
|---|---|---|---|---|---|---|---|
| entry | entry | 67 | 0 | 0 | 0 | 0 | 1–67 |
| runtime | runtime | 235 | 2 | 0 | 0 | 1 | 68–302 |
| payment-return | payment-return | 148 | 12 | 0 | 2 | 0 | 303–450 |
| request-progress | request-progress | 39 | 2 | 0 | 1 | 0 | 451–489 |
| dom-helpers | dom-helpers | 6 | 3 | 0 | 0 | 3 | 490–495 |
| ui/tip | ui | 65 | 5 | 2 | 2 | 3 | 496–560 |
| ui/pop | ui | 192 | 9 | 1 | 5 | 7 | 561–752 |
| ui/checks | ui | 36 | 3 | 0 | 1 | 1 | 753–788 |
| ui/elapsed | ui | 132 | 5 | 0 | 1 | 2 | 789–920 |
| ui/tabs | ui | 21 | 1 | 0 | 1 | 1 | 921–941 |
| ui/motion | ui | 66 | 7 | 0 | 2 | 5 | 942–1007 |
| ui/sort | ui | 118 | 9 | 1 | 8 | 4 | 1008–1125 |
| board/doctor-call | board | 55 | 2 | 0 | 0 | 2 | 1126–1180 |
| board/refresh | board | 418 | 17 | 3 | 13 | 2 | 1181–1598 |
| board/card-pick | board | 20 | 2 | 0 | 1 | 2 | 1599–1618 |
| board/search | board | 76 | 5 | 0 | 2 | 3 | 1619–1694 |
| board/chart-save | board | 365 | 26 | 0 | 7 | 9 | 1695–2059 |
| board/write-pending | board | 175 | 11 | 0 | 10 | 3 | 2060–2234 |
| ui/clear | ui | 6 | 1 | 0 | 0 | 1 | 2235–2240 |
| ui/toast | ui | 50 | 3 | 0 | 2 | 1 | 2241–2290 |
| res/board | res | 689 | 60 | 9 | 4 | 44 | 2291–2979 |
| res/detail | res | 385 | 27 | 8 | 14 | 22 | 2980–3364 |
| shared/phone | shared | 212 | 11 | 0 | 10 | 4 | 3365–3576 |
| res/request | res | 1326 | 78 | 12 | 40 | 9 | 3577–4902 |
| res/detail-v9 | res | 148 | 7 | 2 | 18 | 3 | 4903–5050 |
| res/detail-stages | res | 573 | 23 | 0 | 53 | 8 | 5051–5623 |
| mount | mount | 459 | 7 | 1 | 28 | 3 | 5624–6044, 11715–11752 |
| customer-chart | customer-chart | 1581 | 73 | 4 | 9 | **0** | 6045–7625 |
| questionnaire | questionnaire | 1291 | 18 | 0 | 6 | 1 | 7626–8916 |
| agency | agency | 2688 | 1 | 0 | 7 | 1 | 8917–11604 |
| notify | notify | 110 | 4 | 2 | 2 | 2 | 11605–11714 |
| res/display-link | res | 92 | 6 | 2 | 7 | 0 | 11753–11844 |
| boot | boot | 72 | 2 | 1 | 16 | 0 | 11845–11916 |
| staff-settings | staff-settings | 313 | 0 | 0 | 0 | 0 | 11917–12229 |
| room-settings | room-settings | 1052 | 0 | 0 | 0 | 0 | 12230–13281 |
| hospital-board | hospital-board | 310 | 0 | 0 | 0 | 0 | 13282–13591 |
| **합계** | | **13,591** | **442** | **48** | | | |

- `shared/phone`(S18)은 둘로 갈린다: 순수 함수 `phoneDigits`(3371) · `phoneSplit` · `phoneKorea` · `phoneFormat`(3397) · `phoneDialOf` · `phoneApply`(3425) · `resJson`(3475 — 의존 0)과, 예약 상태(`resKeep` · `resLock` · `resWaits` …)를 쓰는 뒷부분. 문진 · 에이전시가 빌리는 것은 앞쪽뿐이다.
- `resYmd`(2309) · `resBirthYmd`(2480) · `pad2`(2308)는 `res/board` 에 있지만 문진이 빌린다(의존 = `pad2` 하나).

구획끼리 가장 많이 부르는 쌍(이름 수, `secmatrix.mjs`): S21→S16 35 · S19→S17 16 · S19→S16 15 · S13→S12 7 · S18→S17 7 · S21→S17 7 · S20→S16 6 · S17→S21 6 · S22→S02 5 · S07→S06 5. 모듈 후보 사이 건너가는 이름은 module-map.json `edges`(「a>b」: a 가 b 의 이름을 씀)에 전부 있다.

### 1-3. 여러 모듈이 같이 쓰는 가변 상태(`hand.mjs`)

`let` 48개 중 다른 모듈 후보가 닿는 것 22개 + 내용만 바뀌는 `Map` 1개. **✋ = 다른 모듈이 다시 대입한다 — ES 모듈에서는 가져온 이름에 대입할 수 없어 그대로 옮기면 문법 오류**(setter · 상태 객체 · 같은 모듈로 묶기 중 하나가 필요).

| 이름 | 선언 줄 | 집 모듈 | 다른 모듈의 다시 대입 줄 | 다른 모듈의 읽기 |
|---|---|---|---|---|
| ✋ drag | 1012 | ui/sort | 11883(boot) | board/refresh · boot |
| ✋ refreshDeferred | 1183 | board/refresh | 11885(boot) | — |
| ✋ resNoticeKeep | 2321 | res/board | 5286 · 5542(res/detail-stages) | res/detail-stages |
| ✋ resFilter | 2364 | res/board | 5403(res/detail-stages) | — |
| ✋ resSide | 2365 | res/board | 5444(res/detail-stages) | res/detail-stages |
| ✋ resInCat | 2366 | res/board | 5381(res/detail-stages) | — |
| ✋ resInY | 2368 | res/board | 5427 · 5441(res/detail-stages) | res/detail-stages |
| ✋ resScroll | 2371 | res/board | 5552(res/detail-stages) | — |
| ✋ resNavDate | 2398 | res/board | 5278 · 5564(res/detail-stages) | res/request · res/detail-stages |
| ✋ resDrag | 3000 | res/detail | 4273 · 4305(res/request) | res/request · res/detail-v9 · res/detail-stages |
| ✋ resMoving | 3001 | res/detail | 4243 · 4697(res/request) | res/request · res/detail-v9 |
| ✋ resPollMissed | 3002 | res/detail | 3972 · 3976(res/request) · 5507 · 5533(res/detail-stages) | res/request |
| ✋ resFlash | 3003 | res/detail | 3825 · 4875(res/request) | res/request |
| ✋ resPvHide | 3004 | res/detail | 4749(res/request) | res/request |
| ✋ resKeep | 3033 | res/detail | 3575(shared/phone) | — |
| ✋ resDetailWant | 3146 | res/detail | 11812(res/display-link) | — |
| ✋ resFocus | 4967 | res/detail-v9 | 5273(res/detail-stages) | res/detail-stages |
| tipOwner | 499 | ui/tip | — | res/detail-v9 · boot |
| openPop | 563 | ui/pop | — | board/refresh · board/chart-save · res/detail · res/request · res/detail-stages · mount · customer-chart · agency · res/display-link · boot(10모듈) |
| resCatsX | 2369 | res/board | — | res/detail-stages |
| resGoDate | 2395 | res/board | — | res/request · res/detail-stages |
| stopNotify | 11612 | notify | — | boot |
| writeWaits(`new Map`) | 2066 | board/write-pending | 내용 바꿈: board/chart-save | board/chart-save |

정리: 다시 대입 ✋ **17이름 · 26자리**(그중 15이름이 `res/*` 안), 읽기만 5이름(ES 모듈의 live binding 으로 그대로 됨), 내용만 바꿈 1. 전체 `let` 48개의 다시 대입 줄은 부록 A.

### 1-4. document · window 리스너(`listeners.mjs`)

- day.js 전체 `addEventListener` / `runtime.listen` 호출 **228개**(document 204 · window 12 · runtime.listen 10 · 기타 2). document/window 216개 중 **읽는 순간 등록 207개**(코어 162 · 꼬리 45).
- 코어 162개를 모듈 후보별 · 이벤트별로 센 표 = 부록 B(합계 207 · 나중 등록 15).
- 잦은 이벤트를 문서에 거는 자리(읽는 순간): `input` 7(shared/phone 3452 · res/request 4607 · res/detail-stages 5240 · 5609 · mount 5952 · customer-chart 6352 · 7428 + 꼬리 room-settings 13013) · `scroll`(캡처) 4(ui/tip 550 · ui/pop 678 · res/request 4416 · res/detail-stages 5420) · `pointermove` 2(ui/sort 1089 · res/request 4323 + room-settings 12814) · `mousemove` 1(res/detail-v9 4964) · `wheel`(passive:false) 1(res/detail-stages 5451 + room-settings 12887) · `resize`(window) 3(ui/pop 676 · res/detail-stages 5431 · mount 5677 + 꼬리 2) · `pointerover` 2(payment-return 449 · ui/tip 540) · `keydown` 10. 이 리스너들은 **페이지와 상관없이** 모든 페이지에서 등록된다(모든 페이지가 같은 day.js 를 싣는다 — Q7).
- **등록 순서에 기대는 코드(읽고 판단 · 근거 줄).**
  1. `defaultPrevented` 를 읽는 자리 4곳: payment-return `paymentAction`(click, 391–433 · 등록 434 — 지금 **첫 번째 버블 click**), customer-chart click(7024 → `ccMemoClick` 6844 · 7091)과 keydown(7261 → 7273). customer-chart 쪽은 앞서 등록된 버블 리스너(mount click 5741 · keydown 5969 등은 `preventDefault` 함)가 먼저 돌았다는 것에 기댄다 — 등록 순서가 바뀌면 결과가 달라질 수 있는 자리.
  2. `stopImmediatePropagation` 3곳: board/search `boardSessionEnded`(sse:session_expired · 캡처 1694 — 같은 이벤트를 듣는 우리 리스너는 이것 하나), board/chart-save click 캡처(1834 · 1890 · 1895 — 뒤에 등록되는 캡처 click 5개: res/request 4624 · res/detail-stages 5171 · notify 11696(runtime.listen once) · staff-settings 12088 · 12158 를 막는다. 고르는 선택자가 서로 겹치지 않아 지금은 같은 클릭에 둘이 걸리지 않는 것으로 읽었다), customer-chart `popstate`(window 캡처 7304 — htmx 의 popstate 처리보다 먼저 돌아야 하는 자리. 같은 대상의 캡처는 버블보다 먼저라 등록 순서와 무관하다고 읽었다 · 확인 안 됨: 브라우저 실측).
  3. 캡처 + `stopPropagation`(res/request 4624 · res/detail-v9 5050 · res/detail-stages 5171 · staff-settings 12088 · 12098 · 12099 · 12158 · room-settings 13082): 같은 document 캡처끼리는 서로 안 막고, 버블 쪽(코어 위임 · medikit.js · htmx 요소 리스너)을 막는다 — 등록 순서와 무관.
  4. 모듈별로 모으면 순서가 바뀌는 (대상 · 이벤트 · 단계)는 **2개뿐**: `htmx:afterSwap`(지금 customer-chart 7327 → mount 11716) · `htmx:oobAfterSwap`(customer-chart 7597 → mount 11738). mount 가 두 줄 범위(5624–6044 · 11715–11752)로 갈라져 있어서다. 뒤 범위를 별도 모듈로 두면 자동으로 지켜진다(§Q9-8).
  5. `DOMContentLoaded` 4개: 코어 `boot`(11914) → staff-settings(12229 부근) → room-settings `armRooms`(13279) → hospital-board `hbBoot`(13587). 꼬리 둘은 `day:adopt` 를 보내고 코어 mount `dayOnAdopt`(11743–11752)가 받는다.

### 1-5. 파일을 읽는 순간 실행되는 것과 순서

1. 64 `"use strict"` → 66 `data-day-mounted` 가 있으면 **IIFE 전체에서 `return`** → 67 표시를 단다.
2. 302 `runtime = createDayRuntime(window)`(`matchMedia` 1회) · 476 `requestProgress` · 920 `elapsed = createElapsedClock(...)` · 1703 `CHART_SENT` · 5489 `resOrder = createResOrder()`.
3. 리스너 등록 162개(+ 552 forEach 2 · customer-chart `runtime.listen` 7221 · 7509 · 7526).
4. 11913 `DOMContentLoaded`(이미 지났으면 바로) → `boot()`(11847–11877): `init(document)` → `[data-day-q]` 있으면 `startQuestionnaire` → `[data-day-ag]` 있으면 `startAgency` → `startNotify()`(로그인 화면의 `body[data-day-notify]` 가 있으면 EventSource 를 연다) → `#day-toasts` MutationObserver.
5. 꼬리 IIFE 3개는 코어 다음에 차례로 읽히고 각자 리스너를 건다(가드 없음).

`data-day-mounted` 의 뜻(읽고 판단): 같은 문서에서 day.js 가 두 번 평가되면(같은 스크립트가 다시 실리거나 시험이 같은 창에 두 번 `eval` 할 때) 코어 리스너 167개가 두 벌 걸리는 것을 막는다. htmx 는 `allowScriptTags:false`(base.html 의 `htmx-config`)라 조각 교체로는 다시 실리지 않는다. 판이 바뀌면 `location.reload()`(11736)로 새 문서를 연다. **꼬리 IIFE 3개에는 이 가드가 없다**(발견 3). ES 모듈은 최상위 `return` 을 못 쓰므로 이 가드는 모양을 바꿔야 한다(Q10 손 1).

### 1-6. 순환 참조

- 모듈 후보 그래프의 강한 연결 성분(Tarjan, `hand.mjs`): **1개 · 12모듈** = ui/pop · ui/sort · board/refresh · board/chart-save · board/write-pending · res/board · res/detail · shared/phone · res/request · res/detail-v9 · res/detail-stages · mount.
- 서로 부르는 쌍 7개(이름):
  - board/refresh ⇄ ui/pop (`closePop`,`openPop` | `flushRefresh` — `closePop` 564 가 `flushRefresh` 를 부른다)
  - board/refresh ⇄ ui/sort (`drag` | `flushRefresh`)
  - board/chart-save ⇄ board/write-pending (`writeLocks`,`writeWaitId`,`writeWaits` | `CHART_FORM`,`CHART_ROW`,`chartBaseline`,`chartDirty`,`chartKey`,`chartSync`,`chartValue`)
  - res/detail ⇄ res/request (4 | 16이름)
  - res/detail ⇄ res/detail-stages (6 | 7)
  - res/detail-v9 ⇄ res/request (3 | 1)
  - res/detail-stages ⇄ res/request (2 | 2)
- 순환이 **읽는 순간 오류(TDZ)를 낼 자리는 0개**: 읽는 순간 다른 모듈 이름을 실제로 부르는 문장은 `elapsed`(920 → runtime) · customer-chart `runtime.listen` 3개(→ runtime)뿐이고 runtime 은 순환 밖 잎이다. 다른 모듈의 이름 붙은 함수를 리스너로 바로 넘기는 등록도 0개(`hand.mjs` 끝 줄). 나머지 교차 참조는 전부 콜백 안이라 호출 시점에 풀린다.

### 1-7. 옮기기 쉬운 순서(근거만 — 정하지 않음)

| 순 | 후보 | 빌려 쓰는 이름 | 순환 안? | 근거 |
|---|---|---|---|---|
| 1 | staff-settings · room-settings · hospital-board | 0 | 아니오 | 독립 IIFE. 이름 대신 DOM 이벤트(`day:adopt` · `day:sorted` · `day:tab`)와 `DOMContentLoaded` 순서만 |
| 2 | runtime · dom-helpers · board/doctor-call · ui/clear | 0 | 아니오 | 잎 |
| 3 | request-progress · ui/checks · ui/elapsed · ui/tabs · board/card-pick | 1 | 아니오 | |
| 4 | payment-return · ui/tip · ui/motion · board/search · ui/toast · notify | 2 | 아니오 | notify 는 `stopNotify` let 을 boot 가 읽음(읽기만) |
| 5 | questionnaire | 6 | 아니오 | 빌리는 6개가 순수 함수 · 잎(runtime · phone 2 · resJson · resYmd · resBirthYmd) |
| 6 | agency | 7 | 아니오 | `openPop`(let 읽기 3) · `closePop` · `togglePop` 가 순환 안의 ui/pop 이라 ui/pop 이 먼저 있어야 import 가능 |
| 7 | res/display-link | 7 | 아니오 | `resDetailWant` 다시 대입(✋ 11812) |
| 8 | customer-chart | 9 | 아니오 | 빌려 주는 이름 0. 빌리는 것 중 `chartAskClose` · `chartGuarded` 가 board/chart-save(순환 안) |
| 9 | 순환 12개 | 4~53 | 예 | ✋ 15이름이 여기 |
| 10 | boot | 16 | 아니오 | ✋ `drag` · `refreshDeferred` 다시 대입. 모든 것을 import 하므로 마지막 |

---

## Q2. 독립 덩어리 5개 재검증

| 덩어리 | 줄 | 바깥에서 빌리는 이름(셈) | 가설 | 코어가 이 안의 것을 쓰나 |
|---|---|---|---|---|
| 직원 설정 IIFE | 11919–12229 | 0 — scope `through` = `Array, Boolean, CSS, JSON, Set, URL, document, history, undefined, window` | 0 ✓ | 아니오(스코프가 따로) |
| 시술실 관리 IIFE | 12234–13281 | 0 — through = 브라우저 전역 17개 | 0 ✓ | 아니오 |
| 원내 현황 IIFE | 13287–13591 | 0 — through = 브라우저 전역 14개 | 0 ✓ | 아니오 |
| `startAgency` | 8924–11604(2,681줄) | 7: `runtime`(×10) · `openPop`(let · 읽기 ×3) · `closePop` · `togglePop` · `phoneDigits` · `phoneFormat` · `resJson` | 7 ✓ | 이름 `startAgency` 만 — boot 11854 |
| `startQuestionnaire`+`Q_*`(7627–8917) | 7740–8916(1,177줄) + 7633–7739 | 6: `runtime`(×2) · `resYmd`(×3) · `resBirthYmd`(×5) · `phoneDigits`(×7) · `phoneFormat`(×2 — 하나는 `qPhoneHint` 7705) · `resJson` | 6 ✓ | 이름 `startQuestionnaire` 만 — boot 11852. `Q_*` 는 구획 밖에서 0회 |

명령: `node range.mjs <work> 7627-8917` 등(부록 E).

**이름 말고 이어진 자리(실행 순서가 바뀌면 달라질 수 있는 곳).**

- `day:adopt` — room-settings · hospital-board 가 보내고(`new CustomEvent("day:adopt")`) 코어 mount `dayOnAdopt`(11743–11752)가 받는다. 꼬리만 따로 실리는 번들이 생기면 받는 쪽이 없다.
- `day:sorted` — 코어 ui/sort `emitOrder`(1014–1024 · 보냄 1019)를 room-settings `rsOnDaySorted`(13117)가 받는다.
- `day:tab` — 코어 ui/tabs `selectTab`(939)이 보내고 staff-settings(12001) · 코어 3곳(640 · 1961 · 5436)이 받는다.
- `window.htmx` — room-settings 3회 · hospital-board 2회 사용(설정 바꾸기는 아님 — `htmx.config` 를 고치는 코드는 파일 전체에 0). htmx 설정은 `base.html` meta `htmx-config` 한 곳.
- `DOMContentLoaded` 순서 — 위 §1-4 ⑤. 코어 `boot` 가 먼저 돌아 `init(document)` 를 마친 뒤 꼬리의 `armRooms` · `hbBoot` 가 돈다.
- 캡처 click — 코어 board/chart-save(1834)의 `stopImmediatePropagation` 이 staff-settings 의 캡처 click(12088 · 12158)보다 먼저 등록돼 있다(선택자는 안 겹침 — 읽고 판단).
- 직원 설정의 `beforeunload`(11984 · 함수 안) · 시술실 관리의 `submit` 캡처 + `stopPropagation`(13082)은 코어 버블 리스너를 막는다 — 등록 순서와 무관.
- 엄격 모드: 코어는 `"use strict"`(64)이고 **꼬리 3개는 아니다**. ES 모듈로 옮기면 셋 다 엄격 모드가 된다. Rollup 은 트리 셰이킹 여부와 상관없이 `'use strict'` 를 바깥 래퍼로 올려 지금도 꼬리까지 엄격 모드로 만든다 — 그 번들로 JS 시험 238/238 통과(엄격 모드로 바뀌어 깨지는 시험은 없었다).

---

## Q3. `app.css` 지도

### 3-1. 구획(줄 범위 → 파일 후보 · `css.mjs` + 머리 주석 · module-map.json `css.sections`)

| 줄 | 파일 후보 | 잎 규칙 | 주 접두어 |
|---|---|---|---|
| 1–25 | (진입) `@import tailwind` · `@config` · `@source` · `@font-face` | 0 | — |
| 26–260 | tokens(`html[data-product="crm"]` 토큰 블록) | 1 | — |
| 261–2693 | 바탕 · 공용 부품(G1 셸 · 버튼/입력 확장 · G2~G17 · 빈 상태 · 모달 확장 · 차트 · 사진) | 389 | day 159 · day-card 34 · day-proc 23 · day-chart 23 |
| 2694–2893 | /kit 견본 페이지 | 51 | day 35 · day-kit 15 |
| 2894–3086 | 로그인 | 28 | day-login 18 |
| 3087–4176 | 예약 현황 | 163 | day-res 159 |
| 4177–6987 | 고객 차트 1 | 536 | cc 523 |
| 6988–7854 | 예약 상세 | 152 | day-res 151 |
| 7855–8331 | 예약 등록 · 변경 창 | 76 | day-res 76 |
| 8332–8455 | 예약 상세 띄우기 진행 | 23 | day-res 23 |
| 8456–9070 | 문진 /q | 108 | day-q 106 |
| 9071–9785 | 예약 요청 스레드 | 108 | day-rq 106 |
| 9786–10936 | 에이전시 /agency | 214 | day-ag 214 |
| 10937–11218 | 고객 차트 2(카탈로그 등) | 56 | cc 50 |
| 11219–11638 | 설정 · 직원 | 91 | day-settings 86 |
| 11639–12034 | 설정 · 시술실 관리 | 68 | day-rs 53 |
| 12035–12397 | 원내 현황 | 68 | day-hb 48 · day-res 9 |
| **합계 12,397줄** | | **2,132** | |

- 접두어별 잎 규칙(첫 클래스 기준): `.cc-` 573 · `.day-res` 421 · 공용 `day-*`/요소/`is-*` 492 · `.day-ag` 214 · `.day-q` 106 · `.day-rq` 106 · `.day-settings` 86 · `.day-rs` 53 · `.day-hb` 48 · `.day-login` 18 · `.day-kit` 15.
- 고객 차트 규칙은 두 덩어리(4177–6987 · 10937–11218)로 떨어져 있고, 예약 현황 구획(머리 3087) 안에 고객 차트가 이어 붙어 있다 — 머리 주석만으로는 경계가 안 나와 postcss 로 접두어가 바뀌는 줄을 찾았다.
- **화면 사이 선택자 결합**(한 규칙이 두 화면 접두어를 같이 씀, 290규칙 중 상태 클래스 `is-*` · 키트 `ms-*` 결합을 빼면): `day-ag + day-rq` 6(에이전시가 예약 요청 스레드 모양을 씀) · `day-res + day-hb` 4 · `day-card + day-rs` 4 · `day-hb + day-card` 2 · `day-room + day-card` 2 · `cc + day-photo` 2 · `day-settings + day-tab` 2. 원내 현황 구획에는 `day-res` 규칙 9개가 들어 있다.

### 3-2. 나눠서 `@import` 로 이으면 결과가 같나 — scratchpad 에서 실제로 빌드

`cssbuild.mjs`(build.mjs 와 같은 처리, 배너만 뺌) · 입력 = `backend/day` 전체 사본(아래 ⓪ 때문).

| 시험 | 방법 | 결과 |
|---|---|---|
| ⓪ 원본 다시 빌드 | 그대로 | 커밋된 `day.css`(배너 뺌)와 **글자 단위 같음**. 단 `styles`·`templates`·`day.js` 만 꺼낸 사본에서는 `.absolute` · `.transition` 유틸리티 2개가 빠져 8줄 달랐다 — Tailwind v4 가 `base: backend/day` 아래 **파이썬 파일까지 자동으로 훑는다**(발견 4) |
| B | 진입 app.css = 머리 17줄 + `@import "./parts/a.css"` · `"./parts/agency.css"`(9786–10936) · `"./parts/c.css"` | 공백을 빼면 같음 **단 하나 빼고**: `@font-face` 의 `url("PretendardVariable.woff2")` 가 `url("./parts/PretendardVariable.woff2")` 로 **다시 계산됐다** → 글꼴 404. 글자 단위로는 787줄 다름(가져온 파일의 여러 줄 선택자가 한 줄로 합쳐짐) |
| C | 규칙 사이(9786 자리)에 `@import "./parts/agency.css"` | Tailwind 가 **그 자리에 끼워 넣는다**(CSS 명세상 무효 자리지만 올리지 않음). 공백을 빼면 **같음**, 글자 단위로는 42줄 다름(가져온 쪽 선택자 줄바꿈) |

뜻: 규칙은 레이어 밖이라 순서가 곧 우선순위인데, `@import` 자리에 그대로 끼워지므로 **순서 · 내용은 지켜진다**. 바뀌는 것은 ① 생성물 줄바꿈 모양(첫 PR 에서 `day.css` diff 가 한 번 크게 남) ② 하위 폴더 `url()` 다시 계산 ③ `build.mjs` 의 `source-sha256`(57 · 58줄)이 **app.css 한 파일만** 해시하므로 나뉜 파일을 고쳐도 지문이 안 바뀜 — `test_web_rules.py:84–88` 의 「빌드를 잊으면 잡힌다」가 나뉜 파일에는 안 걸린다 ④ `@source "../static/day.js"`(17줄)는 JS 를 모듈로 나누면 소스 폴더로 바꿔야 한다(그대로 두면 생성물을 훑음 — 읽을 수 있는 번들이면 클래스 글자는 남는다).

### 3-3. `day.css` 249,817B 의 구성(`csslayers.mjs`)

| 몫 | 바이트 |
|---|---|
| Tailwind `@layer properties` · `theme` · `utilities` | 1,338 · 311 · 2,900 |
| `@property`(Tailwind 변수 등록) | 2,495 |
| 작성 규칙(레이어 밖 rule) · `@media` · `@container` · `@keyframes` · `@font-face` | 227,038 · 8,905 · 3,068 · 1,245 · 144 |
| 배너 · 주석 | 261 |

Tailwind 몫 ≈ **7~8KB(3%)**, 작성 규칙 ≈ **241KB(97%)**. app.css(278,458B)보다 day.css 가 작은 것은 주석이 빠져서다.

---

## Q4. 이름에 묶인 곳 전수

**방법.** `git grep -nE 'day\.js|app\.css|day\.css|ASSET_NAMES|STATIC_DIR|STATIC_PATH|asset_v|build-css|styles/|static/|scripts/frontend' 1a3741e8 -- . ':!backend/day/static/day.css' ':!scripts/frontend/package-lock.json'` → **408줄 · 128파일**. 줄마다 파일 종류 · 글자 모양으로 분류(`q4class.mjs`) 뒤 틀린 15줄은 손으로 바로잡았다(코드 안 `OV` 표). 파일별 전체 표 = 부록 C(합계 408 = 파일 합).

| 읽는 방식 | 줄 | 파일 | day.js 가 생성물이 되면 |
|---|---|---|---|
| **day.js 글자 읽기 — 정규식 · `in`**(파이썬 시험) | 28 | 13 | **뜻이 달라짐** — 생성물을 읽게 된다. 실제로 돌려 봄: Rollup 읽을 수 있는 번들 3실패 · esbuild 12실패(Q5) |
| **app.css 글자 읽기**(파이썬 시험) | 12 | 5 | **깨짐**(app.css 한 파일 가정 — 나누면 그 규칙이 다른 파일로 감) |
| **돌연변이 시험 — 글자 치환** | 2 | 2 | **깨짐** — `scripts/devtools/verification_cases.py:30`(`day.js` 안 글자를 바꿔 검증 대조군을 만든다) · `verification_branches.py:676`. 소스 모듈 글자 + 다시 빌드로 바뀌어야 함 |
| **lint · format 대상 경로** | 2 | 1 | **뜻이 달라짐** — `package.json:11`(eslint 대상 `backend/day/static/day.js`) · `:12`(prettier) |
| **lint 규칙 대상 글롭** | 1 | 1 | **깨짐** — `eslint.config.mjs` `files: ["**/day.js"]` · `sourceType: "script"` → 모듈은 `"module"` |
| **Tailwind `@source`** | 1 | 1 | **뜻이 달라짐** — `app.css:17` |
| 원본 지문(app.css 해시) | 2 | 1 | CSS 를 나누면 깨짐 — `test_web_rules.py:87–88` |
| 빌드 입출력 경로 | 2 | 1 | CSS 를 나누면 해시 대상 바뀜 — `build.mjs` |
| 빌드 · 검사 명령 / 설치 스크립트 / CI 명령 검사 | 1+1+1+2+1 = 6 | 6 | JS 빌드 · 재현 검사를 더할 자리 — `package.json:9` · `:10` · `checking.py:91` · `build-css.sh:5` · `setup-local.sh:5` · `tests/deploy/test_check_workflow.py:19` |
| 이름으로 잘라 `vm` 실행 | 1 | 1 | 생성물이면 그대로(읽을 수 있는 번들 238/238) · 줄이면 깨짐 — `production.mjs` |
| jsdom 통째 실행(경로) | 8 | 6 | 생성물이면 그대로 |
| day.js 경로를 node 로 넘김 | 1 | 1 | 그대로 — `test_board_page_board_controller.py:48` |
| 바이트 비교(서버 정적 = 파일) | 1 | 1 | 생성물 커밋이면 그대로 — `verification.py:90` |
| 템플릿 싣기 `<script>` `<link>` | 4 | 1 | 이름 유지면 그대로 · **페이지별 번들이면 바뀜** — `base.html` |
| 판 표시 `asset_v()` · 판 해시 정의 · 계산 · 시험 | 6+5+3+7 | 8 | 그대로. 파일이 늘면 `ASSET_NAMES`(web.py:46)와 시험(`test_board_page_board_controller.py:85–93`)이 같이 |
| 서버 GET 정적 · 허용 스크립트 목록 · 정적 JS 규칙 시험 · 렌더 HTML 정규식 | 5+1+1+1 | 5 | 이름 유지면 그대로 |
| day.css 글자 읽기(생성물) | 8 | 7 | 그대로 |
| 고정본 HTML · 정적 마운트 · bombadil 경로 · 검증 사본 node_modules · JS 시험 파일 경로 · 라이선스 | 12+2+4+1+1+1 | 9 | 그대로 |
| 주석 · docstring · 문서(템플릿 118 · 시험 48+20 · 문서 22 · 서버 18+7+2 · app.css 20 · build.mjs 11 · Flutter 5 · day.js 자신 4 · tailwind 설정 3) | 278 | — | 그대로(문구만 낡음) |
| CI(`checks.yaml:45` npm ci) | 1 | 1 | 그대로 |
| **합계** | **408** | **128** | 깨짐 · 뜻 달라짐 **56줄** / 그대로 352줄(페이지별 번들이면 `base.html` 싣기 4줄이 더 바뀜) |

배포 쪽: `deploy/Dockerfile` 은 `COPY backend ./backend` 뿐이라 커밋된 `static/` 을 그대로 싣는다(node 없음). `deploy-dev.yaml` · `deploy-prod.yaml` 은 그 이미지를 빌드/재사용한다. `compose.yaml` 에 정적 볼륨 없음. Caddyfile 에는 정적 · 압축 지시가 없다(Q7).

---

## Q5. 시험 묶음이 치르는 값

### 5-1. `production.mjs` 구조

`production(name, globals)`(production.mjs:9–46): day.js 글자 전체를 ESLint `Linter` 로 한 번 파싱하면서 임시 규칙 `capture` 로 ① `function name(){}` ② `const name = …` 의 초기값 ③ `name === "inputListener"` 또는 `"listener:<이벤트>"` 면 `document.addEventListener("<이벤트>", <인라인 함수>)` 의 함수 — 의 **글자 범위**를 찾아 잘라 내고, `vm.runInNewContext("(" + 글자 + ")", globals, {timeout: 1000})` 로 **그 함수 하나만** 새 컨텍스트에서 만든다. 그 함수가 바깥 이름을 쓰면 시험이 `globals` 로 넣어 준다. `fixture()` 는 `createDayRuntime` 을 같은 방식으로 꺼내 가짜 시계 · EventSource 와 묶는다. → **이름과 「함수가 자기 글자 안에서 닫혀 있음」에 기댄다.**

### 5-2. JS 시험 32파일(238개)

| 방식 | 파일 | 무엇을 잘라 쓰나 |
|---|---|---|
| 이름으로 잘라 `vm`(19) | board-session · chart-save · controllers · day-status-fix1 · focus-state · hospital-board · layout-lifecycle · phone-format · photos-tick · questionnaire-v2 · res-debounce · res-detail-refused · res-display-link · res-fix3 · res-order · room-settings · runtime · staff-settings · write-pending | 이름 130여 개(예: `chartSave` · `signalDecision` · `createElapsedClock` · `Q_*` 15개 · `rs*` · `hb*` · `listener:htmx:afterRequest` · `listener:pointermove` · `inputListener`). 파일별 목록 = 부록 E 마지막 명령 |
| jsdom 에 통째로(10) | agency-form · board-room-view · chart-customer-navigation · chart-customer-payment-refresh · res-browser · res-companion · res-detail-memo · res-detail-refresh · res-inhouse · res-notice(뒤 6개는 `res-dom.mjs` 로 `htmx.min.js` + `day.js`) | 파일 전체를 `window.eval` · `runScripts` |
| day.js 안 읽음(3) | chart-trace · effect-boundary(샘플 글자를 lint) · verification-oracle | — |

### 5-3. 파이썬 시험 중 day.js 글자를 읽는 파일 13개

`test_screen_copy.py:495`(한글 전수 — 화면 문구 표) · `test_web_rules.py:115–125`(innerHTML 금지 · 정적 JS 규칙) · `test_agency_page.py:50`(한글 0 · 아이콘 키 `ic("…")` 정규식) · `test_board_feedback.py:191 · 305 · 519 · 536` · `test_board_page_board_controller.py:55 · 72 · 101 · 132 · 147 · 204 · 213 · 224 · 269` · `test_board_page_chart_controller.py:111` · `test_board_page_chart_photos.py:94 · 148 · 178 · 206` · `test_board_write_pending_screen.py:210` · `test_day_status_fix1_screen.py:224 · 339`(`test_reservation_detail_screen.py` 의 `_one` 정규식 도우미를 빌림) · `test_phone_fields_screen.py:31` · `test_questionnaire_v2_screen.py:66` · `test_reservation_bugfix_screen.py:176` · `board_page_fixtures.py:186`(`signalDecision` 글자를 잘라 node 로 돌림). 모양: 대부분 코드 조각이 `in js` 로 있는지 · 정규식으로 함수 몸을 잘라 그 안을 본다. **들여쓰기에 기대는 정규식**이 있다(예: `const hbSig = \(el\) => \{.*?\n  \};`, `NOTIFY_KIND = [` 줄 모양).

### 5-4. 두 길의 비용 — 실제로 돌린 수

명령: `run-variant.sh <번들> <이름>`(JS · 한 번에 하나 · `--test-concurrency=2`), 파이썬은 scratchpad 사본의 `day.js` 를 바꿔 끼우고 `pytest -m "not infra" --ignore=backend/tests/deploy backend/tests`(한 번에 하나).

| 시험이 읽는 day.js | JS 시험 | 파이썬 시험(2,979개) | 비고 |
|---|---|---|---|
| 원본 | **238/238** | 2,978 통과 · 1 실패 | 실패 1 = `test_verification_sync.py::test_current_formal_sync_receipts_match_reviewed_source` — scratchpad 사본이 git 저장소가 아니라서. **무관** |
| esbuild 읽을 수 있는 번들(`--bundle`) | **238/238** | 2,966 · **12 실패**(+무관 1) | 주석이 전부 빠지고 모양이 바뀜(diff −w 5,577줄). 실패 파일: board_feedback 1 · board_page_board_controller 3 · board_page_chart_controller 1 · board_page_chart_photos 3 · board_write_pending 1 · day_status_fix1 2 · questionnaire_v2 1 |
| Rollup 읽을 수 있는 번들(iife · 트리 셰이킹 켬) | **238/238** | 2,975 · **3 실패**(+무관 1) | `test_board_feedback.py:327`(NOTIFY_KIND 줄 모양) · `test_day_status_fix1_screen.py` 2(들여쓰기 정규식 `\n  \}` — 감싸는 래퍼로 들여쓰기가 한 칸 깊어짐) |
| esbuild 줄인 번들(`--minify`) | 111/223(파일 로드 실패로 시험 수가 줄어듦 · `Missing production function` 37종) | 13파일 묶음 139개 중 27 실패 | 이름이 사라져 `production()` 이 못 찾음 |
| Rollup 줄인 번들(terser) | 111/223 | — | 이 한 번은 병렬 부하 중에 잰 값(코디 중지 지시 전). esbuild 줄인 번들을 혼자 다시 돌린 값과 같았다 |

ⓐ **시험이 생성물 `day.js` 를 계속 읽는 길**: 읽을 수 있는 출력이면 JS 시험은 고칠 것 0. 이름 · 함수 모양이 보존된다(번들 안에서 같은 이름이 둘이면 esbuild 가 `init2` 처럼 이름을 바꿀 수 있다 — 모듈로 나눈 뒤에 생길 수 있는 일이고 지금 단일 진입점에서는 0건). 파이썬 글자 시험은 출력 모양 따라 3~12개를 고쳐야 한다. 줄인 출력이면 둘 다 크게 깨진다.

ⓑ **시험이 소스 모듈을 읽는 길**: 고칠 곳 = `production.mjs` 1파일(파일 하나 대신 소스 폴더 전체에서 이름을 찾기) + jsdom 10파일은 생성물(또는 시험 전 빌드)이 필요 + 파이썬 글자 시험 13파일 28줄(경로를 소스 모듈로 · 한 파일 가정을 여러 파일로). 모듈 최상위는 들여쓰기가 0칸이 되므로 **들여쓰기 정규식(`_one(... \n  \} ...)`)은 이 길에서도 다시 고쳐야 한다**. `production()` 이 잘라 쓰는 함수가 `import` 한 이름을 쓰면 지금처럼 `globals` 로 넣어 주면 된다(모양은 그대로).

**ESLint 규칙(`effect-boundary.mjs`)이 모듈에서도 도나 — 돌려 봄.** scratchpad 에 `runtime.js`(`createDayRuntime` + `export const runtime`)와 `hospital-board.js`(꼬리 IIFE 몸 + `import { runtime }` + 일부러 넣은 `setTimeout` 한 줄)를 만들고 `sourceType: "module"` 설정으로 lint → **넣은 `setTimeout` 하나만 잡고 runtime.js 는 통과**. 규칙이 「`createDayRuntime` 함수 안이냐」와 「전역(정의 없음)이냐」만 보므로 파일이 나뉘어도 같다. 바꿀 것은 설정 쪽(`files` 글롭 · `sourceType`)뿐. 참고: 생성물을 lint 하면 esbuild 출력은 `no-empty` 9개(주석만 있던 `catch {}` 가 빈 블록이 됨), Rollup 출력(트리 셰이킹 켬)은 `no-unused-vars` 1개(`first` — 발견 6)가 난다 → lint 는 소스에 거는 것이 맞는 모양.

---

## Q6. 번들러 사실

설치(scratchpad `bundlers/`): esbuild 0.28.2(MIT · node ≥18) · rollup 4.70.2(MIT · node ≥18) · @rollup/plugin-terser 1.1.0(MIT · node ≥20) · terser 5.51.4(BSD-2-Clause). 모두 node ≥ 22.15 에서 돈다(여기서는 node 25.5.0 으로 실행. 레포 CI 는 22.15.0 — `checks.yaml:40`).

| 항목 | esbuild | Rollup |
|---|---|---|
| 같은 입력 = 같은 출력 | 두 번 빌드 `cmp` 같음 ✓. 단 출력에 입력 경로 주석(`// ../day-src/backend/day/static/day.js`)이 들어가 **실행 위치가 같아야** 같은 바이트 | 두 번 빌드 같음 ✓ |
| 읽을 수 있는 출력 | `--bundle`: 460,158B · **주석 전부 삭제** · 다시 찍음(diff −w 5,577줄) | iife: 560,864B(한 칸 들여씀) · 주석 유지 · 트리 셰이킹 켜면 코드가 바뀐다(diff −w 14줄: `if (!first)` 삭제 · `restoreState` 셋째 인자 삭제 · `void typed` 삭제 · `"use strict"` 를 래퍼로) · **`treeshake:false` 면 원본 대비 래퍼 5줄만 다름** |
| 줄인 출력(원본 534,045B) | 250,470B · gzip 77,211 · brotli 67,383 | terser: 249,840B · gzip 74,108 · brotli 63,757 |
| 소스맵 | `--sourcemap` → `.map` 942,018B 생성 확인 | 지원(문서) |
| 진입점 여러 개 · 공용 조각 | `splitting` 은 **`format: esm` 에서만** — https://esbuild.github.io/api/#splitting | 여러 진입점 + 공용 청크는 es/system/amd/cjs 등 청크 형식. **`iife` · `umd` 는 code-splitting 빌드에 쓸 수 없다** — https://rollupjs.org/configuration-options/#output-format |
| `<script defer>` 일반 스크립트(iife)로 낼 때 | 진입점마다 독립 iife — 공용 코드는 **진입점마다 복사**된다 | 같음 |
| CSP(`script-src 'self'` · eval 없음) | 출력 4종에 `eval(` · `new Function` 0건(`grep`) | 같음 0건 |
| 이름 유지 | 읽을 수 있는 출력은 최상위 이름 유지(JS 시험 238/238). `--keep-names` 는 `.name` 속성 보존용(https://esbuild.github.io/api/#keep-names) | 읽을 수 있는 출력은 유지 |
| 문서 | 형식 https://esbuild.github.io/api/#format · 줄이기 https://esbuild.github.io/api/#minify · 소스맵 https://esbuild.github.io/api/#sourcemap · 법적 주석 https://esbuild.github.io/api/#legal-comments | https://rollupjs.org/configuration-options/ · 트리 셰이킹 https://rollupjs.org/configuration-options/#treeshake |

(문서 URL 은 공식 문서 주소다. 이번 조사에서 웹 페이지를 열어 다시 읽지는 않았다 — 위 표의 동작은 전부 scratchpad 실행 결과로 확인했고, 「splitting 은 esm 만 · iife 는 code-splitting 불가」만 문서 기억에 기댄 사실이다. **확인 안 됨: 이번 세션에서 해당 문서 페이지 재확인.**)

**「서버 실행에 node 가 필요 없다 · 생성물을 커밋한다」를 JS 에도 쓰면 / 이미지 빌드 때 만들면 — 바뀌는 자리(읽고 판단).**

| | 생성물 커밋(지금 `day.css` 방식) | 이미지 빌드 때 생성 |
|---|---|---|
| `deploy/Dockerfile` | 그대로(`COPY backend`) | node 단계(멀티 스테이지) + `npm ci` + 빌드 추가. 지금 이미지에 node 없음 |
| `deploy-dev.yaml` · `deploy-prod.yaml` | 그대로 | 그대로(이미지 빌드 안에서 처리) — 단 「같은 SHA 이미지 재사용」 전제가 빌드 재현성에 기댐 |
| `checks.yaml` · `checking.py:91` · `package.json:10` | `build.mjs --check` 처럼 **JS 재현 검사**(`--check`) 추가 | 시험 전에 빌드 단계 추가(파이썬 글자 시험 · jsdom 시험이 생성물을 읽으므로) |
| 로컬 서버 · `verification.py:90`(서버 정적 = 파일 바이트) | 그대로 | 로컬에서도 빌드가 있어야 서버가 뜬다 → 「node 없이 서버」 원칙이 바뀜 |
| 워크트리 충돌 | 생성물 `day.js` 충돌은 남는다(지금 `day.css` 가 30일 69커밋 — 생성물이라 다시 빌드로 풀 수는 있음) | 생성물 충돌 없음 |

---

## Q7. 브라우저 무게 실측

### 7-1. 페이지마다 싣는 파일

- 화면 템플릿 14개(`login` · `board` · `reservations` · `customers` · `customer_registration` · `customer_chart` · `staff_settings` · `room_settings` · `hospital_board` · `questionnaire` · `agency` · `kit` · `forbidden` · `public_page`)가 **전부 `base.html` 을 상속**한다(`grep extends`). 셸을 안 쓰는 화면 템플릿은 0개. → 모든 페이지가 같은 파일을 싣는다(base.html: `medikit.css` · `day.css` · `htmx.min.js`(defer) · `htmx-ext-sse.js`(defer) · `medikit.js`(defer) · `day.js`(defer)).

| 파일 | 원본 B | gzip -6 | gzip -9 | brotli 5 | brotli 11 |
|---|---|---|---|---|---|
| day.js | 534,045 | 147,333 | 146,286 | 135,561 | 116,837 |
| day.css | 249,817 | 38,719 | 37,977 | 37,408 | 31,059 |
| htmx.min.js | 50,917 | 16,387 | 16,355 | 15,954 | 14,802 |
| htmx-ext-sse.js | 8,921 | 2,541 | 2,530 | 2,389 | 2,118 |
| medikit.js | 3,374 | 1,342 | 1,341 | 1,231 | 1,118 |
| medikit.css | 13,670 | 3,515 | 3,506 | 3,259 | 2,934 |
| PretendardVariable.woff2 | 2,057,688 | 2,045,410 | 2,045,399 | 2,045,615 | 2,045,226 |
| **합계** | **2,918,432** | 2,255,247 | | | |

(`sizes.mjs` — node zlib.) JS+CSS 만 보면 원본 860,744B → gzip -6 약 209,837B.

- 글꼴: `app.css:19–24` `@font-face … font-display: swap`. **첫 화면(/login)에서 바로 받는다** — headless Chrome 리소스 목록에 /login · /agency 모두 `PretendardVariable.woff2` 2,057,988B(전송) 있음(`cdp.mjs`).

### 7-2. 서버가 실제로 압축 · 캐시하나 — dev 에 GET(로그인 없음)

`https://day-dev.medisolveai.com`(주소 출처 `deploy/config/edge.env:2`). dev 가 이 sha 의 파일을 내는지: /login HTML 의 `?v=a6db8260a45f` = 이 sha 의 `day.css`+`day.js`+`medikit.css`+`medikit.js` sha256 앞 12자리(직접 계산해 같음).

| 요청(`Accept-Encoding: gzip, br, zstd`) | 응답 |
|---|---|
| `/static/day.js` | 200 · `content-length: 534045` · **`content-encoding` 없음** · **`cache-control` 없음** · `etag` · `last-modified: Fri, 11 Dec 2026 01:43:11 GMT` |
| `/static/day.css` · `htmx.min.js` | 같음(압축 · cache-control 없음) |
| `/static/PretendardVariable.woff2` | 같음 · **`content-type: application/octet-stream`**(발견 1) |
| `If-None-Match` 같은 ETag | 304 · 본문 0 |
| `/login` | `cache-control: no-store` · CSP `script-src 'self'` … · 2,037B |
| `/agency` 200 · `/kit` 404 · `/q/x` 404 | |

근거: Caddyfile(`deploy/caddy/Caddyfile`)에 `encode` 지시가 없고 `reverse_proxy` 만 있다. 앱은 `StaticFiles(directory=STATIC_DIR)`(main.py:66)이고 GZip 미들웨어가 없다(`grep GZip` 0). Starlette `StaticFiles` 는 `ETag` · `Last-Modified` 만 주고 `Cache-Control` 을 안 단다 → 브라우저는 휴리스틱 캐시 + 304 재확인. dev 정적 파일 네 개의 `Last-Modified` 가 모두 같은 시각(배포 체크아웃 시각)이다 — ETag 가 mtime·크기 기반이라 **내용이 안 바뀐 글꼴 · htmx 도 배포마다 새 ETag → 다시 받는다**(발견 2 · 읽고 판단: Starlette ETag 계산식은 코드에서 재확인 안 함 · dev 관찰은 사실). `?v=` 는 `asset_v`(내용 해시)로 day/medikit 4파일에만 붙고 글꼴(CSS 안 상대 url) · htmx(고정 `?v=2.0.4`)는 내용 판이 없다.

### 7-3. 페이지가 실제로 쓰는 몫

두 가지로 쟀다 — ⓐ 선언 폐포(기계 · 정확): 그 페이지의 진입 함수가 닿는 최상위 선언을 module-map 의 reads/writes 로 따라감. ⓑ 템플릿 맞대기(기계 · 근사): 페이지 템플릿(+같은 접두어 partial)에 나오는 `data-*` 중 **한 모듈에서만 쓰는 속성**이 겹치면 그 모듈을 쓴다고 셈 + 공통 9모듈(entry · runtime · dom-helpers · request-progress · mount · boot · notify · ui/toast · payment-return = 1,186줄). HTMX 로 나중에 받는 조각 · 동적 생성은 못 잡는다.

| 페이지 | ⓐ 진입 함수 폐포 | ⓑ 근사: 쓰는 모듈 · 줄(전체 13,591 중) | CSS 근사(잎 규칙 2,132 중: 공용 492 + 그 페이지 접두어) |
|---|---|---|---|
| 로그인 | — | 공통 9 · 1,186줄(9%) | 510(day-login) |
| 시술 현황판 | — | 15 · 3,919줄(29%) | 913(day-res 포함 — 판 안 예약 칩) |
| 예약 현황 | — | 20 · 6,770줄(50%) | 1,592(day-res · cc · day-rq) |
| 고객 | — | 11 · 2,959줄(22%) | 1,486(cc · day-res) |
| 설정 · 직원 | — | 10 · 1,499줄(11%) | 1,151 |
| 설정 · 시술실 | — | 12 · 3,647줄(27%) | 966 |
| 원내 현황 | — | 12 · 2,863줄(21%) | 961 |
| **문진 /q** | **`startQuestionnaire` → 선언 28 · 1,601줄**(questionnaire 18 · shared/phone 5 · res/board 3 · runtime 2) | 10 · 2,477줄(18%) | 598(day-q) |
| **에이전시 /agency** | **`startAgency` → 선언 19 · 3,142줄**(ui/pop 5 · board/refresh 3 · shared/phone 5 · ui/sort 1 · board/doctor-call 1 …) | 10 · 3,874줄(29%) | 706(day-ag) |
| /kit | — | 10 · 1,304줄(10%) | 507 |

ⓑ 에는 거짓 양성이 있다(예: 설정 · 시술실에 questionnaire — 같은 속성 이름이 우연히 한 모듈에만 있음). 근사로만 읽는다.

**모듈 단위로 번들을 만들면 끌려오는 양(기계):** 모듈 후보 그래프 폐포로 /q 진입을 잡으면 **26모듈 · 7,186줄(53%)**, /agency 26모듈 · 8,583줄, 고객 차트 26모듈 · 7,476줄 — `shared/phone` 의 뒷부분이 예약 상태를 쓰고(→ res 순환 묶음 전체), `closePop` 이 `flushRefresh` 를 불러(→ board) 순환 묶음 12개가 통째로 따라오기 때문이다. 같은 계산에서 boot 하나만 = 28모듈 · 9,989줄, mount 하나만 = 24모듈 · 5,828줄(`init` 의 선언 폐포 = 141선언 · 2,104줄로 res 43 · res/request 31 등을 부름). 꼬리 IIFE 셋은 진입 + 자기 = 2모듈(3~8%). → **페이지별 번들의 이득은 모듈 경계(특히 shared/phone · ui/pop→board · mount)를 어떻게 끊느냐에 달려 있다.**

### 7-4. 실행 무게

- 읽는 순간 document/window 리스너 207개(코어 162 + 꼬리 45, 페이지 무관). 잦은 이벤트 목록 §1-4.
- 늘 도는 타이머: 없음. 조건부 — 경과 시계 1초(`createElapsedClock` 843–918: `elements.size` 가 있고 문서가 보일 때만 · 887–901) · 예약 상세 띄우기 1초(`dpTick` 11756–11773: `[data-day-res-dp-left]` 있을 때만) · 예약 현황 지금 선 1분(2584 · 2625). 그 밖은 `runtime.defer` 한 번짜리.
- 페이지와 무관하게 도는 초기화: `boot` → `init(document)`(5707–5739: 체크 그룹 · 검색 · 차트 줄 기준값 · 경과 시계 등록 · `resInit` 등 `querySelectorAll` 수십 번) · `startNotify`(로그인 화면 전부에서 `/api/notifications` EventSource 1개) · `matchMedia` 1회 · `#day-toasts` MutationObserver.
- 브라우저 실측(`cdp.mjs` · chrome-headless-shell 1255 · 페이지마다 **새 브라우저 5회** · 캐시 끔 · 스로틀 없음 · 이 Mac 데스크톱 · dev 공개 페이지 GET 만):

| 페이지 | day.js | ScriptDuration(ms) 5회 | TaskDuration(ms) | load 이벤트(ms) |
|---|---|---|---|---|
| /login | 원본 | 3 · 3 · 3 · 3 · 3 | 44~50 | 205~221 |
| /login | esbuild 줄인 것(가로채 바꿔 줌) | 3~4 | 45~52 | 209~415 |
| /agency | 원본 | 13 · 15 · 15 · 15 · 13 | 40~45 | 228~349 |
| /agency | esbuild 줄인 것 | 12 · 13 · 13 · 13 · 13 | 39~43 | 207~371 |

  ScriptDuration 은 htmx · medikit.js 까지 합친 스크립트 시간이다. 줄인 번들로 바꿔도 /agency 에서 1~2ms 차이. **태블릿 · 저사양 기기, 로그인 화면(현황판 · 예약 현황)의 값은 확인 안 됨**(로그인 필요 · 이 조사는 로그인 없는 GET 만).

### 7-5. 줄일 수 있는 양의 상한(첫 방문 · 원본 2,918,432B 기준)

| 방법 | 줄어드는 양(상한) | 근거 |
|---|---|---|
| 압축만(Caddy `encode` 또는 앱 GZip) | JS+CSS 860,744B → gzip -6 209,837B(**−651KB**) · brotli 11 이면 168,868B. 글꼴은 woff2 라 0 | §7-1 표 |
| 줄이기만(day.js minify) | 534,045 → 250,470B(−284KB 원본). 압축과 같이 쓰면 gzip 146,286 → 77,211B(**−69KB**) | Q6 |
| 페이지별 번들(줄이기 없이) | /q: 코어 11,854줄 중 1,601줄 + 공통만 실으면 day.js 의 약 75~85% 를 안 받음(상한 · 모듈 경계를 끊은 경우). 지금 경계 그대로면 /q 도 53% 를 끌고 옴 | §7-3 |
| 글꼴 서브셋 | 2,057,688B → KS X 1001 한글 2,350자 + 라틴 · 기호: **466,200B(−1.59MB)** / 한글 11,172자 전부 유지: 1,756,512B(−0.30MB) | `pyftsubset`(fonttools · scratch venv). 서브셋은 드문 한글 · 다른 문자(문진 다국어)를 대체 글꼴로 그린다 — 위험 · 정할 것 |
| 캐시 머리 | 다시 방문 · 배포 뒤 다시 받는 양: 지금은 배포마다 2.92MB 전부(ETag 바뀜). `?v=` 붙은 파일에 장기 캐시 + 글꼴 판을 붙이면 배포 뒤 바뀐 파일만 | §7-2 |

---

## Q8. 지금 부딪힐 작업 · 30일 변경

### 8-1. 열린 PR · 원격 · 로컬 브랜치

- `gh pr list -R MediSolveAIDev/CENTURION_DAY --state open` → **#324**(`docs/ops-doc-sync-20261203` · 문서만) 1개. day.js · app.css · day.css · `scripts/frontend/` 를 고치는 열린 PR **0개**.
- 원격 브랜치 54개 중 이 sha 보다 앞선 커밋이 있고 네 경로를 고친 것 16개 — **전부 머지된 PR 의 옛 브랜치**(스쿼시 머지라 앞선 것처럼 보임: #274 · #360 · #279 · #266 · #280 · #299 · #303 · #311 · #312 · #292 · #354 · #255 · #250 · #257 · #363, `origin/archive` 는 4월 옛 역사). 지금 부딪힐 원격 작업 0.
- 로컬 브랜치(사용자 체크아웃): 앞선 것은 전부 3~4월 옛 역사(`stg` · `release/*` · `bugfix/CENDAY-*` 등 — 같은 3파일 4,499줄 추가 = 리라이트 전 코드). 워크트리 `day-design-baseline` 은 이 sha 보다 앞선 커밋 0 · 네 경로 변경 0. 사용자 체크아웃의 `dev` 는 `a6aa4ba5`(#257)로 origin/dev 보다 뒤.
- **확인 안 됨**: 다른 사람 로컬에만 있는 미푸시 작업.

### 8-2. 최근 30일(`--since=2026-11-11`) 변경이 몰린 곳

- 30일 전(`378e3ae3` · 11-11) day.js **920줄 · 머리 15개** → 지금 13,591줄 · 머리 31개(새 머리 17개 — 이름 바뀐 것 포함). app.css 622줄 → 12,397줄. 즉 지금 코드의 93% 이상이 30일 안에 생겼다.
- day.js 를 고친 커밋(머지 제외) 61개가 닿은 구획(커밋 수, `churn-js.mjs`): 고객 차트 28 · 예약 상세 · 등록 창 11 · G16 팝오버 11 · 조각 들어올 때(mount · G10 메모) 10 · 예약 상세 2~4판 9 · 머리(런타임 · 결제 복귀) 9 · 예약 요청 스레드 7 · 예약 현황 7 · 판 다시 받기 7 · 연락처 번호 6 · 툴팁 6 · 웹 원장 알림 6 · 직원 설정 5 · 토스트 5 · 차트 자동 저장(옛 이름) 5 · 문진 4 · 차트 탭 저장 4 · … (전체 = 부록 D).
- app.css 를 고친 커밋 68개가 닿은 접두어(`churn-css.mjs`): `cc` 37 · 공용 `day-*` 26 · 기타(요소 · `is-*`) 18 · `day-res` 14 · `day-settings` 9 · 그 밖 1~2.
- **충돌이 실제로 나는 자리**(읽고 판단): 여러 작업이 같이 고치는 공용 구획 — 팝오버(ui/pop 11커밋) · mount(10) · 머리(9) · 토스트(5) · 툴팁(6), 그리고 파일 끝(새 구획을 늘 끝에 붙임 — 30일에 새 머리 17개).

### 8-3. 변경 종류(추가 지시 02 ③)

최상위 단위(이름 있는 선언 · 이름 없는 문장)로 커밋 전후를 비교(`churn-js.mjs` · `churn-css.mjs`). 「이동」 = 전후에 글자가 같은 단위 중 순서가 바뀐 수(LIS 밖).

| | 새로 생김 | 고침 | 지움 | 이동 |
|---|---|---|---|---|
| day.js 이름 있는 선언(61커밋) | **571** | 240 | 40 | 6(4커밋) |
| day.js 이름 없는 문장(리스너 등) | 209 | 118 | 26 | (위에 포함) |
| app.css 규칙(68커밋) | **2,165** | 617 | 402 | 26(4커밋) |

- 커밋당 새 이름 수 분포(day.js): 0개 17커밋 · 1~5개 24 · 6~20개 13 · 21개 이상 7(큰 기능 추가: 시술실 관리 111 · 예약 현황 73 · 예약 등록 70 · 고객 차트 43 · 고객 정보 모달 41 · 예약 요청 30 · 차트 저장 21). **기존 이름만 고친 커밋은 14개.**
- app.css 는 68커밋 중 65커밋이 새 규칙을 더했다(중앙값 약 10규칙).
- 뜻: 다시 돌릴 때 「지도에 없는 새 이름」은 **거의 매 커밋**(61 중 44) 생긴다. 줄 이동은 드물다(6건) → 이름 · 구획 머리로 배정하는 스크립트는 새 이름을 대부분 자동으로 따라갈 수 있고, 줄 번호로 배정하면 매번 틀어진다.

---

## Q10. 스크립트로 옮길 수 있는 몫(추가 지시 02 ②)

module-map.json 엔트리 616개(코어 최상위 문장 611 + 래퍼 2 + 꼬리 IIFE 3)를 「지도대로 글자 그대로 옮기고 `import`/`export` 만 붙이면 끝」인지, 사람 손이 필요한지로 나눴다(`hand.mjs`).

### 10-1. 손이 필요한 자리

| # | 종류 | 개수 | 자리 |
|---|---|---|---|
| 손1 | 모듈 최상위 `return`(가드) | 1 | 66–67 `data-day-mounted` — ES 모듈은 최상위 `return` 불가 |
| 손2 | 다른 모듈이 다시 대입하는 `let` | **17이름 · 26자리 · 엔트리 17개**(대입이 든 최상위 문장) | §1-3 ✋ 표. 15이름이 res 순환 안 · 2이름(`drag` · `refreshDeferred`)은 boot 의 `htmx:beforeCleanupElement`(11878–11892) |
| 손3 | 등록 순서가 바뀌는 자리 | 2(이벤트) · 엔트리 2 | `htmx:afterSwap` 11716 · `htmx:oobAfterSwap` 11738(mount 뒤 범위). mount 뒤 범위를 따로 두면 자동 |
| 손4 | 순환(12모듈 SCC · 쌍 7) | 경계 결정 1건 · 건너는 이름을 가진 선언 48 | TDZ 위험 0(§1-6) — 기계적으로 옮겨도 돌지만, 페이지별 번들 · 모듈 경계를 깨끗하게 하려면 `shared/phone` 쪼개기 · `closePop→flushRefresh` 같은 역방향 호출을 사람이 정리 |
| 손5 | 등록 순서에 기대는 핸들러 | 6 | §1-4 ①②: `paymentAction` 434 · customer-chart click 7024 · keydown 7261 · `boardSessionEnded` 1694 · chart-save 캡처 click 1834 · popstate 7304. 파일 순서대로 import 하면 지켜짐 — 검수 항목 |
| 손6 | 엄격 모드 전환 | 3 | 꼬리 IIFE 3개(지금 비엄격). 시험은 Rollup(엄격 래퍼)으로 통과 — 검수 항목 |
| 손7 | 꼬리 IIFE 껍데기 벗기기 | 3 | 11919 · 12234 · 13287 의 `(() => { … })();` — 기계로 가능하나 들여쓰기 2칸이 빠져 파이썬 정규식(Q5) 영향 |
| 손8 | 시험 · 도구 | 59줄(Q4 깨짐 · 뜻 달라짐) | 파이썬 글자 시험 13파일 · app.css 글자 시험 5파일 · lint/format 설정 · `@source` · 돌연변이 시험 2 · 지문 · 빌드 명령 |

엔트리 기준 합계(겹침 제거 · 기계로 셈): 손1 2 + 손2 17 + 손3 2 + 손5 6 + 손6/7 3 = **30개**. 손4(순환 쌍 7개를 건너는 이름을 가진 선언)는 48개이고 위와 겹치는 것을 빼고 합치면 **76개**. → **나머지 586엔트리(95%) — 손4 까지 사람 몫으로 치면 540엔트리(88%) — 는 글자 그대로 옮기고 `import`/`export` 를 붙이면 된다.** 각 엔트리의 `reads` · `writes` · `mutates` 가 module-map.json 에 있어 import · export 목록은 기계가 만들 수 있다.

### 10-2. dev 의 `day.js` 가 바뀐 뒤 다시 돌리면

| 바뀐 모양 | 30일 빈도(§8-3) | 자동으로 따라오나 |
|---|---|---|
| 기존 구획 안 새 최상위 선언 · 리스너 | 거의 매 커밋(61 중 44커밋 · 새 이름 571) | **자동** — 배정을 「구획 머리 제목 → 모듈」로 하면 새 문장은 자기 구획을 따라간다(지금 `modmap.mjs` 는 줄 번호 표 `RULES` 라 **그대로는 안 됨** — 머리 제목 표로 바꿔야 함 · §Q9-15) |
| 기존 선언 고침 | 240(+이름 없는 118) | 자동(글자 그대로 옮김) |
| 줄 이동 | 6 | 자동(이름 · 머리 기준이면) |
| **새 구획 머리** | 30일에 17개 | **사람** — 새 모듈 후보 이름을 정해야 함 |
| **새 교차 `let` 대입**(다른 구획이 대입) | 확인 안 됨(커밋별로 안 셈) | **사람** — `hand.mjs` 가 다시 찾아 준다(목록은 기계, 고치는 건 사람) |
| 새 순환 · 새 등록 순서 변화 · 새 `defaultPrevented` 읽기 | 확인 안 됨 | 찾기는 기계(`hand.mjs` · `listeners.mjs`), 판단은 사람 |
| app.css 새 규칙 | 68 중 65커밋 | 구획 줄 범위 표(`css.sections`)는 줄 번호라 **매번 다시 잡아야 함**. 접두어 기준 배정이면 자동(공용 `day-*` 는 사람) |

---

## Q9. 정할 것

추천은 근거와 함께 적되 결정문이 아니다.

1. **번들러** — ⓐ esbuild(빠름 · 읽을 수 있는 출력이 주석을 지움 → 파이썬 글자 시험 12개 · 생성물 lint `no-empty` 9) ⓑ Rollup(주석 유지 · `treeshake:false` 면 원본 대비 래퍼 5줄 · 트리 셰이킹을 켜면 코드를 바꿈 · 파이썬 3개). 위험: Rollup 트리 셰이킹을 켠 채 쓰면 「구조만 바꾼다」가 깨진다. 추천: 첫 단계 비교 기준으로는 Rollup(`treeshake:false`)가 원본과 가장 가깝다는 사실.
2. **JS 생성물을 커밋하나 · 이미지 빌드 때 만드나**(Q6 표) — 커밋하면 node 없는 서버 · 바이트 비교 · `--check` 가 유지되지만 생성물 충돌은 남는다. 위험: 이미지 빌드로 가면 로컬 서버 · 시험 순서가 전부 「빌드 먼저」가 된다.
3. **출력 모양: 읽을 수 있는 것 / 줄인 것** — 줄이면 원본 −53% · gzip −69KB(압축과 같이), 대신 `production()` 시험 112개 · 파이썬 27개가 깨지고 소스맵이 필요. 압축을 켜면 줄이기의 추가 이득은 69KB.
4. **시험이 무엇을 읽나: 생성물 / 소스 모듈**(Q5 ⓐⓑ) — 위험: ⓑ 로 가도 들여쓰기 정규식은 고쳐야 한다.
5. **페이지별 번들을 할지 · 형식** — iife 여러 개(공용 코드 복사) / esm + 공용 청크(`<script type="module">` — 사용자가 뺀 「브라우저가 ES 모듈을 직접 읽는 방식」에 해당하는지 사용자 확인 필요). 근거: 지금 경계로는 /q 도 53% 를 끌고 옴.
6. **순환 묶음 12개 처리** — 그대로 한 묶음 / `shared/phone` 쪼개기 · `resYmd` 류 공용 날짜 모듈 · `closePop`→`flushRefresh` 역호출을 이벤트로. 위험: 동작 불변 원칙과 역호출 정리의 경계.
7. **다른 모듈이 대입하는 `let` 17개** — setter 함수 / 상태 객체 하나 / 대입하는 쪽과 같은 모듈로 묶기(15개가 res 안이라 res 를 한 모듈로 두면 2개만 남음).
8. **mount 의 뒤 범위(11715–11752)** — 별도 모듈(순서 자동 유지) / mount 에 합치고 `htmx:afterSwap` · `oobAfterSwap` 순서 변화를 검수.
9. **`data-day-mounted` 가드의 새 모양**(진입 모듈의 조건부 import · 모든 모듈 초기화를 함수로 감싸기 등) · 꼬리에도 가드를 둘지.
10. **CSS 나누는 법** — 진입 `app.css` + 같은 폴더 `@import`(url 다시 계산 없음) / 하위 폴더(글꼴 `@font-face` 는 진입에 남겨야 함). 생성물 줄바꿈 차이 1회 수용 여부 · `source-sha256` 을 나뉜 파일 전부로 · app.css 글자 시험 12줄.
11. **압축을 이번 일에 넣나** — Caddy `encode` 한 줄(인프라 · dev/prod 엣지 공용) / 앱 GZip. 가장 큰 단일 이득(−651KB)이지만 「프론트 구조」 밖.
12. **캐시 머리** — `?v=` 붙은 파일 장기 캐시 · 글꼴 · htmx 판 붙이기. 근거: 지금 배포마다 2.92MB 다시 받음.
13. **글꼴 서브셋** — KS X 1001(466KB) / 한글 전체(1.76MB) / 그대로. 위험: 문진 /q 다국어 · 드문 이름 글자.
14. **돌연변이 시험(`verification_cases.py:30`)** — 소스 모듈 글자 + 다시 빌드로.
15. **다시 돌리는 스크립트의 배정 기준** — 줄 번호(지금 지도) / 구획 머리 제목 / 이름 목록. 근거: 30일 이동 6건 · 새 이름 571 · 새 머리 17.
16. **단계 순서와 범위** — 사용자 순서(틀 → 독립 → 공개 → 코어)에 맞는 사실: 독립(꼬리 3)은 이름 0 · 이벤트 3갈래, 공개(/q · /agency)는 순수 함수 6~7개만 빌리지만 그 함수가 순환 안 모듈(shared/phone · ui/pop)에 있어 「공개 페이지」 단계 전에 그 함수들을 꺼내야 한다. 끝 조건 후보: JS 238/238 · 파이썬(무관 제외) 전부 · `--check` 재현 · 생성물 diff 기준.

## 발견(고치지 않음 · 한 줄씩)

1. `/static/PretendardVariable.woff2` 가 `content-type: application/octet-stream` 으로 나간다(dev 실측).
2. 정적 파일 ETag 가 mtime 기반이라 배포마다 안 바뀐 글꼴 · htmx 도 다시 받는다(dev `Last-Modified` 네 파일 같은 시각).
3. 꼬리 IIFE 3개에 `data-day-mounted` 같은 두 번 실행 가드가 없고 `"use strict"` 도 없다.
4. Tailwind v4 가 `base: backend/day` 아래 파이썬 파일까지 자동으로 훑어 유틸리티(`.absolute` · `.transition`)를 만든다 — `@source` 두 줄만이 원천이 아니다.
5. `build.mjs` 의 `source-sha256` 은 app.css 한 파일만 본다(CSS 를 나누면 지문 검사가 빠짐).
6. `restoreState` 의 셋째 인자 `first` 는 호출 두 곳(1427 · 1562)이 다 `false` 라 `if (!first)`(1378)가 늘 참 — Rollup 트리 셰이킹이 지운 자리. `void typed;`(4193)도 같은 종류.
7. esbuild 출력은 주석만 든 `catch {}` 를 빈 블록으로 만들어 현재 lint(`no-empty`)에 걸린다.
8. `/kit` 은 dev 에서 404(견본 페이지가 dev 에서 꺼져 있음 — 의도인지 확인 안 됨).
9. 사용자 체크아웃 `dev` 브랜치가 `a6aa4ba5`(#257)로 origin/dev 보다 한참 뒤다(무관).
10. 브리프가 가리킨 `day-room-memo-fix1` 워크트리는 이미 없다.

## 다시 돌리는 법(요지)

```sh
SP=<scratchpad>; REF=<sha>
git -C /Users/kknaks/git/CENTURION_DAY archive $REF | tar -x -C $SP/day-src
npm --prefix $SP/day-src/scripts/frontend ci --ignore-scripts           # espree · eslint-scope · postcss
N=/opt/homebrew/bin/node; T=$SP/day-src/scripts/frontend; JS=$SP/day-src/backend/day/static/day.js; CSS=$SP/day-src/backend/day/styles/app.css
$N analyze.mjs  $T $JS $SP/work            # decls.json(선언 · 읽기/쓰기/바꾸기 자리 · 꼬리 through)
$N listeners.mjs $T $JS $SP/work           # listeners.json
$N css.mjs      $T $CSS $SP/work           # css-rules.json
$N modmap.mjs   $SP/work $JS $CSS $SP/work/module-map.json   # 지도 + 합계 검증(checks)
$N hand.mjs     $SP/work/module-map.json $SP/work/decls.json # 순환 · 공유 let · 등록 순서 · 읽는 순간 실행
$N churn-js.mjs $T /Users/kknaks/git/CENTURION_DAY $REF 2026-11-11 out.json ; $N churn-css.mjs …
```

스크립트 원문은 부록 E. 줄 번호 표(`RULES` · `CSSR`)는 이 sha 전용이다(§Q9-15).

---

## 부록 A. 코어 최상위 선언 442개(이름 · 줄 · 종류 · 모듈 후보 · 쓰는 곳)

「읽는 자리」= 읽기 참조 수(괄호 = 그중 다른 모듈 후보). 「다시 대입하는 줄」은 `let` 의 재대입 전부(같은 모듈 포함). 「내용 바꾸는 줄」= `.set()` 등 · 속성 대입. 원천 = `decls.json`(analyze.mjs).

| 이름 | 줄 | 종류 · 초기값 | 모듈 후보 | 읽는 자리(다른 모듈) | 다시 대입하는 줄 | 내용 바꾸는 줄 |
|---|---|---|---|---|---|---|
| createDayRuntime | 70 | function | runtime | 1 |  |  |
| runtime | 302 | const · call createDayRuntime | runtime | 102 (payment-return, request-progress, ui/tip, ui/pop, ui/elapsed, ui/motion, ui/sort, board/refresh, board/chart-save, board/write-pending, ui/toast, res/board, res/detail, shared/phone, res/request, res/detail-v9, res/detail-stages, mount, customer-chart, questionnaire, agency, notify, res/display-link, boot) |  |  |
| openedPayments | 303 | const · new Set | payment-return | 1 |  | 413.add() |
| paymentReturns | 304 | const · new Map | payment-return | 5 |  | 338.delete(), 378.delete(), 418.delete(), 420.delete(), 421.set() |
| paymentChecks | 305 | const · new Set | payment-return | 2 |  | 343.add(), 361.delete() |
| PAYMENT_RETURN_WINDOW | 306 | const · BinaryExpression | payment-return | 1 |  |  |
| paymentView | 307 | const · fn | payment-return | 6 |  |  |
| paymentToast | 313 | const · fn | payment-return | 2 |  |  |
| paymentControlKey | 321 | const · fn | payment-return | 2 |  |  |
| syncPaymentChecks | 326 | const · fn | payment-return | 5 |  |  |
| checkPayment | 335 | const · fn | payment-return | 3 |  |  |
| paymentReturn | 374 | const · fn | payment-return | 3 |  |  |
| paymentAction | 391 | const · fn | payment-return | 2 |  |  |
| holdingsReturnOnInteraction | 443 | const · fn | payment-return | 2 |  |  |
| createRequestProgress | 452 | function | request-progress | 1 |  |  |
| requestProgress | 476 | const · call createRequestProgress | request-progress | 3 |  |  |
| $el | 491 | const · fn | dom-helpers | 34 (ui/tip, ui/pop, ui/sort, board/search, board/chart-save, res/request, res/detail-stages, mount, customer-chart) |  |  |
| each | 492 | const · fn | dom-helpers | 102 (ui/pop, ui/checks, ui/tabs, ui/motion, board/refresh, board/card-pick, board/search, board/chart-save, board/write-pending, ui/toast, res/board, res/detail, shared/phone, res/request, res/detail-v9, res/detail-stages, mount, res/display-link) |  |  |
| INTERACTIVE | 494 | const · literal | dom-helpers | 3 (mount) |  |  |
| tip | 498 | let · literal | ui/tip | 4 | 502 | 503.className=, 505.id= |
| tipOwner | 499 | let · literal | ui/tip | 10 (res/detail-v9, boot) | 513, 538 |  |
| tipEl | 500 | const · fn | ui/tip | 1 |  |  |
| showTip | 509 | const · fn | ui/tip | 3 (res/detail-v9) |  |  |
| hideTip | 534 | const · fn | ui/tip | 7 (res/detail-v9, boot) |  |  |
| openPop | 563 | let · literal | ui/pop | 55 (board/refresh, board/chart-save, res/detail, res/request, res/detail-stages, mount, customer-chart, agency, res/display-link, boot) | 570, 653 |  |
| closePop | 564 | const · fn | ui/pop | 25 (board/refresh, res/board, res/request, res/detail-stages, mount, customer-chart, agency, res/display-link, boot) |  |  |
| placePop | 575 | const · fn | ui/pop | 4 (customer-chart) |  |  |
| popScrollEnd | 623 | const · fn | ui/pop | 2 |  |  |
| popOnTab | 630 | const · fn | ui/pop | 1 |  |  |
| togglePop | 641 | const · fn | ui/pop | 3 (mount, agency) |  |  |
| moveInPop | 716 | const · fn | ui/pop | 2 (mount) |  |  |
| setComboOption | 728 | const · fn | ui/pop | 2 (customer-chart) |  |  |
| pickOption | 750 | const · fn | ui/pop | 2 (res/request, mount) |  |  |
| lastCount | 755 | const · new WeakMap | ui/checks | 1 |  | 774.set() |
| lastQuick | 756 | const · new WeakMap | ui/checks | 1 |  | 775.set() |
| syncChecks | 757 | const · fn | ui/checks | 3 (mount) |  |  |
| pad | 791 | const · fn | ui/elapsed | 4 |  |  |
| fmtElapsed | 792 | const · fn | ui/elapsed | 1 |  |  |
| createSingleFlight | 800 | function | ui/elapsed | 1 (notify) |  |  |
| createElapsedClock | 843 | function | ui/elapsed | 1 |  |  |
| elapsed | 920 | const · call createElapsedClock | ui/elapsed | 6 (mount, boot) |  |  |
| selectTab | 923 | const · fn | ui/tabs | 4 (board/refresh, res/board, mount) |  |  |
| reduceMotion | 944 | const · fn | ui/motion | 2 (ui/sort) |  |  |
| motionMs | 945 | const · fn | ui/motion | 5 (ui/sort, board/refresh) |  |  |
| easeOut | 953 | const · fn | ui/motion | 2 (ui/sort) |  |  |
| flipKey | 958 | const · fn | ui/motion | 2 |  |  |
| flipRect | 963 | const · fn | ui/motion | 2 |  |  |
| snapshotRects | 972 | const · fn | ui/motion | 2 (ui/sort, board/refresh) |  |  |
| playFlip | 980 | const · fn | ui/motion | 2 (ui/sort, board/refresh) |  |  |
| drag | 1012 | let · literal | ui/sort | 12 (board/refresh, boot) | 1046, 1105, 11883 |  |
| SORT_ITEMS | 1013 | const · literal | ui/sort | 3 |  |  |
| emitOrder | 1014 | const · fn | ui/sort | 2 (mount) |  |  |
| sortable | 1025 | const · fn | ui/sort | 4 (mount) |  |  |
| follow | 1026 | const · fn | ui/sort | 1 |  |  |
| moveItem | 1034 | const · fn | ui/sort | 2 (mount) |  |  |
| moveDrag | 1061 | const · fn | ui/sort | 1 |  |  |
| flushDrag | 1083 | const · fn | ui/sort | 2 |  |  |
| endDrag | 1095 | const · fn | ui/sort | 2 |  |  |
| syncPick | 1128 | const · fn | board/doctor-call | 2 (mount) |  |  |
| fillPickProcs | 1162 | const · fn | board/doctor-call | 2 (ui/pop, mount) |  |  |
| refreshDeferred | 1183 | let · literal | board/refresh | 2 | 1200, 1491, 1524, 11885 |  |
| flushRefresh | 1185 | function | board/refresh | 7 (ui/pop, ui/sort, boot) |  |  |
| busy | 1206 | const · fn | board/refresh | 2 |  |  |
| captureFocus | 1213 | const · fn | board/refresh | 1 |  |  |
| restoreFocus | 1247 | const · fn | board/refresh | 1 |  |  |
| keepState | 1279 | const · fn | board/refresh | 2 |  |  |
| restoreState | 1341 | const · fn | board/refresh | 2 |  |  |
| kept | 1394 | const · new WeakMap | board/refresh | 4 |  | 1422.set(), 1428.delete(), 1555.set(), 1563.delete() |
| flips | 1395 | const · new WeakMap | board/refresh | 1 |  | 1556.set(), 1567.delete() |
| clearOnOob | 1396 | let · literal | board/refresh | 2 | 1530 |  |
| FLIP_SELECTOR | 1441 | const · literal | board/refresh | 2 |  |  |
| haveVersion | 1445 | const · fn | board/refresh | 2 |  |  |
| ownVersions | 1451 | const · new Set | board/refresh | 3 |  | 1455.add(), 1458.delete() |
| fetchingVersion | 1452 | let · literal | board/refresh | 2 | 1497 |  |
| rememberOwnVersion | 1453 | const · fn | board/refresh | 1 |  |  |
| signalDecision | 1461 | function | board/refresh | 1 |  |  |
| signalVersion | 1471 | const · fn | board/refresh | 2 |  |  |
| clearCards | 1601 | const · fn | board/card-pick | 3 (mount) |  |  |
| selectCard | 1605 | const · fn | board/card-pick | 2 (board/refresh, mount) |  |  |
| markText | 1621 | const · fn | board/search | 2 |  |  |
| runSearch | 1639 | const · fn | board/search | 3 (board/refresh, mount) |  |  |
| markServerSearch | 1663 | const · fn | board/search | 1 (mount) |  |  |
| flashSections | 1677 | const · fn | board/search | 1 (mount) |  |  |
| boardSessionEnded | 1685 | const · fn | board/search | 1 |  |  |
| CHART_ROW | 1701 | const · literal | board/chart-save | 11 (board/write-pending, mount) |  |  |
| CHART_FORM | 1702 | const · literal | board/chart-save | 3 (board/write-pending) |  |  |
| CHART_SENT | 1703 | const · call [
    "taskId",
    "bo | board/chart-save | 1 |  |  |
| chartKey | 1714 | const · fn | board/chart-save | 4 (board/write-pending) |  |  |
| chartValue | 1716 | const · fn | board/chart-save | 4 (board/write-pending) |  |  |
| chartBaseline | 1719 | const · fn | board/chart-save | 4 (board/write-pending, mount) |  |  |
| chartDirty | 1724 | const · fn | board/chart-save | 4 (board/write-pending) |  |  |
| chartUnsaved | 1726 | const · fn | board/chart-save | 1 |  |  |
| chartSync | 1729 | const · fn | board/chart-save | 7 (board/write-pending, mount) |  |  |
| chartLock | 1744 | const · fn | board/chart-save | 2 |  |  |
| chartSave | 1751 | const · fn | board/chart-save | 1 |  |  |
| chartForm | 1775 | const · fn | board/chart-save | 2 |  |  |
| chartDiscardActions | 1820 | const · new WeakMap | board/chart-save | 1 |  | 1824.set(), 1878.delete() |
| chartAskClose | 1821 | const · fn | board/chart-save | 4 (customer-chart) |  |  |
| chartGuarded | 1828 | const · fn | board/chart-save | 5 (customer-chart) |  |  |
| chartEscape | 1901 | const · fn | board/chart-save | 1 |  |  |
| PHOTOS_TICK_MS | 1927 | const · literal | board/chart-save | 1 |  |  |
| photosBox | 1928 | const · fn | board/chart-save | 2 |  |  |
| photosShown | 1929 | const · fn | board/chart-save | 2 |  |  |
| photosBusy | 1934 | const · fn | board/chart-save | 2 |  |  |
| photosCheck | 1941 | const · fn | board/chart-save | 2 |  |  |
| photosTick | 1949 | const · fn | board/chart-save | 3 |  |  |
| photosPickDone | 1979 | const · fn | board/chart-save | 3 |  |  |
| photosWrite | 2009 | const · fn | board/chart-save | 2 |  |  |
| photosListOnly | 2022 | const · fn | board/chart-save | 1 |  |  |
| photosLoaded | 2052 | const · fn | board/chart-save | 1 |  |  |
| writeWaits | 2066 | const · new Map | board/write-pending | 6 (board/chart-save) |  | 1811.set(), 2114.set(), 2116.set(), 2196.delete() |
| WRITE_REREAD | 2067 | const · new Set | board/write-pending | 1 |  |  |
| writeWaitId | 2068 | const · fn | board/write-pending | 2 (board/chart-save) |  |  |
| writeLock | 2076 | const · fn | board/write-pending | 3 |  |  |
| writeLocks | 2083 | const · fn | board/write-pending | 4 (board/chart-save) |  |  |
| PHOTO_WRITES | 2105 | const · literal | board/write-pending | 2 |  |  |
| writeAfterRequest | 2107 | const · fn | board/write-pending | 1 |  |  |
| writeRelock | 2137 | const · fn | board/write-pending | 2 |  |  |
| chartReread | 2143 | const · fn | board/write-pending | 1 |  |  |
| writeSettle | 2190 | const · fn | board/write-pending | 1 |  |  |
| writeSseMessage | 2211 | const · fn | board/write-pending | 1 |  |  |
| syncClear | 2237 | const · fn | ui/clear | 2 (mount) |  |  |
| raiseToasts | 2245 | const · fn | ui/toast | 2 |  |  |
| toastDedupe | 2261 | const · fn | ui/toast | 1 |  |  |
| showToasts | 2268 | const · fn | ui/toast | 9 (payment-return, board/refresh, res/detail, res/detail-stages, mount, customer-chart, boot) |  |  |
| RES_MAIN | 2297 | const · literal | res/board | 4 (res/request, res/detail-stages) |  |  |
| resToken | 2298 | const · fn | res/board | 18 (res/request, res/detail-v9, res/detail-stages) |  |  |
| resNum | 2304 | const · fn | res/board | 39 (res/request, res/detail-stages) |  |  |
| pad2 | 2308 | const · fn | res/board | 4 |  |  |
| resYmd | 2309 | const · fn | res/board | 10 (res/detail-stages, questionnaire) |  |  |
| resDate | 2311 | const · fn | res/board | 4 (res/detail-stages) |  |  |
| resHm | 2315 | const · fn | res/board | 6 (res/request, res/detail-v9) |  |  |
| RES_NOTICE | 2320 | const · literal | res/board | 6 (res/detail-stages) |  |  |
| resNoticeKeep | 2321 | let · literal | res/board | 2 (res/detail-stages) | 5286, 5542 |  |
| resNoticeEditing | 2322 | const · fn | res/board | 2 (res/detail-stages) |  |  |
| resNoticeCount | 2326 | const · fn | res/board | 5 (res/detail-stages) |  |  |
| resNoticeError | 2339 | const · fn | res/board | 4 (res/detail-stages) |  |  |
| resNoticeOpen | 2343 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| resNoticeClose | 2354 | const · fn | res/board | 2 (res/detail-stages) |  |  |
| resFilter | 2364 | let · literal | res/board | 7 | 2635, 5403 |  |
| resSide | 2365 | let · literal | res/board | 2 (res/detail-stages) | 5444 |  |
| resInCat | 2366 | let · literal | res/board | 4 | 2669, 5381 |  |
| resInY | 2368 | let · literal | res/board | 1 (res/detail-stages) | 5427, 5441 |  |
| resCatsX | 2369 | let · literal | res/board | 2 (res/detail-stages) | 2702 |  |
| resShown | 2370 | const · fn | res/board | 2 (res/detail-stages) |  |  |
| resScroll | 2371 | let · literal | res/board | 2 | 2969, 5552 |  |
| resLoaded | 2372 | const · new WeakMap | res/board | 1 |  | 2962.set() |
| RES_NAV_TIMEOUT_MS | 2376 | const · literal | res/board | 1 |  |  |
| RES_POLL_TIMEOUT_MS | 2377 | const · literal | res/board | 1 (res/request) |  |  |
| resGo | 2378 | const · fn | res/board | 1 |  |  |
| RES_GO_DELAY_MS | 2394 | const · literal | res/board | 1 |  |  |
| resGoDate | 2395 | let · literal | res/board | 5 (res/request, res/detail-stages) | 2423, 2433 |  |
| resNavDate | 2398 | let · literal | res/board | 6 (res/request, res/detail-stages) | 2382, 5278, 5564 |  |
| resBox | 2399 | const · fn | res/board | 3 |  |  |
| resCurrentDate | 2401 | const · fn | res/board | 4 (res/request, res/detail-stages) |  |  |
| resTodayDate | 2402 | const · fn | res/board | 5 (res/detail-v9) |  |  |
| resShownDate | 2404 | const · fn | res/board | 3 (res/request, res/detail-v9, res/detail-stages) |  |  |
| resShift | 2408 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| resLabel | 2414 | const · fn | res/board | 3 (res/detail-stages) |  |  |
| resPick | 2422 | const · fn | res/board | 6 (res/request, res/detail-v9, res/detail-stages) |  |  |
| resCalPickView | 2442 | const · fn | res/board | 1 |  |  |
| resBirthYmd | 2480 | const · fn | res/board | 6 (questionnaire) |  |  |
| resBirthOpen | 2490 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| resBirthPick | 2503 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| resCalRender | 2516 | const · fn | res/board | 8 (res/request, res/detail-stages) |  |  |
| resSyncScroll | 2564 | const · fn | res/board | 3 (res/detail-stages) |  |  |
| resNow | 2576 | const · fn | res/board | 4 (res/request) |  |  |
| resNowLoop | 2617 | const · fn | res/board | 2 |  |  |
| resApplyFilter | 2629 | const · fn | res/board | 2 (res/detail-stages) |  |  |
| resApplyInhouse | 2664 | const · fn | res/board | 2 (res/detail-stages) |  |  |
| resSyncCats | 2688 | const · fn | res/board | 5 (res/detail-stages) |  |  |
| resApplySide | 2719 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| RES_ROW_MIN | 2731 | const · literal | res/board | 5 |  |  |
| resRows | 2732 | const · fn | res/board | 1 |  |  |
| resRowAt | 2754 | const · fn | res/board | 5 (res/request) |  |  |
| resAt | 2758 | const · fn | res/board | 8 (res/detail-v9) |  |  |
| resYOf | 2761 | const · fn | res/board | 1 |  |  |
| resHeight | 2768 | const · fn | res/board | 1 |  |  |
| resSpan | 2775 | const · fn | res/board | 3 |  |  |
| resGrayPieces | 2792 | const · fn | res/board | 1 |  |  |
| resPlace | 2804 | const · fn | res/board | 4 |  |  |
| resY | 2852 | const · new WeakMap | res/board | 2 |  | 2869.set() |
| resRowsOf | 2853 | const · new WeakMap | res/board | 4 (res/request) |  | 2870.set() |
| resGeom | 2855 | const · fn | res/board | 3 (res/request) |  |  |
| resLayout | 2958 | const · fn | res/board | 1 (res/detail-stages) |  |  |
| RES_DRAG_MIN | 2988 | const · literal | res/detail | 1 (res/request) |  |  |
| resEl | 2990 | const · fn | res/detail | 37 (shared/phone, res/request, res/detail-v9, res/detail-stages, res/display-link) |  |  |
| RES_SLOT_MIN | 2991 | const · literal | res/detail | 2 (res/request) |  |  |
| RES_FLASH_MS | 2992 | const · literal | res/detail | 2 (res/request, res/detail-v9) |  |  |
| resWaits | 2993 | const · new Map | res/detail | 2 (shared/phone) |  | 3284.delete(), 3325.set() |
| RES_STAGE_ACTIONS | 2994 | const · new Set | res/detail | 1 |  |  |
| resDrag | 3000 | let · literal | res/detail | 8 (res/request, res/detail-v9, res/detail-stages) | 4273, 4305 |  |
| resMoving | 3001 | let · literal | res/detail | 10 (res/request, res/detail-v9) | 3315, 4243, 4697 |  |
| resPollMissed | 3002 | let · literal | res/detail | 2 (res/request) | 3972, 3976, 5507, 5533 |  |
| resFlash | 3003 | let · literal | res/detail | 2 (res/request) | 3301, 3825, 4875 |  |
| resPvHide | 3004 | let · literal | res/detail | 5 (res/request) | 4749 |  |
| resToast | 3005 | const · fn | res/detail | 4 (res/request, res/detail-stages) |  |  |
| resLock | 3019 | const · fn | res/detail | 6 (shared/phone, res/request, res/detail-stages) |  |  |
| resKeep | 3033 | let · literal | res/detail | 1 | 3072, 3171, 3575 |  |
| resSnapshot | 3034 | const · fn | res/detail | 2 (shared/phone) |  |  |
| resRestore | 3069 | const · fn | res/detail | 1 (res/request) |  |  |
| RES_BUSY_MAX_MS | 3145 | const · literal | res/detail | 3 (res/request) |  |  |
| resDetailWant | 3146 | let · literal | res/detail | 2 | 3163, 3219, 3237, 11812 |  |
| resDetailActive | 3147 | let · literal | res/detail | 2 | 3170, 3174 |  |
| resDetailRun | 3148 | const · fn | res/detail | 5 |  |  |
| resMemoClosed | 3192 | const · fn | res/detail | 2 |  |  |
| resOpenDetail | 3217 | const · fn | res/detail | 5 (res/request) |  |  |
| resCustUnlock | 3223 | const · fn | res/detail | 1 |  |  |
| resRefreshDetail | 3228 | const · fn | res/detail | 7 (shared/phone, res/detail-stages, res/display-link) |  |  |
| resOpenBook | 3263 | const · fn | res/detail | 2 (res/request) |  |  |
| resBookClose | 3272 | const · fn | res/detail | 2 (res/request, res/detail-stages) |  |  |
| resSettle | 3281 | const · fn | res/detail | 3 (shared/phone) |  |  |
| phoneDigits | 3371 | const · fn | shared/phone | 12 (questionnaire, agency) |  |  |
| phoneSplit | 3373 | const · fn | shared/phone | 6 |  |  |
| phoneKorea | 3384 | const · fn | shared/phone | 1 |  |  |
| phoneFormat | 3397 | const · fn | shared/phone | 4 (questionnaire, agency) |  |  |
| phoneDialOf | 3419 | const · fn | shared/phone | 1 |  |  |
| phoneApply | 3425 | const · fn | shared/phone | 4 |  |  |
| resCustPhoneInit | 3446 | const · fn | shared/phone | 1 (res/detail-stages) |  |  |
| phoneOfBox | 3448 | const · fn | shared/phone | 2 |  |  |
| resJson | 3475 | const · fn | shared/phone | 3 (questionnaire, agency) |  |  |
| resWaitElsewhere | 3485 | const · fn | shared/phone | 1 |  |  |
| resWriteRefused | 3546 | const · fn | shared/phone | 1 |  |  |
| RQ | 3583 | const · literal | res/request | 8 |  |  |
| RQ_ROW_ABOVE | 3584 | const · literal | res/request | 1 |  |  |
| rqOpenId | 3585 | let · literal | res/request | 3 | 3627, 3744, 3877 |  |
| rqMode | 3586 | let · literal | res/request | 7 | 3623, 3643, 3779, 3878, 3895 |  |
| rqPicks | 3587 | let · array | res/request | 6 | 3624, 3780, 3879, 3910 | 3901.splice(), 3908.splice() |
| rqKeep | 3588 | let · literal | res/request | 1 | 3621, 3743, 3860 |  |
| rqSent | 3589 | let · literal | res/request | 2 | 3778, 3853, 3868 |  |
| rqWaits | 3590 | const · new Map | res/request | 1 |  | 3817.delete(), 3832.set() |
| rqDialog | 3591 | const · fn | res/request | 8 |  |  |
| rqMarkCards | 3592 | const · fn | res/request | 4 |  |  |
| rqSnapshot | 3600 | const · fn | res/request | 2 |  |  |
| rqLoad | 3617 | const · fn | res/request | 5 |  |  |
| rqSync | 3639 | const · fn | res/request | 6 |  |  |
| rqSumScroll | 3699 | const · fn | res/request | 2 |  |  |
| rqThreadEnd | 3716 | const · fn | res/request | 2 |  |  |
| rqDay | 3720 | const · fn | res/request | 2 |  |  |
| rqInit | 3734 | const · fn | res/request | 1 (res/detail-stages) |  |  |
| rqListBusy | 3787 | let · literal | res/request | 1 | 3790, 3803 |  |
| rqListAgain | 3788 | let · literal | res/request | 1 | 3792, 3800 |  |
| rqListDone | 3789 | const · fn | res/request | 3 |  |  |
| rqListRefresh | 3796 | function | res/request | 2 |  |  |
| rqSettle | 3814 | function | res/request | 1 (res/detail) |  |  |
| rqQueued | 3828 | const · fn | res/request | 1 |  |  |
| rqSseMessage | 3840 | const · fn | res/request | 1 |  |  |
| rqBeforeRequest | 3850 | const · fn | res/request | 1 |  |  |
| rqWriteRefused | 3863 | const · fn | res/request | 1 |  |  |
| rqClosed | 3872 | const · fn | res/request | 1 |  |  |
| rqClick | 3883 | const · fn | res/request | 1 |  |  |
| rqHourKey | 3920 | const · fn | res/request | 1 |  |  |
| rqOpenOnLoad | 3929 | const · fn | res/request | 2 |  |  |
| RES_RETRY_MS | 3943 | const · literal | res/request | 2 |  |  |
| resPollBusy | 3945 | let · literal | res/request | 2 | 3952, 3979 |  |
| resPollAgain | 3946 | let · literal | res/request | 1 | 3954, 3962 |  |
| resRefresh | 3947 | function | res/request | 8 (board/write-pending, res/detail, shared/phone) |  |  |
| resPollDone | 3950 | function | res/request | 3 |  |  |
| resRefreshRun | 3958 | function | res/request | 1 |  |  |
| resRefreshMissed | 3989 | function | res/request | 3 |  |  |
| resSlotAt | 3998 | const · fn | res/request | 3 (res/detail-v9) |  |  |
| resInterval | 4044 | const · fn | res/request | 3 (res/detail-v9) |  |  |
| resFreeLane | 4047 | const · fn | res/request | 1 (res/detail-v9) |  |  |
| RES_LANES | 4063 | const · literal | res/request | 1 |  |  |
| resGhostSeat | 4064 | const · fn | res/request | 1 |  |  |
| resGhost | 4096 | let · literal | res/request | 7 | 4100, 4145 |  |
| resGhostOff | 4097 | function | res/request | 6 (res/detail) |  |  |
| resGhostAt | 4104 | const · fn | res/request | 2 |  |  |
| ghostInfo | 4150 | let · object | res/request | 10 | 4206 |  |
| resBookPlace | 4152 | const · fn | res/request | 2 |  |  |
| resGhostShow | 4168 | const · fn | res/request | 1 |  |  |
| resBookGhost | 4178 | const · fn | res/request | 6 |  |  |
| resBookGhostIn | 4186 | const · fn | res/request | 1 |  |  |
| resMoveMark | 4233 | const · fn | res/request | 3 |  |  |
| resMoveEnd | 4242 | const · fn | res/request | 2 |  |  |
| resCtxSend | 4246 | const · fn | res/request | 2 |  |  |
| resDragDown | 4267 | const · fn | res/request | 1 |  |  |
| resDragMove | 4283 | const · fn | res/request | 1 |  |  |
| resDragUp | 4302 | const · fn | res/request | 2 |  |  |
| resCtxCard | 4328 | let · literal | res/request | 4 | 4375, 4398 |  |
| resCtxPane | 4331 | const · fn | res/request | 2 |  |  |
| resCtxSubOff | 4343 | const · fn | res/request | 3 |  |  |
| resCtxSubOpen | 4351 | const · fn | res/request | 1 |  |  |
| resCtxSubPlace | 4364 | const · fn | res/request | 1 |  |  |
| resCtxClose | 4371 | const · fn | res/request | 6 |  |  |
| resCtxGrpSaved | 4383 | const · fn | res/request | 1 |  |  |
| resBookIn | 4430 | const · fn | res/request | 19 |  |  |
| resBookMissing | 4433 | const · fn | res/request | 2 |  |  |
| resBookCheck | 4453 | function | res/request | 6 (res/detail) |  |  |
| resBookDialNation | 4470 | const · fn | res/request | 1 |  |  |
| resWhoMode | 4489 | const · fn | res/request | 5 |  |  |
| resPickCustomer | 4522 | const · fn | res/request | 1 |  |  |
| resComboClear | 4533 | const · fn | res/request | 2 |  |  |
| resBookSlots | 4543 | const · fn | res/request | 1 |  |  |
| resDupPick | 4576 | const · fn | res/request | 1 |  |  |
| resBookInput | 4601 | const · fn | res/request | 1 |  |  |
| resBookCal | 4645 | const · fn | res/request | 1 |  |  |
| resSlotClick | 4665 | const · fn | res/request | 1 |  |  |
| resGrpEdit | 4806 | const · fn | res/request | 2 |  |  |
| resPvApply | 4824 | const · fn | res/request | 2 |  |  |
| resDetailInit | 4838 | const · fn | res/request | 1 (res/detail-stages) |  |  |
| resHint | 4907 | let · literal | res/detail-v9 | 16 | 4912, 4928 |  |
| resHintOff | 4908 | const · fn | res/detail-v9 | 3 |  |  |
| resHintMove | 4914 | const · fn | res/detail-v9 | 1 |  |  |
| resFocus | 4967 | let · literal | res/detail-v9 | 2 (res/detail-stages) | 4993, 5273 |  |
| resFocusCard | 4968 | const · fn | res/detail-v9 | 2 (res/detail-stages) |  |  |
| resSelMark | 4997 | const · fn | res/detail-v9 | 3 (res/request) |  |  |
| resWhoKey | 5024 | const · fn | res/detail-v9 | 1 |  |  |
| RES_FLASH_FIELD_MS | 5055 | const · literal | res/detail-stages | 2 (res/request) |  |  |
| resDetailOf | 5056 | const · fn | res/detail-stages | 3 |  |  |
| resIn | 5058 | const · fn | res/detail-stages | 2 |  |  |
| resRoomLabel | 5066 | const · fn | res/detail-stages | 2 (res/detail) |  |  |
| resOnlyOn | 5078 | const · fn | res/detail-stages | 4 (res/detail) |  |  |
| resMissing | 5082 | const · fn | res/detail-stages | 2 |  |  |
| resAssignCheck | 5100 | const · fn | res/detail-stages | 4 (res/detail, res/request) |  |  |
| resOrderShow | 5111 | const · fn | res/detail-stages | 3 (res/detail) |  |  |
| resOnlyBox | 5124 | const · fn | res/detail-stages | 2 (res/detail) |  |  |
| resOnlySet | 5131 | const · fn | res/detail-stages | 4 (res/detail) |  |  |
| resInit | 5260 | const · fn | res/detail-stages | 1 (mount) |  |  |
| createResOrder | 5468 | function | res/detail-stages | 1 |  |  |
| resOrder | 5489 | const · call createResOrder | res/detail-stages | 4 |  |  |
| resTokens | 5490 | const · new WeakMap | res/detail-stages | 2 |  | 5512.set() |
| resBeforeRequest | 5491 | const · fn | res/detail-stages | 1 |  |  |
| resBeforeSwap | 5514 | const · fn | res/detail-stages | 1 |  |  |
| resAfterRequest | 5554 | const · fn | res/detail-stages | 1 |  |  |
| resNoticeForm | 5573 | const · fn | res/detail-stages | 3 |  |  |
| resNoticeFailed | 5580 | const · fn | res/detail-stages | 2 |  |  |
| resNoticeBeforeRequest | 5584 | const · fn | res/detail-stages | 1 |  |  |
| resNoticeBeforeSwap | 5590 | const · fn | res/detail-stages | 1 |  |  |
| resNoticeAfterRequest | 5594 | const · fn | res/detail-stages | 1 |  |  |
| resNoticeInput | 5603 | const · fn | res/detail-stages | 1 |  |  |
| watchedMemos | 5634 | const · new WeakSet | mount | 1 |  | 5643.add() |
| fitRoomMemo | 5635 | function | mount | 5 (board/refresh) |  |  |
| fitMemos | 5661 | const · fn | mount | 3 (boot) |  |  |
| chartOpener | 5682 | let · literal | mount | 1 | 5856 |  |
| bindChartFocus | 5683 | const · fn | mount | 1 |  |  |
| init | 5707 | const · fn | mount | 4 (boot) |  |  |
| cc | 6059 | const · fn | customer-chart | 8 |  |  |
| ccChart | 6060 | const · fn | customer-chart | 2 |  |  |
| ccOpener | 6061 | let · literal | customer-chart | 3 | 6990, 7038 |  |
| ccFromBoard | 6062 | let · literal | customer-chart | 2 | 6923, 6987 |  |
| ccCurrent | 6063 | let · literal | customer-chart | 4 | 6944, 6991 |  |
| ccHistoryUrl | 6064 | let · literal | customer-chart | 1 | 6969, 7322 |  |
| ccSaleDayStates | 6065 | const · new WeakMap | customer-chart | 3 |  | 6471.set() |
| ccPaymentDigests | 6066 | const · new WeakMap | customer-chart | 1 |  | 7388.set() |
| ccPaymentSwaps | 6067 | const · new WeakMap | customer-chart | 2 |  | 6722.set(), 6733.delete() |
| ccPaymentNavigation | 6068 | const · new WeakMap | customer-chart | 1 |  | 6603.delete(), 6609.set(), 7011.delete() |
| CC_PAYMENT_INTERVAL | 6069 | const · literal | customer-chart | 2 |  |  |
| ccToast | 6071 | const · fn | customer-chart | 2 |  |  |
| ccScrollShadow | 6079 | const · fn | customer-chart | 2 |  |  |
| ccDismissPop | 6085 | const · fn | customer-chart | 4 |  |  |
| ccCloseMemoMenu | 6091 | const · fn | customer-chart | 3 |  |  |
| ccTab | 6096 | const · fn | customer-chart | 4 |  |  |
| ccDisclosureRuns | 6127 | const · new WeakMap | customer-chart | 1 |  | 6140.set(), 6149.delete() |
| ccDisclosureDuration | 6128 | const · fn | customer-chart | 2 |  |  |
| ccExpanded | 6129 | const · fn | customer-chart | 8 |  |  |
| ccRunDisclosure | 6131 | const · fn | customer-chart | 3 |  |  |
| ccRevealVisit | 6175 | const · fn | customer-chart | 2 |  |  |
| ccSetDetails | 6186 | const · fn | customer-chart | 5 |  |  |
| ccSetMemoDisclosure | 6198 | const · fn | customer-chart | 2 |  |  |
| ccPhotoViewers | 6205 | const · new WeakMap | customer-chart | 2 |  | 6239.set(), 6252.delete() |
| ccShowPhoto | 6206 | const · fn | customer-chart | 2 |  |  |
| ccOpenPhotoViewer | 6227 | const · fn | customer-chart | 1 |  |  |
| ccStepPhoto | 6243 | const · fn | customer-chart | 2 |  |  |
| ccOpenVisit | 6258 | const · fn | customer-chart | 4 |  |  |
| ccVisitToggles | 6280 | const · literal | customer-chart | 2 |  |  |
| ccLedgerDates | 6281 | const · literal | customer-chart | 4 |  |  |
| ccExpandLabel | 6282 | const · fn | customer-chart | 11 |  |  |
| ccCatalogUpdate | 6311 | const · fn | customer-chart | 2 |  |  |
| ccCatalogInput | 6347 | const · fn | customer-chart | 1 |  |  |
| ccFlash | 6361 | const · fn | customer-chart | 2 |  |  |
| ccHighlight | 6370 | const · fn | customer-chart | 1 |  |  |
| ccFocusVisit | 6380 | const · fn | customer-chart | 2 |  |  |
| ccCalendarDraw | 6399 | const · fn | customer-chart | 3 |  |  |
| ccCalendarLabel | 6441 | const · fn | customer-chart | 3 |  |  |
| ccCalendarPick | 6448 | const · fn | customer-chart | 1 |  |  |
| ccSetSaleDay | 6470 | const · fn | customer-chart | 4 |  |  |
| ccFocusLedgerRows | 6475 | const · fn | customer-chart | 3 |  |  |
| ccFocusPayment | 6497 | const · fn | customer-chart | 3 |  |  |
| ccFilterState | 6525 | const · fn | customer-chart | 6 |  |  |
| ccApplyLedgerFilter | 6549 | const · fn | customer-chart | 5 |  |  |
| ccFilter | 6584 | const · fn | customer-chart | 8 |  |  |
| ccNavigatePayment | 6598 | const · fn | customer-chart | 2 |  |  |
| ccRefreshPayments | 6612 | const · fn | customer-chart | 7 |  |  |
| ccUpdateVisitPayment | 6640 | const · fn | customer-chart | 1 |  |  |
| ccPendingHoldings | 6654 | const · new WeakSet | customer-chart | 0 |  | 6659.add(), 6691.delete() |
| ccRefreshHoldings | 6655 | const · fn | customer-chart | 3 |  |  |
| ccHoldingsAfterRequest | 6681 | const · fn | customer-chart | 1 |  |  |
| ccPaymentControls | 6700 | const · fn | customer-chart | 2 |  |  |
| ccRememberPaymentView | 6703 | const · fn | customer-chart | 1 |  |  |
| ccRestorePaymentView | 6730 | const · fn | customer-chart | 1 |  |  |
| ccReset | 6787 | const · fn | customer-chart | 3 |  |  |
| ccMemoTriggers | 6806 | const · new WeakMap | customer-chart | 2 |  | 6828.delete(), 6836.set() |
| ccCloseDetails | 6807 | const · fn | customer-chart | 7 |  |  |
| ccOpenMemo | 6830 | const · fn | customer-chart | 3 |  |  |
| ccMemoClick | 6841 | const · fn | customer-chart | 2 |  |  |
| ccBoardTransitions | 6879 | const · new WeakMap | customer-chart | 1 |  | 6907.set(), 6922.delete() |
| ccDirectoryRetry | 6880 | const · new WeakMap | customer-chart | 1 |  | 7545.set() |
| ccCloseChart | 6881 | const · fn | customer-chart | 1 |  |  |
| ccOpenFromBoard | 6905 | const · fn | customer-chart | 1 |  |  |
| ccInit | 6940 | const · fn | customer-chart | 2 |  |  |
| ccSearch | 7214 | const · fn | customer-chart | 2 |  |  |
| ccAgreementImageState | 7238 | function | customer-chart | 2 |  |  |
| ccAgreementPrintAfterRequest | 7250 | function | customer-chart | 1 |  |  |
| ccRegistrationReferrerInput | 7422 | function | customer-chart | 1 |  |  |
| ccProfileError | 7470 | const · fn | customer-chart | 2 |  |  |
| ccProfileBusy | 7481 | const · fn | customer-chart | 3 |  |  |
| ccMemoBusy | 7497 | const · fn | customer-chart | 2 |  |  |
| ccRequestError | 7536 | const · fn | customer-chart | 3 |  |  |
| ccMemoSwaps | 7577 | const · new WeakMap | customer-chart | 1 |  | 7583.set(), 7602.delete() |
| Q_TOKEN | 7633 | const · literal | questionnaire | 1 |  |  |
| Q_SCREEN_CODES | 7634 | const · new Set | questionnaire | 1 |  |  |
| Q_NONE | 7641 | const · literal | questionnaire | 5 |  |  |
| Q_ETC | 7642 | const · literal | questionnaire | 3 |  |  |
| Q_EMAIL | 7644 | const · literal | questionnaire | 1 |  |  |
| Q_MESSENGER | 7645 | const · literal | questionnaire | 1 |  |  |
| Q_VISIT | 7646 | const · literal | questionnaire | 1 |  |  |
| Q_LANGS | 7647 | const · literal | questionnaire | 3 |  |  |
| Q_TREAT | 7649 | const · array | questionnaire | 1 |  |  |
| Q_HEALTH | 7656 | const · array | questionnaire | 1 |  |  |
| qNorm | 7669 | const · fn | questionnaire | 2 |  |  |
| qIs | 7674 | const · fn | questionnaire | 5 |  |  |
| qPlace | 7675 | const · fn | questionnaire | 1 |  |  |
| Q_DIAL_LEN | 7700 | const · object | questionnaire | 2 |  |  |
| qPhoneHint | 7701 | const · fn | questionnaire | 1 |  |  |
| Q_ICONS | 7708 | const · object | questionnaire | 1 |  |  |
| Q_SNS | 7722 | const · object | questionnaire | 1 |  |  |
| startQuestionnaire | 7740 | function | questionnaire | 1 (boot) |  |  |
| startAgency | 8924 | function | agency | 1 (boot) |  |  |
| NOTIFY_KIND | 11607 | const · array | notify | 1 |  |  |
| stopNotify | 11612 | let · fn | notify | 3 (boot) | 11707 |  |
| notifyExpired | 11613 | let · literal | notify | 1 | 11691 |  |
| startNotify | 11614 | const · fn | notify | 2 (boot) |  |  |
| dayOnAdopt | 11743 | const · fn | mount | 1 |  |  |
| DP_TICK_MS | 11755 | const · literal | res/display-link | 1 |  |  |
| dpTick | 11756 | const · fn | res/display-link | 2 |  |  |
| dpLinkTab | 11780 | let · literal | res/display-link | 2 | 11808, 11822 |  |
| dpLinkCopy | 11783 | let · literal | res/display-link | 2 | 11786, 11790, 11824 |  |
| dpCopyStart | 11784 | const · fn | res/display-link | 1 |  |  |
| dpLinkAfterRequest | 11816 | const · fn | res/display-link | 1 |  |  |
| booted | 11846 | let · literal | boot | 1 | 11849 |  |
| boot | 11847 | const · fn | boot | 2 |  |  |

## 부록 B. document · window 리스너 — 모듈 후보별 · 이벤트별

원천 = `listeners.json`(listeners.mjs). 「읽는 순간」= IIFE 최상위(또는 꼬리 IIFE 최상위)에서 등록. runtime.listen 으로 document/window 에 거는 것은 「그 밖」에 셈(customer-chart 7221 · 7509 · 7526 은 최상위지만 runtime.listen 이라 여기 「그 밖」).

| 모듈 후보 | document/window 리스너(읽는 순간) | 그 밖(함수 안 · 나중) | 이벤트(×수 · cap=캡처 · !=stop/preventDefault · ?=defaultPrevented 읽음) |
|---|---|---|---|
| payment-return | 7 | 0 | click!? · htmx:afterSwap · auxclick · win:focus · visibilitychange · pointerover · keydown |
| request-progress | 3 | 0 | htmx:beforeRequest · htmx:beforeSend · htmx:afterRequest |
| ui/tip | 4 | 1 | pointerover · focusin · focusout · scroll(cap) · type(cap) |
| ui/pop | 5 | 0 | day:tab · mousedown · win:resize · scroll(cap) · keydown |
| ui/sort | 4 | 0 | pointerdown! · pointermove · pointerup · pointercancel |
| board/refresh | 7 | 0 | htmx:oobBeforeSwap · htmx:oobAfterSwap · htmx:beforeRequest! · htmx:beforeSwap · htmx:afterSwap · close(cap) · htmx:responseError |
| board/search | 1 | 0 | sse:session_expired(cap)! |
| board/chart-save | 14 | 1 | htmx:beforeSwap×2 · htmx:afterRequest×3 · click(cap)! · keydown(cap)! · cancel(cap)! · day:tab · visibilitychange · click · win:focus · change · cancel(cap) · htmx:beforeRequest |
| board/write-pending | 4 | 0 | htmx:afterRequest · htmx:afterSwap · htmx:oobAfterSwap · htmx:sseBeforeMessage! |
| res/detail | 7 | 0 | day:pop-closed · toggle(cap) · htmx:oobAfterSwap · day:payment-refreshed(cap) · htmx:beforeSwap · day:res-queued · day:res-saved |
| shared/phone | 7 | 0 | input · change · htmx:configRequest · htmx:sseBeforeMessage! · htmx:sseMessage · htmx:afterRequest · htmx:beforeRequest |
| res/request | 29 | 0 | day:res-queued · htmx:sseBeforeMessage · htmx:beforeRequest · htmx:afterRequest×2 · close(cap) · click×2 · keydown! · DOMContentLoaded · htmx:load · visibilitychange · htmx:configRequest · pointerdown! · pointermove! · pointerup · pointercancel · htmx:afterSwap · contextmenu! · pointerdown(cap) · scroll(cap) · keydown · change×2 · input · submit! · htmx:confirm! · click(cap)! · mousedown |
| res/detail-v9 | 4 | 0 | mousemove · click · close(cap) · keydown(cap)! |
| res/detail-stages | 18 | 0 | change · click(cap)! · htmx:afterOnLoad · input×2 · keydown · click · scroll(cap) · win:resize · day:tab · wheel! · htmx:beforeRequest!×2 · htmx:beforeSwap×2 · htmx:afterRequest×2 · day:notice-saved |
| mount | 9 | 0 | transitionend · win:resize · click! · change · input · keydown! · htmx:afterSwap · htmx:oobAfterSwap · day:adopt |
| customer-chart | 31 | 5 | close(cap)×2 · htmx:oobBeforeSwap×2 · input×3 · click×3 · day:holdings-returned(cap) · day:payment-refreshed(cap) · htmx:afterRequest×3 · win:focus · visibilitychange · click!? · toggle(cap) · compositionend · change×3 · load(cap) · error(cap) · keydown!? · win:popstate(cap)! · htmx:afterSwap · htmx:beforeSwap · cc:profile-failed · htmx:beforeSend · htmx:responseError · htmx:sendError · htmx:timeout · htmx:oobAfterSwap · DOMContentLoaded |
| questionnaire | 0 | 3 | type · keydown · win:hashchange |
| agency | 0 | 3 | type · keydown! · mousedown |
| notify | 0 | 1 | click(cap) |
| res/display-link | 3 | 0 | htmx:afterSettle · click · htmx:afterRequest |
| boot | 5 | 0 | htmx:beforeCleanupElement · visibilitychange · win:pagehide · win:pageshow · DOMContentLoaded |
| staff-settings | 15 | 1 | win:beforeunload! · day:tab · DOMContentLoaded · change · click · click(cap)!×2 · submit(cap)!×2 · htmx:afterSwap · htmx:beforeRequest · htmx:afterRequest · cancel(cap)! · htmx:beforeSwap · close(cap) · day:settings-saved |
| room-settings | 21 | 0 | pointerdown · pointermove · pointerup · pointercancel · wheel! · click×2 · keydown!×2 · keyup! · click! · input · change · submit(cap)! · day:sorted · close(cap) · htmx:afterRequest · htmx:beforeSwap · htmx:afterSwap · win:resize · DOMContentLoaded |
| hospital-board | 9 | 0 | htmx:beforeRequest! · htmx:beforeSwap · htmx:afterSwap · htmx:beforeRequest · htmx:configRequest · click · htmx:load · win:resize · DOMContentLoaded |
| **합계** | **207** | **15** | |

## 부록 C. 이름에 묶인 곳 — 파일별(합계 408줄 · 128파일)

원천 = `q4-all.txt`(git grep) → `q4class.mjs`. 줄 번호는 1a3741e8 기준.

| 파일 | 줄 수 | 읽는 방식(줄 수) | 줄 번호 |
|---|---|---|---|
| .agents/skills/verify-day-web/features/customer-chart.md | 1 | 문서×1 | 53 |
| .agents/skills/verify-day-web/features/reservations.md | 1 | 문서×1 | 46 |
| .github/workflows/checks.yaml | 1 | CI×1 | 45 |
| AGENTS.md | 3 | 문서×3 | 65,66,126 |
| README.md | 4 | 문서×4 | 9,278,279,282 |
| app/lib/state/chart_controller.dart | 1 | 주석(Flutter)×1 | 24 |
| app/lib/ui/reservation_table.dart | 3 | 주석(Flutter)×3 | 14,37,50 |
| app/lib/ui/theme.dart | 1 | 주석(Flutter)×1 | 1 |
| backend/day/main.py | 3 | 정적 파일 마운트×2 · docstring×1 | 28,65,66 |
| backend/day/presentation/agency_text.py | 1 | 주석/docstring(서버)×1 | 3 |
| backend/day/public.py | 1 | docstring×1 | 308 |
| backend/day/routers/agency.py | 3 | 주석/docstring(서버)×3 | 3,48,65 |
| backend/day/routers/board.py | 2 | 주석/docstring(서버)×2 | 51,682 |
| backend/day/routers/board_messages.py | 1 | 주석/docstring(서버)×1 | 39 |
| backend/day/routers/hospital_board.py | 1 | 주석/docstring(서버)×1 | 139 |
| backend/day/routers/public_pages.py | 1 | 주석/docstring(서버)×1 | 101 |
| backend/day/routers/reservation_customer.py | 1 | 주석/docstring(서버)×1 | 43 |
| backend/day/routers/reservation_detail.py | 2 | 주석/docstring(서버)×2 | 107,161 |
| backend/day/routers/reservation_requests.py | 1 | 주석/docstring(서버)×1 | 143 |
| backend/day/routers/reservations.py | 3 | 주석/docstring(서버)×3 | 16,85,91 |
| backend/day/routers/write_status.py | 1 | 주석/docstring(서버)×1 | 7 |
| backend/day/static/SIMPLE-ICONS-LICENSE.txt | 1 | 라이선스 문구×1 | 3 |
| backend/day/static/day.js | 4 | 주석(day.js 자신)×4 | 37,54,2294,7720 |
| backend/day/styles/app.css | 21 | 주석(app.css)×20 · Tailwind @source(스캔 경로)×1 | 2,4,17,186,195,666,875,1036,1268,1335,3088,3451,3702,3730,3977,7860,8299,9787,11640,12037,12368 |
| backend/day/styles/build.mjs | 13 | 주석(build.mjs)×11 · 빌드 입출력 경로×2 | 1,2,4,5,6,15,29,30,48,53,54,58,65 |
| backend/day/styles/tailwind.config.mjs | 3 | 주석(tailwind 설정)×3 | 1,2,3 |
| backend/day/templates/agency.html | 2 | 주석(템플릿)×2 | 5,9 |
| backend/day/templates/base.html | 10 | 주석(템플릿)×4 · 판 표시(asset_v)×2 · 템플릿 싣기(경로)×4 | 9,11,12,14,15,18,19,22,38,77 |
| backend/day/templates/board.html | 2 | 주석(템플릿)×2 | 15,25 |
| backend/day/templates/partials/board_chart_parts.html | 8 | 주석(템플릿)×8 | 7,9,40,41,53,91,107,146 |
| backend/day/templates/partials/board_chart_tab.html | 1 | 주석(템플릿)×1 | 5 |
| backend/day/templates/partials/board_main.html | 3 | 판 표시(asset_v)×1 · 주석(템플릿)×2 | 9,60,76 |
| backend/day/templates/partials/board_parts.html | 3 | 주석(템플릿)×3 | 59,75,266 |
| backend/day/templates/partials/board_regions.html | 4 | 주석(템플릿)×4 | 4,13,19,38 |
| backend/day/templates/partials/board_toast_error.html | 1 | 주석(템플릿)×1 | 2 |
| backend/day/templates/partials/hospital_board_main.html | 2 | 주석(템플릿)×1 · 판 표시(asset_v)×1 | 5,10 |
| backend/day/templates/partials/hospital_board_plan.html | 1 | 주석(템플릿)×1 | 2 |
| backend/day/templates/partials/hospital_board_side.html | 1 | 주석(템플릿)×1 | 11 |
| backend/day/templates/partials/hospital_board_ui.html | 2 | 주석(템플릿)×2 | 2,5 |
| backend/day/templates/partials/kit_page.html | 2 | 주석(템플릿)×2 | 19,322 |
| backend/day/templates/partials/reservations_book.html | 5 | 주석(템플릿)×5 | 3,8,20,68,168 |
| backend/day/templates/partials/reservations_book_who.html | 1 | 주석(템플릿)×1 | 2 |
| backend/day/templates/partials/reservations_ctx_companions.html | 1 | 주석(템플릿)×1 | 5 |
| backend/day/templates/partials/reservations_detail.html | 8 | 주석(템플릿)×8 | 6,132,270,307,315,325,329,417 |
| backend/day/templates/partials/reservations_dialogs.html | 8 | 주석(템플릿)×8 | 21,47,60,61,76,124,126,134 |
| backend/day/templates/partials/reservations_display.html | 3 | 주석(템플릿)×3 | 4,13,77 |
| backend/day/templates/partials/reservations_main.html | 3 | 주석(템플릿)×2 · 판 표시(asset_v)×1 | 6,11,34 |
| backend/day/templates/partials/reservations_parts.html | 12 | 주석(템플릿)×12 | 38,54,66,106,108,120,143,146,166,180,188,219 |
| backend/day/templates/partials/reservations_request_day.html | 2 | 주석(템플릿)×2 | 5,6 |
| backend/day/templates/partials/reservations_request_list.html | 2 | 주석(템플릿)×2 | 2,5 |
| backend/day/templates/partials/reservations_request_thread.html | 2 | 주석(템플릿)×2 | 3,6 |
| backend/day/templates/partials/reservations_request_window.html | 1 | 주석(템플릿)×1 | 6 |
| backend/day/templates/partials/room_picker.html | 1 | 주석(템플릿)×1 | 7 |
| backend/day/templates/partials/room_settings_board.html | 1 | 주석(템플릿)×1 | 3 |
| backend/day/templates/partials/room_settings_dialogs.html | 2 | 주석(템플릿)×2 | 3,4 |
| backend/day/templates/partials/room_settings_main.html | 2 | 주석(템플릿)×1 · 판 표시(asset_v)×1 | 3,8 |
| backend/day/templates/partials/room_settings_side.html | 1 | 주석(템플릿)×1 | 5 |
| backend/day/templates/questionnaire.html | 1 | 주석(템플릿)×1 | 5 |
| backend/day/templates/reservations.html | 7 | 주석(템플릿)×7 | 5,13,14,15,24,27,29 |
| backend/day/templates/ui.html | 23 | 주석(템플릿)×23 | 1,3,4,80,125,133,142,143,171,180,194,242,260,262,268,312,313,353,389,434,435,467,495 |
| backend/day/web.py | 15 | 주석/docstring(web.py)×7 · 정적 경로 · 판 해시 정의×5 · 판 해시 계산×3 | 3,8,31,32,46,50,53,59,64,65,133,142,158,185,186 |
| backend/day/web_errors.py | 1 | 주석/docstring(서버)×1 | 130 |
| backend/tests/architecture/test_agency_screen_copy.py | 2 | 주석/docstring(시험)×2 | 8,55 |
| backend/tests/architecture/test_screen_copy.py | 2 | 주석/docstring(시험)×1 · day.js 글자 읽기(정규식 · 포함)×1 | 4,495 |
| backend/tests/architecture/test_web_rules.py | 10 | 주석/docstring(시험)×3 · 허용 스크립트 목록×1 · day.css 글자 읽기(생성물)×2 · 원본 지문(app.css 해시)×2 · 정적 JS 규칙 시험(파일 목록)×1 · day.js 글자 읽기(정규식 · 포함)×1 | 6,21,66,67,84,87,88,89,115,125 |
| backend/tests/day/board/test_public_questionnaire.py | 1 | 주석/docstring(시험)×1 | 303 |
| backend/tests/day/test_reservation_request_confirmed_list.py | 1 | 주석/docstring(시험)×1 | 82 |
| backend/tests/day/web/board_page_fixtures.py | 1 | day.js 글자 읽기(정규식 · 포함)×1 | 186 |
| backend/tests/day/web/test_agency_page.py | 7 | 주석/docstring(시험)×3 · day.js 글자 읽기(정규식 · 포함)×1 · 렌더 HTML 정규식(script src)×1 · 서버로 GET(정적 서빙)×2 | 5,7,50,69,161,184,187 |
| backend/tests/day/web/test_board_feedback.py | 11 | app.css 글자 읽기(정규식 · 포함)×3 · 주석/docstring(시험)×3 · day.js 글자 읽기(정규식 · 포함)×4 · day.css 글자 읽기(생성물)×1 | 159,166,191,300,305,519,536,540,553,560,583 |
| backend/tests/day/web/test_board_page_board_controller.py | 27 | 주석/docstring(시험)×8 · day.js 경로를 node 로 넘김(함수 실행)×1 · day.js 글자 읽기(정규식 · 포함)×9 · 판 해시 시험×7 · app.css 글자 읽기(정규식 · 포함)×2 | 26,38,48,55,62,64,72,85,87,88,90,91,92,93,97,101,111,127,132,143,147,178,204,213,224,237,269 |
| backend/tests/day/web/test_board_page_chart_controller.py | 2 | day.js 글자 읽기(정규식 · 포함)×1 · day.css 글자 읽기(생성물)×1 | 111,130 |
| backend/tests/day/web/test_board_page_chart_photos.py | 4 | day.js 글자 읽기(정규식 · 포함)×4 | 94,148,178,206 |
| backend/tests/day/web/test_board_page_rendering.py | 4 | app.css 글자 읽기(정규식 · 포함)×4 | 420,512,532,592 |
| backend/tests/day/web/test_board_room_view_page.py | 7 | app.css 글자 읽기(정규식 · 포함)×2 · 주석/docstring(시험)×3 · JS 시험 파일 경로(node 실행)×1 · day.css 글자 읽기(생성물)×1 | 243,291,297,303,379,383,401 |
| backend/tests/day/web/test_board_write_pending_screen.py | 2 | 주석/docstring(시험)×1 · day.js 글자 읽기(정규식 · 포함)×1 | 193,210 |
| backend/tests/day/web/test_board_zone_chips_screen.py | 1 | 주석/docstring(시험)×1 | 108 |
| backend/tests/day/web/test_day_status_fix1_screen.py | 6 | 주석/docstring(시험)×3 · day.css 글자 읽기(생성물)×1 · day.js 글자 읽기(정규식 · 포함)×2 | 8,189,193,224,335,339 |
| backend/tests/day/web/test_hospital_board_screen.py | 1 | 주석/docstring(시험)×1 | 469 |
| backend/tests/day/web/test_kit.py | 3 | 서버로 GET(정적 서빙)×3 | 128,129,135 |
| backend/tests/day/web/test_phone_fields_screen.py | 4 | 주석/docstring(시험)×3 · day.js 글자 읽기(정규식 · 포함)×1 | 3,4,16,31 |
| backend/tests/day/web/test_questionnaire_v2_screen.py | 3 | 주석/docstring(시험)×1 · day.css 글자 읽기(생성물)×1 · day.js 글자 읽기(정규식 · 포함)×1 | 5,48,66 |
| backend/tests/day/web/test_reservation_book_screen.py | 1 | 주석/docstring(시험)×1 | 272 |
| backend/tests/day/web/test_reservation_bugfix_screen.py | 3 | day.js 글자 읽기(정규식 · 포함)×1 · app.css 글자 읽기(정규식 · 포함)×1 · day.css 글자 읽기(생성물)×1 | 176,260,269 |
| backend/tests/day/web/test_reservation_detail_stages_screen.py | 2 | 주석/docstring(시험)×2 | 165,477 |
| backend/tests/day/web/test_reservation_fix2_screen.py | 1 | 주석/docstring(시험)×1 | 172 |
| backend/tests/day/web/test_reservations_companion_screen.py | 5 | 주석/docstring(시험)×5 | 3,4,29,39,56 |
| backend/tests/day/web/test_reservations_screen.py | 4 | 주석/docstring(시험)×4 | 315,325,529,666 |
| backend/tests/deploy/test_check_workflow.py | 1 | CI 명령 검사×1 | 19 |
| docs/development/frontend-engineering.md | 2 | 문서×2 | 94,96 |
| docs/development/local-development-audit.md | 1 | 문서×1 | 18 |
| docs/development/medikit-htmx-design-guide.md | 5 | 문서×5 | 7,9,16,29,41 |
| docs/development/quality-gates.md | 1 | 문서×1 | 53 |
| docs/development/refactoring-conventions.md | 1 | 문서×1 | 38 |
| scripts/build-css.sh | 1 | 빌드/설치 스크립트×1 | 5 |
| scripts/devtools/checking.py | 1 | 검사 명령(npm run check)×1 | 91 |
| scripts/devtools/verification.py | 1 | 바이트 비교(서버 정적 = 파일)×1 | 90 |
| scripts/devtools/verification_branches.py | 1 | 돌연변이 시험(글자 치환)×1 | 676 |
| scripts/devtools/verification_browser.py | 1 | bombadil 스크립트 경로×1 | 193 |
| scripts/devtools/verification_cases.py | 2 | 돌연변이 시험(글자 치환)×1 · 검증 사본 node_modules 연결×1 | 30,134 |
| scripts/devtools/verification_properties.py | 3 | bombadil 도구 경로×1 · bombadil 스크립트 경로×2 | 29,330,337 |
| scripts/frontend/README.md | 3 | 문서×3 | 3,5,6 |
| scripts/frontend/eslint.config.mjs | 1 | lint 규칙 대상(files 글롭)×1 | 12 |
| scripts/frontend/package.json | 4 | 빌드 명령(CSS)×1 · 검사 명령(재현 · lint · format · test)×1 · lint · format 대상 경로×2 | 9,10,11,12 |
| scripts/frontend/tests/agency-form.test.mjs | 4 | 주석(JS 시험)×3 · jsdom 통째 실행(경로)×1 | 7,13,42,43 |
| scripts/frontend/tests/board-room-view.test.mjs | 3 | 주석(JS 시험)×1 · jsdom 통째 실행(경로)×2 | 8,11,12 |
| scripts/frontend/tests/chart-customer-navigation.test.mjs | 1 | jsdom 통째 실행(경로)×1 | 22 |
| scripts/frontend/tests/chart-save.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/frontend/tests/day-status-fix1.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/fixtures/agency-page.html | 6 | 고정본 HTML 싣기×6 | 7,8,9,10,11,12 |
| scripts/frontend/tests/fixtures/reservations-page.html | 6 | 고정본 HTML 싣기×6 | 7,8,9,10,11,12 |
| scripts/frontend/tests/phone-format.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/production.mjs | 1 | 이름으로 잘라 vm 실행×1 | 7 |
| scripts/frontend/tests/questionnaire-v2.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/res-browser.test.mjs | 1 | 주석(JS 시험)×1 | 8 |
| scripts/frontend/tests/res-companion.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/res-debounce.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/res-detail-memo.test.mjs | 1 | jsdom 통째 실행(경로)×1 | 8 |
| scripts/frontend/tests/res-detail-refresh.test.mjs | 1 | jsdom 통째 실행(경로)×1 | 7 |
| scripts/frontend/tests/res-detail-refused.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/frontend/tests/res-display-link.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/res-dom.mjs | 4 | 주석(JS 시험)×2 · jsdom 통째 실행(경로)×2 | 5,10,14,138 |
| scripts/frontend/tests/res-fix3.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/frontend/tests/res-inhouse.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/frontend/tests/res-notice.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/frontend/tests/res-order.test.mjs | 1 | 주석(JS 시험)×1 | 6 |
| scripts/frontend/tests/write-pending.test.mjs | 1 | 주석(JS 시험)×1 | 5 |
| scripts/setup-local.sh | 1 | 빌드/설치 스크립트×1 | 5 |
| **합계 128 파일** | **408** | | |

## 부록 D. 최근 30일 커밋별 변경 종류(day.js 61커밋 · app.css 열은 같은 커밋의 규칙 +/~/−)

| 커밋 | 날짜 | 새 이름 | 고친 이름 | 지운 이름 | 이름 없는 문장 +/~/− | 이동 | 구획 | app.css 규칙 +/~/− |
|---|---|---|---|---|---|---|---|---|
| b5e78b7c | 2026-12-10 | 2 | 1 | 0 | 2/3/0 | 0 | 예약 상세 · 등록 창 · · Customer chart | 18/0/10 |
| c88405c6 | 2026-12-10 | 6 | 10 | 8 | 3/4/0 | 0 | G16 팝오버 · Customer chart | 128/17/139 |
| 7d00fdd5 | 2026-12-10 | 0 | 3 | 0 | 0/1/0 | 0 | 예약 요청 스레드(DAY- | 8/4/3 |
| 62ae72a5 | 2026-12-09 | 41 | 7 | 2 | 5/0/2 | 0 | G16 팝오버 · 고객 문진 웹(DAY-SP · 에이전시 요청 페이지(DA · T2 시술실 관리 · T3 원내 현황 | 92/17/11 |
| 37743425 | 2026-12-09 | 1 | 1 | 3 | 2/3/0 | 0 | T1 직원 설정 | 26/2/29 |
| 420fed6e | 2026-12-09 | 0 | 1 | 0 | 0/0/0 | 0 | 차트 탭 저장(U-14 · | — |
| 0946a4b3 | 2026-12-09 | 0 | 2 | 0 | 2/0/0 | 0 | G16 팝오버 · Customer chart | 20/2/2 |
| f5ddf44a | 2026-12-09 | 2 | 0 | 0 | 3/1/0 | 0 | Customer chart | 22/0/0 |
| 846c0e88 | 2026-12-09 | 0 | 1 | 0 | 0/1/0 | 0 | G16 팝오버 | 5/0/0 |
| c7fbba19 | 2026-12-08 | 5 | 4 | 0 | 0/1/1 | 0 | G16 팝오버 · 예약 현황(DAY-SPEC · 연락처 번호 칸(DAY-S · 예약 상세 2 ~ 4판(U | 14/0/0 |
| 3be71269 | 2026-12-08 | 4 | 10 | 0 | 0/2/1 | 0 | 예약 현황(DAY-SPEC · 예약 상세 · 등록 창 · · 연락처 번호 칸(DAY-S · 예약 요청 스레드(DAY- | 5/0/2 |
| 69c85c83 | 2026-12-08 | 0 | 0 | 0 | 0/1/0 | 0 | Customer chart | 3/0/0 |
| 332b1ca9 | 2026-12-08 | 0 | 1 | 0 | 0/1/0 | 0 | G10 메모 「펼치기」 — · Customer chart | — |
| 76b60b7c | 2026-12-08 | 0 | 0 | 0 | 0/1/0 | 0 | Customer chart | — |
| c147dfc8 | 2026-12-08 | 2 | 2 | 2 | 0/4/0 | 0 | Customer chart | 16/7/21 |
| 434635c7 | 2026-12-08 | 4 | 1 | 0 | 1/3/0 | 0 | Customer chart | 23/0/1 |
| 06a8bcf2 | 2026-12-08 | 1 | 0 | 0 | 0/3/0 | 0 | Customer chart | 1/0/3 |
| 1473c524 | 2026-12-08 | 0 | 0 | 0 | 0/2/0 | 0 | T1 직원 설정 | 11/3/1 |
| d1daab4c | 2026-12-08 | 2 | 1 | 0 | 1/4/0 | 0 | Customer chart | 17/4/8 |
| 20bf1827 | 2026-12-08 | 111 | 3 | 0 | 29/1/0 | 0 | G16 팝오버 · 판 다시 받기(SSE) — · 예약 상세 2 ~ 4판(U · T2 시술실 관리 · T3 원내 현황 | 136/0/0 |
| 56a0a9c4 | 2026-12-07 | 0 | 1 | 0 | 1/2/0 | 0 | T1 직원 설정 | 22/0/0 |
| 1a1b2fe2 | 2026-12-07 | 12 | 2 | 0 | 5/3/2 | 0 | T1 직원 설정 | 5/0/0 |
| d4d6236d | 2026-12-07 | 9 | 0 | 0 | 9/0/0 | 0 | T1 직원 설정 | 60/0/0 |
| 620964e3 | 2026-12-04 | 1 | 7 | 0 | 5/1/2 | 0 | 머리 · Customer chart | 7/0/2 |
| 17121e95 | 2026-12-03 | 3 | 1 | 0 | 1/3/0 | 0 | Customer chart | 34/5/4 |
| 40003b69 | 2026-12-02 | 0 | 2 | 0 | 0/0/0 | 0 | Customer chart | 7/0/0 |
| f574446e | 2026-12-02 | 4 | 2 | 0 | 3/2/0 | 0 | Customer chart | 35/0/0 |
| 46a43aae | 2026-12-02 | 12 | 3 | 0 | 7/0/0 | 0 | 머리 · 예약 상세 · 등록 창 · · Customer chart | 5/3/1 |
| c4b52263 | 2026-12-02 | 1 | 3 | 1 | 0/1/0 | 0 | Customer chart | 8/1/5 |
| 03262824 | 2026-12-02 | 12 | 6 | 1 | 4/3/0 | 0 | 차트 탭 저장(U-14 · · 쓰기 반영 대기(DAY-S · 토스트 · 예약 상세 · 등록 창 · · 연락처 번호 칸(DAY-S | 0/0/4 |
| b45ff96a | 2026-12-01 | 0 | 4 | 1 | 0/3/1 | 0 | Customer chart | 11/3/3 |
| 636a9a9f | 2026-12-01 | 0 | 2 | 0 | 0/0/0 | 0 | Customer chart | 18/10/14 |
| e8be606e | 2026-12-01 | 9 | 5 | 0 | 1/2/1 | 0 | Customer chart | 21/5/10 |
| 4249182e | 2026-12-01 | 2 | 2 | 1 | 0/1/0 | 0 | Customer chart | 5/0/4 |
| ec47ad61 | 2026-12-01 | 0 | 0 | 0 | 0/1/0 | 0 | Customer chart | 14/1/11 |
| 5bd497ff | 2026-12-01 | 2 | 6 | 2 | 1/2/0 | 0 | 예약 상세 · 등록 창 · · 연락처 번호 칸(DAY-S · 예약 상세 2 ~ 4판(U · 예약 상세 띄우기 진행(D | — |
| eeca5301 | 2026-12-01 | 6 | 3 | 1 | 4/1/0 | 0 | 예약 요청 스레드(DAY- · 시안 v9 대조 보강(1판 · 예약 상세 2 ~ 4판(U | 2/0/0 |
| 712eecd2 | 2026-11-30 | 10 | 12 | 0 | 3/4/0 | 3 | 토스트 · 예약 현황(DAY-SPEC · 예약 상세 · 등록 창 · · 연락처 번호 칸(DAY-S · 예약 요청 스레드(DAY- · 예약 상세 2 ~ 4판(U · | 5/2/5 |
| 7ed17b67 | 2026-11-30 | 8 | 3 | 0 | 3/1/0 | 1 | 머리 · 연락처 번호 칸(DAY-S · 예약 요청 스레드(DAY- · 에이전시 요청 페이지(DA · 고객 문진 웹(DAY-SP | 215/0/0 |
| 7af15621 | 2026-11-28 | 12 | 11 | 0 | 3/0/1 | 0 | G16 팝오버 · 예약 현황(DAY-SPEC · 예약 상세 · 등록 창 · · 예약 요청 스레드(DAY- · 시안 v9 대조 보강(1판 · 예약 상세 띄우기 진행 | 6/6/3 |
| 65506f35 | 2026-11-27 | 30 | 7 | 0 | 9/0/0 | 0 | 예약 현황(DAY-SPEC · 예약 상세 · 등록 창 · · 예약 요청 스레드(DAY- · 예약 상세 2 ~ 4판(U · Customer chart | 111/1/0 |
| 3543d8b2 | 2026-11-26 | 0 | 1 | 0 | 0/1/0 | 0 | 예약 상세 · 등록 창 · · 예약 상세 2 ~ 4판(U | 0/0/0 |
| 8fe0095a | 2026-11-26 | 5 | 3 | 0 | 2/1/0 | 0 | 머리 · 예약 상세 · 등록 창 · · 예약 상세 2 ~ 4판(U · 예약 상세 띄우기 진행(D · 고객 문진 웹(DAY-SP | 55/0/0 |
| cfb159e0 | 2026-11-26 | 1 | 6 | 1 | 0/2/0 | 0 | Customer chart | 24/4/9 |
| 387f1738 | 2026-11-26 | 5 | 6 | 0 | 0/1/0 | 0 | Customer chart | 23/9/12 |
| a3328f67 | 2026-11-26 | 2 | 6 | 0 | 0/2/0 | 0 | 차트 탭 저장(U-14 · · Customer chart | 88/24/24 |
| d03baacb | 2026-11-26 | 3 | 3 | 0 | 1/3/0 | 0 | 머리 · 판 다시 받기(SSE) — · G10 메모 「펼치기」 — | 11/2/0 |
| 55e60aa4 | 2026-11-24 | 70 | 10 | 6 | 26/0/0 | 0 | G16 팝오버 · 토스트 · 예약 현황(DAY-SPEC · 예약 상세 · 등록 창 · · 시안 v9 대조 보강(1판 · 예약 상세 2 ~ 4판(U | 235/3/2 |
| e76e27be | 2026-11-24 | 21 | 7 | 10 | 14/3/6 | 1 | 차트 탭 저장(U-14 · · 토스트 · G10 메모 「펼치기」 — · Customer chart · G3 툴팁 · 차트 자동 저장(U-14 | 21/1/0 |
| fed616a8 | 2026-11-24 | 43 | 2 | 0 | 20/0/2 | 0 | G3 툴팁 · Customer chart · 웹 원장 호출 OS 알림( | 308/1/0 |
| 4bf0b4a1 | 2026-11-24 | 73 | 2 | 0 | 18/1/0 | 1 | G3 툴팁 · 예약 현황(DAY-SPEC · G10 메모 「펼치기」 — | 135/1/0 |
| 5ece25ea | 2026-11-20 | 0 | 2 | 0 | 0/0/0 | 0 | 웹 원장 호출 OS 알림( | — |
| 9b1a4d99 | 2026-11-19 | 1 | 0 | 0 | 1/0/0 | 0 | 찾기(시술 완료 탭 E25 | — |
| 2c97d183 | 2026-11-19 | 9 | 3 | 0 | 4/1/1 | 0 | 머리 · 차트 자동 저장(U-14 | — |
| e7668cb2 | 2026-11-18 | 9 | 12 | 0 | 3/5/0 | 0 | 머리 · G3 툴팁 · G11 전체 선택 · G1 · 움직임(FLIP) — 시간 · G9 끌어서 순서(F19 · 판 다시 받기(SSE) — · G10 메모 「펼치 | — |
| d8ca0256 | 2026-11-18 | 9 | 7 | 1 | 8/6/2 | 0 | 머리 · G3 툴팁 · G16 팝오버 · G13 실시간 경과 · 판 다시 받기(SSE) — · 차트 자동 저장(U-14 · 토스트 · G10 메모 「펼치기」 —  | — |
| f36c5a1f | 2026-11-18 | 0 | 34 | 0 | 4/17/4 | 0 | 머리 · G3 툴팁 · G16 팝오버 · G11 전체 선택 · G1 · G13 실시간 경과 · G2 탭 · 움직임(FLIP) — 시간 · G9 끌어서 순서(F19 | 0/418/0 |
| a6aa4ba5 | 2026-11-17 | 0 | 0 | 0 | 0/1/0 | 0 | G10 메모 「펼치기」 — | 10/1/2 |
| 0c401726 | 2026-11-17 | 3 | 1 | 0 | 0/3/0 | 0 | G11 전체 선택 · G1 · 판 다시 받기(SSE) — · G10 메모 「펼치기」 — · 웹 원장 호출 OS 알림( | 6/2/1 |
| 0106654e | 2026-11-12 | 1 | 2 | 0 | 1/2/0 | 0 | 판 다시 받기(SSE) — · G10 메모 「펼치기」 — | 3/4/1 |
| 88210079 | 2026-11-11 | 2 | 3 | 0 | 0/3/0 | 0 | G16 팝오버 · 차트 자동 저장(U-14 · 조각이 들어올 때 · 처음 | 6/6/1 |

## 부록 E. 분석 스크립트 원문(scratchpad 에서 돌린 그대로)

모든 스크립트는 첫 인자로 `scripts/frontend`(espree · eslint-scope · postcss 가 깔린 곳)를 받는다. node ≥ 22.15. 대상 사본은 `git archive <sha> | tar -x` 로 만든다.

### analyze.mjs

```js
// usage: node analyze.mjs <scripts/frontend dir> <day.js> <outdir>
import { createRequire } from "node:module";
import { readFileSync, writeFileSync } from "node:fs";
const [tools, file, out] = process.argv.slice(2);
const req = createRequire(tools + "/package.json");
const espree = req("espree");
const eslintScope = req("eslint-scope");
const src = readFileSync(file, "utf8");
const lines = src.split("\n");
const ast = espree.parse(src, { ecmaVersion: "latest", sourceType: "script", loc: true, range: true, comment: true });
// parent pointers
(function walk(n, p) {
  if (!n || typeof n.type !== "string") return;
  n.parent = p;
  for (const k of Object.keys(n)) {
    if (k === "parent" || k === "loc" || k === "range") continue;
    const v = n[k];
    if (Array.isArray(v)) v.forEach((c) => c && typeof c.type === "string" && walk(c, n));
    else if (v && typeof v.type === "string") walk(v, n);
  }
})(ast, null);
const sm = eslintScope.analyze(ast, { ecmaVersion: 2024, sourceType: "script" });
const iife = ast.body[0].expression.callee;
const scope = sm.acquire(iife);
const body = iife.body.body;
const END = iife.loc.end.line;
// sections from header comments `  // ── `
const heads = [];
lines.forEach((l, i) => { if (i + 1 < END && /^  \/\/ ── /.test(l)) heads.push({ line: i + 1, title: l.replace(/^  \/\/ ── /, "").replace(/[─ ]+$/, "").slice(0, 60) }); });
// merge adjacent (<=2 lines)
const secs = [{ line: 63, title: "머리 — 런타임 · 공용 도우미" }];
for (const h of heads) { if (h.line - secs[secs.length - 1].line <= 2) continue; secs.push(h); }
secs.forEach((s, i) => { s.id = "S" + String(i).padStart(2, "0"); s.end = i + 1 < secs.length ? secs[i + 1].line - 1 : END; });
const secOf = (line) => { let r = secs[0]; for (const s of secs) if (s.line <= line) r = s; return r.id; };
// statement index by range
const stmtOf = (pos) => { let lo = 0, hi = body.length - 1; while (lo <= hi) { const m = (lo + hi) >> 1; const s = body[m]; if (pos < s.range[0]) hi = m - 1; else if (pos >= s.range[1]) lo = m + 1; else return m; } return -1; };
// declarations
const decls = [];
const byVar = new Map();
for (const v of scope.variables) {
  if (v.name === "arguments") continue;
  const d = v.defs[0];
  if (!d) continue;
  let kind = d.type === "FunctionName" ? "function" : d.type === "Variable" ? d.parent.kind : d.type;
  let init = "";
  if (d.type === "Variable") {
    const i = d.node.init;
    if (!i) init = "(none)";
    else if (/Function/.test(i.type)) init = "fn";
    else if (i.type === "NewExpression") init = "new " + (i.callee.name || "?");
    else if (i.type === "ObjectExpression") init = "object";
    else if (i.type === "ArrayExpression") init = "array";
    else if (i.type === "Literal" || i.type === "TemplateLiteral") init = "literal";
    else if (i.type === "CallExpression") init = "call " + src.slice(...i.callee.range).slice(0, 40);
    else init = i.type;
    if (d.node.id.type !== "Identifier") init += " (destructure)";
  }
  const line = d.name.loc.start.line;
  const si = stmtOf(d.name.range[0]);
  const st = body[si];
  const rec = { name: v.name, line, endLine: (d.type === "Variable" ? d.node : d.node).loc.end.line, kind, init, sec: secOf(line), stmt: si,
    reads: [], reassigns: [], mutates: [] };
  decls.push(rec); byVar.set(v, rec);
}
const declAtStmt = new Map(); // stmt index -> decl names (for VariableDeclaration/FunctionDeclaration)
for (const d of decls) { if (!declAtStmt.has(d.stmt)) declAtStmt.set(d.stmt, []); declAtStmt.get(d.stmt).push(d); }
const ownerOf = (id) => {
  const si = stmtOf(id.range[0]);
  const ds = declAtStmt.get(si);
  if (ds) { if (ds.length === 1) return ds[0].name; const d = ds.find((x) => { const n = body[si]; return true; });
    // multiple declarators: find declarator containing
    for (const decl of body[si].declarations || []) if (id.range[0] >= decl.range[0] && id.range[1] <= decl.range[1]) {
      const names = []; (function ids(p){ if(!p) return; if(p.type==="Identifier") names.push(p.name); else if(p.type==="ObjectPattern") p.properties.forEach(q=>ids(q.value||q.argument)); else if(p.type==="ArrayPattern") p.elements.forEach(ids); else if(p.type==="AssignmentPattern") ids(p.left); else if(p.type==="RestElement") ids(p.argument);})(decl.id); return names[0]; }
    return ds[0].name; }
  return "stmt@" + body[si].loc.start.line;
};
const MUT = new Set(["set","add","delete","clear","push","pop","shift","unshift","splice","sort","reverse","fill"]);
for (const [v, rec] of byVar) {
  for (const r of v.references) {
    const id = r.identifier;
    const owner = ownerOf(id);
    const site = { owner, sec: secOf(id.loc.start.line), line: id.loc.start.line };
    if (r.init) continue;
    if (r.isWrite()) rec.reassigns.push(site);
    if (r.isRead() || !r.isWrite()) {
      const p = id.parent;
      if (p && p.type === "MemberExpression" && p.object === id) {
        const pp = p.parent;
        const prop = p.computed ? null : p.property.name;
        if (pp && pp.type === "CallExpression" && pp.callee === p && MUT.has(prop)) { rec.mutates.push({ ...site, how: "." + prop + "()" }); continue; }
        if (pp && ((pp.type === "AssignmentExpression" && pp.left === p) || (pp.type === "UpdateExpression"))) { rec.mutates.push({ ...site, how: "." + (prop || "[]") + "=" }); continue; }
        if (pp && pp.type === "UnaryExpression" && pp.operator === "delete") { rec.mutates.push({ ...site, how: "delete ." + prop }); continue; }
      }
      if (r.isRead()) rec.reads.push(site);
    }
  }
}
// tail IIFEs and through refs
const tails = ast.body.slice(1).map((st) => { const fn = st.expression.callee; const sc = sm.acquire(fn);
  const thr = new Set(); for (const r of sc.through) thr.add(r.identifier.name); return { start: st.loc.start.line, end: st.loc.end.line, through: [...thr].sort(), vars: sc.variables.length - 1 }; });
const bigThrough = [...new Set(scope.through.map((r) => r.identifier.name))].sort();
// globals assigned (window.x = )
writeFileSync(out + "/decls.json", JSON.stringify({ secs, decls, tails, bigThrough, bodyLen: body.length,
  stmts: body.map((s, i) => ({ i, type: s.type + (s.kind ? ":" + s.kind : ""), line: s.loc.start.line, end: s.loc.end.line, sec: secOf(s.loc.start.line),
    text: src.slice(s.range[0], Math.min(s.range[1], s.range[0] + 90)).replace(/\s+/g, " ") })) }, null, 1));
console.log("sections", secs.length, "decls", decls.length, "body", body.length);
console.log("kinds", JSON.stringify(decls.reduce((a, d) => (a[d.kind] = (a[d.kind] || 0) + 1, a), {})));
console.log("tails", JSON.stringify(tails.map(t=>({s:t.start,e:t.end,vars:t.vars,through:t.through}))));
console.log("bigThrough", bigThrough.join(","));
```

### listeners.mjs

```js
import { createRequire } from "node:module";
import { readFileSync, writeFileSync } from "node:fs";
const [tools, file, out] = process.argv.slice(2);
const req = createRequire(tools + "/package.json");
const espree = req("espree");
const src = readFileSync(file, "utf8");
const ast = espree.parse(src, { ecmaVersion: "latest", sourceType: "script", loc: true, range: true });
const J = JSON.parse(readFileSync(out + "/decls.json", "utf8"));
const secOf = (line) => { if (line > 11916) { const t = J.tails.findIndex(t => line >= t.start && line <= t.end); return "T" + (t + 1); } let r = J.secs[0]; for (const s of J.secs) if (s.line <= line) r = s; return r.id; };
// map of top-level named functions/consts in all scopes (name -> node range) — simple: collect VariableDeclarator with fn init and FunctionDeclaration
const named = new Map();
const res = [];
function walk(n, parents) {
  if (!n || typeof n.type !== "string") return;
  if (n.type === "FunctionDeclaration" && n.id) named.set(n.id.name + "@" + n.loc.start.line, n);
  if (n.type === "VariableDeclarator" && n.id.type === "Identifier" && n.init && /Function/.test(n.init.type)) named.set(n.id.name + "@" + n.loc.start.line, n.init);
  if (n.type === "CallExpression" && n.callee.type === "MemberExpression") {
    const prop = n.callee.property.name;
    let target, type, handler, opts;
    if (prop === "addEventListener") { target = src.slice(...n.callee.object.range); [type, handler, opts] = n.arguments; }
    if (prop === "listen" && src.slice(...n.callee.object.range) === "runtime") { target = "runtime.listen→" + src.slice(...n.arguments[2].range); type = n.arguments[3]; handler = n.arguments[4]; opts = n.arguments[5]; }
    if (target) {
      const fnDepth = parents.filter(p => /Function/.test(p.type)).length; // 1 = directly in IIFE
      res.push({ line: n.loc.start.line, sec: secOf(n.loc.start.line), target, type: type?.type === "Literal" ? type.value : src.slice(...type.range),
        handlerNode: handler, handler: handler ? (/Function/.test(handler.type) ? "inline" : src.slice(...handler.range)) : "",
        opts: opts ? src.slice(...opts.range).replace(/\s+/g, " ") : "", loadTime: fnDepth === 1 });
    }
  }
  for (const k of Object.keys(n)) { if (k === "loc" || k === "range") continue; const v = n[k];
    if (Array.isArray(v)) v.forEach(c => walk(c, [...parents, n])); else if (v && typeof v.type === "string") walk(v, [...parents, n]); }
}
walk(ast, []);
const fnByName = (name, line) => { let best = null; for (const [k, v] of named) { const [nm, l] = k.split("@"); if (nm === name && +l <= line && (!best || +l > best[0])) best = [+l, v]; } return best?.[1]; };
for (const r of res) {
  let body = r.handlerNode && /Function/.test(r.handlerNode.type) ? r.handlerNode : r.handlerNode?.type === "Identifier" ? fnByName(r.handler, r.line + 100000) : null;
  if (r.handlerNode?.type === "Identifier") { // nearest preceding definition
    let best=null; for (const [k,v] of named){const [nm,l]=k.split("@"); if(nm===r.handler && (!best || Math.abs(+l-r.line)<Math.abs(best[0]-r.line))) best=[+l,v];} body = best?.[1]; }
  const t = body ? src.slice(...body.range) : "";
  r.stop = /stopPropagation\(\)/.test(t); r.stopImm = /stopImmediatePropagation/.test(t); r.prevent = /preventDefault\(\)/.test(t); r.checksPrevented = /defaultPrevented/.test(t);
  r.handlerLines = body ? body.loc.end.line - body.loc.start.line + 1 : 0;
  delete r.handlerNode;
}
writeFileSync(out + "/listeners.json", JSON.stringify(res, null, 1));
const glob = res.filter(r => /^(document|window|document\.body|document\.documentElement)$/.test(r.target));
console.log("all addEventListener/listen calls", res.length, "on document/window/body/html", glob.length, "loadTime(top-level)", glob.filter(r => r.loadTime).length);
const tgt = {}; res.forEach(r => tgt[r.target.replace(/runtime\.listen→.*/, "runtime.listen")] = (tgt[r.target.replace(/runtime\.listen→.*/, "runtime.listen")] || 0) + 1); console.log(JSON.stringify(tgt));
// by type
const byType = {}; glob.forEach(r => { (byType[r.type] ||= []).push(r.sec + (r.loadTime ? "" : "*") + (r.opts ? "(" + r.opts + ")" : "") + (r.stop ? "!stop" : "") + (r.stopImm ? "!imm" : "") + (r.prevent ? "!pd" : "") + (r.checksPrevented ? "?dp" : "")); });
for (const [k, v] of Object.entries(byType).sort((a, b) => b[1].length - a[1].length)) console.log(k.padEnd(28), v.length, v.join(" "));
```

### css.mjs

```js
import { createRequire } from "node:module";
import { readFileSync, writeFileSync } from "node:fs";
const [tools, file, out] = process.argv.slice(2);
const req = createRequire(tools + "/package.json");
const postcss = req("postcss");
const src = readFileSync(file, "utf8");
const root = postcss.parse(src);
const fam = (cls) => {
  const m = cls.match(/^(day-(?:res|ag|q|rq|settings|rs|hb|dp|room|card|chart|pop|tip|tab|toast|login|kit|rail|header|memo|btn|input|check|modal|empty|proc|bar|avatar|badge|chip|sort|late|photo|opt)|cc|ms|day)/);
  return m ? m[1] : cls.split("-")[0];
};
const classesOf = (sel) => [...sel.matchAll(/\.([A-Za-z_][\w-]*)/g)].map((m) => m[1]);
const rules = []; // leaf rules
root.walkRules((r) => { if (r.parent.type === "atrule" && /keyframes/.test(r.parent.name)) return;
  const cls = classesOf(r.selector); const fams = [...new Set(cls.map(fam))];
  rules.push({ line: r.source.start.line, end: r.source.end.line, sel: r.selector.replace(/\s+/g, " "), fams, decls: r.nodes.filter(n => n.type === "decl").length }); });
// prefix counts (rule contains a class beginning with prefix)
const P = [".day-res-", ".day-res", ".day-ag", ".day-q", ".day-rq", ".day-settings", ".day-rs", ".day-hb", ".cc-", ".day-dp", ".day-login", ".day-kit"];
const lines = src.split("\n");
for (const p of P) {
  const ruleCnt = rules.filter((r) => r.sel.includes(p)).length;
  const firstCnt = rules.filter((r) => r.sel.trim().startsWith(p)).length;
  const grepCnt = lines.filter((l) => l.startsWith(p)).length;
  console.log(`prefix ${p} rules-containing=${ruleCnt} rules-starting=${firstCnt} grep^=${grepCnt}`);
}
// top-level nodes → family runs
const tops = root.nodes.map((n) => { let fams = {};
  const add = (r) => { const cls = classesOf(r.selector); const f = cls.length ? fam(cls[0]) : "(element)"; fams[f] = (fams[f] || 0) + 1; };
  if (n.type === "rule") add(n); else if (n.type === "atrule") { if (/keyframes/.test(n.name)) fams["@keyframes"] = 1; else n.walkRules((r) => { if (!(r.parent.type === "atrule" && /keyframes/.test(r.parent.name))) add(r); }); if (!Object.keys(fams).length) fams["@" + n.name] = 1; } else fams["(" + n.type + ")"] = 1;
  const top = Object.entries(fams).sort((a, b) => b[1] - a[1])[0][0];
  return { line: n.source?.start.line, end: n.source?.end.line, type: n.type, fam: top }; });
const runs = []; for (const t of tops) { if (t.type === "comment") continue; const last = runs[runs.length - 1]; if (last && last.fam === t.fam) { last.end = t.end; last.n++; } else runs.push({ fam: t.fam, line: t.line, end: t.end, n: 1 }); }
writeFileSync(out + "/css-rules.json", JSON.stringify({ rules, tops, runs }, null, 1));
console.log("leaf rules", rules.length, "top nodes", root.nodes.length, "runs", runs.length);
// family totals
const ft = {}; for (const r of rules) { const f = r.fams[0] || "(element)"; ft[f] = ft[f] || { n: 0 }; ft[f].n++; }
console.log(JSON.stringify(Object.entries(ft).sort((a, b) => b[1].n - a[1].n).map(([k, v]) => k + ":" + v.n)));
// cross-family selectors
const cross = {}; for (const r of rules) if (r.fams.length > 1) { const k = r.fams.join("+"); cross[k] = (cross[k] || 0) + 1; }
console.log("cross-family rules", Object.values(cross).reduce((a, b) => a + b, 0), JSON.stringify(Object.entries(cross).sort((a, b) => b[1] - a[1]).slice(0, 40)));
```

### modmap.mjs

```js
// usage: node modmap.mjs <workdir(decls.json·listeners.json·css-rules.json)> <day.js> <app.css> <out module-map.json>
import { readFileSync, writeFileSync } from "node:fs";
const [W, JS, CSS, OUT] = process.argv.slice(2);
const J = JSON.parse(readFileSync(W + "/decls.json", "utf8"));
const L = JSON.parse(readFileSync(W + "/listeners.json", "utf8"));
const jsLines = readFileSync(JS, "utf8").split("\n"); const TOTAL = jsLines.length - (jsLines.at(-1) === "" ? 1 : 0);
// 모듈 후보 배정표 — 최상위 문장의 시작 줄 기준(구획 머리 주석 줄 · 코디 조사 기준). 이름은 후보일 뿐이다.
const RULES = [[64, "entry"], [70, "runtime"], [303, "payment-return"], [452, "request-progress"], [491, "dom-helpers"],
  [497, "ui/tip"], [562, "ui/pop"], [754, "ui/checks"], [790, "ui/elapsed"], [922, "ui/tabs"], [943, "ui/motion"], [1009, "ui/sort"],
  [1127, "board/doctor-call"], [1182, "board/refresh"], [1600, "board/card-pick"], [1620, "board/search"], [1696, "board/chart-save"], [2061, "board/write-pending"],
  [2236, "ui/clear"], [2242, "ui/toast"], [2292, "res/board"], [2981, "res/detail"], [3365, "shared/phone"], [3578, "res/request"], [4904, "res/detail-v9"],
  [5052, "res/detail-stages"], [5625, "mount"], [6058, "customer-chart"], [7627, "questionnaire"], [8918, "agency"], [11605, "notify"], [11715, "mount"],
  [11753, "res/display-link"], [11846, "boot"]];
const modOf = (line) => { let m = RULES[0][1]; for (const [l, n] of RULES) if (l <= line) m = n; return m; };
const group = (m) => m.split("/")[0];
// 엔트리: 코어 최상위 문장마다 1개(주석 · 빈 줄은 다음 문장에 붙인다)
const stmts = J.stmts; const entries = [];
entries.push({ id: "wrapper-open", name: null, kind: "wrapper", line_start: 1, line_end: 63, code_start: 63, module: "entry", note: "파일 머리 주석 + 코어 IIFE 여는 줄 `(() => {`" });
const declByStmt = {}; for (const d of J.decls) (declByStmt[d.stmt] ||= []).push(d);
let prev = 63;
for (const s of stmts) {
  const ds = declByStmt[s.i] || [];
  const e = { id: ds.length ? ds.map(d => d.name).join(",") : `stmt@${s.line}`, name: ds.length ? ds[0].name : null,
    kind: ds.length ? (ds[0].kind === "function" ? "function" : ds[0].kind + (ds[0].init ? ":" + ds[0].init.split(" ")[0] : "")) : s.type.replace("Statement", "").toLowerCase(),
    line_start: prev + 1, line_end: s.end, code_start: s.line, module: modOf(s.line), reads: [], writes: [], mutates: [] };
  if (!ds.length) e.summary = s.text.slice(0, 80);
  entries.push(e); prev = s.end;
}
entries.push({ id: "wrapper-close", name: null, kind: "wrapper", line_start: prev + 1, line_end: 11916, code_start: 11916, module: "boot", note: "코어 IIFE 닫는 줄 `})();`" });
// 꼬리 IIFE 3개
const tailNames = ["staff-settings", "room-settings", "hospital-board"];
J.tails.forEach((t, i) => { entries.push({ id: "iife:" + tailNames[i], name: null, kind: "iife", line_start: (i === 0 ? 11917 : entries.at(-1).line_end + 1), line_end: t.end, code_start: t.start, module: tailNames[i], reads: [], writes: [], mutates: [], globals: t.through, note: "독립 IIFE — 코어 이름 참조 0(scope through = 브라우저 전역만)" }); });
if (entries.at(-1).line_end < TOTAL) entries.at(-1).line_end = TOTAL;
// reads/writes — 코어 선언을 쓰는 자리(소유 엔트리 = 그 자리를 담은 최상위 문장)
const entryByOwner = new Map(); for (const e of entries) { if (e.name) for (const n of e.id.split(",")) entryByOwner.set(n, e); if (!e.name && e.code_start) entryByOwner.set("stmt@" + e.code_start, e); }
for (const d of J.decls) {
  for (const [list, key] of [[d.reads, "reads"], [d.reassigns, "writes"], [d.mutates, "mutates"]]) for (const u of list) {
    const e = entryByOwner.get(u.owner); if (!e) { console.error("no owner", u.owner); continue; }
    if (e.name === d.name && key === "reads") continue; // 재귀
    if (!e[key].includes(d.name)) e[key].push(d.name);
  }
}
// 리스너 붙이기(최상위에서 거는 것)
for (const l of L) { if (l.line > 11916) continue; const e = entries.find(x => x.line_start <= l.line && l.line <= x.line_end && x.kind !== "wrapper"); if (!e) continue;
  (e.listeners ||= []).push({ line: l.line, target: l.target, event: l.type, capture: /^true$|capture: *true/.test(l.opts || ""), load_time: l.loadTime, stops: [l.stop && "stopPropagation", l.stopImm && "stopImmediatePropagation", l.prevent && "preventDefault", l.checksPrevented && "reads defaultPrevented"].filter(Boolean) }); }
// 줄 합계 검증
let covered = 0, okChain = true; entries.forEach((e, i) => { covered += e.line_end - e.line_start + 1; if (i && e.line_start !== entries[i - 1].line_end + 1) okChain = false; });
// 모듈 표
const mods = {}; for (const e of entries) { const m = (mods[e.module] ||= { name: e.module, group: group(e.module), entries: 0, decls: 0, lets: 0, lines: 0, ranges: [], out: new Set(), in: new Set() });
  m.entries++; if (e.name) m.decls += e.id.split(",").length; if (/^let/.test(e.kind)) m.lets++; m.lines += e.line_end - e.line_start + 1;
  const r = m.ranges.at(-1); if (r && r[1] + 1 === e.line_start) r[1] = e.line_end; else m.ranges.push([e.line_start, e.line_end]); }
const ownerMod = new Map(); for (const e of entries) if (e.name) for (const n of e.id.split(",")) ownerMod.set(n, e.module);
const edges = {}; // a>b : names
for (const e of entries) for (const k of ["reads", "writes", "mutates"]) for (const n of e[k] || []) { const tm = ownerMod.get(n); if (!tm || tm === e.module) continue; const key = e.module + ">" + tm; (edges[key] ||= new Set()).add(n); mods[e.module].out.add(n); mods[tm].in.add(n); }
// 꼬리 IIFE · startAgency · startQuestionnaire 같은 모양 요약
const chunk = (n) => entries.find(e => e.name === n);
// css
const C = JSON.parse(readFileSync(W + "/css-rules.json", "utf8")); const cssLines = readFileSync(CSS, "utf8").split("\n"); const CT = cssLines.length - (cssLines.at(-1) === "" ? 1 : 0);
const CSSR = [[1, 25, "app.css(진입 — @import tailwind · @config · @source · @font-face)"], [26, 260, "tokens.css"], [261, 2693, "base · 공용 부품(G1 셸 ~ 모달 확장 · 차트 · 사진)"], [2694, 2893, "kit.css(견본 페이지 /kit)"], [2894, 3086, "login.css"],
  [3087, 4176, "res/board.css(예약 현황)"], [4177, 6987, "customer-chart.css(cc-* 1)"], [6988, 7854, "res/detail.css(예약 상세)"], [7855, 8331, "res/book.css(예약 등록 · 변경 창)"], [8332, 8455, "res/display-link.css(예약 상세 띄우기 진행)"],
  [8456, 9070, "questionnaire.css(/q)"], [9071, 9785, "res/request.css(예약 요청 스레드)"], [9786, 10936, "agency.css(/agency)"], [10937, 11218, "customer-chart.css(cc-* 2 · 카탈로그)"], [11219, 11638, "settings/staff.css(설정 · 직원)"],
  [11639, 12034, "settings/rooms.css(시술실 관리)"], [12035, CT, "hospital-board.css(원내 현황)"]];
const famCount = (a, b) => { const f = {}; for (const r of C.rules) if (r.line >= a && r.line <= b) { const k = r.fams[0] || "(element)"; f[k] = (f[k] || 0) + 1; } return Object.fromEntries(Object.entries(f).sort((x, y) => y[1] - x[1]).slice(0, 6)); };
const cssSections = CSSR.map(([a, b, f]) => ({ line_start: a, line_end: b, file_candidate: f, rules: C.rules.filter(r => r.line >= a && r.line <= b).length, families: famCount(a, b) }));
const cssCovered = cssSections.reduce((s, x) => s + x.line_end - x.line_start + 1, 0);
const out = {
  meta: { repo: "MediSolveAIDev/CENTURION_DAY", ref: "origin/dev", sha: "1a3741e8eb4005e9b79c925ba92ec6b732ae31c3", js: "backend/day/static/day.js", css: "backend/day/styles/app.css",
    generated: "2026-12-11", status: "후보(결정 아님) — 모듈 이름 · 경계는 코디네이터 · 사용자가 정한다",
    regenerate: "research-front-map.md 부록 E 의 명령(analyze.mjs → listeners.mjs → css.mjs → modmap.mjs)", line_rule: "각 엔트리 = 최상위 문장 1개 + 그 앞 주석 · 빈 줄. 전체 줄이 빠짐없이 한 엔트리에 속한다" },
  checks: { js_total_lines: TOTAL, js_covered_lines: covered, js_contiguous: okChain, js_entries: entries.length, core_decls: J.decls.length,
    core_decls_in_entries: entries.reduce((s, e) => s + (e.name ? e.id.split(",").length : 0), 0), css_total_lines: CT, css_covered_lines: cssCovered },
  modules: Object.values(mods).map(m => ({ name: m.name, group: m.group, lines: m.lines, entries: m.entries, decls: m.decls, lets: m.lets, ranges: m.ranges, borrows: [...m.out].sort(), lends: [...m.in].sort() })),
  edges: Object.fromEntries(Object.entries(edges).map(([k, v]) => [k, [...v].sort()])),
  entries, css: { file: "backend/day/styles/app.css", sections: cssSections },
};
writeFileSync(OUT, JSON.stringify(out, null, 1) + "\n");
console.log(JSON.stringify(out.checks));
console.log("| 모듈 후보 | 묶음 | 줄 | 선언 | let | 빌려 쓰는 이름 | 빌려 주는 이름 | 줄 범위 |");
for (const m of out.modules) console.log(`| ${m.name} | ${m.group} | ${m.lines} | ${m.decls} | ${m.lets} | ${m.borrows.length} | ${m.lends.length} | ${m.ranges.map(r => r.join("–")).join(", ")} |`);
for (const s of cssSections) console.log(`css | ${s.line_start}–${s.line_end} | ${s.file_candidate} | ${s.rules} | ${JSON.stringify(s.families)}`);
```

### hand.mjs

```js
// usage: node hand.mjs <module-map.json> <decls.json> — 순환 · 공유 가변 상태 · 등록 순서 · 읽는 순간 실행 자리
import { readFileSync, writeFileSync } from "node:fs";
const M = JSON.parse(readFileSync(process.argv[2], "utf8")); const J = JSON.parse(readFileSync(process.argv[3], "utf8"));
const E = M.entries; const mods = M.modules.map(m => m.name);
const ownerMod = new Map(); for (const e of E) if (e.name) for (const n of e.id.split(",")) ownerMod.set(n, e.module);
// 1) SCC
const adj = {}; for (const k of Object.keys(M.edges)) { const [a, b] = k.split(">"); (adj[a] ||= new Set()).add(b); }
let idx = 0; const st = [], on = new Set(), ix = {}, low = {}, sccs = [];
const sc = (v) => { ix[v] = low[v] = idx++; st.push(v); on.add(v); for (const w of adj[v] || []) { if (ix[w] === undefined) { sc(w); low[v] = Math.min(low[v], low[w]); } else if (on.has(w)) low[v] = Math.min(low[v], ix[w]); }
  if (low[v] === ix[v]) { const c = []; let w; do { w = st.pop(); on.delete(w); c.push(w); } while (w !== v); if (c.length > 1) sccs.push(c); } };
for (const m of mods) if (ix[m] === undefined) sc(m);
console.log("SCC(순환 묶음):", JSON.stringify(sccs));
const pairs = []; for (const k of Object.keys(M.edges)) { const [a, b] = k.split(">"); if (a < b && M.edges[b + ">" + a]) pairs.push(`${a} ⇄ ${b} (${M.edges[k].join(",")} | ${M.edges[b + ">" + a].join(",")})`); }
console.log("서로 부르는 쌍", pairs.length); pairs.forEach(p => console.log("  ", p));
// 2) 공유 가변 상태
console.log("\n가변 상태(다른 모듈이 다시 쓰거나 바꾸는 것 · 또는 let 을 다른 모듈이 읽는 것)");
const shared = [];
for (const d of J.decls) { const home = ownerMod.get(d.name); const isLet = d.kind === "let"; const mutable = isLet || /new (Map|Set|WeakMap|WeakSet)|object|array/.test(d.init);
  if (!mutable) continue;
  const site = (u) => E.find(e => e.line_start <= u.line && u.line <= e.line_end)?.module;
  const wr = [...new Set(d.reassigns.map(site))].filter(m => m !== home), mu = [...new Set(d.mutates.map(site))].filter(m => m !== home), rd = [...new Set(d.reads.map(site))].filter(m => m !== home);
  if (wr.length || mu.length || (isLet && rd.length)) shared.push({ name: d.name, line: d.line, kind: d.kind, init: d.init, home, writes_from: wr, mutates_from: mu, reads_from: rd, hand: wr.length > 0 }); }
shared.forEach(s => console.log(`  ${s.hand ? "✋" : "  "} ${s.name}@${s.line} ${s.kind} ${s.init} home=${s.home} write←[${s.writes_from}] mutate←[${s.mutates_from}] read←[${s.reads_from}]`));
console.log("lets total", J.decls.filter(d => d.kind === "let").length, "| let 을 다른 모듈이 재대입:", shared.filter(s => s.hand).length, "| 다른 모듈이 내용만 바꿈:", shared.filter(s => !s.hand && s.mutates_from.length).length, "| let 을 다른 모듈이 읽기만:", shared.filter(s => !s.hand && !s.mutates_from.length).length);
// 3) 등록 순서 — 지금 순서 vs 모듈별로 모아 첫 등장 순서대로 평가했을 때
const ls = []; for (const e of E) for (const l of e.listeners || []) if (l.load_time && /^(document|window)$/.test(l.target)) ls.push({ ...l, module: e.module });
const firstSeen = []; for (const e of E) if (!firstSeen.includes(e.module)) firstSeen.push(e.module);
const reordered = [...ls].sort((a, b) => firstSeen.indexOf(a.module) - firstSeen.indexOf(b.module) || a.line - b.line);
const key = (l) => l.target + "|" + l.event + "|" + (l.capture ? "cap" : "bub");
const changed = {}; for (const k of new Set(ls.map(key))) { const a = ls.filter(l => key(l) === k).map(l => l.line).join(), b = reordered.filter(l => key(l) === k).map(l => l.line).join(); if (a !== b) changed[k] = { now: ls.filter(l => key(l) === k).map(l => l.module + "@" + l.line), grouped: reordered.filter(l => key(l) === k).map(l => l.module + "@" + l.line) }; }
console.log("\n읽는 순간 거는 document/window 리스너", ls.length, "| 모듈별로 모으면 순서가 바뀌는 (대상|이벤트|단계)", Object.keys(changed).length);
for (const [k, v] of Object.entries(changed)) console.log("  ", k, "\n     now:", v.now.join(" "), "\n     grp:", v.grouped.join(" "));
// 4) 읽는 순간 실행되는 문장이 다른 모듈 이름을 부르는 자리(평가 순서 의존)
console.log("\n읽는 순간 실행 문장(리스너 등록 제외 · 함수 정의 제외)");
for (const e of E) { if (["function", "wrapper", "iife"].includes(e.kind) || /:fn$/.test(e.kind)) continue; const isListen = (e.summary || "").match(/^(document|window)\.addEventListener/); if (isListen) continue;
  const foreign = [...(e.reads || [])].filter(n => ownerMod.get(n) && ownerMod.get(n) !== e.module);
  if (e.name && !/call|new|\(none\)|literal|object|array|Identifier|Member|Binary|Logical|Conditional|Template|Arrow/.test(e.kind)) continue;
  if (/:(literal|object|array|Literal|new)/.test(e.kind) && !foreign.length) continue;
  console.log(`  ${e.code_start} ${e.module} ${e.kind} ${e.id.slice(0, 40)} ${e.summary ? e.summary.slice(0, 60) : ""} foreign=[${foreign}]`); }
writeFileSync(process.argv[2].replace(/module-map\.json$/, "hand.json"), JSON.stringify({ sccs, pairs, shared, changed }, null, 1));
```

### range.mjs

```js
import { readFileSync } from "node:fs";
const J = JSON.parse(readFileSync(process.argv[2] + "/decls.json", "utf8"));
const [a, b] = process.argv[3].split("-").map(Number);
const inR = (l) => l >= a && l <= b;
const borrowed = {}, lent = {};
for (const d of J.decls) {
  const uses = [...d.reads.map(u=>({...u,k:"r"})), ...d.reassigns.map(u=>({...u,k:"w"})), ...d.mutates.map(u=>({...u,k:"m"}))];
  if (!inR(d.line)) { const u = uses.filter(u => inR(u.line)); if (u.length) borrowed[d.name] = `${d.sec}:${d.line} ${d.kind} ${d.init} ×${u.length} ${[...new Set(u.map(x=>x.k))].join("")}`; }
  else { const u = uses.filter(u => !inR(u.line)); if (u.length) lent[d.name] = `${d.line} ×${u.length} from ${[...new Set(u.map(x=>x.line))].join(",")}`; }
}
console.log("RANGE", a, b, "borrowed", Object.keys(borrowed).length); for (const [k, v] of Object.entries(borrowed)) console.log("  <", k, v);
console.log("lent", Object.keys(lent).length); for (const [k, v] of Object.entries(lent)) console.log("  >", k, v);
```

### secmatrix.mjs

```js
import { readFileSync, writeFileSync } from "node:fs";
const J = JSON.parse(readFileSync(process.argv[2] + "/decls.json", "utf8"));
const { secs, decls, stmts } = J;
const sid = Object.fromEntries(secs.map(s => [s.id, s]));
const declBySec = {}; decls.forEach(d => (declBySec[d.sec] ||= []).push(d));
const out = {}; const inn = {}; const outNames = {}; const inNames = {}; const pair = {};
for (const d of decls) for (const u of [...d.reads, ...d.reassigns, ...d.mutates]) {
  if (u.sec === d.sec) continue;
  out[u.sec] = (out[u.sec] || 0) + 1; inn[d.sec] = (inn[d.sec] || 0) + 1;
  (outNames[u.sec] ||= new Set()).add(d.name); (inNames[d.sec] ||= new Set()).add(d.name);
  const k = u.sec + ">" + d.sec; (pair[k] ||= new Set()).add(d.name);
}
let rows = [];
for (const s of secs) {
  const st = stmts.filter(x => x.sec === s.id);
  const lst = st.filter(x => /Expression|If/.test(x.type)).length;
  rows.push({ id: s.id, line: s.line, end: s.end, lines: s.end - s.line + 1, decls: (declBySec[s.id] || []).length, lets: (declBySec[s.id] || []).filter(d => d.kind === "let").length, exprStmts: lst,
    outNames: outNames[s.id]?.size || 0, outRefs: out[s.id] || 0, inNames: inNames[s.id]?.size || 0, inRefs: inn[s.id] || 0, title: s.title });
}
console.log("| id | 줄 | 줄 수 | 선언 | let | 최상위 실행문 | 나가는 이름/참조 | 들어오는 이름/참조 | 제목 |");
for (const r of rows) console.log(`| ${r.id} | ${r.line}–${r.end} | ${r.lines} | ${r.decls} | ${r.lets} | ${r.exprStmts} | ${r.outNames}/${r.outRefs} | ${r.inNames}/${r.inRefs} | ${r.title} |`);
console.log("TOTAL decls", rows.reduce((a, r) => a + r.decls, 0), "lines", rows.reduce((a,r)=>a+r.lines,0), "stmts", stmts.length);
writeFileSync(process.argv[2] + "/pairs.json", JSON.stringify(Object.fromEntries(Object.entries(pair).map(([k, v]) => [k, [...v]])), null, 1));
// top pairs
const P = Object.entries(pair).map(([k, v]) => [k, v.size]).sort((a, b) => b[1] - a[1]);
console.log(P.slice(0, 60).map(([k, n]) => k + ":" + n).join("  "));
```

### churn-js.mjs

```js
// usage: node churn-js.mjs <tools> <repo> <ref> <since>  — 최근 커밋의 day.js 변경을 최상위 단위로 분류
import { createRequire } from "node:module"; import { execFileSync } from "node:child_process"; import { writeFileSync } from "node:fs";
const [tools, repo, ref, since, out] = process.argv.slice(2);
const espree = createRequire(tools + "/package.json")("espree");
const git = (...a) => execFileSync("git", ["-C", repo, ...a], { encoding: "utf8", maxBuffer: 1 << 28 });
const P = "backend/day/static/day.js";
const commits = git("log", "--no-merges", `--since=${since}`, "--format=%H %cs %s", ref, "--", P).trim().split("\n").map(l => { const [h, d, ...s] = l.split(" "); return { h, d, s: s.join(" ") }; });
const TAIL = ["T1 직원 설정", "T2 시술실 관리", "T3 원내 현황"];
function units(src) {
  const ast = espree.parse(src, { ecmaVersion: "latest", sourceType: "script", range: true, loc: true });
  const lines = src.split("\n"); const res = new Map();
  ast.body.forEach((st, ti) => {
    const fn = st.expression?.callee; if (!fn || !/Function/.test(fn.type)) { res.set(`top:${ti}`, { text: src.slice(...st.range), sec: "top", idx: ti }); return; }
    const heads = []; if (ti === 0) lines.forEach((l, i) => { if (/^  \/\/ ── /.test(l)) heads.push([i + 1, l.replace(/^  \/\/ ── /, "").slice(0, 14)]); });
    const anonSeen = {};
    fn.body.body.forEach((s, i) => {
      let name = s.type === "FunctionDeclaration" ? s.id.name : s.type === "VariableDeclaration" ? s.declarations.map(d => d.id.name || "{}").join(",") : null;
      const text = src.slice(...s.range);
      if (!name) { const k = text.replace(/\s+/g, " ").slice(0, 70); anonSeen[k] = (anonSeen[k] || 0) + 1; name = "anon:" + k + "#" + anonSeen[k]; }
      let sec = ti === 0 ? "머리" : TAIL[ti - 1] || "tail" + ti; if (ti === 0) for (const [l, t] of heads) if (l <= s.loc.start.line) sec = t;
      res.set(`${ti}:${name}`, { text, sec, idx: i, lines: s.loc.end.line - s.loc.start.line + 1 });
    });
  });
  return res;
}
function lis(a) { const t = []; for (const x of a) { let lo = 0, hi = t.length; while (lo < hi) { const m = (lo + hi) >> 1; if (t[m] < x) lo = m + 1; else hi = m; } t[lo] = x; } return t.length; }
const rows = []; const bySec = {};
for (const c of commits) {
  let before, after; try { after = units(git("show", `${c.h}:${P}`)); } catch (e) { rows.push({ ...c, err: "parse-after" }); continue; }
  try { before = units(git("show", `${c.h}^:${P}`)); } catch (e) { before = new Map(); }
  let add = 0, del = 0, mod = 0, addAnon = 0, modAnon = 0, delAnon = 0; const secs = new Set();
  for (const [k, u] of after) { const b = before.get(k); const anon = k.includes(":anon:");
    if (!b) { anon ? addAnon++ : add++; secs.add(u.sec); } else if (b.text !== u.text) { anon ? modAnon++ : mod++; secs.add(u.sec); } }
  for (const [k, u] of before) if (!after.has(k)) { k.includes(":anon:") ? delAnon++ : del++; secs.add(u.sec); }
  const common = [...after.keys()].filter(k => before.has(k) && !k.startsWith("top"));
  const order = common.map(k => before.get(k).idx + (k.split(":")[0] * 100000));
  const moved = common.length - lis(order);
  for (const s of secs) bySec[s] = (bySec[s] || 0) + 1;
  rows.push({ h: c.h.slice(0, 8), d: c.d, s: c.s.slice(0, 50), add, mod, del, addAnon, modAnon, delAnon, moved, secs: [...secs] });
}
writeFileSync(out, JSON.stringify({ rows, bySec }, null, 1));
const sum = (k) => rows.reduce((a, r) => a + (r[k] || 0), 0);
console.log("commits", rows.length, "errors", rows.filter(r => r.err).length);
console.log("named: add", sum("add"), "mod", sum("mod"), "del", sum("del"), "| anon: add", sum("addAnon"), "mod", sum("modAnon"), "del", sum("delAnon"), "| moved", sum("moved"));
console.log("commits adding ≥1 new named decl:", rows.filter(r => r.add > 0).length, "| only modifying existing:", rows.filter(r => !r.add && !r.addAnon && (r.mod || r.modAnon)).length);
console.log("sections touched (commit count):", JSON.stringify(Object.entries(bySec).sort((a, b) => b[1] - a[1])));
```

### churn-css.mjs

```js
// usage: node churn-css.mjs <tools> <repo> <ref> <since> <out> — app.css 변경을 규칙(선택자) 단위로 분류
import { createRequire } from "node:module"; import { execFileSync } from "node:child_process"; import { writeFileSync } from "node:fs";
const [tools, repo, ref, since, out] = process.argv.slice(2);
const postcss = createRequire(tools + "/package.json")("postcss");
const git = (...a) => execFileSync("git", ["-C", repo, ...a], { encoding: "utf8", maxBuffer: 1 << 28 });
const P = "backend/day/styles/app.css";
const commits = git("log", "--no-merges", `--since=${since}`, "--format=%H %cs %s", ref, "--", P).trim().split("\n").map(l => { const [h, d, ...s] = l.split(" "); return { h, d, s: s.join(" ") }; });
const fam = (sel) => { const m = sel.match(/\.((?:day-(?:res|ag|q|rq|settings|rs|hb|login|kit)|cc)(?=[-_])|day|ms)/); return m ? m[1] : "(other)"; };
function rules(src) { const root = postcss.parse(src); const m = new Map(); let i = 0; const seen = {};
  root.walkRules((r) => { const ctx = r.parent.type === "atrule" ? "@" + r.parent.name + " " + r.parent.params + " " : ""; let k = ctx + r.selector.replace(/\s+/g, " "); seen[k] = (seen[k] || 0) + 1; k += "#" + seen[k]; m.set(k, { text: r.toString(), idx: i++, fam: fam(r.selector) }); }); return m; }
function lis(a) { const t = []; for (const x of a) { let lo = 0, hi = t.length; while (lo < hi) { const mm = (lo + hi) >> 1; if (t[mm] < x) lo = mm + 1; else hi = mm; } t[lo] = x; } return t.length; }
const rows = []; const byFam = {};
for (const c of commits) { const a = rules(git("show", `${c.h}:${P}`)); let b; try { b = rules(git("show", `${c.h}^:${P}`)); } catch { b = new Map(); }
  let add = 0, mod = 0, del = 0; const fams = new Set();
  for (const [k, u] of a) { const o = b.get(k); if (!o) { add++; fams.add(u.fam); } else if (o.text !== u.text) { mod++; fams.add(u.fam); } }
  for (const [k, u] of b) if (!a.has(k)) { del++; fams.add(u.fam); }
  const common = [...a.keys()].filter(k => b.has(k)); const moved = common.length - lis(common.map(k => b.get(k).idx));
  for (const f of fams) byFam[f] = (byFam[f] || 0) + 1;
  rows.push({ h: c.h.slice(0, 8), d: c.d, add, mod, del, moved, fams: [...fams] }); }
writeFileSync(out, JSON.stringify({ rows, byFam }, null, 1));
const s = (k) => rows.reduce((x, r) => x + r[k], 0);
console.log("commits", rows.length, "rules add", s("add"), "mod", s("mod"), "del", s("del"), "moved", s("moved"), "| commits with add>0", rows.filter(r => r.add).length, "only-mod", rows.filter(r => !r.add && r.mod).length, "with moved>0", rows.filter(r => r.moved).length);
console.log("families touched (commit count)", JSON.stringify(Object.entries(byFam).sort((a, b) => b[1] - a[1])));
```

### cssbuild.mjs

```js
// usage: node cssbuild.mjs <tools dir> <styles dir> <entry.css> <out.css>  — build.mjs 와 같은 처리(배너 제외)
import { createRequire } from "node:module"; import { readFile, writeFile } from "node:fs/promises"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [tools, here, entry, out] = process.argv.slice(2);
const fromTools = createRequire(path.join(path.resolve(tools), "package.json"));
const postcss = (await import(pathToFileURL(fromTools.resolve("postcss")).href)).default;
const tailwind = (await import(pathToFileURL(fromTools.resolve("@tailwindcss/postcss")).href)).default;
const twDir = path.dirname(fromTools.resolve("tailwindcss/package.json"));
const input = path.join(here, entry);
const source = (await readFile(input, "utf8")).replace('@import "tailwindcss/theme.css"', `@import "${path.join(twDir, "theme.css")}"`).replace('@import "tailwindcss/utilities.css"', `@import "${path.join(twDir, "utilities.css")}"`);
const result = await postcss([tailwind({ base: path.resolve(here, "..") })]).process(source, { from: input, to: out });
await writeFile(out, result.css); console.log(out, result.css.length);
```

### csslayers.mjs

```js
import { createRequire } from "node:module"; import { readFileSync } from "node:fs";
const req = createRequire(process.argv[2] + "/package.json"); const postcss = req("postcss");
const css = readFileSync(process.argv[3], "utf8"); const root = postcss.parse(css);
const out = {}; for (const n of root.nodes) { const k = n.type === "atrule" ? "@" + n.name + " " + (n.name === "layer" ? n.params : "") : n.type; const s = n.toString().length; out[k] = (out[k] || 0) + s; }
console.log(JSON.stringify(out, null, 1), "total", css.length, Buffer.byteLength(css));
```

### sizes.mjs

```js
import { readFileSync } from "node:fs";
import zlib from "node:zlib";
for (const f of process.argv.slice(2)) {
  const b = readFileSync(f);
  const gz = zlib.gzipSync(b, { level: 9 }).length, gz6 = zlib.gzipSync(b, { level: 6 }).length;
  const br = zlib.brotliCompressSync(b, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 11 } }).length;
  const br5 = zlib.brotliCompressSync(b, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 5 } }).length;
  console.log(`| ${f.split("/").slice(-1)[0]} | ${b.length} | ${gz6} | ${gz} | ${br5} | ${br} |`);
}
```

### q4class.mjs

```js
// usage: node q4class.mjs <q4-all.txt> — 이름에 묶인 줄을 읽는 방식별로 분류(휴리스틱 + 파일별 규칙)
import { readFileSync, writeFileSync } from "node:fs";
const rows = readFileSync(process.argv[2], "utf8").trim().split("\n").map(l => { const m = l.match(/^([^:]+):(\d+):(.*)$/); return { file: m[1], line: +m[2], text: m[3] }; });
const OV = {
 "backend/tests/day/web/test_kit.py:128":["서버로 GET(정적 서빙)","그대로"], "backend/tests/day/web/test_kit.py:129":["서버로 GET(정적 서빙)","그대로"],
 "backend/tests/architecture/test_web_rules.py:115":["정적 JS 규칙 시험(파일 목록)","그대로(이름 유지) · 소스 모듈에도 걸지 정할 것"],
 "backend/tests/day/web/test_board_page_board_controller.py:88":["판 해시 시험","그대로 · 파일 늘면 같이"], "backend/tests/day/web/test_board_page_board_controller.py:91":["판 해시 시험","그대로 · 파일 늘면 같이"], "backend/tests/day/web/test_board_page_board_controller.py:93":["판 해시 시험","그대로 · 파일 늘면 같이"],
 "backend/tests/day/web/test_board_room_view_page.py:297":["JS 시험 파일 경로(node 실행)","그대로"],
 "backend/tests/deploy/test_check_workflow.py:19":["CI 명령 검사","JS 빌드 단계 추가 시 같이"],
 "scripts/devtools/checking.py:91":["검사 명령(npm run check)","JS 빌드 검사 추가 자리"],
 "scripts/devtools/verification_browser.py:193":["bombadil 스크립트 경로","그대로"], "scripts/devtools/verification_properties.py:29":["bombadil 도구 경로","그대로"], "scripts/devtools/verification_properties.py:330":["bombadil 스크립트 경로","그대로"], "scripts/devtools/verification_properties.py:337":["bombadil 스크립트 경로","그대로"],
 "scripts/devtools/verification_cases.py:134":["검증 사본 node_modules 연결","그대로"],
 "scripts/frontend/package.json:9":["빌드 명령(CSS)","JS 빌드 추가 자리"], "scripts/frontend/package.json:10":["검사 명령(재현 · lint · format · test)","JS 재현 검사 추가 자리"],
};
const C = (r) => { if (OV[r.file+":"+r.line]) return OV[r.file+":"+r.line]; const f = r.file, t = r.text.trim();
  if (/\.(md)$/.test(f) || f === "AGENTS.md" || f === "README.md") return ["문서", "그대로(뜻 갱신)"];
  if (/^app\//.test(f)) return ["주석(Flutter)", "그대로(뜻 갱신)"];
  if (/LICENSE/.test(f)) return ["라이선스 문구", "그대로"];
  if (f === "backend/day/static/day.js") return ["주석(day.js 자신)", "옮길 때 같이"];
  if (f === "backend/day/styles/app.css") { if (/@source/.test(t)) return ["Tailwind @source(스캔 경로)", "깨짐/뜻 달라짐 — 소스 모듈 경로로"]; if (/@config|@import/.test(t)) return ["CSS 빌드 지시", "그대로(진입 파일에 남김)"]; return ["주석(app.css)", "그대로"]; }
  if (f === "backend/day/styles/build.mjs") { if (/app\.css"|"\.\.\/static\/day\.css"|input|output/.test(t) && !/^\/\//.test(t)) return ["빌드 입출력 경로", "CSS 를 나누면 해시 대상 바뀜"]; return ["주석(build.mjs)", "그대로"]; }
  if (f === "backend/day/styles/tailwind.config.mjs") return ["주석(tailwind 설정)", "그대로"];
  if (/^backend\/day\/templates\//.test(f)) { if (/<script|<link/.test(t)) return ["템플릿 싣기(경로)", "그대로(출력 이름 유지 시) · 페이지별 번들이면 바뀜"]; if (/asset_v\(\)/.test(t)) return ["판 표시(asset_v)", "그대로(ASSET_NAMES 따라)"]; return ["주석(템플릿)", "그대로(뜻 갱신)"]; }
  if (/^scripts\/frontend\/tests\/fixtures\//.test(f)) { if (/<script|<link/.test(t)) return ["고정본 HTML 싣기", "그대로"]; return ["고정본 HTML 주석", "그대로"]; }
  if (f === "scripts/frontend/tests/production.mjs") return ["이름으로 잘라 vm 실행", "생성물이면 그대로(읽을 수 있는 번들 238/238) · 줄이면 깨짐"];
  if (/^scripts\/frontend\/tests\//.test(f)) { if (/readFileSync|new URL\(|\["htmx\.min\.js", "day\.js"\]|STATIC/.test(t)) return ["jsdom 통째 실행(경로)", "생성물이면 그대로"]; return ["주석(JS 시험)", "그대로"]; }
  if (f === "scripts/frontend/package.json") return ["lint · format 대상 경로", "깨짐/뜻 달라짐 — 소스 모듈로"];
  if (f === "scripts/frontend/eslint.config.mjs") return ["lint 규칙 대상(files 글롭)", "깨짐/뜻 달라짐 — 소스 모듈로 · sourceType module"];
  if (/^scripts\/frontend\//.test(f)) return ["도구 주석/설정", "확인"];
  if (/^scripts\/devtools\//.test(f)) { if (/read_bytes|get_bytes/.test(t)) return ["바이트 비교(서버 정적 = 파일)", "그대로(생성물 커밋 시)"]; return ["돌연변이 시험(글자 치환)", "깨짐 — 소스 모듈 글자 + 다시 빌드"]; }
  if (/^scripts\/build-css\.sh|^scripts\/setup-local\.sh/.test(f)) return ["빌드/설치 스크립트", "JS 빌드 추가 자리"];
  if (f === "backend/day/web.py") { if (/ASSET_NAMES =|STATIC_DIR =|STATIC_PATH =|globals/.test(t)) return ["정적 경로 · 판 해시 정의", "그대로(이름 유지) · 파일 늘면 ASSET_NAMES"]; if (/stat\(|read_bytes|for name in/.test(t)) return ["판 해시 계산", "그대로"]; return ["주석/docstring(web.py)", "그대로"]; }
  if (/^backend\/day\/(main|public)\.py/.test(f)) { if (/StaticFiles|import/.test(t)) return ["정적 파일 마운트", "그대로"]; return ["docstring", "그대로"]; }
  if (/^backend\/day\//.test(f)) return ["주석/docstring(서버)", "그대로(뜻 갱신)"];
  if (/^backend\/tests\//.test(f)) {
    if (/client\.get\(f?"\/static|client\.get\("\/static/.test(t)) return ["서버로 GET(정적 서빙)", "그대로"];
    if (/src="\/static\/day\\\.js/.test(t)) return ["렌더 HTML 정규식(script src)", "그대로(이름 유지 시)"];
    if (/ASSET_NAMES|STATIC_DIR|utime|write_text\("changed"\)/.test(t)) return ["판 해시 시험", "그대로 · 파일 늘면 같이"];
    if (/hashlib|sha256/.test(t)) return ["원본 지문(app.css 해시)", "CSS 를 나누면 깨짐"];
    if (/read_text|read_bytes|files\.append|"day\.js",|"day\.css",|for name in \(/.test(t) && !/^\s*#/.test(r.text) && !/"""/.test(t)) {
      if (/app\.css/.test(t)) return ["app.css 글자 읽기(정규식 · 포함)", "CSS 를 나누면 깨짐(파일 하나 가정)"];
      if (/day\.css/.test(t)) return ["day.css 글자 읽기(생성물)", "그대로"];
      if (/ALLOWED_SCRIPTS/.test(t)) return ["허용 스크립트 목록", "그대로(이름 유지) · 늘면 같이"];
      return ["day.js 글자 읽기(정규식 · 포함)", "뜻 달라짐 — 생성물을 읽음(ro 3 · es 12 실패)"]; }
    if (/ALLOWED_SCRIPTS|parametrize/.test(t)) return ["허용 스크립트 목록", "그대로(이름 유지) · 늘면 같이"];
    if (/js = LOADER/.test(t)) return ["day.js 경로를 node 로 넘김(함수 실행)", "생성물이면 그대로"];
    return ["주석/docstring(시험)", "그대로(뜻 갱신)"]; }
  if (/^\.github\//.test(f)) return ["CI", "확인"];
  return ["기타", "확인"]; };
const out = rows.map(r => ({ ...r, kind: C(r)[0], effect: C(r)[1] }));
writeFileSync(process.argv[2].replace(".txt", ".class.json"), JSON.stringify(out, null, 1));
const byKind = {}; for (const r of out) { const k = r.kind + " → " + r.effect; (byKind[k] ||= { n: 0, files: new Set() }); byKind[k].n++; byKind[k].files.add(r.file); }
let tot = 0; for (const [k, v] of Object.entries(byKind).sort((a, b) => b[1].n - a[1].n)) { tot += v.n; console.log(`| ${k.split(" → ")[0]} | ${v.n} | ${v.files.size} | ${k.split(" → ")[1]} |`); }
console.log("TOTAL", tot, "rows", rows.length, "files", new Set(rows.map(r => r.file)).size);
```

### pageuse2.mjs

```js
// usage: node pageuse.mjs <backend/day> <module-map.json> <css-rules.json> — 페이지 가족별로 템플릿 data-* · class 와 모듈 코드 · CSS 접두어를 맞대어 쓰는 몫을 근사
import { readFileSync, readdirSync } from "node:fs";
const [DAY, MAP, CSSJ] = process.argv.slice(2);
const M = JSON.parse(readFileSync(MAP, "utf8")); const C = JSON.parse(readFileSync(CSSJ, "utf8"));
const js = readFileSync(DAY + "/static/day.js", "utf8").split("\n");
const T = DAY + "/templates"; const parts = readdirSync(T + "/partials");
const fam = { "로그인": ["login.html", /^login_/], "시술 현황판": ["board.html", /^board_/], "예약 현황": ["reservations.html", /^reservations_/], "고객": ["customers.html", /^customer/], "고객 등록": ["customer_registration.html", /^customer_registration/],
  "설정·직원": ["staff_settings.html", /^staff_settings_/], "설정·시술실": ["room_settings.html", /^room_settings_/], "원내 현황": ["hospital_board.html", /^hospital_board_/], "문진 /q": ["questionnaire.html", /^$/], "에이전시 /agency": ["agency.html", /^$/], "/kit": ["kit.html", /^kit_/] };
const attrs = (s) => new Set([...s.matchAll(/\bdata-[a-z0-9-]+/g)].map(m => m[0]).filter(a => !["data-product"].includes(a)));
const classes = (s) => new Set([...s.matchAll(/class="([^"]+)"/g)].flatMap(m => m[1].split(/\s+/)).filter(c => /^[a-z]/.test(c) && !c.includes("{")));
const base = readFileSync(T + "/base.html", "utf8");
const modAttrs = {}; for (const m of M.modules) { let text = ""; for (const [a, b] of m.ranges) text += js.slice(a - 1, b).join("\n"); modAttrs[m.name] = attrs(text); }
const cnt = {}; for (const m of M.modules) for (const a of modAttrs[m.name]) cnt[a] = (cnt[a] || 0) + 1;
for (const m of M.modules) modAttrs[m.name] = new Set([...modAttrs[m.name]].filter(a => cnt[a] === 1));
const always = new Set(["entry", "runtime", "dom-helpers", "request-progress", "mount", "boot", "notify", "ui/toast", "payment-return"]);
const total = M.modules.reduce((s, m) => s + m.lines, 0);
const pfx = (c) => { const m = c.match(/^(day-(?:res|ag|q|rq|settings|rs|hb|login|kit)(?=[-_])|cc(?=-)|day|ms)/); return m ? m[1] : null; };
const cssByPfx = {}; for (const r of C.rules) { const f = r.fams[0] || "(element)"; const k = /^day-(res|ag|q|rq|settings|rs|hb|login|kit)$/.test(f) || f === "cc" ? f : "공용(day-* · 요소 · is-*)"; cssByPfx[k] = (cssByPfx[k] || 0) + 1; }
console.log("CSS 규칙 수(접두어):", JSON.stringify(cssByPfx));
for (const [name, [page, re]] of Object.entries(fam)) {
  let text = base + readFileSync(T + "/" + page, "utf8"); for (const p of parts) if (re.source !== "^$" && re.test(p)) text += readFileSync(T + "/partials/" + p, "utf8");
  const A = attrs(text); const used = []; let lines = 0;
  for (const m of M.modules) { const hit = [...modAttrs[m.name]].filter(a => A.has(a)); if (always.has(m.name) || hit.length) { used.push(m.name); lines += m.lines; } }
  const cls = classes(text); const p = new Set([...cls].map(pfx).filter(Boolean));
  const cssUsed = Object.entries(cssByPfx).filter(([k]) => k.startsWith("공용") || p.has(k)).reduce((s, [, v]) => s + v, 0);
  console.log(`| ${name} | ${used.length} | ${lines} | ${(100 * lines / total).toFixed(0)}% | ${[...p].filter(x => x !== "day" && x !== "ms").join(",")} | ${cssUsed} | ${used.filter(u => !always.has(u)).join(", ")} |`);
}
```

### cdp.mjs

```js
// usage: node cdp.mjs <chrome-headless-shell> <url> <runs> [replacement day.js] — 한 브라우저 · 한 탭 · GET 만
import { spawn } from "node:child_process"; import { readFileSync, mkdtempSync } from "node:fs"; import { tmpdir } from "node:os"; import path from "node:path";
const [bin, url, runs = "5", repl] = process.argv.slice(2);
const port = 39000 + Math.floor(Math.random() * 900);
const prof = mkdtempSync(path.join(process.env.SPX || tmpdir(), "prof-"));
const ch = spawn(bin, [`--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, "--no-first-run", "--disable-extensions", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let targets; for (let i = 0; i < 50; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(200); } }
const page = targets.find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const pending = new Map(); const listeners = [];
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && pending.has(d.id)) { pending.get(d.id)(d); pending.delete(d.id); } else listeners.forEach((f) => f(d)); };
const send = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
await send("Page.enable"); await send("Performance.enable"); await send("Network.enable"); await send("Network.setCacheDisabled", { cacheDisabled: true });
const body = repl ? Buffer.from(readFileSync(repl)).toString("base64") : null;
if (repl) { await send("Fetch.enable", { patterns: [{ urlPattern: "*/static/day.js*" }] });
  listeners.push(async (d) => { if (d.method === "Fetch.requestPaused") await send("Fetch.fulfillRequest", { requestId: d.params.requestId, responseCode: 200, responseHeaders: [{ name: "Content-Type", value: "text/javascript; charset=utf-8" }], body }); }); }
const res = []; process.on("exit", () => ch.kill());
for (let i = 0; i < +runs; i++) {
  const loaded = new Promise((r) => { const f = (d) => { if (d.method === "Page.loadEventFired") { listeners.splice(listeners.indexOf(f), 1); r(); } }; listeners.push(f); });
  await send("Page.navigate", { url }); await loaded; await sleep(1500);
  const m = Object.fromEntries((await send("Performance.getMetrics")).result.metrics.map((x) => [x.name, x.value]));
  const ev = await send("Runtime.evaluate", { expression: `JSON.stringify(performance.getEntriesByType("resource").map(e=>({n:e.name.split("/").pop().split("?")[0],t:e.transferSize,b:e.encodedBodySize,d:Math.round(e.duration)})).concat([{nav:Math.round((performance.getEntriesByType("navigation")[0]||{}).domContentLoadedEventEnd), load: Math.round((performance.getEntriesByType("navigation")[0]||{}).loadEventEnd)}]))`, returnByValue: true }); if (false) { console.error(JSON.stringify(ev).slice(0,500)); }
  res.push({ script_ms: Math.round(m.ScriptDuration * 1000), task_ms: Math.round(m.TaskDuration * 1000), layout_ms: Math.round(m.LayoutDuration * 1000), heap_mb: +(m.JSHeapUsedSize / 1048576).toFixed(1), listeners: m.JSEventListeners, entries: JSON.parse(ev.result.result.value) });
}
ws.close(); ch.kill();
const med = (k) => { const a = res.map((r) => r[k]).sort((x, y) => x - y); return a[Math.floor(a.length / 2)]; };
console.log(JSON.stringify({ url, repl: repl ? path.basename(repl) : null, runs: res.length, median: { script_ms: med("script_ms"), task_ms: med("task_ms"), layout_ms: med("layout_ms"), heap_mb: med("heap_mb"), listeners: med("listeners") }, all_script: res.map((r) => r.script_ms), resources: res[0].entries }));
```

### run-variant.sh

```js
#!/bin/bash
# usage: run-variant.sh <bundle.js> <label>  — 각 변형을 자기 사본에서 시험한다
SP=/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-clownfish/140704c5-b729-4ee8-a8e2-aaa5130b4db7/scratchpad
D=$SP/tb-$2; rm -rf $D; mkdir -p $D
git -C /Users/kknaks/git/CENTURION_DAY archive 1a3741e8 backend/day scripts/frontend | tar -x -C $D
ln -sfn $SP/day-src/scripts/frontend/node_modules $D/scripts/frontend/node_modules
cp "$1" $D/backend/day/static/day.js
cd $D/scripts/frontend && /opt/homebrew/bin/node --test --test-concurrency=2 --test-reporter=tap tests/*.test.mjs > $SP/work/test-$2.tap 2>&1
echo "$2: $(grep -E '^# (tests|pass|fail)' $SP/work/test-$2.tap | tr '\n' ' ')"
```

### JS 시험별 production() 이름 목록

```sh
cd scripts/frontend/tests; for f in *.test.mjs; do echo "$f: $(grep -oE 'production\(\s*"[^"]+"' $f | sed -E 's/production\(\s*"//;s/"$//' | sort -u | tr '
' ',')"; done
```
