# 문진 /q v2 — 시안 → 코드 조사(researcher · 2026-12-09)

기준: 코드 `CENTURION_DAY/day-status-fix1` HEAD `9e510895`(C = `backend/day`) · 시안 `day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/`(V) · 결정 `design-feedback.md` F44 · F45 · F47 최종. 확인됨 = 파일·실호출로 봄 · 추정 = 표시.

## 결론 한 줄

**서버 계약은 거의 그대로, 일은 `day.js` 의 문진 화면(`startQuestionnaire` C/static/day.js:7637-8307 · 약 670줄)을 시안 `qv2.js` 꼴로 다시 그리는 것.** 제출 본문은 질문 id 로 만들어져 쪽 나눔과 무관(확인됨). 서버 변경은 ① 이메일 ② (택) 필수 검사 정도. 위험 1위 = **마케팅 약관이 KOS 공개 약관 API 에 없음**(DEMO 실호출 확인).

## 1. /q 코드 지도

| 파일 | 역할 |
|---|---|
| C/routers/public_pages.py:98-110 | `GET /q` 페이지 · 글자(`q_text`) 실음 · `Referrer-Policy` |
| C/templates/questionnaire.html (13줄) | 빈 껍데기 `[data-day-q]` — 화면 전부 JS 가 그림 |
| C/routers/api/public_questionnaire.py:90-137 | `GET/POST /api/public/questionnaire`(토큰 헤더 · no-store) |
| C/schemas/public_questionnaire.py | 응답(`form.pages` · `agreements` · `prefill` · `dialOptions`) · 제출 본문 10칸(:140-183) — **email 칸 없음** |
| C/services/questionnaire_public.py:212-291 · 307-387 | 불러오기(KOS 양식 + 방문객 병렬) · 제출 저장(`questionnaire_history.answers` = 본문 그대로 · :362) |
| C/services/questionnaire_kos.py:89-143 | 저장 행 → KOS `submit-visitor-questionnaire`(응답 뒤 · 다시 보내기) |
| C/emr/kos/identity.py:51-55 · 237-274 | KOS 경로: 공개 양식 · 공개 약관 · 내부 방문객 · 공개 제출 |
| C/policies/questionnaire.py | 언어 결정 `resolve` · `dial_options` · 건강 위험 배지(예약 상세 쪽) |
| C/presentation/questionnaire_text.py | 6개 언어 화면 글자 34키 |
| C/static/day.js:7637-8307 | **화면 전부**(시작 · 기본 · KOS 쪽마다 · 동의 · 끝 · 제출 본문) |
| C/styles/app.css(→ static/day.css 빌드본) `.day-q*` 34규칙 | 모양 |
| 시험 | backend/tests/day/board/test_public_questionnaire.py · _guard.py · test_kos_questionnaire_sync.py · tests/day/emr/test_kos_questionnaire_read.py · tests/day/web/test_public_pages.py — **화면(JS) 시험 없음**(확인됨: tests 에 `day-q__` grep 0) |

### 시안 장면별 바꿀 자리(전수 — 모두 day.js 문진 블록 + app.css)

| 장면(V README) | 지금 | 바꿀 것 | 서버 |
|---|---|---|---|
| S0a/S0b 시작 | 언어 칩 6 · 인사 · [시작](day.js:8110-8125) | 머리 언어 = day-combo(F46) · **동의 2개를 시작 화면으로**(F45) · 필수 동의 전 [시작] 꺼짐 · 동의 쪽 삭제(:8248-8300) | 없음 |
| S1a~S1d 기본 정보 | 이름 · `type=date` · 성별 라디오 · `<select>` 국가번호 · 주소(:8130-8215) | 생년월일 달력(F2) · 국가번호 day-combo 1:2(F3 · F36) · 이메일 필수 칸 추가 · 이름 밑 여권 안내(F35 · ko 외) · 메신저(맨 위 고르기 + 줄 `[아이콘 이름][아이디][×]` · F28 · F37~39) · 방문 유형 2열(F8 · F23) · 카드 패널 제거(F24) · [다음] 늘 켜고 빠진 칸 빨강(C) | 이메일(§3) |
| S2a/S2b 시술 정보 | KOS 쪽 그대로(:8217-8243) | 원하시는 시술 · 예산 1열(F47) · 보충 글 `[선택지][입력]` 같은 줄(F18+ · F25) · 언어(3열 · 필수 F20 · F27) · 통역 2열 — **DAY 가 질문을 쪽에 묶음**(F9 · F44) | 없음 |
| S3a/S3b 건강 | KOS 「건강 정보」 쪽 | 과거 시술력(KOS 는 「시술 정보」 쪽)을 건강으로 이동 · 복수 먼저 → 이지선다 아래(F32) · 1열 / 이지선다 2열(F43) · 8개 필수(F19) · 이 쪽에 [제출](F45) | (택) 필수 서버 검사 |
| S5 끝 | ✓ + 감사(:8099-8110) | 단계 표시 n/4 | 없음 |
| 공통 | `frame` 머리 `n / total`(total = 쪽+2) | 단계 1 기본 · 2 시술 · 3 건강 · 4 끝 | — |

