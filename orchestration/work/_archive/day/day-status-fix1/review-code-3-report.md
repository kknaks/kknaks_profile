# review code 3 — Delivery #357 D 문진 /q v2 (+ dial region) 검수

- 대상: 워크트리 `CENTURION_DAY/day-status-fix1`의 HEAD `9e510895` 위 미커밋 변경(수정 8 · 새 파일 4)
- 기준: Issue #357(A1 · A2b) · SPEC-007 고침 22 §3 「고객 문진 웹 v2」(mediness#987) · 시안 `questionnaire-v2/qv2.js` · design-feedback F28 · F37 · F39 · F45 · 보고 `code-3-fe-report.md` · `be-dial-region-report.md`
- 리포 파일은 수정하지 않았다. 로컬 스택 · KOS 호출 · 격리 인프라도 쓰지 않았다.

## 판정: **PASS(WARN 4)** — FAIL 없음

배포를 막을 결함은 없다. WARN 4건은 모두 「조용히 통과하는 자리」이거나 SPEC 문구와의 작은 차이다. 오늘 배포 전에 고칠 만한 것은 W1(한 줄)뿐이다.

---

## 1. 제출 본문 회귀 — PASS

옛 `submit`(HEAD `day.js:8043-8064`)과 새 `submit`(`day.js:8695-8716`)을 줄 단위로 비교했다.

| 칸 | 옛 | 새 | 판정 |
|---|---|---|---|
| `language` | `lang` | `st.lang` | 같음 |
| `name` · `gender` · `address` · `addressDetail` | trim | trim | 같음 |
| `dateOfBirth` | `type=date` `YYYY-MM-DD` → 8자리 | `resBirthYmd(YYYY.MM.DD)` → 8자리 | 같은 꼴(`YYYYMMDD`) |
| `phone.countryCode` · `phoneNumber` | 숫자만 | 숫자만(`cc()` = 고른 줄 code) | 같음 |
| `agreements` | `{...a, agreed: st.agreed[a.id]}` | `{...a, agreed: st.agreed[i]}` | 같은 꼴. 열쇠만 id에서 차례로 바뀜 |
| `answers[]` | KOS 쪽 → 질문 → 답 차례 · 질문 id | `qs`(KOS 차례 그대로) → 답 · 질문 id(`day.js:8110-8130`) | 차례 · 칸 같음 |
| 이메일 | 쪽에 보인 INPUT_BOX 답 | 같은 질문 · 같은 답 · `inputText` = 기본 정보 이메일(`textOf` `day.js:8107`) | 계약대로(D ②) |
| 메신저 아이디 | `hasSub` = 제목 비교 → `subText` | `hasSub` = `q === place.messenger`(같은 제목 비교) → `subText` | 같음(SPEC 862 ①) |

- 쪽 묶음 `qPlace`(`day.js:7667-7690`)는 `treat`에 `qs.filter(q => !used.has(q))`를 붙여 **표 밖 질문을 잃지 않는다**. 이메일 질문은 화면에만 없고 `answersBody`는 `qs` 전체를 돈다.
- 서버: 스키마 · 라우터 · 서비스의 제출 경로는 바뀌지 않았다(`git diff`는 `DialOption.region` 하나). SPEC 고침 22 「제출 본문 · 저장 · KOS 제출 변경 없음」을 지킨다.
- node 시험 `questionnaire-v2.test.mjs:420`이 answers = 질문 id · 이메일 qid 6 `inputText` · 메신저 `subText`를 본다.

## 2. 약관 — PASS

- 개수 = KOS 그대로(`agreements` 전체를 그림 · `day.js:8732-8780`). 「모두 동의」 줄은 2개 이상일 때만 보인다. 필수 배지는 `required === true`를 따른다. [시작] `disabled = !agreeOk()`(`day.js:8846`)이다.
- 링크는 http(s)만 걸고, `target=_blank` · `rel=noopener noreferrer`이다. 제목은 `agreementKey[st.lang]` 번역이고, 없으면 `title`이다(옛 규칙 그대로).
- A2b: node 시험 `:254`가 prod 꼴 2개를 본다. 필수 배지 1 · 개인정보만 켜면 [시작] 켜짐 · `agreements[1].agreed=false`. 「로컬 화면 1회 · 캡처」는 QA 몫으로 남는다.

