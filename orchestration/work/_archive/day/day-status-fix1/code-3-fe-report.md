# code 3 frontend — D 문진 /q v2 보고 (task_7858bdb13fca · ctx_7c16c9281674)

워크트리 `CENTURION_DAY/day-status-fix1` · HEAD `9e510895` 위 · **커밋 · push 안 함**. 로컬 스택 · 실 DB · credential · 배포 안 씀.

## 결론
`/q` 화면을 시안 questionnaire-v2(qv2.js · qv2.css) 꼴로 다시 그렸다. 시작(인사 · 언어 · 동의) → 1 기본 → 2 시술 → 3 건강 [제출] → 4 끝, 머리 `n / 4`. 시안 장면을 headless 로 캡처해 대조했다(정적 fixture · 430 · 800 폭). 8개 장면은 픽셀 차이가 0이다. 나머지 3개 장면의 차이는 아래 「대조」에 이유를 적었고, 모두 의도했거나 장면 값이 달라서 생긴 것이다.

## 바꾼 파일 (frontend 몫)
| 파일 | 무엇 |
|---|---|
| `backend/day/static/day.js` | 문진 블록 전면 교체. 먼저 상수 · 함수를 둔다(`Q_*` 제목 표 · `qPlace` 쪽 묶음 · `qPhoneHint` · `Q_ICONS` · `Q_SNS` 브랜드 아이콘). 그다음 `startQuestionnaire`(불러오기 · 실패 화면 · 토큰 처리는 그대로)를 다시 그린다. 동작은 문서 위임(`data-day-q-click/change/input`)으로 둔다(DAY lint `owned-effects` 규칙 · 칸마다 리스너 없음). 고르기 판 · 달력은 칸 바로 아래에 뜨고, 바깥을 누르거나 Esc 를 누르면 닫힌다 |
| `backend/day/styles/app.css` → `static/day.css`(빌드) | `.day-q*` 를 시안 qv2.css 꼴로 바꿨다(`.day-q--v2` 범위는 `.day-q` 로 접음). 지난 판 부품(칩 · choice · mark · label · req · input · question · count)은 뺐다. 색은 DS 토큰만 쓰고, 예외는 SNS 브랜드색(path `fill` 속성 · F38) 하나다. 인라인 style 속성은 0이다(진행 막대 폭은 전처럼 CSSOM) |
| `backend/day/presentation/questionnaire_text.py` | 새 글자 3키 `email` · `select` · `namePassport` 를 6개 언어로 넣었다(시안 qv2-text.js 값 그대로 · D 결정 ⑤). 모듈 머리 「짓지 않음」 원칙 옆에 예외를 적었다(SPEC-007 고침 22) |
| `backend/tests/architecture/test_screen_copy.py` | 근거 표에 2묶음을 더했다(근거 = SPEC-007 고침 22). 묶음 1 = 쪽 묶음 판정 글자(KOS 질문 한국어 제목 14). 묶음 2 = 메신저 아이콘 열쇠 4. 둘 다 화면에 보이는 글자가 아니라 KOS 원문 비교 키다 |
| `scripts/frontend/tests/questionnaire-v2.test.mjs` (새) · `fixtures/q-form-demo.json` (새 · DEMO 공개 양식 pages) | node 행동 시험 8개 |
| `backend/tests/day/web/test_questionnaire_v2_screen.py` (새) | pytest 3개: /q 렌더 · 새 글자 6언어 · CSS 규칙 · SNS 에셋 · 칸 리스너 0 · innerHTML 0 |

같은 워크트리의 `policies/questionnaire.py` · `schemas/public_questionnaire.py` · `tests/day/board/test_public_questionnaire.py` · `tests/day/test_questionnaire_dial_rules.py` 는 backend 몫이다(dialOptions `region` · 코디 답 (a)). 나는 건드리지 않았다.