## 2. KOS 양식 · 약관

- **읽는 경로**(확인됨): 공개 `visitor/open/v1/queries/get-visitor-questionnaire {visitorId}` + `get-questionnaire-agreements {}`(identity.py:237-248) → 응답 `pages` · `agreements` 객체를 **그대로** 화면에 넘김(questionnaire_public.py:276-277). 질문 객체에 **필수 표시 칸 없음** → 지금 화면은 필수 0(day.js:7823 `required` 는 늘 false · research.md:214).
- **원본 자리**: DAY DB 에 양식 사본 없음(저장은 제출 답만). 시안 `form.json` = **2026-12-09 KOS DEMO 공개 읽기 전체 선택지**(V/form.json `_source`) → A 는 이미 풀림. 다시 읽지 않음.
- **양식 전체(DEMO · 질문 15 · 선택지 70)** — 시안이 쓴 것과 같음:

| qid | 질문 | 꼴 | 선택지(isSubText = ★) |
|---|---|---|---|
| 6 | 이메일 | INPUT_BOX 1 | — |
| 7 | 사용 중인 메신저 (복수) | CHECK | 없음 · 카카오톡 · 라인★ · 위챗★ · 왓츠앱 |
| 8 | 방문 유형 | SELECT | 초진 · 재진 |
| 9 | 원하시는 시술 (복수) | CHECK | 보톡스 · 리프팅 · 필러 · 레이저 · 피부관리 · 기타★ |
| 10 | 대략적인 시술 예산 | SELECT | 50만원 미만 · 50~100 · 100~200 · 200만원 이상 · 기타★ |
| 11 | 과거 시술력 (복수) | CHECK | 없음 · 6개월 내 시술★ · 필러 시술★ · 안면 수술★ · 기타★(subText 「상세 내용 (선택)」) |
| 12 | 질환 | CHECK | 없음 + 7 · 기타★ |
| 13 | 복용 약물 | CHECK | 없음 + 6 · 기타★ |
| 14 | 알레르기 | CHECK | 없음 + 4 · 기타★ |
| 15 · 16 · 18 | 임신/수유 · 켈로이드 · 지혈 | SELECT | 예 · 아니오 |
| 17 | 신체 내 금속장치 | CHECK | 없음 + 4 · **기타(★ 아님)** |
| 19 | 사용 가능한 언어 | CHECK | 8개 · 기타★ |
| 20 | 통역 필요 | SELECT | 예 · 아니오 |

- **시안과 다른 곳 / 주의**:
  1. **약관(확인됨 · 오늘 실호출 1회 · 공개 키 · 시스템 로그인 안 씀 → 해제할 것 없음)**: DEMO `get-questionnaire-agreements` = **1개뿐**(개인정보 · PERSONAL_INFORMATION · required true · 번역 en/ja/zh). **마케팅(ADVERTISEMENT)은 이 응답에 없음** — 시안의 2번째 약관은 HAR 제출본에서 가져온 것(V/form.json `_source.agreements`). 코드는 KOS 약관을 그대로 그리므로 **배포하면 DEMO 에선 1개만 보인다.** → 정할 것 ①.
  2. 금속장치 「기타」는 isSubText 아님 → 시안 규칙(기타 = [선택지][입력])을 적용하면 KOS 에 없는 입력 칸이 생김. 확인 안 됨: 시안이 이걸 어떻게 그렸는지(F18+ 는 「isSubText 전부」라 입력 없음이 맞음 · 추정).
  3. 메신저: 카카오톡 · 왓츠앱은 isSubText 아님 — 지금 코드는 메신저 질문 제목 비교로 「없음」 외 전부 아이디 칸(day.js:7883-7886 · SPEC-007 고침 10 ⑤ ①). 시안 줄 구조와 맞음.
  4. 과거 시술력 subText 「상세 내용 (선택)」 = KOS 원천 있음 → F29 「원천 없으면 뺌」 해당 안 됨(자리 글로 씀).
  5. 약관 번역 `id` 없음 → 인도네시아어 화면에선 한국어 약관 제목(지금도 같음 · AGREEMENT_KEY questionnaire_text.py:20).

