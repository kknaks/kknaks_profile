
# 재개 노트 — day-front-refactor (day)

**지금**: PR #369 머지됨(dev `e10ee459` · Create a merge commit) · 태그 `front-monolith-last` = `c8100058` push · dev 배포 성공 · 실측 통과(생성물 해시 = git · 상태 정상 · KOS 401 0건) · QA 끝(리팩토링 기인 콘솔 오류 0 · FAIL 0 · A/B 대조 · 설정 2화면은 데모 계정 403 으로 못 봄) · **로컬 스택 내림** · 워커 터미널 0.
**다음**: 사용자 확인 대기 — dev 에서 로그인 화면(특히 QA 가 못 본 직원 설정 · 시술실 관리: 끌기 · 저장 안 하고 나가기) + 안내문을 taewoo 에게. 확인되면 마감: `archive-work.sh day day-front-refactor --dry-run` → SUMMARY(회고 — 전체를 덮는다: 병렬 시험 부하 사고 · 영수증 시험 · names.js 순서 · git 이 생성물에 섞는 것 · 단계별 머지 → PR 하나로 뒤집힘) → 개념 소화 → 프로필 PR. 아카이브 전 `git status --ignored`(워크트리의 `deploy/*.env` 는 canonical 사본 — 지워져도 됨 · `.local/checks` 증거는 버려도 됨). prod 배포는 사용자 지시 때만.

세팅: `scripts/new-work.sh day day-front-refactor` · 설정 SSOT `config/projects/day.json`
코디handle: `term_18fe1d70-c899-4706-b269-267df35fb1f1` · Run `run_a2842a03c2f6`(끊기면 `orca orchestration run-use --id run_a2842a03c2f6`)

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디 · researcher: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish`(브랜치 `kknaksss/clownfish`)
- 코드(CENTURION_DAY): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`(브랜치 `kknaksss/day-front-refactor` · base origin/dev `1a3741e8`). 단계마다 PR → dev 머지 뒤 같은 워크트리를 dev 최신으로 올려 이어 쓴다.

## 1. 지금

- [!] 사용자 확인 대기 — dev 화면(직원 설정 · 시술실 관리 포함) · taewoo 안내 · prod 는 지시 때
- [ ] 마감(회고 · 개념 · 아카이브 · 프로필 PR)
- [ ] 후속 후보(이 작업 밖): 페이지별 번들 재측정 · 글꼴 범위 분할 · 에이전시 2,699줄(함수 하나) · `/kit` 화면 글자 · QA 참고(1024 폭 가로 넘침 — 기존 여부 미확인) · `/q/<토큰>` 404(기존)
- [!] **형식 검증 영수증**: `scripts/devtools/verification_*.py` 와 `source-map.json` 이 적은 파일은 한 글자도 못 바꾼다(`test_verification_sync`). 돌연변이는 생성물 글자를 바꾼다 → **생성물의 들여쓰기 · 글자를 끝까지 지키는 쪽**으로 설계(모듈은 내어쓰고 Rollup `indent: "  "` 로 되돌리는 안 — 3단계 워커가 재 본다). 못 지키면 형식 검증 재실행(verify-day-chart 스킬)이 필요 — 사용자 판단.
- [!] **git 은 통짜 `day.js` 의 작은 수정을 생성물 `day.js` 에 충돌 없이 섞는다**(5단계 발견 1 · 예행에서 실제로 자동 머지됨). ⓐ PR 머지 버튼 직전에 dev 가 「다시 돌린 뒤」 안 움직였는지 꼭 확인(`git merge-base --is-ancestor origin/dev origin/kknaksss/day-front-refactor`) — 움직였으면 절차 1~6 다시 ⓑ PR 뒤 통짜를 고친 브랜치가 그냥 머지되면 생성물만 바뀐 채 들어올 수 있다 — `scripts/check.sh`(`build-js --check`) · pytest JS 지문 시험이 잡지만 `skip-ci` + 로컬 검사 생략이면 못 막는다 → 사용자 · 다른 개발자에게 알릴 것.
- [!] 마지막 PR 전: ⓪ 범위 밖 주석 · 화면 글자의 `styles/app.css` 언급 처리 결정(`ui.html:1` · `kit_page.html:19`(화면 글자) · `app/lib/ui/theme.dart:1` · `reservation_table.dart:14,37,50`) · `split-front` 를 PR 에 남길지(갈라진 브랜치 살리는 데 쓸 수 있음: 브랜치를 리팩토링 직전 dev 로 올린 뒤 그 통짜에 다시 돌리는 방식) ① 최신 dev 통짜에 `split-front.sh` 다시 돌림 ② 「이 변경 전에 갈라진 브랜치」 복구 절차를 모듈 상태에서 다시 정하고 실제로 돌려 봄(2단계 워커 발견 2) ③ 리눅스 · node 22.15 에서 `--check` 바이트 확인(검수 「확인 안 됨」) ④ 사용자에게 먼저 알림
- [ ] 1단계 규칙 개정(`AGENTS.md` · `docs/development/` — 코드 레포 문서라 frontend 워커 몫 · mediness 스펙은 안 고친다)
- [ ] 2단계 틀(번들러 · 소스 폴더 · 시험 경로 · `--check`) → 3단계 독립 3개 → 4단계 공개 2개 → 5단계 코어 → 브라우저 무게(줄이기 · 페이지별 번들 · 압축)
- [!] **rebase 대비가 설계의 중심**: 2단계(틀)에서 번들 틀과 함께 「지도대로 옮기는 스크립트」 · 「지도에 없는 새 이름이 있으면 멈추고 목록을 내는 검사」 · 「옮기기 전후 동작 같음 검증」을 만든다. 손이 필요한 자리(공유 `let` · 등록 순서)는 작은 커밋으로 따로 쌓는다.
  `day-room-memo-fix1` 은 12-11 마감(prod `095fb54a`) — 2단계 워크트리는 그 뒤 dev 최신에서.
