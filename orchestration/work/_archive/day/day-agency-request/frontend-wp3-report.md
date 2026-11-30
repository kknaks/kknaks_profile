# day-agency-request WP-3 FE 결과 보고 — 에이전시 화면 `/agency` · 병원 쪽 보낸 쪽 이름 자리

## 상태: done (커밋 · push · PR 없음 — 워크트리 변경만)

## 수행 — 템플릿 · 조각 · 정적 파일

| 파일 | 내용 |
|---|---|
| `backend/day/routers/agency.py`(새) | `GET /agency` — 로그인 없이 템플릿 한 장 · CSP 그대로 · `Referrer-Policy: no-referrer` · `Cache-Control: no-store`. 화면 설정 `config()` = ext 경로 `/api/ext` · 병원 시간대 · 갱신 주기 30초 · 판정 지연 300ms · 글자 표 `TEXT`(SPEC-008 §2 「에이전시 임시 글자 목록」 · 비움 = 빈 글자) · 고르기 목록(국적 · 국가번호 · SNS · 성별 = 시안 v6 값 + DAY 표시 이름 · 통역 언어 = SPEC §3 이름표 · APP_LANGS 일곱) |
| `backend/day/routers/public_pages.py` | `router.include_router(agency_router)` 한 줄(`day/main.py` 는 allowed 밖이라 `/q` 와 같은 공개 라우터에 붙임) |
| `backend/day/templates/agency.html`(새) | `base.html` 확장 · body = `[data-day-ag]` + 설정 JSON + 아이콘 `<template>` 12개(innerHTML 없이 day.js 가 복제) |
| `backend/day/static/day.js` | `startAgency(main)`(~2,500줄 · prettier 후) + 부팅 한 줄 + `runtime.file`(Bearer 헤더 파일 받기 — A6) |
| `backend/day/styles/app.css` → `static/day.css`(빌드) | `day-ag-*` 배치 클래스 · 새 색 0(토큰만) · `@media (width <= 900px)` 한 칸 |
| `backend/day/templates/partials/reservations_request_list.html:23` | 「링키 / {시각}」 → `{{ [it.sender, it.partner_at]\|select\|join(" / ") }}` — BE 가 `read_list` 에 `sender`(Rule 14) 를 이미 넣음(확인) |
| `backend/tests/day/web/test_agency_page.py`(새) · `test_reservation_requests_screen.py`(가짜 값에 `sender` · 에이전시 이름 단언 1) | 화면 테스트 |

화면(시안 v6 전부 · 시연 막대 AG-X1 없음): 로그인 L1 · L2(띠 · 칸 빨강 · 비밀번호 비움 · 아이디 유지 · 429 = 같은 띠 빈 글자) · 머리(에이전시 \| 병원 · 탭 둘 · [로그아웃] = A2 → 토큰 버림) · 왼쪽 줄 「요청」 · 요청 현황(E4 updated_since 5분 겹침 · 커서 → 바뀐 「요청됨」/열린 스레드만 E5 · 묶음 「답변 대기중 n」 맨 위 · 「보낸 요청 n」 · 카드 순서 = 마지막 버전 `receivedAt` 최신 위 · 희망 일시 지남 빨강 · 「요청 {v1 시각}」) · 상세 요약 + 버튼(U-A4 표 — `reservationId` 로 고름) + 스레드(버전 카드 앞 → 뒤 · 병원 글 「병원 · {이름}」 · 내 글 = `author.name` · 변경 요청 + [이 시간으로 수정 요청] · 시스템 줄 · 입력부 = 요청됨 · 확정만 · E6 `authorName` 안 보냄) · [새 요청] 폼(판정 A3 · 시간 표 A4 · 원장/상담사 A7 · 화면 검사 = 시안 `validate` · E1 / E2 change · `funnelId` · `customerId` 안 보냄 · Idempotency-Key = 같은 본문이면 같은 키) · 철회(E3) · 취소 요청(E2 cancel) 창 · 요청 목록(조회 줄 · ‹ › 한 달 = 바로 조회 · 상태 다중 칩 + 「+n」 · 모두 빼면 A5 안 부르고 0건 · 합계 셋 = A5 totals · 표 8열 · 품목 접기(기본 접힘) · 구성 「└」 · 취소선 · 「방문 전」/「—」 · 상세 모달 1000×760 · 스레드 없는 예약 줄 = 예약 요약만 · 엑셀 A6 Blob 받기 + 토스트) · 401 어디서든 = 토큰 버리고 로그인 · 반응형(≤ 900 한 칸 · 목록 ↔ 상세 + ‹ · 표 → 카드 · 조회 줄 접힘 · 모달 화면 가득 · 폼 → 표 → 보내기 sticky).