## 3. 제출 경로

| 물음 | 답 | 근거 |
|---|---|---|
| 쪽 다시 나눠도 `answers[]` 그대로? | **예(확인됨)**. 본문은 모든 쪽 · 질문 · 선택지를 돌며 고른 것만 `{...선택지 원본, parentQuestionId, parentQuestionTitle, id, title, inputType, inputText, subText}` 로 만든다 — 쪽 번호 안 씀. 화면 쪽 묶음은 `pages` 를 질문 id/제목으로 재배열하는 화면 일 | day.js:7848-7866 · 서버는 4키만 검사 schemas:16 · 177-179 |
| 이메일 질문 숨기고 기본 값으로 | 화면에서 qid 6 을 그리지 않고, 제출 때 `{…INPUT_BOX 선택지, inputText: email}` 를 answers 에 넣으면 됨 — **서버 변경 없이 가능**(answers 는 키 통과). 단 DAY 제출 스키마에 `email` 칸 없음 → 서버 검사(필수 · 꼴) · DAY `customer.email`(models/customer.py:97) 반영을 원하면 스키마 + 서비스 변경. 미리 채움도 `prefill` 에 email 없음(KOS 방문객 읽기 identity.py:253-265 에 email 안 읽음) | 정할 것 ② |
| 메신저 · 방문 유형을 기본 정보로 | 화면 위치만 바뀌고 값은 같은 answers 줄 → **그대로 KOS 양식 답**(확인됨 · 위 첫 줄과 같은 이유) | day.js:7848-7866 |
| 동의 2개 제출 자리 | `agreements: KOS 약관 객체 + agreed` 그대로(day.js:8061-8064 · schemas:155-159). 화면을 시작으로 옮겨도 같은 상태값(`st.agreed`)이면 본문 동일. 마케팅은 KOS 가 안 주면 보낼 객체 자체가 없음(§2-1) | |
| 시작 화면 동의로 [시작] 막기 | 화면만으로 가능(`agreeOk` day.js:7843-7846 을 시작 단계 `canNext` 로). **서버는 필수 약관을 검사 안 함**(research.md:196) — 지금도 같음 | 정할 것 ③ |
| 건강 8 · 언어 필수 | KOS 질문에 필수 칸 없음 → **화면 강제만**(qid 목록 또는 한국어 제목으로). 서버 검사 없음 | 정할 것 ③ |

## 4. 재사용 부품(공개 /q · CSP `script-src 'self'; style-src 'self'; img-src 'self' data:` — C/web.py:38)

| 부품 | 지금 자리 | /q 에서 | 판정 |
|---|---|---|---|
| 생년월일 달력 | Jinja 매크로 `birth_button`·`birth_popover`(partials/reservations_dialogs.html:136-) + day.js:2430-2560 · 클릭 위임 day.js:5239 · 5277-5285 | 매크로는 서버 렌더라 /q(JS 그림) 에서 못 씀 → **같은 DOM 을 JS 로 만들면** 문서 위임 핸들러가 붙음(위임은 모든 페이지 · 추정: /q `draw()` 재그리기와 팝오버 상태 충돌 시험 필요). 머리 「년 · 월」 · 요일 한국어 고정 → 외국어는 `Intl`(시안 v2-3) | 가능 · M |
| DAY pick / day-combo | 매크로 `pick(...)`(reservations_book.html:83) · day.js:584-740 | 같음 — JS 로 `[data-day-combo]` DOM 생성. 시안 `qv2.js` 가 이미 동작을 다시 구현(V/qv2.js:275 · 539) | 가능 |
| `data-day-phone` 자동 `-` | **이미 /q 에서 씀**(day.js:8150-8183) | 그대로 | ✓ |
| SNS 아이콘 | DAY 에 없음(F38) · 시안 V/qv2-sns.js = Simple Icons 13.21.0 CC0 path + 브랜드색 | JS 로 `<svg><path fill=…>` 생성 = CSP 문제 없음(`fill` 속성은 style-src 대상 아님 · `el.style.x` CSSOM 도 허용 · 문자열 `style=""` 만 막힘). 파일 자리 = day.js 상수 또는 static 새 파일(라이선스 줄 = 기존 `*-LICENSE.txt` 선례 C/static) | 가능 · S |

