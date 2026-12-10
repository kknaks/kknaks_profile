# day-chatting 시안 결과 보고 — 고객 문진 웹(/q) v2 · 시안 v1

## 상태: done

- 시안 = 기준판 안 로컬 정적 HTML(브리프대로 Claude Design 안 씀): `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/index.html` (`?s=<장면>`)
- 스크린샷 30장: `orchestration/work/day-chatting/design/q-v2-<장면>-{390,820}.png`
- 지금 화면 근거: 기준판 `questionnaire.html` · `_check/questionnaire.png` · CENTURION_DAY `2cc43a30` day.js `startQuestionnaire`(:7552-8235) · 기준판 `assets/day.css` `.day-q*`(기준판 파일 :7594-7790 — 브리프의 :8042 는 2cc43a30 줄 번호, 내용 같음 · research B4)

---

## ① 지금 화면 가독성 문제 ↔ 시안 해법

| # | 무엇이 | 어디서 | 근거(클래스 · 값) | 시안 해법 |
|---|---|---|---|---|
| 1 | 언어 칩 6개가 **모든 단계 맨 위**에 가로로 늘어서고, 좁으면 잘린다(기준판 스크린샷 「Bahasa Inc」) | 시작 · 기본 · 양식 · 동의 | `chips()` 를 `frame()` · 시작 화면 `shell(chips(), …)` 에 매번 넣음 · `.day-q__chips{overflow-x:auto}` · 칩 = `ms-btn--l` 높이 44 | 시작 화면은 언어를 **2열 선택 카드 목록**(S1) — 잘림 없음. 단계 화면은 머리 오른쪽 **작은 고르기 칸 하나**(`ms-input ms-input--m` + select) |
| 2 | 시작 화면 — 칩 줄과 인사 사이 큰 빈 공간, 인사 · [시작] 이 화면 한가운데 떠 있음 | S1 | `.day-q__center{flex:1;justify-content:center}` · `min-height:100vh` | 인사(28px) → 안내 → 언어 목록을 위에서부터 읽는 순서로, [시작] 은 아래 고정 줄(`day-q__foot`) |
| 3 | 칸 이름이 **회색 14px** 라 입력 칸보다 약하다 | 기본 정보 | `.day-q__label{color:var(--day-text-tertiary)(=gray-700);font-size:14px}` | 칸 이름 15px(태블릿 16) · 600 · `--day-text-primary` |
| 4 | 필수 / 선택 구분이 빨간 「 *」 한 글자뿐, 선택 칸은 표시 없음 — 어느 것이 꼭 해야 하는지 한눈에 안 보임 | 기본 정보 | `.day-q__req` = `" *"` · 국가번호는 조건부인데 표시 없음(`field(…, false, …)`) | 필수 4칸(이름 · 생년월일 · 성별 · 이메일)을 **흰 카드 하나**로 묶고 칸마다 「필수」 배지(`ms-badge--danger`, 글자 = 원천 `required`). 선택 칸(국가번호 · 휴대폰 · 주소 · 상세 주소)은 **회색 카드**로 따로 — 배지 없음 |
| 5 | 필수가 비면 [다음] 이 **이유 없이 꺼짐** — 어디가 빠졌는지 알 수 없음 | 기본 정보 | `syncNext()` → `nextButton.disabled = !basicOk()` · 「꺼진 이유 글자 없음」(코드 주석) | [다음] 을 켜 두고, 누르면 빠진 필수 칸에 빨간 테두리(`ms-input--error` · 성별은 선택 카드 빨간 테두리) — S4. **동작 변경이라 ⑤ 사용자 확인** |
| 6 | 질문 제목이 선택지와 같은 16px — 질문 · 답 경계가 약하고 질문 사이 구분은 여백 24px 뿐 | 양식 쪽 | `.day-q__qtitle{margin:0;font-weight:600}`(크기 = 상속 16px) · `.day-q__question{margin-bottom:24px}` | 질문 하나 = **카드 하나**(`day-q__card`) · 제목 18px(태블릿 20) 700 |
| 7 | 선택지가 전부 한 줄씩 세로 — 선택지 9개 질문(사용 가능한 언어)은 긴 벽 | 양식 쪽 | `.day-q__choice{display:flex;flex:1;min-height:48px}` 세로 나열 | 선택 카드 **격자** — 휴대폰 2열 · 태블릿 3열(`day-q__opts`) |
| 8 | 고르면 테두리가 1→2px 로 바뀌며 글자 · 줄이 1px 밀림 · 체크 표시는 브라우저 기본 18px | 양식 쪽 · 성별 · 동의 | `.day-q__choice.is-on{border:2px solid}` · `.day-q__mark{accent-color}` | 테두리는 1px 그대로 + 안쪽 그림자로 두껍게(`box-shadow: inset 0 0 0 1px var(--ms-primary)`) — 밀림 없음. 표시 = 기준판 `ms-checkbox` · `ms-radio`(20px) |
| 9 | 「없음」 이 다른 선택지 사이에 섞여 있어 배타인 줄 안 보임 | 복수 질문 | 선택지 KOS 순서 그대로 | 「없음」 을 **맨 위 한 줄 전체**로(`day-q__opt--none`) — S6 |
| 10 | 보충 글 칸이 선택지 밑에 **떨어진 입력 칸**으로 붙어 어느 선택지 것인지 약함 | 「기타」 · 메신저 | `sec.append(input(...))` — 선택지와 같은 세로 줄의 별도 칸 | 고른 선택지 카드 바로 밑에 **이어 붙은 칸**(같은 파랑 테두리 · 연파랑 바탕 · `day-q__sub`) |
| 11 | 약관 「(필수)」 가 글자 **뒤에** 빨간 글씨로 붙음 — 긴 약관 글자면 줄 끝으로 밀림 | 동의 | `row.append(node("span","day-q__req",` (${t("required")})`))` | 「필수」 배지를 체크 바로 **앞**에 · 「모두 동의」 는 큰 카드로 위에 따로(S8b) |
| 12 | 오류 화면 — 「무엇」 과 「할 일」 이 같은 20px 두 줄 | 오류 | `.day-q__fail{font-size:20px;white-space:pre-line}` · 원문 「 · 」 를 줄바꿈 | 앞(무엇)은 20px 굵게, 뒤(할 일)는 16px 회색 줄 · 위에 빨간 원 표시(`day-q__done--fail`) — 글자는 원천 한 문장을 「 · 」 에서 나눈 것뿐 |
| 13 | 태블릿에서 560px 가운데 칸 하나 — 양옆이 비고 선택지는 여전히 한 줄씩 | 태블릿 | `.day-q__shell{max-width:560px}` · `day-q` 전용 `@media` 없음(research B4) | 768 이상: 680px 흰 판 + 회색 바탕(`--day-surface-head`) · 선택지 3열 · 글자 한 단계 큼 · 버튼 56px |
| 14 | 단계 표시 「n / 전체」 가 연회색이라 잘 안 보임 | 단계 머리 | `.day-q__count{color:var(--ms-gray-500)}`(#cfcfcf) | 지금 단계 숫자 파랑 굵게 + 전체 `--day-text-tertiary` · 진행 막대는 머리 밑에 꽉 차게, 머리 전체가 위에 붙어 있음(sticky) |

---

## ② 화면 파일 · 장면 · 스크린샷

화면 파일: `questionnaire-v2/index.html` · `qv2.css` · `qv2.js` · `qv2-text.js` · `form.json`(+`qv2-form.js` 같은 내용) · `README.md`

| # | 장면 | 데이터 | 있음 | 스크린샷(390 · 820) |
|---|---|---|---|---|
| S1 | 시작 — 언어 고르기 · 「김하늘 님」 · 안내 · [시작] | 가짜 이름 | ○ | q-v2-S1-390 · -820 |
| S2 | 기본 정보 — 빈 칸 · 필수 4 / 선택 구분 | — | ○ | q-v2-S2-* |
| S3 | 기본 정보 — 미리 채움(이름 · 생년월일 · 성별) · 이메일 비어 있음 | 가짜 | ○ | q-v2-S3-* |
| S4 | 기본 정보 — 필수 빠뜨리고 [다음] 누른 뒤(생년월일 · 성별 · 이메일 빨강) | 가짜 | ○ | q-v2-S4-* |
| S5 | 양식 쪽 — 하나 고르기(방문 유형 · 예산) + 여러 개(원하시는 시술) | HAR | ○ | q-v2-S5-* |
| S6 | 양식 쪽 — 여러 개 + 「없음」 배타(알레르기 = 없음만) + 보충 글 열림(질환 · 복용 약물 「기타」) | HAR | ○ | q-v2-S6-*(긴 쪽 · 전체 높이) |
| S7 | 양식 쪽 — 글 입력(`INPUT_BOX` 「이메일」) + 메신저 보충 칸 | HAR + 가짜 메일 | ○ | q-v2-S7-* |
| S8 | 동의 — HAR 약관 1개(필수) 안 함 → [제출] 꺼짐 | HAR | ○ | q-v2-S8-* |
| S8b | 동의 — 약관 2개(필수 + 선택) · 「모두 동의」 · 필수 안 함 → [제출] 꺼짐 | HAR + 자리표 「—」 | ○ | q-v2-S8b-* |
| S9 | 끝(제출됨) | — | ○ | q-v2-S9-* |
| S10 | 오류 — a 링크 없음(`invalid`) · b 만료(`expired`) · c 불러오기 실패(`loadFailed` + [다시 시도]) | — | ○ | q-v2-S10a/b/c-* |
| S11 | a = S3 English · b = S5 日本語 | 글자 원천 · HAR translsMap | ○ | q-v2-S11a-* · S11b-* |

---

## ③ 쓴 기준판 부품 · 새로 만든 부품 · 배치 CSS

**기준판 부품(그대로)**: `day-q` · `day-q__shell` · `day-q__body` · `day-q__foot` · `day-q__prev` · `day-q__next` · `day-q__title` · `day-q__bar` · `day-q__bar-fill` · `day-q__field` · `day-q__row` · `day-q__qtitle` · `day-q__center` · `day-q__hello` · `day-q__intro` · `day-q__fail` · `day-q__done` · `day-q__wide` · `ms-btn ms-btn--primary|--outline ms-btn--l ms-btn--block` · `ms-input` · `ms-input--m` · `ms-input--error` · `ms-checkbox` · `ms-radio` · `ms-badge ms-badge--danger ms-badge--sm` · 폰트 Pretendard(`--ms-font`)

**새로 만든 부품**(코디 추가 지시 2026-12-09 — 전부 `questionnaire-v2/qv2.css` 안 · 색 = 기존 변수만)

| 이름 | 왜 필요했나 | 쓴 토큰 |
|---|---|---|
| `day-q__top` · `__top-row` | 단계 표시 + 언어 고르기 + 진행 막대를 한 머리로 묶고 위에 붙임(①-1 · 14) | `--ms-white` · `--ms-gray-200` |
| `day-q__step` | 「n / 전체」 단계 표시 — 지금 단계 강조(①-14) | `--day-text-tertiary` · `--ms-primary` |
| `day-q__lang` · `day-q__sel` | 단계 화면 언어 고르기 칸 · 고르기 칸 화살표(`ms-input > select` 는 appearance:none 이라 화살표가 없음) | `--day-text-secondary` · `--ms-gray-700` |
| `day-q__card` · `--soft` | 필수 칸 묶음 / 선택 칸 묶음 / 질문 하나 카드(①-4 · 6) | `--ms-gray-300` · `--ms-gray-200` · `--ms-gray-100` · `--ms-white` |
| `day-q__lab` | 칸 이름 + 「필수」 배지 한 줄(①-3 · 4) | `--day-text-primary` |
| `day-q__opts` · `--two` | 선택 카드 격자(휴대폰 2열 · 태블릿 3열 · 2개짜리는 2열)(①-7) | — |
| `day-q__opt` · `.is-on` · `.is-error` · `.has-sub` | 큰 선택 카드(라디오 · 체크 한 줄) — 밀림 없는 선택 표시(①-8) | `--ms-gray-300` · `--ms-white` · `--day-text-primary` · `--ms-primary` · `--ms-primary-100` · `--ms-red` |
| `day-q__opt--none` | 「없음」 한 줄 전체(①-9) | — |
| `day-q__opt--all` | 「모두 동의」 큰 카드(①-11) | — |
| `day-q__sub` | 고른 선택지 밑에 이어 붙는 보충 글 칸(①-10) | `--ms-primary` · `--ms-primary-100` |
| `day-q__agree` · `__agree-list` · `__agree-t` | 약관 줄(체크 · 배지 · 글자)(①-11) | `--ms-gray-200` |
| `day-q__intro-box` · `day-q__langs` | 시작 화면 인사 · 언어 목록 자리(①-2) | `--day-text-secondary` |
| `day-q__fail-sub` · `day-q__done--fail` | 오류 화면 「할 일」 줄 · 빨간 원 표시(①-12) | `--day-text-tertiary` · `--ms-red` · `--ms-red-100` |
| `day-q--v2` | v2 범위(기준판 `.day-q` 위에 덮을 때만) · 회색 바탕 | `--day-surface-head` · `--ms-font` |
| `day-q__scenes` | **시안 보기용 장면 줄** — 화면 디자인 아님(`?shot=1` 이면 없음) | `--ms-gray-200` · `--ms-white` · `--day-text-secondary` · `--ms-primary` |

**기준판 부품 위에 덮은 값(크기 · 간격만)**: `ms-input` 높이 44→52 · 둥글기 8→10 · 안 글자 14→16px(휴대폰 확대 방지 겸) / `ms-badge--sm` 글자 10→12px · 높이 22 / `ms-checkbox` · `ms-radio` 16→20px / `ms-btn` (아래 줄) 높이 52(태블릿 56) · 17px / `day-q__title` 22(태블릿 26) / `day-q__hello` 28(태블릿 32) / `day-q__qtitle` 18(태블릿 20) / `day-q__bar` 둥글기 0 · 머리 폭 꽉 / 태블릿 `@media (min-width:768px)` 판 폭 680 · `--day-shadow-card`.

---

## ④ 검증

| 항목 | 결과 |
|---|---|
| S1~S11 전부 | 15 장면(S8b · S10a/b/c · S11a/b 포함) — ② 표 |
| 스크린샷 | **30장** = 15 장면 × {390, 820}(`chrome-headless-shell` · file:// · 쪽 전체 높이) |
| 필수 표시 | S2 렌더 DOM 의 `ms-badge--danger` = **4** — 이름 · 생년월일 · 성별 · 이메일 **4칸만**(+ 약관 필수 1 — 브리프 S8 요구). 선택 칸 배지 0 |
| 새 색 | `qv2.css` 에서 `#hex` · `rgb()` · `hsl()` · 색 이름 grep = **0** · `var(--…)` 38곳(토큰 15종 — ③ 표). `qv2.js` · `index.html` 색 값 0 |
| 외부 네트워크 | 폴더 안 `http(s)://` grep = **0** · CSS · JS · 글꼴 전부 기준판 `assets/` 상대 경로 |
| JS 예외 | 30회 렌더마다 `window.onerror` 기록(`data-err`) = **0** |
| HAR 에서 옮긴 키 | 질문 `questionId` · `title` / 선택지 `answerId` · `title` · `inputType` · `isSubText`(제출본 `subText` 가 비지 않았는지 참거짓만 — 글자는 안 옮김) / 약관 `title` · `required` · `type` · `translsMap`(`id` 는 가짜 `ag-1` 로). **안 옮김**: 이름 · 연락처 · 생년월일 · 주소 · 상세 주소 · `inputText` · `subText` 글자 · `token` · 약관 `link`(병원 도메인) · 약관 원 id · 테넌트 id. form.json 에서 숫자 10자리 이상 · `010` grep = 0 |
| 화면 사람 값 | 이름 「김하늘」 · 메일 `haneul.kim@example.com` · 생년월일 1992-04-17 — 전부 가짜 |
| git status | 새 것 = `reference/…/public/questionnaire-v2/`(7 파일) · `orchestration/work/day-chatting/design/q-v2-*.png`(30) · `design-1-report.md`. 기준판 `assets/` · 다른 `pages/` · `index.html` · `README.md` 변경 0. (` M orchestration/work/README.md` · ` M para/…/work-index.md` · `research.md` 는 작업 전부터 있던 코디 변경 — 안 건드림) |

---

## ⑤ 사용자 확인 — 지어야 했던 글자 · 기본값으로 그린 곳

**글자(원천에 없음 → 비우거나 원천 글자로)**

1. **「이메일」 ko 외 5개 언어 글자 없음** — S11a(English) 에서 칸 이름이 비고 「Required」 배지만 보인다. ja · zh-Hans · zh-Hant · en · id 글자가 필요하다.
2. **「선택」 표시 글자 없음** — 원천에 `required`(필수)만 있어 선택 칸은 「회색 카드 + 배지 없음」 으로만 구분했다. 「선택」 배지를 붙이려면 6개 언어 글자가 필요.
3. **칸별 오류 문장 없음** — S4 는 빨간 테두리만. 「필수 칸을 채워 주세요」 류 문장을 넣으려면 6개 언어 글자가 필요.
4. **양식 쪽 제목 없음** — KOS 쪽(page) 제목이 HAR 에 없어 비웠다(머리에 「n / 6」 만). 실제로는 KOS `pages[].title`(` >> ` 앞)이 들어간다.
5. **S8b 두 번째 약관 글자 「—」** — HAR 약관은 1개(필수 「개인정보 수집 이용 동의」)뿐이라, 「모두 동의」 · 선택 약관 모양을 보이려고 글자 없는 자리표 줄을 하나 더 그렸다.
6. **S11b 일본어 — 질문 · 선택지 글자는 한국어 원문 그대로** — HAR 에 질문 · 선택지 `translsMap` 이 없다(약관만 있음). 지금 코드처럼 번역 없으면 원문. 머리 · 버튼 글자만 일본어.
7. 약관 ja 번역 원문이 「(必須)個人情報収集利用同意」 — 글자 안에 이미 (必須) 가 있어 배지 「必須」 와 겹친다(지금 화면도 「(必須)」 두 번). KOS 글자 쪽 정리 필요 여부.
8. 오류 화면 빨간 원 안 「!」 · 끝 화면 「✓」 는 기호(지금 끝 화면 「✓」 와 같은 방식).

**기본값으로 그린 곳 · 동작**

9. **[다음] 을 늘 켜 둠(S4)** — 지금은 필수가 비면 꺼짐(이유 없음). 브리프 「[다음] 누른 오류 상태」 를 그리려고 「켜 두고 누르면 빠진 칸 빨강」 으로 그렸다 — 이 동작 변경을 받을지.
10. **선택 칸 = 국가번호 + 휴대폰 · 주소 · 상세 주소 남김**(코디 기본값). 국가번호 「휴대폰 있으면 필수」 는 그대로(배지 없음 · 비면 빨강).
11. **새 필수 칸 「이메일」 과 KOS 양식 질문 「이메일」(`INPUT_BOX` · questionId 6)이 겹친다** — HAR 의 실제 KOS 양식 첫 질문이 이메일이라, 기본 정보 이메일 + 양식 쪽 이메일을 고객이 두 번 쓰게 된다(S2 와 S7). KOS 제출 본문(최상위)에는 이메일 칸이 없다(research B3 — required 4개 · 선택 칸에도 없음). 기본 정보 이메일 값을 어디로 보낼지 · 양식 질문을 숨길지 결정 필요.
12. **HAR 은 제출본이라 고른 선택지만 있다** — 하나 고르기 질문(방문 유형 「재진」 · 예산 「50~100만원」 · 임신/수유 · 켈로이드 · 지혈 · 통역 「예」)이 선택지 1개로 보인다. 「초진」 · 「아니오」 등은 HAR 에 없어 그리지 않았다. 원하시는 시술 · 메신저 등도 일부만. 전체 양식은 KOS `get-visitor-questionnaire` 응답이 있어야 채운다.
13. **쪽 나눔은 시안이 정함** — HAR 에 쪽 정보가 없어 4쪽(①이메일 · 메신저 ②방문 유형 · 시술 · 예산 ③건강 8문항 ④언어 · 통역)으로 나눴다(전체 6단계).
14. 국가번호 목록 = 예약 등록 창 `DIALS` 10개(`reservation_detail.py`) 그대로 · 생년월일은 지금처럼 브라우저 날짜 칸(`type=date` — 표시 모양은 기기 언어를 따른다, 스크린샷은 영문 mm/dd/yyyy).
15. 태블릿(820)은 휴대폰과 같은 흐름 · 판 폭 680 + 선택 3열. 직원이 건네는 화면이라 따로 다른 장면은 없다.