## 검증 — 명령과 결과

| 명령 | 결과 |
|---|---|
| `uv run pytest -q backend/tests/day/web/test_agency_page.py backend/tests/day/web/test_reservation_requests_screen.py` | **27 passed** |
| `PYTHONPATH=. uv run pytest -q backend/tests/architecture/test_web_rules.py test_screen_copy.py` | **25 passed**(인라인 스크립트 0 · style 0 · innerHTML 0 · 템플릿 클래스 ⊂ 빌드 CSS · 화면 문구 표) |
| `PYTHONPATH=. uv run pytest -q backend/tests/architecture` | 390 passed · 3 failed → 내 것 1(`day-ag__root` CSS 없음) 고침 · **남은 2 = BE 진행 중(`public.py` agency_accounts · `funnel_id` 타입) — 무관** |
| CSS 빌드 `DAY_CSS_TOOLS=~/.cache/day-css-tools node backend/day/styles/build.mjs`(tailwind 4.3.4 = 잠금판) | 1회(+ root 클래스 뒤 1회) · 뜻밖의 유틸 0 |
| prettier 3.6.2 · eslint 10.15.0(+`day/owned-effects`) · stylelint 16.26.0(잠금판 · 스크래치패드 설치) | 모두 통과(day.js 는 prettier --write — 내 부분만 바뀜) |
| ruff check · ruff format · mypy(내 Python 3파일) | 통과 |
| jsdom 브라우저 흉내(스크래치패드 · 커밋 안 함 — 진짜 day.js + 서버 렌더 /agency + 계약 모양 가짜 ext 응답) | **51 PASS · 0 FAIL** · 호출 전부 `credentials: omit` · Bearer |
| grep `<script>` · `style=` (내 템플릿 2개) | 0 |

못 한 것(pending): 실제 브라우저 · 실물 ext(BE A1 ~ A7 실행) e2e · 모바일 실기 폭 확인 — e2e WP 몫. `scripts/check.sh` 전체는 BE 진행 중이라 돌리지 않음.

## 계약 대조 — SPEC · 시안

- 같음: A1(form · 응답 이름 셋) · A2 · A3(본문 = name + 식별값만 — `customerId` · `phoneticName` · `gender` 없음) · A4 · A5 · A6 · A7(`roleTags` DOCTOR / COUNSELOR) · E1 ~ E7 · 오류 모양 `error.code` · 401 → 로그인 · 칸 이름 바꾼 것 없음.
- 다름 / 기본값으로 정한 것:
  - 요청 현황 갱신 주기 **30초**(U-A2 「주기 = WORK」 — 값 없음) · 숨은 탭이면 5초 뒤 다시 봄.
  - 서버 400 `request_past_start` 만 기존 글 「지난 시각이에요 — …」 칸 오류로 · 그 밖 400 · 409 · 404 · 429 · 판정 · 시간 표 · 목록 · 엑셀 실패 = 글자 비움(아무것도 안 보임 · 버튼만 다시 켜짐).
  - 엑셀 파일 이름 = `Content-Disposition` 그대로 · 없으면 `reservations.xlsx`.
  - SNS 이름 = DAY 표시 이름(LINE · WhatsApp — 시안은 「라인」 · 「왓츠앱」) · 국적 이름 = DAY 표시 이름(「한국」 — 시안 「대한민국」).
  - 기간 날짜 = 브라우저 날짜 칸(시안 달력 창은 그려지지 않았음 — 리포트 ⑤).

## 이슈 · 코디가 확인할 것

1. **글자 표 위치**: 화면 글자는 `routers/agency.py` `TEXT`(키마다 SPEC 줄)에 두고 day.js 는 키만 씀 — `/q` 선례(`presentation/questionnaire_text.py`)와 같은 모양이지만 `presentation/` 이 allowed 밖이라 router 에 둠. 그래서 `tests/architecture/test_screen_copy.py` 표가 이 글자를 보지 않는다(대신 `test_agency_page.py` 가 day.js 한글 0 · 키 ⊂ 표 · 비움 줄 빈 글자를 지킴). `presentation/agency_text.py` 로 옮기거나 screen_copy 가 이 표를 읽게 할지 결정 필요.
2. `/agency` 등록 = `public_pages` 에 include(`day/main.py` 안 건드림) — main.py 에 직접 붙일지는 코디 판단.
3. architecture 실패 2건(BE 진행 중 `public.py`)은 BE 몫.
4. `day.js` 가 ~8,900줄로 커짐(JS 한 파일 규칙 · `ALLOWED_SCRIPTS`).