## 5. i18n

- 지금 /q 글자 = C/presentation/questionnaire_text.py 34키(6개 언어) → 페이지에 JSON 으로 실음(public_pages.py:105). 시안 V/qv2-text.js = 같은 34키 + **새 3키**: `email` · `select`(「선택해주세요」 F22) · `namePassport`(「여권 영문명으로 적어 주세요」 F35) — ko 외는 코디 기본값.
- 넣을 자리 = questionnaire_text.py `TEXT` 에 3키 추가(파일 머리 「DAY 가 짓거나 번역하지 않는다」(:4) 원칙과 부딪힘 → 기록만, 결정은 코디). 달력 머리 · 요일 · 국가 이름 = 브라우저 `Intl`(새 글자 없음).
- 양식 · 약관 글자 = KOS `translsMap` 그대로(변화 없음).

## 6. 앱

- 앱에 문진 화면 **없음**(확인됨). [문진 QR] = `qrUrl`(웹 /q) 전체 화면 QR · [태블릿에 보내기] = `display-requests {kind, deviceId}` → 태블릿이 같은 웹 주소를 띄움(app/lib/ui/display_flows.dart:1-6 · 155-164 · 244 · 295-298). **앱 변경 불필요.**

## 7. 크기 · 위험

- 크기: **M**(day.js 문진 블록 다시 쓰기 ~700줄 + CSS ~30규칙 교체 + 서버 이메일 소폭). 시안 `qv2.js`(963줄) · `qv2.css`(791줄)가 동작 · 모양 원본이라 짓는 일은 적음.
- 오늘 저녁 위험 자리:
  1. 마케팅 약관 KOS 미제공(§2-1) — 시안대로 2개를 보이려면 DAY 가 짓게 됨(F13 「약관 = KOS 그대로」 위반).
  2. 쪽 재배열을 **한국어 질문 제목**으로 묶으면 다른 지점 · 양식 바뀜에 취약(지금 메신저도 제목 비교). qid 는 지점마다 다를 수 있음(추정).
  3. 달력 · combo 를 JS 재그리기 안에 붙이는 부분 — 화면 시험 없음 → 손 e2e 만.
  4. 이메일을 answers 로만 보내면 DAY 서버 검사 0(빈 값 · 꼴).
- 줄인다면 다음으로 미룰 후보: SNS 아이콘(F38 · F39) · 외국어 달력 `Intl` · 서버 필수 검사 · 이메일 DAY 저장.

## 정할 것

1. **마케팅 약관**: KOS DEMO 공개 약관 = 1개. (a) KOS 가 주는 대로 1개(시안 2개와 다름) · (b) KOS 설정에 마케팅 약관 추가 요청 · (c) 다른 지점(명동 prod)에서 2개 오는지 먼저 확인.
2. **이메일**: (a) 화면 → answers(qid 6) 로만 · 서버 무변경 · (b) 제출 스키마에 `email` 추가 + 서버가 answers 채움 + `customer.email` 반영.
3. **필수 강제(건강 8 · 언어 · 동의)**: 화면만 / 서버도 400.
4. **쪽 묶음 기준**: 한국어 질문 제목 / qid / KOS 쪽+제목 혼합.
5. **새 글자 3키**(email · select · namePassport) ko 외 번역 = 코디 기본값 그대로 넣나(questionnaire_text.py 원칙 :4 예외).
6. **금속장치 「기타」**(isSubText 아님) 입력 칸 없음으로 두나.
7. 오늘 범위에서 빼는 것(§7 끝 후보 중).