## 3. 필수 · [다음] — PASS

- 기본 4(+ 번호가 있으면 국가번호)는 `missing()`(`day.js:8095-8101`)이 본다. 건강 8 · 사용 가능한 언어는 `isReq`(`day.js:7983`)가 본다. [다음] · [제출]은 `disabled = st.sending`일 때만 꺼진다. 누르면 `tried`가 켜지고 빨강으로 표시하며, 첫 빨간 칸으로 스크롤한다.
- 건강 차례는 복수가 먼저, 이지선다가 아래다(`qPlace` health 정렬).

## 4. 보안 · 에셋 — PASS(W2 참고)

- 인라인 `style=""` 0(`test_q_틀…` 단언) · 진행 막대는 CSSOM이다. `innerHTML`은 문진 블록에 0이다. 칸마다 리스너를 붙이지 않고 문서 위임으로 처리한다(pytest로 단언).
- 더한 줄에서 `fetch` · 외부 URL · `url(`은 0이다(`http://www.w3.org/2000/svg`는 이름공간 글자). `Intl`은 브라우저 안에서만 돈다. 더한 CSS 줄에 hex · rgb는 0이다(브랜드색은 SVG `fill` 속성).

## 5. 글자 — PASS

`questionnaire_text.py`의 3키 × 6언어를 시안 값으로 넣었다. `test_screen_copy`에 근거 2묶음이 있다(쪽 묶음 판정 제목 14 · 메신저 열쇠 4 — 화면 글자가 아니라 KOS 원문 비교 키).

## 6. 이전 /q 경로 — PASS(시험 없음 · 코드 대조)

`failOf` · `Q_SCREEN_CODES` · 토큰 → `sessionStorage` · 주소창 지우기 · `hashchange` reload는 옛 코드와 같은 글자다. 제출 실패 처리도 같다. 화면 코드(`q_expired` · `q_submitted` · `q_submitting` · `q_canceled` · `q_not_found`)는 `failScreen`으로, 그 밖은 마지막 쪽 `submitErr` + 버튼 「retrySubmit」으로 간다. 새 node 시험은 이 갈래를 몰지 않는다(옛 node 시험도 없었다). 실물 확인은 QA A2 몫이다.

---

## WARN

### W1 — 시술 · 건강 쪽이 둘 다 비면 [다음]이 제출 없이 「끝」으로 간다(조용히 통과)
- 자리: `backend/day/static/day.js:7993`(`lastPage = ORDER[ORDER.length-2]`) · `:8682`(`go(nextOf("basic"))`). 제출(`submit()`)은 시술 · 건강 쪽 [제출]에서만 부른다(`:8874`).
- 근거: SPEC-007 고침 22 쪽 구성은 「3 건강 정보 [제출]」이다. 옛 화면은 마지막에 늘 동의 쪽 → 제출로 갔다.
- 일어나는 때: KOS 양식에 이메일 · 메신저 · 방문 유형 말고는 질문이 없을 때(`p2` · `p3`가 둘 다 비어 `ORDER`에서 빠짐). 양식 응답의 `pages`가 비어 와도 같다.
- **사용자가 실물에서 만날 자리**: 고객이 기본 정보를 채우고 [다음]을 누르면 ✓ 감사 화면이 뜬다. 그런데 KOS · DAY에는 아무것도 가지 않는다. 예약 상세 「초진 문진」은 미제출로 남는다.
- 고칠 방향: basic `onNext`에서 `if (lastPage === "basic") return submit();`(한 줄)을 넣는다. 아니면 그 경우 basic 버튼 글자를 `submit`으로 한다.