## 결정 반영
- ① 약관 = KOS 가 준 개수 그대로 시작 화면에 둔다. 필수 배지는 KOS `required` 를 따르고, 필수에 동의하기 전에는 [시작] 이 꺼진다. 「모두 동의」 줄은 약관이 2개 이상일 때만 보인다. 제목은 화면 언어 번역(`agreementKey`)이고 없으면 `title`. **본문은 KOS `link`**: 제목 글자가 그 링크다(http(s) 만 · 새 탭 · `noopener noreferrer`). 코디 참고(prod 2개 · link)대로다.
- ② 이메일 = 기본 정보 필수 칸이다(양식에 「이메일」 INPUT_BOX 질문이 있을 때만 보임). 제출할 때 그 질문의 답(`inputText`)으로 채운다. 서버 스키마는 바꾸지 않았다. 꼴 검사는 화면에서만 한다(`x@y`).
- ③ 필수는 화면에서만 강제한다: 기본 4(이름 · 생년월일 · 성별 · 이메일) + 번호가 있으면 국가번호, 건강 8, 사용 가능한 언어, 동의. [다음] 은 늘 켜져 있다. 누르면 빠진 칸이 빨갛게 되고 그 쪽에 머물며, 첫 빨간 칸으로 스크롤한다.
- ④ 쪽 묶음은 한국어 질문 제목으로 한다. 기본 = 메신저(고르기 + 줄) · 방문 유형(맨 끝). 시술 = 원하시는 시술 · 예산 · 언어 · 통역, 그리고 **표 밖 질문은 시술 쪽 끝에 붙인다**(KOS 쪽 번호로 배정하지 않음 · 스펙 검수 3). 건강 = 8개이고, 복수 선택이 먼저, 이지선다가 아래다.
- 쪽 머리: KOS 쪽 제목에서 ` >> ` 앞은 제목, 뒤 설명은 그 밑 `day-q__lead` 줄이다. 제목은 그 쪽 질문이 가장 많이 온 KOS 쪽 제목을 쓴다(시술 정보 · 건강 정보).
- ⑤ 새 글자는 시안 값 그대로다. ⑥ 금속장치 「기타」는 KOS 대로 isSubText 가 아니므로 입력 칸이 없다. ⑦ 빠진 것 없음: SNS 아이콘 · 달력 · 외국어 Intl 모두 넣었다.
- 기본 정보 칸 차례(스펙 검수 3): 필수 4 → 국가번호 + 휴대폰(1:2 · 휴대폰 폭 479 이하에서는 위아래) → 메신저 → 주소 · 상세 → 방문 유형.
- 국가번호는 `dialOptions` 를 쓴다. `region` 이 있으면 외국어 화면에서 `Intl.DisplayNames` 나라 이름을, 없으면 서버 label 을 쓴다(코디 답 a). +1 미국 · 캐나다는 줄 번호로 구분한다. 번호 칸은 공용 `data-day-phone` 이고, 숨은 칸 `data-day-phone-dial` 에 지금 국가번호를 넣어 「-」 를 자동으로 붙인다.
- 생년월일은 달력(머리 → 연도 → 월 → 일 · 오늘 뒤는 막음)이다. 한국어는 dev 글자, 외국어는 `Intl` 이다(시안 v2-3).
- SNS 아이콘 에셋 자리 = `day.js` 상수 `Q_SNS`(Simple Icons 13.21.0 CC0 · 출처 주석). 「JS 는 day.js 하나」 규칙 때문에 새 정적 파일은 두지 않았다. CSP: SVG path `fill` 속성은 style-src 대상이 아니라 문제없다.

## 검증 (각 1회 · 마지막 상태)
- `npm --prefix scripts/frontend run check` = build --check · ESLint · Stylelint · Prettier · node **228/228** 통과.
- 새 node 시험 8개: 쪽 묶음 · 약관 1개(DEMO) · **약관 2개 prod 꼴**(필수 배지 1 · 개인정보만 켜면 [시작] 켜짐 · 제목 en 번역 · link · 제출 `agreements` = `[[PERSONAL_INFORMATION,true],[ADVERTISEMENT,false]]`) · 기본 빨강 · 칸 차례 · 국가번호 빨강 → 고르면 「010-1234-5678」 · 쪽 머리와 설명 · 시술 · 건강 빨강(언어 · 건강 8) · 보충 글 같은 줄 · 메신저 줄 · 제출 본문(answers = 질문 id · 이메일 = qid 6 INPUT_BOX `inputText` · 메신저 아이디 = `subText`) · 외국어(여권 안내 · Intl 달력 · Intl 나라 이름).
- 변이 확인: 필수 약관 검사를 없애면 2개가 실패하고, 이메일 답을 없애면 1개가 실패한다. 확인 뒤 원복했다(day.js 바이트 비교 같음).
- pytest: architecture 전체 + 새 화면 시험 + day-status-fix1 화면 = 418 통과(중간), 마지막 3파일 25 통과. ruff check · format 전체 통과.
- 대조(정적 fixture `scratchpad/q-harness.html` + 장면 몰기 `drive.js` · fetch 가짜 · medikit.css + day.css · `data-product="crm"`). 시안 `index.html?s=…&shot=1` 과 픽셀을 비교했다(차이 > 40 인 화소 수):

| 장면 | 430 | 800 | 설명 |
|---|---|---|---|
| S1a · S1b · S1d · S2a · S4c · S3a · S3b · S5 | 0 | 0 | 같음 |
| S0a | 288 | 288 | 약관 제목 밑줄 = KOS `link`(코디 참고 · 의도) |
| S1c | 7001 | 7971 | 달력 같음 · 장면 값 차이(시안 장면은 국가번호 · 메신저 빈 상태) |
| S4b | 9191 | 12207 | 장면 값 차이(내 몰기는 시술 · 예산도 고름) |

  - 대조 중 고친 것 1: 태블릿 본문 간격. 시안에서 실제로 먹는 값은 24(v4 규칙이 뒤에 있어서 이김)인데, 내 CSS 는 태블릿 20 이 뒤에 와서 4px 씩 밀렸다. 태블릿 gap 을 빼서 고쳤다.
  - 캡처 경로: `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-CENTURION-DAY-day-status-fix1/f5768717-daaf-4f0a-b0f4-a99467cea762/scratchpad/shots/`(`design-{폭}-{장면}.png` · `new-…` · `cmp-…`).

## 남은 것 · 알아 둘 것
- 실물(실 KOS 양식 · prod 약관 2개 · iOS Safari 키보드 · 실제 제출)은 QA 몫이다.
- 이메일은 양식에 「이메일」 질문이 없으면 칸을 숨긴다(값이 갈 곳이 없어서). DEMO · prod 양식에는 있다.
- 이메일 꼴 검사는 화면의 느슨한 `x@y` 하나뿐이고, 서버 검사 · DAY 저장은 범위 밖이다(D ⑦).
- 생년월일 칸은 이제 `YYYY.MM.DD` 손 입력과 달력을 쓰고, 보낼 때 `YYYYMMDD` 로 바꾼다(전에는 `type=date`).