---

# 코드 검수 1 고침 — W5 · W6 (2026-11-28)

## 상태: done (커밋 없음)

- **W5** `static/day.js` `sendForm` — 서버 실패 중 `request_past_start` 만 내원 일시 칸 오류 · 그 밖 400 · 404 · 409 · 429 · 통신 실패 = `f.err = { server: T.formError }` → 폼 맨 위 AG-F3 머리 글 「보내지 못했어요 — 표시된 칸을 확인해 주세요」(이미 있는 글자 · 새 글자 0) · 칸 강조 없음 · 버튼은 켜진 채. 401 은 그대로 로그인으로.
- **W6** `TEXT` · `LANGS`(통역 언어 한글 이름) → `backend/day/presentation/agency_text.py`(새) · `routers/agency.py` 는 import 만(설정 모양 · 동작 변화 0). `tests/architecture/test_screen_copy.py` 에 `AGENCY_COPY_GROUPS`(SPEC-008 §2 줄 · §3 이름표 근거) + `test_에이전시_페이지_글자_표도_근거_표에_있는_것만`(그 표의 한글을 같은 정규식으로 뽑아 근거 표 ⊂ 확인). `test_agency_page` 는 `presentation.agency_text.TEXT` 를 본다.

## 검증
- `uv run pytest -q backend/tests/day/web/test_agency_page.py` — 7 passed
- `PYTHONPATH=. uv run pytest -q backend/tests/architecture` — **394 passed**(앞 판 BE 쪽 실패 2도 지금은 통과)
- ruff · ruff format · mypy(바뀐 4파일) · prettier(day.js unchanged) · eslint(owned-effects) 통과 · 인라인 0 · CSS 이번 판 안 건드림(손 CSS 0)
- jsdom 흉내(스크래치패드) 52 PASS · 0 FAIL — 새 줄: 서버 400 `invalid_request` → AG-F3 머리 글 · 칸 빨강 0 · 버튼 켜짐

---

# 연락처 입력 칸 — 숫자만 · 국가번호별 - 자동 (SPEC-007 고침 9 · SPEC-008 고침 5 · 2026-11-28)

## 상태: done (커밋 없음 · 서버 코드 안 건드림)

- **공용 함수 한 곳**(`static/day.js` · resJson 앞): `phoneDigits` · `phoneSplit` · `phoneKorea` · `phoneFormat(dial, value)` — SPEC-007 §3 ② 표(82 한국: 02 · 0xx · 2 · 그 밖 앞 칸 + 가운데 3(≤10자리)/4 + 끝 4 · 886 `[4,3,3]`/`[3,3,3]` · 81 `[3,4,4]`/`[2,4,4]` · 86 `[3,4,4]` · 852 `[4,4]` · 1 `[3,3,4]` · 61 `[4,3,3]`/`[3,3,3]` · 그 밖 = 숫자만 · 친 데까지만 묶음). 위임 동작: `input[data-day-phone]` 칠 때마다 다시 묶고 커서 = 친 숫자 뒤 · `[data-day-phone-box="국가번호 칸 선택자"]` 안 국가번호가 바뀌면(콤보 숨은 칸 change · select · 입력) 다시 묶음 · `htmx:configRequest` = 폼 안 `input[data-day-phone][name]` 값을 숫자만으로.
- **칸 전수**(grep): ① 병원 예약 등록 새 고객(RB-05 · `reservations_book.html` — `data-day-phone` · `inputmode="numeric"` · 상자 → `[data-day-res-bk-in="dial"]` · htmx 로 숫자만) ② 에이전시 폼 연락처(`startAgency` — 보이기 = phoneFormat · 상태 `f.v.phone` = 숫자만 · E1/E2/A3 본문 숫자만) ③ 고객 문진 웹 연락처(`startQuestionnaire` — 국가번호 칸 `data-day-phone-dial` · 번호 칸 묶음 · 제출 숫자만). 별도 「고객 등록」 화면은 웹에 없음(예약 등록 새 고객이 그 자리) · 고객 목록 검색 칸은 찾기라 제외. 글자 새로 0 · 인라인 0 · CSS 안 건드림.
- **시험**: `backend/tests/day/web/test_phone_fields_screen.py`(새 — 예약 등록 칸 렌더 · 공용 함수 한 곳 · 세 칸이 씀 · htmx 숫자만) · `scripts/frontend/tests/phone-format.test.mjs`(새 — 실제 day.js 함수를 꺼내 82 · 886 · 81 · 86 · 852 · 1 · 61 · 그 밖 · SPEC 예시 표 9줄 · 친 데까지만 · 커서 · 국가번호 바꾸기).