- [!] 각 단계 닫기 = 로컬 `scripts/check.sh` 전체 통과 → PR `skip-ci` 라벨 → dev 머지 → **dev 실제 화면 확인**. prod 는 사용자 지시 때만.

## 1-1. 4단계 설계 메모(코디 · 3단계 워커 실측 바탕 — 검수 의견 받아 확정)

- 목표: **생성물 글자를 지킨다**(파이썬 들여쓰기 정규식 · 돌연변이 글자 · 형식 검증 영수증을 안 건드리기 위해).
- 길: 코어 IIFE 몸을 모듈 최상위로 내리며 2칸 내어쓰기(템플릿 문자열 안은 빼고 — 실측: 2877~2881 다섯 줄) + Rollup `output.indent: "  "` → 코어 몸 11,848줄 글자 같음(실측).
- 걸리는 것: ① 머리 문서 주석 62줄(들여써짐 → 따로 둘 자리) ② `data-day-mounted` 가드(모듈 최상위 `return` 불가 → Rollup `output.intro` 로 래퍼 안 맨 앞 안) ③ `"use strict"`(코어만 엄격 · 꼬리 비엄격 → 한 스코프면 `output.strict` 하나로 정해야 함) ④ 꼬리 3개(IIFE 로 두면 2칸 밀림 1,670줄 · 벗기면 이름 겹침 `drag`(코어∩시술실) · `leaveAction`(직원∩시술실) → Rollup 이 `$1` 로 바꿈).
- 생성물이 달라지는 자리는 「목록으로 설명되는 차이」만 허용하고 대조 스크립트로 증명한다.
- 3단계 검수 §6 실측: ⓐ 꼬리 3개는 엄격 모드로 가도 뜻이 안 바뀜(블록 안 함수 선언 · 선언 없는 대입 · `this` · `arguments` 0건) ⓑ **`output.intro` 로 가드를 맨 앞에 두면 코어의 `"use strict"` 가 지시문이 아니게 돼 조용히 꺼진다** → `output.strict: true`(래퍼 맨 앞) + 원본 지시문 제거, 또는 intro = `"use strict";` + 가드 ⓒ 이름이 겹치면 Rollup 은 **앞 모듈(코어)** 쪽을 `$1` 로 바꾼다 → 꼬리 쪽 이름(`drag` · `leaveAction`)을 바꾸는 것이 전제(스크립트 변환으로 · 생성물에서 꼬리의 그 이름만 달라짐) ⓓ 안 머리 순서 검사 필요.

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-11 | 프론트 전체 리팩토링을 한다 — **동작은 안 바꾼다**(버그 · 개선 발견은 기록만) | 사용자 |
| 2026-12-11 | 방식 B — 소스는 ES 모듈 · 번들러가 묶는다. 일반 스크립트 여러 개 + 전역 이름공간(A) · 브라우저 직접 ES 모듈(C)은 안 쓴다 | 사용자 「B로 갈건데」 |
| 2026-12-11 | 목표 둘 — 개발 무게 + 브라우저 무게 | 사용자 「양쪽다」 |
| 2026-12-11 | 코디가 계획 · 발주 · 검수 · 머지를 쥐고 마감까지. 코드는 전부 워커 | 사용자 「전체를 관장해서 마감까지」 |
| 2026-12-11 | ~~한 브랜치로 몰지 않는다 — 단계마다 PR 을 내 dev 에 바로 머지~~ → **12-11 뒤집음**: 2~5단계는 브랜치 `kknaksss/day-front-refactor` 에 커밋 · 푸시만 하고 **끝에 PR 하나**. 마지막에 최신 dev 의 `day.js` · `app.css` 에 옮기는 스크립트를 다시 돌려 맞춘다. PR 올리기 전에 사용자에게 먼저 알린다. 1단계(#368)는 이미 dev 에 있음 — 그대로 | 사용자 「2단계부터는 커밋푸쉬만 하고 한번에 pr」 · dev 배포를 몰랐음 · 다른 작업과 충돌 걱정 |
| 2026-12-11 | mediness 제품 스펙은 안 고친다(화면 동작 불변) — 규칙은 코드 레포 `AGENTS.md` · `docs/development/` 에만 | 코디 기본값(통보함 · 이의 없음) |
| 2026-12-11 | 메디킷(`medikit.js` · `medikit.css` · preset)은 안 건드린다 — 센추리온 origin/main `d6c6508e` 와 차이 0줄 | 코디 실측 |
| 2026-12-11 | 워커는 전부 opus | 사용자 규칙(11-18) |
| 2026-12-11 | **충돌은 피하지 않고 대비한다** — dev 는 계속 바뀐다(taewoo · 사용자 본인도 새 페이지 작업 중). 다른 개발자에게 멈춤 · 조율을 요구하지 않는다. 리팩토링을 「지도(`module-map.json`) + 다시 돌릴 수 있는 스크립트」로 만들어, rebase = 최신 dev 의 `day.js` · `app.css` 에 다시 돌리기 | 사용자 「어차피 한번은 해야 · 리베이스 대비하라」 |
| 2026-12-11 | **묻지 않고 마감까지 간다** — 단계 사이 승인 질문 금지(위험 · 되돌리기 어려운 것만: prod 배포는 사용자 지시 때) | 사용자 「다 끝내라고 했는데」 |
| 2026-12-11 | 압축 · 캐시는 **앱에서**(Caddy 안 건드림) — plan.md §1-11 을 바꿈. 앞단은 dev · prod 공용 · 128m · 12-10 메모리 장애 | 코디(배포 구조 확인) |
| 2026-12-11 | 전체 검사는 코디가 `scratchpad/gentle_check.py` 로 — `checking.py` 의 frontend 걸음만 풀어 JS 시험을 `--test-concurrency=2` 로(나머지는 원본 그대로 · `--workers 2`). `npm run check` 는 동시 실행 제한을 못 건다 | 코디(부하) |
| 2026-12-11 | 생성물 자리 · 이름은 `static/day.js` 그대로 · 옛 방식 수정은 소스맵으로 소스에 되돌려 붙이는 도구로 살린다(2단계 산출물) | 코디(rebase 대비) |
| 2026-12-11 | PR 머지 = 일반 머지(최근 dev 관례 #364 ~ #367) · `skip-ci` 라벨 | 관례 |
| 2026-12-11 | 4단계: 모듈은 서로 직접 import 하지 않고 **이름 모음 `names.js` 에서만** 가져온다 — Rollup 이 의존 순서로 모듈을 늘어놓아 리스너 등록 순서(162개 · 순서 의존 6곳)가 바뀌는 것을 막는다. `names.js` 줄 순서 = 실행 순서 = 통짜 순서 | 코디(설계) — 워커가 실험으로 확인 |
| 2026-12-11 | 4단계에서 허용하는 동작 차이는 하나: `data-day-mounted` 가드가 꼬리 3개까지 덮음(두 번 실행될 때만 다름) | 코디 |
| 2026-12-11 | 다른 모듈이 대입하는 `let` 17개 = 선언 모듈에 setter · 호출로 바꿔 씀(스크립트 변환) — 생성물이 그 26자리 + setter 17개만 달라짐 | plan §1-7 |
| 2026-12-11 | 글꼴 나누기는 뒤로 — 장기 캐시로 재전송부터 없앤다 | 코디 |
| 2026-12-11 | 워커의 시험 · 빌드는 한 번에 하나 · 동시 실행 2개 이하 · 코디가 부하를 직접 본다 | 병렬 시험 세 벌로 메모리 17GB · load 50(사용자 발견) |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| (없음 — 워커 터미널 전부 닫음) | | | | | |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- 리포트: `research-front-map.md`(1,936줄 · 분석 스크립트 원문 부록 E) · 지도 `module-map.json`(616엔트리 · 모듈 후보 36)
- 계획: `plan.md`
- 1단계: `be-stage1-report.md` · 검수 `review-stage1-report.md`(WARN 4 → 전부 반영) · 지시 `be-instructions-02.md` · 전체 검사 4411 passed · JS 238/238(415초 · 워커 2)
- 1단계(옛 줄): `be-stage1-report.md`(web.py `StaticAssets` · 압축본 메모리 213,553B · `check.sh` 병렬 방식 = `--workers N`)

## 5. 이력 (최신이 위)

- `2026-12-11` QA 완료(Playwright headless · 쓰기 요청 abort 0건 · 통짜 기준선으로 A/B · 로그인 · agency · 현황판 · 차트 모달 · 원내 현황 픽셀 차이 0) → 스택 내림.
- `2026-12-11` 사용자 「dev 배포 해도 될듯 · 안내문 줘」 → 머지 직전 dev 확인 → #369 머지 → 태그 → dev 배포 성공 · 실측. 안내문 전달.
- `2026-12-11` 사용자 「PR 올리고 검사 · QA 발주 — 로그인하고 로그아웃하면 되잖아」 → PR #369 · x86_64 리눅스 컨테이너 `--check` 통과(JS · CSS · split 관문) · 로컬 스택(canonical 의 `local.env` · `kos-demo.env` 사본 · `--migrate` → `seed-demo --kos-demo` → `--kos-demo --scheduler`) · QA 발주. 스택 시작이 두 번 막힘 = 코디의 curl 이 11040 을 TIME_WAIT 로 묶음(시작 스크립트가 bind 로 포트를 확인) — 기다렸다 시작.
- `2026-12-11` 5단계 반영(W1~W4 · W6 · 몸 지문 `output-sha256` — pytest 가 섞인 상태를 잡음 실측) → 전체 검사 통과 → 커밋 `d307a2c9` 푸시. 워커 터미널 0. 사용자에게 PR 전 결정 요청.
- `2026-12-11` 사용자 「전체 검사 병렬로 돌아가지?」 — pytest 워커 2 · JS 2 · DB 컨테이너 4 · load 6.4 · 여유 42%. 줄이려면 `--workers 1`(느림 · 25분 한도 위험).
- `2026-12-11` 5단계 검수 WARN: W1 도구가 알리지 않고 버리는 수정 둘(손으로 고친 `day.css` · `"use strict"` 줄 주석) · W2 rebase 해 버린 경우 길 없음 · W3 `--check` 실패 문구가 port 로 보냄 · W4 멈춤 안내 · W5 절차서 틈 · W6 stash 권유. 「사용자에게 알릴 것」 5(skip-ci · 다른 개발자 안내 · 머지 방식 · 머지 직전 확인 · `split.config.json` 공유 파일). 검수의 「pytest 에 JS 지문 시험 없음」은 틀림 — `test_web_rules.py:154` 에 있음(워커에게 섞인 상태에서 실패하는지 실측 요청). frontend 재발주.
- `2026-12-11` 5단계 frontend 완료 → reviewer 발주. origin/dev 는 여전히 `c8100058`.
- `2026-12-11` 4단계 반영 확인 · 전체 검사 통과 → 커밋 `1256237f` 푸시. 5단계 발주.
- `2026-12-11` 4단계 검수 WARN: W1 마지막 PR 뒤 `names.js` 규칙을 지키는 장치 없음(직접 import 로 구획이 1132줄 → 499줄로 옮겨지는 것 재현 · build · lint 조용) · W2 값 쓰는 대입 괄호 · W3 편집기가 78 을 못 찾음 · W4 화살표 스코프 `arguments` → frontend 재발주. 설명되는 차이 ⓑ~ⓖ 는 전부 「같음」 확인(rename 19줄 · setter 26자리 하나씩 대조).
- `2026-12-11` 4단계 frontend 완료. 워커 질문 2회에 답함: 꼬리 머리 주석 8줄 2칸 들여쓰기 허용(ⓒ') · 템플릿 `${}` 식 5줄 내어쓰기 허용(ⓖ · AST 확인 조건) · export 는 모든 모듈 끝 목록 하나로 통일. 가장 큰 모듈 = agency 2,699(함수 하나 `startAgency` 2,681줄) · customer-chart 1,592 · res/request 1,385. reviewer 발주.
- `2026-12-11` 3단계 반영 확인 · 전체 검사 통과 → 커밋 `0f5336fa` 푸시. 4단계 발주.
- `2026-12-11` 3단계 검수 FAIL(F1: 머리 없는 최상위 선언을 다른 IIFE 가 쓰면 나눈 뒤 Rollup 이 `$1` 로 바꿔 `ReferenceError` — 나누기 · 빌드 모두 조용 · 지금 통짜에는 해당 0건) · WARN 8 → frontend 재발주.
- `2026-12-11` 3단계 frontend 완료(split 스크립트 601줄 · 설정 · 시험 10 · JS 259/259 · 파이썬 818 · 시연 4종) → 코디 관문 확인 → reviewer 발주.
- `2026-12-11` 2단계 전체 검사 1 failed(`test_current_formal_sync_receipts_match_reviewed_source` — 워커가 `verification_cases.py` · `verification_branches.py` 를 고쳐 영수증이 낡음) → 코디가 두 파일을 HEAD 로 되돌림(생성물 글자가 같아 원래 돌연변이가 그대로 듣는다 · 1번 나옴 확인) → 커밋 `016a1574` 푸시. 참고: closed-dialog 둘째 치환 글자는 dev 원본에서도 0번(이 작업과 무관한 기존 어긋남 — 회고에). 3단계 발주.
- `2026-12-11` 2단계 검수 WARN(W1 문서 순서가 옛 방식 브랜치 수정을 지우게 함 · W2 도구 지문 가드 · W3 지문이 `.DS_Store` 까지 봄 · W4 node 20 · W5 메모리 · W6 symlink · W7 pytest 지문 · W8 돌연변이 단언 · W9 옛 문장) → frontend 재발주. 계획을 「끝에 PR 하나」로 바꿈.
- `2026-12-11` 사용자 「배포 됐다고?」 — dev 머지 = 자동 배포. **이후 dev 머지 전에 먼저 알린다.**
- `2026-12-11` 2단계 frontend 완료 → reviewer 발주.
- `2026-12-11` 1단계 dev 실측(배포 run 48708508588 success · 판 `c4c86d5fe5d4`): `day.js?v` gzip 147,333B · immutable · vary · 304 · `v` 없으면 no-cache · 글꼴 `font/woff2` immutable · 404 에 캐시 머리 없음 · 본문 sha = git. 참고: `Accept-Encoding` 없는 요청은 Caddy 가 원본에 gzip 으로 받아 풀어 준다(본문 534,045B 정상 · ETag 글자만 `-gzip`) — 무해 · 회고에.
- `2026-12-11` 1단계: backend 완료 → 검수 WARN 4 → 반영 → 전체 검사 1차 taut TEST002 실패 → 수정 → 통과 → #368 머지 · dev 배포 시작. 2단계 frontend 발주.
- `2026-12-11` 사용자: 승인 묻지 말고 끝까지 → 코드 워크트리 세움(dev `1a3741e8`) · backend 1단계 발주.
- `2026-12-11` researcher 완료(task_4fb52a2a4a73). 코디 재검증: 지도 연속 13,591줄 · 선언 442 · 묶인 곳 408줄 · dev 응답 머리(압축 · cache-control 없음). 계획 `plan.md` 작성.
- `2026-12-11` 사용자: 충돌 대비 = rebase 대비(조율 요구 아님) → researcher 에 추가 지시 02(`module-map.json` · Q10). 병렬 시험 부하 사고 → 직렬 전환.
- `2026-12-11` 사용자와 방향 확정(전체 리팩토링 · 방식 B · 두 목표) → 작업 세팅 → researcher 0단계 조사 발주.
- `2026-12-11` 코디 사전 실측(origin/dev `1a3741e8`): `day.js` 13,591줄 = 큰 IIFE 1(63~11916) + 독립 IIFE 3 · 독립 3개는 바깥 이름 0 ·
  `startAgency` 7개 · `startQuestionnaire` 공용 6개 · `app.css` 12,397줄 · 30일 커밋 188 중 `day.css` 69 · `app.css` 68 · `day.js` 61. 가설로 브리프에 넘김(재검증 요청).

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