### W2 — SNS 아이콘이 「새 정적 에셋 + LICENSE 줄」이 아니라 `day.js` 상수다
- 자리: `day.js:7712-7731`(`Q_SNS` · 출처 주석). `backend/day/static/`에 `*-LICENSE.txt`가 없다.
- 근거: SPEC-007 고침 22 부품 표 「SNS 아이콘」 — 「DAY 에 **새 정적 에셋**(라이선스 줄 = 기존 `static/*-LICENSE.txt` 선례 · 자리 = 구현)」.
- 판단: CC0이라 법적 표기 의무는 없다. 「JS 는 day.js 하나」(AGENTS.md 웹 화면) 때문에 자리를 고른 사유도 타당하다. 다만 SPEC의 「라이선스 줄」은 지켜지지 않았다.
- 고칠 방향: `static/SIMPLE-ICONS-LICENSE.txt`(CC0 1.0 · 13.21.0 · 쓴 아이콘 4개)를 하나 둔다. 아니면 SPEC 행을 「day.js 상수 + 출처 주석」으로 고친다(코디 판단).
- 사용자가 실물에서 만날 자리: 없다(문서 · 감사 추적만).

### W3 — 쪽 묶음이 DEMO 질문 제목과 글자가 같아야만 맞는다. prod 명동점 양식 제목은 확인하지 않았다(조용히 통과)
- 자리: `day.js:7642-7664`(`Q_TREAT` · `Q_HEALTH` · 전체 글자 비교).
- 근거: SPEC 고침 22 「표 밖 질문 = 시술 쪽 끝 · 필수 아님」(결정 ④ — 다시 열지 않음). `questionnaire-research.md:101`도 이 취약점을 미리 적어 두었다.
- **사용자가 실물에서 만날 자리**: prod 양식 제목이 한 글자라도 다르면(예: 「임신 / 수유 중이신가요?」 띄어쓰기) 그 질문은 시술 쪽 끝으로 가고, 필수 빨강이 조용히 빠진다. 건강 쪽이 통째로 비면 [제출]은 시술 쪽으로 옮겨 가고, 오류는 없다.
- 고칠 방향(코드 아님): QA A2/A3 때 prod 명동점 공개 양식의 질문 제목 15개를 이 표와 한 번 비교한다.

### W4 — 생년월일 손 입력이 오늘 뒤 날짜 · 1900년 전 날짜를 받는다
- 자리: `day.js:8098`(`missing().dob = resBirthYmd(st.dob) === ""`). 달력은 오늘 뒤를 막는다(`:8376`). 손 입력 `2030.01.01`은 통과한다.
- 근거: 시안 v2-3 「오늘 뒤는 막음」(달력 규칙). 손 입력 규칙은 SPEC에 없어 WARN으로 둔다.
- 사용자가 실물에서 만날 자리: 오타로 미래 생년월일을 보내면 그대로 KOS에 간다.
- 고칠 방향: `missing().dob`에 `|| resBirthYmd(st.dob) > resYmd(new Date())`를 더한다.

## 정보(판정 영향 없음)
- 메신저 「고른 것은 고르기에서 빠짐」(SPEC · F28)을 화면은 「흐림(disabled)」으로 그린다. 시안 `qv2.js:575`와 같아서 정본(시안)대로다.
- 쪽 머리: SPEC은 「KOS 둘째 · 셋째 쪽 제목」, 구현은 「그 쪽 질문이 가장 많이 온 KOS 쪽 제목」이다. DEMO에서는 결과가 같다(시술 정보 · 건강 정보). 다른 양식에서는 머리가 다를 수 있다.
- prefill에 `email` 칸이 없어 `str(p.email)`은 늘 빈 값이다(서버 스키마 무변경 — 계약대로). 재방문 고객도 이메일을 다시 쓴다.

## 검증 수치(건드린 시험 1회 · 이 검수에서 다시 돌림)
- `scripts/test.sh --pure`: `test_questionnaire_dial_rules` · `web/test_questionnaire_v2_screen` · `architecture/test_screen_copy` · `architecture/test_api_contracts` = **186 passed**. `web/test_public_pages` · `web/test_board_feedback` = **24 passed**.
- `ruff check backend scripts` = All checks passed. `ruff format --check` = 1082 files already formatted.
- `npm --prefix scripts/frontend run check` = build --check · ESLint · Stylelint · Prettier 통과 · node **228/228**.
- 못 돌린 것: `board/test_public_questionnaire.py`(infra · 격리 PostgreSQL). 이 검수에서는 로컬 · 격리 스택을 쓰지 않았다. be 보고는 「격리 인프라 9 passed」였다. 코디 `scripts/check.sh` 때 함께 확인하기를 권한다.
- 무관한 기존 실패: 없음(돌린 범위 안).