## 검증
- `node --test scripts/frontend/tests/*.test.mjs` — 146 passed(새 5 포함)
- `uv run pytest -q backend/tests/day/web` — 299 passed · `PYTHONPATH=. uv run pytest -q backend/tests/architecture` — 394 passed(처음 1 fail = 내 시험이 700줄 넘김 → 새 파일로 나눔)
- prettier · eslint(owned-effects) · ruff · mypy 통과 · jsdom: 위임 동작(입력 묶음 · 국가번호 바꾸기 · configRequest 숫자만) 3/3 · 에이전시 흉내 55/55(연락처 886 묶음 · 다시 묶음 · 보낼 때 숫자만)
- 주의: 한국 휴대 11자리는 10자리까지 「010-123-4567」로 보였다가 11번째 숫자에서 「010-1234-5678」로 바뀜(흔한 입력 방식 · 친 데까지만 규칙).

# 고침 6 — 셀렉터 day-combo · 시간 표 회색 (task_7bdcde0f2049 · 보충 2 포함)

## 한 것
- 에이전시 폼 기본 <select> 10개(국적 · 성별 · 국가번호 · SNS · 날짜 · 시각 · 예약 그룹 · 원장 · 상담사 · 통역 — grep 으로 다시 셈 · 에이전시 화면의 다른 기본 select 없음) → day.js combo_ 가 ui.html combobox 와 같은 DOM(div.day-combo[data-day-combo] · hidden input · .day-combo__trigger[data-day-pop] · .day-pop.day-combo__list[role=listbox] · .day-combo__opt[aria-selected] + 체크 아이콘)을 그림. 열기 · ↑↓ · 바깥 누르면 닫힘 · Tab 닫힘 · 고른 줄 체크 = 문서 공용 togglePop · pickOption 그대로(새 부품 없음). 고른 뒤 포커스 = 새 트리거 · 30초 갱신 중 열린 목록은 다시 열림.
- 시각 목록 = 고른 날 A4 groups[].times 중 고른 그룹 것(날짜별 A4 캐시 · 호출 키 a4-<날짜>) · 그룹 없으면 시각 칸 꺼짐 · 그룹/날짜를 바꿔 지금 시각이 목록에 없으면 비움(병원 resBookSlots 와 같음). 10분 간격 10~22시 목록 지움.
- AG-T2: 줄 = A4 rows[].startMin 그대로(보충 2 — 09:30 오픈이면 09:30 · 10:30 …) · rows[].closed[i] true = td.day-ag-off 안 div.day-res-gray(예약 현황 회색 클래스 재사용) · 숫자 · 버튼 없음. 「—」(T.past) · 브라우저 isPast 판정 지움(isPast 는 보내기 전 errPast · 카드 늦음 표시에만 남음). 칸 누르기 = 날짜 · 그룹 · 그 줄 [startMin, +60) 에 든 그 그룹 첫 times — 없으면 시각 비움(보충 2 ③).
- CSS(app.css → day.css 다시 빌드): 죽은 .day-ag-box > select / .day-ic 규칙 지움 · 콤보 오류 테두리(.day-ag-form .day-combo__trigger.ms-input--error = --ms-red) · .day-ag-off 크기(.day-ag-slot 과 같게). agency.html 아이콘 <template> 에 combo-chevron(chevron-down-20 16) · combo-check(check 16) 추가. 인라인 · 새 글자 없음. 서버 코드 안 건드림.

## 시험
- 새 scripts/frontend/tests/agency-form.test.mjs(3) — 진짜 day.js + /agency 고정본(fixtures/agency-page.html · 새 pytest 가 지금 렌더와 같은지 지킴): 콤보 10개 · select 0 · ↓ 열기 · 바깥 닫힘 · 체크 · 포커스 / 그룹 바꾸면 시각 목록 바뀜 · 비움 · 그룹 없으면 못 고름 / 줄 startMin · closed 회색 · 못 누름 · 첫 times · times 없으면 시각 비움.
- test_agency_page.py +2(고정본 · 콤보/표 소스 규칙). A4 새 모양(groups[].times · rows[].startMin · closed)은 시험 픽스처로 넣음 — BE 응답이 바뀌면 그대로 맞음.

## 검증
- node 149 passed · web pytest 301 passed · architecture 394 passed · eslint · stylelint · prettier · CSS --check · ruff · mypy 통과 · 에이전시 jsdom 흉내 71/71.
- 주의: A4 rows 에 startMin 이 없으면(옛 hour 응답) 줄 머리가 00:00 으로 보임 — BE #973 반영 전제.

# 고침 9 — 생년월일 연 · 월 · 일 콤보 · 판정 뱃지 제목 옆 (task_bbf95933bd0a)

## 한 것
- 생년월일 = day-combo 3개(by · bm · bd — 고침 6 combo_ 그대로 · 새 부품 없음). 연 = 올해 → 1900 내림차순 · 월 01 ~ 12 · 일 01 ~ (고른 연 · 월의 날 수 · 연 없으면 윤년으로 셈) · 단위 글자 없이 숫자만 · 빈 줄 = 기존 T.choose 「선택」. 셋 다 골라야 v.birth = YYYY-MM-DD · 하나라도 비면 ""(idents · A3 · E1/E2 에서 빠짐 — 보내는 값 · 계약 변화 0). 연 · 월을 바꿔 고른 일이 없는 날이 되면 일 비움(평년 2/29 · 2/30 · 4/31). 수정 요청 불러오기 = birthDate 를 셋으로 나눔(형식이 YYYY-MM-DD 가 아니면 비움 · 범위 밖 연이면 목록에 더해 보임). aria-label = T.birthDate 셋 다(있는 글자만). 쓰지 않게 된 phBirth 「YYYY-MM-DD」 키 지움(W4 와 같은 이유).
- 판정 = 「고객」 제목 옆 한 줄(.day-ag-sec__h) · 칸 아래 칩 자리 없앰. 뱃지 = DAY 사각 뱃지 day-badge + 새 크기 day-badge--l · 색 = 지금 tone 그대로(판정 전 gone · 초진 going-wait · 재진 gray · 여러 명 red) · 글자 그대로(판정 전 안내 · 고객 확인 필요 그대로 뱃지 옆) · 실패 = 뱃지 없음(OQ-Q04 비움). data-day-ag-judge = 상태(before · new · returning · ambiguous · fail).
- **크기 클래스 재사용 못 함**: day-badge 에는 크기 변형이 하나도 없음(app.css grep — 예약 현황 · 차트 모두 기본 11px). 차트 머리 큰 라벨 뱃지(.day-content-badge--label 12px · 4/3 여백)는 ms-badge 용이고 :not() 규칙이 회색을 강제해 tone 색을 덮음 → 같은 치수(12px · padding 4px 6px 3px)로 .day-badge--l 하나를 G6 뱃지 묶음에 더함(높이 22px). 더 크게가 필요하면 이 한 줄만 바꾸면 됨.
- CSS: .day-ag-ymd(연 1.4 : 월 1 : 일 1 · 간격 6 · 트리거 안쪽 여백 10) · .day-ag-sec__h · .day-badge--l. day.css 다시 빌드.

## 안내 글(AG-F1) 확인 — 맞음 · 그대로
- SPEC 008:304 AG-F1 은 안내 「생년월일 · 연락처 · SNS · 이메일 중 하나 이상 넣어 주세요」를 폼 칸 목록의 고정 요소로 둠(보이는 조건 없음). 코드 = 늘 보이고 · 보내기 검증에서 식별값이 없으면 같은 자리가 오류 줄(errIdent)로 바뀜 → SPEC 대로. 스크린샷에서 「초진」과 같이 보인 것은 정상(안내는 고정 · 판정은 별개). 이제 판정이 제목 옆으로 가서 둘이 붙어 보이지 않음.

## 시험 · 확인
- agency-form.test.mjs +4(총 8): 3 콤보 → 값(둘만 고르면 A3 안 부름 · 셋 다 = birthDate 1992-04-18) · 연 목록 · 숫자만 · aria-label / 2024→2023 평년 2/29 비움 · 4/31 · 2/30 비움 · 일 수 / 수정 요청 불러오기 나눠 채움(카드 → [수정 요청]) / 뱃지 = 제목 옆 하나 · 판정 전 · 초진 · 재진 · 여러 명 + 고객 확인 필요 · 실패 = 뱃지 없음 · 큰 크기 · 상태별 tone. 콤보 수 단언 10 → 13.
- /agency 고정본 다시 씀(phBirth 빠짐). 실제 Chrome(headless) 로 진짜 day.css 렌더 측정: 폭 390(iframe) = 생년월일 줄 14 ~ 371px(폼 385 안 · 연 142 · 월 102 · 일 101) 한 줄 · 폭 1280 = 반 칸 안 연 102 · 월 72 · 일 73 · 뱃지 높이 22px · 스크린샷 scratchpad shot/m390.png · d1280.png.
- 검증: node 154 passed · web 301 · architecture 394 · eslint · stylelint · prettier · CSS --check · ruff 통과. 서버 코드 안 건드림 · 커밋 안 함.
