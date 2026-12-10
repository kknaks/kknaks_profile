# research — day-status-fix1 · 예약 상세 · 원내 현황 · 시술실 관리 버그 7건 원인 조사

- 코드 기준: `CENTURION_DAY` `origin/dev` = `4a507d0c`(이하 `파일:줄` 은 전부 이 ref · `git show 4a507d0c:<path>` 로 읽음 · 체크아웃 안 바꿈)
- 스펙 기준: `mediness-mediness` `origin/main` = `667bc495` `products/day/20-spec/` — SPEC-007(`spec-007-reservation-detail.md`) · SPEC-010 · SPEC-011
- dev 실데이터: DB `day_dev` 읽기 전용(`PGOPTIONS=-c default_transaction_read_only=on` · SELECT 만 · `ssh -N day-db` 터널) — #6 에만 썼다. dev 웹은 열지 않았다(로그인 · KOS 자리 영향 회피).
- 코드 · 설정 · DB 는 하나도 고치지 않았다. 결정은 하지 않고 §8 「정할 것」에 모았다.

## 0. 요약 표

| # | 원인 한 줄 | 확인 | 고칠 자리 | 크기 |
|---|---|---|---|---|
| 1 | 성명 입력이 `kv_line` 의 내용 폭 `<div>` 안에 갇혀 있고, `<input size="1">` 의 기본 폭이 거의 0 이라 상자가 패딩 크기까지 줄어든다 | 확인됨(코드) | 2(#4 와 같이 하면 #4 에 흡수) | S |
| 2 | `day.js` `placePop` 이 콤보 목록 폭을 **트리거 폭에 고정**(`style.width = r.width`)하고, 항목 글자에 `nowrap` 이 없다 → 좁은 국가번호 칸(≈127px)에서 「+82 대한민국」이 꺾인다 | 확인됨(코드) · 폭 수치는 스크린샷으로 잰 추정 | 2 | S |
| 3 | 두 칸 줄이 `flex: 1 1 0` 이라 **패딩·테두리가 큰 칸이 더 넓어진다** — 입력 상자(`ms-input` 패딩 16+16)가 콤보 바깥 상자(패딩 0)보다 34px 넓다. 글자 들여쓰기 차이도 같은 원인(입력 16px vs 콤보 8px) | 확인됨(코드) | 2 | S |
| 4 | 예약 상세 보기 · 수정 · 저장 경로 어디에도 `name_pronunciation` 이 없다. KOS `phoneticName` 쓰기는 **이미 있다**(고객 차트와 같은 `visitor_personal` 경로) | 확인됨(코드) | 서버 5 + 앱 1(선택) + 스펙 1 | M |
| 5 | 스펙이 일부러 `{날짜} {시작}-{끝}` 을 남겼다(SPEC-007 U-4 · 고침 19 R1 「같은 꼴로 바꾸지 않는 글자」). 코드는 스펙대로 | 확인됨(코드 · 스펙) | 웹 1 + 앱 1 + 스펙 2 · 테스트 1 | S(+스펙 개정) |
| 6 | **같은 사람이 DAY 직원 행 둘**(「이건학」 직무 관리자 `d612…` · 직무 원장 `baf51…` · KOS 직원도 둘). 시술 줄의 원장은 관리자 행이라 「시술 중」 · 방 이동은 관리자 행에 붙고, 의국 · 원장 묶음의 「이건학」(원장 행)은 할 일이 없어 그 자리에 남는다. 직무별 분기 아님 | 확인됨(dev DB) | 코드 0(데이터) · 선택 1 | S |
| 7 | 원내 현황: SSE `reservation` 신호마다 `#hospital-board-main` **전체를 outerHTML 로 교체**하고, 도면 칸 자리는 CSP 때문에 HTML 에 없이 `htmx:load`(교체 뒤 **20ms settle 뒤**)에 JS 가 놓는다 → 그 사이 한 번 칸이 흩어진 모양이 그려진다. 판 번호(version)로 「바뀐 게 없으면 안 받기」도 없다. 시술실 관리: 동기화 신호 수신기는 **없다**(확인됨) — 방 누르기 · 탭 · 저장 결과마다 `#room-settings` 전체를 같은 방식으로 바꿔 끼우는 게 번쩍임 원천 | 원내 현황 확인됨(코드) · 시술실 관리 「동기화 때」 장면은 확인 안 됨 | 원내 현황 3 · 시술실 관리 2 | M |

---

## 1. #1 성명(여권) 입력칸이 「L..」 로 잘림

**원인(확인됨)**: 성명 줄은 두 칸 줄(`kv_pair`)이 아니라 한 칸 줄(`kv_line`)이다. `kv_line` 은 값을 `<div>{{ caller() }}</div>` 로 감싸는데, 이 `<div>` 는 `.day-res-dt__v`(flex · `justify-content: space-between`) 안의 **내용 폭 flex 항목**이다. 안의 `<label class="ms-input day-input--ss day-res-dt__grow">` 는 `flex: 1`(`.day-res-dt__grow`)을 갖지만 부모 `<div>` 가 flex 가 아니라 효과가 없고, `<input size="1">` 의 기본 폭이 한 글자라 상자 = 패딩 32 + 한 글자 폭으로 줄어든다.

근거:
- `backend/day/templates/partials/reservations_detail.html:52-54` — `kv_line` = `<div class="day-res-dt__v"><div>{{ caller() }}</div>…`
- `reservations_detail.html:181` — `{% if foreign %}{% call kv_line("성명(여권)") %}{{ f_input("name", …) }}{% endcall %}{% endif %}`
- `reservations_detail.html:60-61` — `f_input` = `<label class="{{ ui.input_box('ss') }} day-res-dt__grow"><input type="text" size="1" …>`
- `backend/day/styles/app.css:7113-7115` `.day-res-dt__grow { flex: 1 }` · `app.css:7164-7172` `is-line` 값 = flex · `space-between`
- `backend/day/static/medikit.css:58` `.ms-input { display:flex; padding: 0 16px; … overflow:hidden }` · `:62` 안쪽 input `flex:1; min-width:0`

스펙: SPEC-007 §「D5 [고객 정보 수정]」(spec-007 줄 1032) — 성명(여권) = 「글 인풋」 · 모양은 줄 1040 「보기 · 수정 모두 28px 줄」. 폭에 대한 글은 없다(「칸이 제대로 보임」은 스펙에 없음 — 다만 잘리는 칸을 정한 글도 없음).

고칠 자리 전수:

| 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|
| 성명 줄을 두 칸 줄로(#4 `성명(여권)/발음`) | `reservations_detail.html:181` → `kv_pair("성명(여권)/발음")` + `f_input("name")` + `f_input("name_pronunciation")` | 두 입력 모두 `ms-input` 이라 패딩이 같아 정확히 반반 · 잘림 해소 | 내국인 처리(§8 Q4-1) |
| (#4 를 안 할 때) 한 칸 줄 값 `<div>` 가 줄을 채우게 | `reservations_detail.html:53` `kv_line` 의 `<div>` 에 클래스(예 `day-res-dt__grow`) 또는 CSS `.day-res-dt__kv.is-line > .day-res-dt__v > div:first-child { flex:1; min-width:0 }` | 성명 칸이 줄 끝까지 | `kv_line` 은 연락처 · SNS · 생년월일 · 국적 · 신분확인 · 초진 문진 보기 줄에도 쓰임(`reservations_detail.html:196-217`) — 오른쪽 단추가 있는 줄(신분확인 · 초진 문진)에서 단추가 밀리는지 화면 확인 필요 |

같은 매크로를 쓰는 다른 화면: 없음.
```
$ git grep -n "kv_line\|day-res-dt__kv" 4a507d0c -- backend/day/templates | cut -d: -f2 | sort -u
backend/day/templates/partials/reservations_detail.html      ← 이 파일 하나
```
앱(Flutter)은 예약 상세에 [고객 정보 수정]이 없다 — `app/lib/ui/reservation_detail.dart:7` 「[고객 정보 수정](D5)은 앱에 없음(읽기 전용)」.

---

## 2. #2 국가번호 목록 항목이 두 줄로 꺾임

**원인(확인됨)**: 콤보 목록(`.day-combo__list`)을 열 때 `day.js` 가 목록 폭을 트리거 폭과 **같게 고정**한다. 항목 = 패딩 15+15 · 글자 · 간격 16 · ✓ 16 이고 글자 `<span>` 에 `white-space: nowrap` 이 없어서, 글자 칸이 모자라면 꺾인다.

근거:
- `backend/day/static/day.js:582-586` — `const w = Math.max(pop.offsetWidth, pop.matches(".day-combo__list") ? r.width : 0); if (pop.matches(".day-combo__list")) pop.style.width = \`${r.width}px\`;`
- `backend/day/styles/app.css:1025-1039` `.day-combo__opt { gap:16px; padding:15px; … }` — nowrap 없음 · `app.css:1011-1016` 트리거 값(`.day-combo__value`)에만 nowrap
- `reservations_detail.html:80` 항목 = `<span>{{ t }}</span>{{ icon('check', 16) }}`
- 글자 = `backend/day/services/reservation_detail.py:366` `"label": f"+{d} {dict(rules.NATIONS)[c]}"` → 「+82 대한민국」(한 줄 글자, 꺾임은 폭 때문)

폭(추정 · 스크린샷 02 에서 잼 · 표시 배율 1.49 × 레티나 2): 국가번호 트리거 ≈ 127 CSS px → 글자 칸 ≈ 127 − 30 − 16 − 16 = **약 65px**. 「+81 일본」(약 60px)은 들어가고 「+82 대한민국」(약 88px) · 「+886 대만」(약 64~70px)은 넘친다 — 증상과 맞다.
⚠ #3 을 고쳐 두 칸을 반반으로 맞춰도 국가번호 칸은 약 142px → 글자 칸 약 80px 로 「+82 대한민국」은 **여전히 꺾인다**(추정). #2 는 따로 고쳐야 한다.

스펙: SPEC-007 D5 표(줄 1033) 「국가번호 셀렉트」 · 목록 = 등록 창과 같은 `DIALS`. 목록 폭 · 꺾임은 스펙에 없음.

`placePop` 폭 규칙을 함께 받는 곳(전수):
```
$ git grep -n "day-combo__list" 4a507d0c -- backend/day/templates backend/day/static/day.js
reservations_book.html:28      예약 등록 창 pick()  — 국가번호 · SNS · 그룹 · 시간 · 유입 · 원장 · 귀가희망 · 통역 · 국적
reservations_detail.html:78    예약 상세 수정 f_select() — 국가번호 · SNS 종류 · 성별 · 국적
room_settings_side.html:16     시술실 관리 사이드 콤보
ui.html:151                    ui.combobox() — 호출 15곳(고객 목록 · 고객 필터 · 고객 정보 편집 · 직원 설정 · 구매 창 · kit)
day.js:584 · 586 · 608 · 9594  폭 고정 · 왼쪽 맞춤 · /agency(JS 로 만든 콤보)
$ git grep -n "combobox(" 4a507d0c -- backend/day/templates | wc -l   → 15
```

고칠 자리 전수:

| 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|
| A. 예약 상세 28px 콤보만 항목 한 줄 · 목록은 글자만큼 넓어짐 | CSS `.day-combo--ss .day-combo__opt > span { white-space: nowrap }` + `day.js:586` 을 `.day-combo--ss` 목록은 `style.minWidth = r.width`(폭 고정 대신 하한) | 예약 상세 4개 콤보만 바뀜 · 목록이 트리거보다 넓어질 수 있음(왼쪽 맞춤 그대로 `day.js:608`) | `.day-combo--ss` 를 쓰는 곳은 `reservations_detail.html:73` 하나(`git grep -n "day-combo--ss"` 결과 1곳) — 파급 없음 |
| B. 모든 콤보에 같은 규칙 | `app.css:1025` `.day-combo__opt > span { white-space:nowrap }` + `day.js:586` 전부 `minWidth` | 모든 콤보 목록이 「글자 한 줄 · 트리거 이상」 | 위 15+곳 목록 폭이 바뀐다(긴 상품명 · 직원 이름 목록) — 화면 전수 확인 필요 |
| C. 글자를 줄임(「+82」만) | `reservation_detail.py:366` · `:459` | 꺾임 없음 | 등록 창 목록 글자도 바뀜(같은 `dials`) · 「목록 = 등록 창과 같은 목록」(spec 줄 1036) 과 어긋남 |

예약 등록 창(`reservations_book.html:71-72`)은 국가번호 칸이 `grid-template-columns: 150px …`(`app.css:8006-8010`)라 지금은 꺾이지 않는 것으로 보인다(확인 안 됨 — 화면 미확인). 앱 해당 없음.

---

## 3. #3 두 칸 줄 오른쪽 칸 시작선 · 글자 들여쓰기 불일치

**원인(확인됨)**:
1. **폭** — `is-pair` 줄은 `display:flex` + 자식 `flex: 1 1 0; min-width: 0`(`app.css:7174-7180`). 전역 `box-sizing: border-box`(`medikit.css:18`)에서 `flex-basis: 0` 은 테두리 상자를 0 으로 잡지만 패딩 + 테두리 밑으로는 못 줄어서, **남는 공간을 똑같이 나눈 뒤 각 칸 = 나눈 몫 + 자기 패딩 · 테두리**가 된다.
   - 연락처 · SNS 줄: 왼쪽 = `div.day-combo`(패딩 0 · 테두리 0 — 패딩은 안쪽 `button.day-combo__trigger` 에 있음) / 오른쪽 = `label.ms-input`(패딩 16+16 · 테두리 1+1 = 34px) → **오른쪽이 34px 넓다**.
   - 생년월일 줄: 왼쪽 = `div.day-res-birth`(패딩 0) / 오른쪽 = `div.day-combo`(패딩 0) → 반반.
   - 그래서 연락처 · SNS 의 왼쪽 셀렉트가 생년월일 칸보다 약 17px(= 34/2) 짧고 오른쪽 칸 시작선이 어긋난다. 스크린샷 03 의 458 vs 492(표시 단위 · 2배) = 34 → CSS 17px 와 맞다.
2. **글자 들여쓰기** — 입력 상자 = `.ms-input { padding: 0 16px }`(`medikit.css:58`) · `.day-input--ss` 는 높이 · 모서리만 바꾸고 패딩은 그대로(`app.css:621-624`) / 콤보 = `.day-combo--ss .day-combo__trigger { padding-inline: 8px }`(`app.css:10752-10757`). 그래서 「기타」 · 「여성」(콤보)은 8px, 「nomadaz」 · 「1990.01.01」(입력)은 16px 들여진다.

근거: `reservations_detail.html:55-57`(kv_pair) · `:186` · `:190` · `:192` · `app.css:7174-7180` · `medikit.css:18` · `:58` · `app.css:621-624` · `:10752-10757`.

스펙: SPEC-007 줄 1040 「(고침 19 보충 2 E3) 수정 중 두 칸 줄(연락처 · SNS · 생년월일/성별) = **반반(1fr 1fr)** · 칸 사이 같은 간격 · 왼쪽 · 오른쪽 끝 맞춤」 — **지금 코드가 스펙(1fr 1fr)과 다르다**(flex 1 1 0 은 패딩이 다르면 반반이 아님). 글자 들여쓰기는 스펙에 없음.

고칠 자리 전수:

| 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|
| 두 칸 줄 = 그리드 반반 | `app.css:7174-7180` → `.day-res-dt__kv.is-pair > .day-res-dt__v { display:grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 8px }`(자식 flex 규칙 삭제) | 세 줄(+#4 성명/발음 줄) 모두 같은 열 경계 · 오른쪽 칸 시작선 하나 = 스펙 1fr 1fr | `is-line` 의 `gap: 4px`(`app.css:7167`)와 간격 값을 맞출지(지금 4px) — 시안 E2 기준 확인. 사용자 말 「생년월일 칸 폭 기준」 = 생년월일 줄은 지금도 반반이라 결과가 같다 |
| 들여쓰기 통일 | `app.css:621` `.day-input--ss` 에 `padding-inline: 8px` 추가 | 입력 글자도 8px → 「기타 / nomadaz」 시작 맞음 | `.day-input--ss` 쓰는 곳 = 예약 상세뿐(아래 grep) — 파급 없음. 생년월일 칸의 달력 단추 자리(`app.css:3317-3322` `right: 8px`)는 그대로 |

```
$ git grep -n "is-pair\|kv_pair" 4a507d0c -- backend/ app/ | grep -v static/day.css
app.css:7174 · 7177 / reservations_detail.html:55-57 · 186 · 190 · 192 / tests/day/web/test_reservation_fix3_screen.py:482-484 · 581
$ git grep -n "day-input--ss\|input_box('ss')" 4a507d0c -- backend/day/templates backend/day/static/day.js
reservations_detail.html:59 · 61 · 192 / ui.html:42(정의)          ← 예약 상세 한 화면
```
- 예약 등록 창은 `is-pair` 를 안 쓴다(`day-res-bk__ct` 그리드 150px · `app.css:8006`) — 영향 없음.
- 앱: 예약 상세 수정 칸 없음(§1) — 영향 없음.
- 테스트: `tests/day/web/test_reservation_fix3_screen.py:482-484 · 581` 은 `is-line is-pair` 클래스 문자열을 정규식으로 센다 — 클래스 이름을 유지하면 그대로 통과.

---

## 4. #4 예약 상세에 고객 한국어 발음 없음

**원인(확인됨)**: 예약 상세의 고객 값 · 수정 폼 · 허용 칸 · 저장 패치 어디에도 `name_pronunciation` 이 없다. 반면 KOS 쓰기 경로(`visitor_personal` 의 `profile`)는 `name_pronunciation` ↔ `phoneticName` 을 **이미 지원**한다(고객 차트 「기본 정보」 편집이 쓰는 것과 같은 함수).

### 4-1. 발음이 빠진 자리(전수)

```
$ git grep -n "pronunciation\|phoneticName" 4a507d0c -- backend/day/templates/partials/reservations_detail.html \
    backend/day/services/reservation_customer.py backend/day/routers/reservation_customer.py app/lib/ui/reservation_detail.dart
(결과 없음)
$ git grep -n "pronunciation" 4a507d0c -- backend/day/services/reservation_detail.py
reservation_detail.py:144   "local": c.name_pronunciation   ← customer_card()(등록 창 · 미리보기 카드 C) 뿐, 상세 D 에는 없음
reservation_detail.py:586   찾기 조건(ilike)
```

| # | 층 | 자리 | 지금 | 필요한 것 |
|---|---|---|---|---|
| a | 서비스(보기 값) | `services/reservation_detail.py:259-282` `detail["customer"]` | `name` · `passport_name` · 연락처 … 발음 없음 | `"pronunciation": customer.name_pronunciation` |
| b | 서비스(수정 값) | `services/reservation_detail.py:348-368` `customer_form` | `name` 만 | `"name_pronunciation": customer.name_pronunciation` |
| c | 템플릿 보기 | `reservations_detail.html:196` `kv_line("성명(여권)")` | 성명만 | `성명(여권)/발음` 한 줄 두 값(빈 발음 = `—`) |
| d | 템플릿 수정 | `reservations_detail.html:181` | `f_input("name")` 만 | `kv_pair("성명(여권)/발음")` + `f_input("name_pronunciation", "발음", cf.name_pronunciation)` (#1 동시 해결) |
| e | 라우터 허용 칸 | `routers/reservation_customer.py:47-49` `CUSTOMER_FIELDS` | 8칸 · 그 밖 = 400 `unknown field`(`:60-63`) | `"name_pronunciation"` 추가(안 하면 저장 시 400) |
| f | 저장 패치 | `services/reservation_customer.py:121-138` `profile_patch` | `name` · 연락처 · SNS | `if "name_pronunciation" in form:` 빈 값 = `None`(선택값) · 한도 `LIMITS["name_pronunciation"] = 150`(`customer_profile.py:55`) · `\x00` 거절 · 바뀌면 `patch["name_pronunciation"]` |
| g | 앱(읽기 전용) | `app/lib/ui/reservation_detail.dart:366` · `app/lib/model/reservation.dart:274-297` | 성명(여권)만 | 앱에도 보일지 = §8 Q4-3 (서버 a 를 넣으면 앱 응답에도 키가 생김 — 앱 상세도 `detail_view` 를 씀 · `reservation_detail.py:169-171` docstring 「앱 상세」) |
| h | day.js | 해당 없음 | 수정 폼은 HTMX `form=` 속성 제출(`reservations_detail.html:180`) — JS 가 칸 목록을 들고 있지 않음 | 변경 없음(확인: `grep -n "reservation-customer-form\|data-day-res-cust" day.js` 에 칸 이름 목록 없음) |

### 4-2. 그대로 쓰는 것(재사용 확인)

| 단계 | 자리 | 발음 지원 |
|---|---|---|
| 지금 값 · 이전 값 | `services/customer_profile.py:53-55` `LIMITS` · `:112-117` `values()` | ✅ `name_pronunciation` 포함 → `profile_before` 에 실림(`reservation_customer.py:222 · 243`) |
| 큐 적재 | `services/customer_personal.py:42-85` `queue(profile=…)` | ✅ 칸 이름 무관(dict 그대로 봉함) |
| KOS 보내기 | `emr/kos/identity.py:197-235` `send_visitor_personal` → `mapper_personal.merge` | ✅ `mapper_personal.py:8-13` `SCALARS["name_pronunciation"] = "phoneticName"` · `:33-37` `payload["phoneticName"] = patch or ""` |
| 확인(다시 읽기) | `identity.py:150` · `mapper_personal.py:20-30` `profile()` | ✅ `phoneticName` 읽어 비교 |
| 연결 없는 병원 | `reservation_customer.py:170-180` `_apply_day` → `customer_personal.apply_profile`(`customer_personal.py:138-143` setattr) | ✅ |
| 중복 고객 검사 | `mapper_personal.py:17` `IDENTITY` | 발음은 IDENTITY 밖 → 중복 검사 안 탐(고객 차트와 같음) |

→ 서버 저장 · KOS 쓰기 로직은 **새로 만들 것 없음** — 폼 칸 · 허용 칸 · 패치 한 갈래만 더하면 된다.
고객 차트 쪽 보기 `partials/customer_info.html:47` `item("한국어 발음", …)` · 수정 `customer_info_editor.html:46` `field("한국어 발음", "name_pronunciation")` 는 **다른 매크로 체계**(고객 차트 카드)라 그대로 가져다 쓰기는 어렵다 — 같은 서버 경로를 쓰는 것으로 재사용 끝.

확인 안 됨: KOS 가 `phoneticName = ""`(발음 지우기)를 받는지 — 실물 호출 안 함. 고객 차트 편집도 같은 `merge` 로 `""` 를 보내므로 같은 결과일 것(추정).

### 4-3. 스펙

- SPEC-007 U-3 줄 목록(spec 줄 294) · D5 수정 칸 표(줄 1030-1036)에 **발음 줄 없음** → 스펙 개정 필요(U-3 「줄」 · D5 표 한 행 · 「모양」 줄 1040 의 두 칸 줄 목록에 `성명(여권)/발음` 추가).
- 데이터 칸은 스펙에 이미 있음: 줄 555 「이름 · 성명(여권) … | `customer.name` · `name_pronunciation` …」.
- 참고(곁가지): U-3 줄 290 「**이름** = 외국인이면 `name_pronunciation` → 없으면 `name`」인데 코드 머리 이름은 `cu.name`(`reservations_detail.html:161` · `reservation_detail.py:260`) — 스펙과 코드가 다르다. 이번 #4 와 함께 정할지 §8 Q4-4.

---

## 5. #5 예약 일시가 `16:00-16:30` 범위로 나옴

**원인(확인됨)**: 스펙대로다. SPEC-007 U-4(spec 줄 310) 「**예약 일시** = 날짜 + `HH:MM-HH:MM`(끝 = `reserved_end_at` …)」 · 고침 19 R1(줄 974) 「**같은 꼴로 바꾸지 않는 글자**: 예약 상세 「예약 일시」 `{날짜} {시작}-{끝}`(U-4 · 시안 D1)」 — 등록 창 시간 목록만 시작으로 바꾸고 상세는 범위를 남기기로 했던 결정이다. 끝 = 시작 + 그룹 `interval_minutes`(`services/reservation_book.py:259`) 라 사용자가 고른 값은 시작 하나다.

`reserved_end_at` 을 **글자로** 보여 주는 표면(전수):
```
$ git grep -n "reserved_end_at" 4a507d0c -- backend/day app/lib | grep -v "models/\|migrations"
dtos/reservation.py:60 · dtos/sync_rows.py:181 · emr/normalized.py:470 · emr/kos/mapper.py:584 · emr/sync_*.py   ← 저장 · 동기화
policies/reservations.py:253                ← 현황판 카드 세로 길이(_card_span) — 글자 아님
queries/reservation_detail.py:298            ← 겹침 검사 — 글자 아님
queries/reservations.py:150 · 170            ← 현황판 조회
services/ext_detail.py:113 · ext_reservations.py:215 · 275   ← ext API `end`(ISO) — 계약
services/reservation_detail.py:289           ← 예약 상세 `reservation.end`  ★ 화면 글자
$ git grep -nE "start.{0,20}(~|-).{0,10}end" 4a507d0c -- backend/day/templates   → reservations_detail.html:234 하나(나머지는 data-* 숫자 · 고객 달력 기간)
$ git grep -n "resWhen" 4a507d0c -- app/lib   → app/lib/ui/reservation_detail.dart:436  ★ 앱 화면 글자
```

| 표면 | 자리 | 지금 | 바꿀지 |
|---|---|---|---|
| 웹 예약 상세(모든 단계 — 예약 · 접수 · 상담 · 시술 · 귀가 · 취소 · 노쇼가 같은 템플릿) | `reservations_detail.html:234` `{{ rv.date }} {{ rv.start }}-{{ rv.end }}` | 범위 | ★ `{{ rv.date }} {{ rv.start }}` |
| 앱 예약 상세 | `app/lib/ui/reservation_detail.dart:436` `'${r.date} ${r.start}-${r.end}'` | 범위 | ★ 같이 바꿀지 §8 Q5-1(SPEC-003 앱) |
| 서버 값 `reservation.end` | `services/reservation_detail.py:289` | 웹 · 앱 둘 다 씀 | 남겨도 됨(앱이 옛 빌드면 쓰고 있음) — 빼지 않는 것을 기본으로 |
| 현황판 카드 | `policies/reservations.py:249-256` | 글자 없음(카드 길이만) | 안 바꿈 |
| 원내 현황 고객 카드(접수면 예약 일시) | `reservations_parts.html` 고객 카드 · `policies/reservation_inhouse.py` | 범위 글자 없음(확인: 위 grep 에 안 나옴) | 해당 없음 |
| 현황판 [+] 툴팁 「{그룹} \| {시작} ~ {끝}」 | DAY-SPEC-006 U-10 | 슬롯 툴팁(예약 값 아님) | 스펙이 남기기로 한 글자 — 이번 범위 밖(사용자 요청 아님) |
| ext API `end` | `ext_detail.py:113` · `ext_reservations.py:215 · 275` | ISO 끝 시각 | **바꾸지 않음**(계약) |

테스트: `backend/tests/day/web/test_reservation_detail_screen.py:346` `assert "2026.11.23 10:30-11:00" in html` → 고치면 함께 바꿔야 한다(`test_reservation_detail_rules.py:114-116` 의 `10:00-10:30` 은 다른 판정 — 확인 필요).

스펙: SPEC-007 U-4(줄 310) · 고침 19 R1(줄 974) · 원천 비교 표(줄 1426 「예약 일시 끝 = 시작 + 30분 → 끝 = `reserved_end_at`」) 개정 필요. 앱은 SPEC-003(이번엔 안 읽음 — 확인 안 됨).

---

## 6. #6 시술 진행 중인 원장이 의국 · 직원 목록 원래 자리에 남음

**원인(확인됨 · dev DB)**: 직무별 분기가 아니다. 규칙은 상담 · 시술 둘 다 같다 — 「붙은 직원」에 든 사람은 `busy` 가 되어 직원 방에서 빠지고 위치 = 그 방(`policies/hospital_board.py:183-191` `_busy` · `:243-255` `location` · `:371-385` `room_staff`). 시술 진행이면 진행 중 줄의 원장이 붙는다(`:158-163` · 배지는 고정 글자 「원장」 `:68`).
문제는 **「이건학」이 DAY 직원 행 둘**이라는 데이터다:

| staff id(앞 8자) | 이름 | 직무(`job_role`) | 직무 태그 | 계정 | KOS 직원 연결 |
|---|---|---|---|---|---|
| `d612b357` | 이건학 | **관리자** | `{admin, doctor, counselor, nurse, skincare, call_counselor, coordinator}` | 있음 | KOS 직원 `6ad6f1a6…` |
| `baf51ef1` | 이건학 | **원장** | `{doctor}` | 있음 | KOS 직원 `6af271f2…` |

```sql
-- 읽기 전용 · dev
select s.id, s.name, j.name role from day_dev.staff s join day_dev.job_role j on j.id=s.job_role_id where s.name='이건학';
-- 오늘 시술 진행 방문의 줄 · 담당
select v.flow_step, r.title, t.status, t.started_at is not null, s.name, s.id, ts.role
  from day_dev.visit v join day_dev.room r on r.id=v.room_id join day_dev.visit_task t on t.visit_id=v.id
  left join day_dev.visit_task_staff ts on ts.task_id=t.id left join day_dev.staff s on s.id=ts.staff_id
 where v.hospital_id='828d2a81-…' and v.flow_step='procedure' and v.reserved_start_at >= '2026-12-08 15:00+00';
```
결과(A-룸9 방문 1건): 시작된 줄 2개의 `doctor` · `assignee` = **`d612b357`(관리자 이건학)**. 원장 직무 행 `baf51ef1` 은 어디에도 안 붙음.

그래서:
- A-룸9 칸 「원장 이건학」 = 관리자 행(배지가 직무와 무관하게 고정 「원장」이라 원장처럼 보임 — `hospital_board.py:163` `DOCTOR_BADGE`).
- 관리자 행은 `busy` → 직원 목록의 **「관리자」 묶음**에 「이건학 · A-룸9 / 시술 중」으로 있을 것(관리자 직무 첫 태그 `admin` 이 `TAG_ORDER` 밖이라 묶음이 맨 뒤 — `:71-77` · `:290-292`). 스크린샷 07 은 위쪽만 보여 **확인 안 됨**(화면 아래).
- 의국(`room_type_job_role` 의국 = 원장 직무만 — dev 조회) · 「원장」 묶음의 이건학 = 원장 행 `baf51ef1` → 할 일 없음 → 의국 · [자리 비움] 켜짐. 코드대로다.
- 윤아영(상담총괄실장)은 행이 하나라 상담 진행에 붙은 사람 = 목록의 사람 → 정상으로 보인다.
- 직원 목록과 방 칸은 같은 `busy` 를 쓴다(`room_staff` `:383` · `staff_groups` `:273-285`) — 규칙은 하나.

스펙: SPEC-011 §2 붙은 직원 표(줄 142) · 규칙 4 · 5(줄 298-299) — 코드와 같다. 같은 사람의 직원 행이 둘일 때를 묶는 규칙은 **스펙에 없음**. AGENTS.md 「외부 응답에 없는 값을 다른 칸으로 추정해 채우지 않는다」 — 이름으로 두 행을 합치는 건 추정이라 금지 쪽.

고칠 자리:

| 무엇 | 어디 | 효과 | 위험 |
|---|---|---|---|
| A. 데이터 — KOS 데모에서 시술 담당(원장)을 **원장 계정**으로 배정 · 또는 사용자가 원장 계정으로 DAY 로그인해 수락 · 시작 | KOS 데모 · DAY 로그인 계정 | 코드 변경 없이 원장 행이 방으로 이동 | 두 KOS 계정이 남아 있는 한 재발 |
| B. 붙은 원장 배지를 고정 「원장」 대신 그 직원 직무 이름으로(간호 · 관리와 같은 방식 `:168-170`) | `policies/hospital_board.py:163`(+ 상담 원장 `:157`) | 「관리자 이건학」으로 보여 혼동이 줄어든다 | SPEC-011 줄 142 「「원장」」 글자 개정 필요 · 다른 원장 표시도 바뀜 |
| C. 같은 사람 두 행 합치기 | 해당 없음 | — | 이름 추정 = 규칙 위반 · KOS 직원이 둘이라 원천에서 하나로 해야 함 |

→ 코드 결함이 아니라 데이터(계정 둘)라 고칠 코드는 0 이 기본. 결정은 §8 Q6.

---

## 7. #7 원내 현황 · 시술실 관리 도면이 다시 그려지며 번쩍임

### 7-1. 원내 현황 — 경로(확인됨)

1. 연결: `templates/hospital_board.html:7` `sse-connect="/hospital-board/stream"` → `routers/hospital_board.py:162-174` → `routers/reservations_streams.py:88-151` `reservation_stream_events`.
2. 서버가 보내는 `reservation` 이벤트: **연결 직후 1번**(`reservations_streams.py:105`) + 병원 채널 `board` · `reservation` 메시지마다(`:129-130`). `reservation` 종류는 「**다른 날짜** 최신화」 신호(`board_events.py` `reservation_changed`)인데 원내 현황(오늘만)도 받는다.
3. 받는 자리: `partials/hospital_board_side.html:11` `<div hidden data-day-hb-refresh hx-get="{{ current_url }}" hx-trigger="sse:reservation" hx-target="#hospital-board-main" hx-swap="outerHTML" …>` → **조각 전체(머리 · 도면 · 사이드)를 통째로 바꿔 끼움**. 판 번호(이벤트 data = version)를 보지 않고 늘 받는다.
4. 도면 칸 자리는 HTML 에 없다 — CSP 로 style 속성 금지라 `data-day-hb-at="x y w h"` 만 있고(`hospital_board_plan.html:1-2 · 14 · 18`), `.day-hb-plan` 의 CSS 는 `display:grid; width:max-content`(`app.css:11600-11606`)뿐이다. 열 · 줄 틀 · 칸 자리는 `day.js:12581-12605` `hbLayout` 이 `htmx:load` 때 넣는다(`day.js:12625-12637`).
5. htmx 2.0.4(`static/htmx.min.js` `version:"2.0.4"` · `defaultSettleDelay:20`)는 새 DOM 을 끼운 뒤 **settle(20ms setTimeout) 안에서** `htmx:load` 를 쏜다(min.js `function Ae(e){…he(e,"htmx:load")}` 가 settle 작업). → 끼운 순간부터 최소 20ms 동안 도면은 **열 틀 없는 그리드(칸이 한 열로 쌓임)** 로 그려졌다가 JS 가 제자리로 놓는다 = 번쩍임.
6. 오른쪽 사이드는 같은 교체를 받지만 모양이 전부 CSS 라(JS 자리 놓기 없음) 같은 글자면 같은 그림이 그대로 그려진다 → 안 깜빡인다. 스크롤은 `day.js:12608-12636` 가 지킨다.

신호가 얼마나 자주 오는지:
- 일정 동기화(10초 · `common/config.py:124`)는 바뀌었을 때만 `board_changed`(`services/emr_sync.py:417-421` `changed_since_last` 지문 · 쓰기 수 · outbox 변화).
- 기준 정보 동기화(1시간 · `config.py:125`)는 **바뀐 게 없어도** 끝날 때마다 `board_changed`(`emr_sync.py:313`).
- KOS 일정 소켓 확인(`services/schedule_signal_confirm.py:299`) · 쓰기 확인(`write_confirm.py:512-516`) · 자리 비움 · 복귀(`hospital_board.py:185 · 206`) · 시술실 관리 저장(`room_settings.py` 11곳) · 다른 날짜 최신화(`reservation`).
- dev 에서 실제 몇 초마다 오는지는 **확인 안 됨**(dev 로그인 · 스트림 측정을 하지 않음 — KOS 자리 영향 회피). 「바뀐 게 없는데 다시 그림」의 확인된 원천 = ① 연결 직후 1번 ② 1시간 기준 정보 ③ 다른 날짜 `reservation` 신호 ④ 재연결(`retry: 3000` · 최대 1시간 `board_streams.py:29`) 때마다 ②번 첫 이벤트.

선례: 시술 현황은 판 번호로 건너뛴다 — `day.js:1421-1447` `signalDecision`(「신호 version ≤ 가진 판이면 skip」) · `#board-version[data-day-version]`(`day.js:42-43`).

### 7-2. 시술실 관리 — 경로(확인됨) · 「동기화 때마다」 장면은 확인 안 됨

- **동기화 신호를 받지 않는다**: `room_settings.html` · `room_settings_main/board/side.html` 에 `sse-connect` · `hx-trigger` 없음, `day.js` 시술실 관리 묶음(`11612-12534`)에 `EventSource` · 주기 타이머 없음.
```
$ git grep -n "sse-connect\|EventSource" 4a507d0c -- backend/day/templates backend/day/static/day.js
board.html:10 · hospital_board.html:7 · reservations.html:16 · day.js:172(공용 runtime.source) · day.js:11001-11059(알림 스트림 — 화면 안 바꿈)
$ git grep -n "hx-trigger" 4a507d0c -- backend/day/templates/partials/room_settings_*.html backend/day/templates/room_settings.html
(없음)
```
- 대신 **방 누르기 · 구역 탭 · 링크 · 저장 결과 · 실패 뒤 되돌리기**가 전부 `go(url)` = `#room-settings` 전체 `outerHTML` 교체(`day.js:11831-11840` · 호출 `12346 · 12358 · 12377 · 12372 · 12523`). 저장 「반영 중」은 3초마다 결과 모달만 다시 받다가 확인되면 전체 페이지 주소로 보냄(`routers/room_settings.py:325-334` · `staff_settings_write_result.html:9`).
- 교체 뒤 도면 자리 · 줌(transform)도 `htmx:load` 에서 `armRooms → layoutRooms → applyView`(`day.js:11783-11800` · `12526-12529`) — 원내 현황과 같은 20ms 빈틈. 같은 구역이면 배율은 `rsView` 가 지켜 주지만(`day.js:11749-11758`), 그 전 20ms 는 transform 없는 원래 크기 · 자리로 한 번 그려진다.
- 사이드(방 목록 · 편집 칸) 스크롤은 지키는 코드가 없다(원내 현황 `SCROLLS` 같은 것 없음) — 방을 누를 때마다 목록 스크롤이 처음으로(추정 — 화면 미확인).
- 사용자가 본 「동기화될 때마다」가 무엇이었는지(방을 누른 때인지 · 다른 탭의 원내 현황인지)는 **확인 안 됨** → §8 Q7-3.

스펙: SPEC-011 「실시간 갱신」(줄 226) 「`board` · `reservation` 신호를 받으면 화면(도면 · 사이드 지금 탭)을 다시 받는다」 · 줄 102 · 200 「사이드만 바뀜 — 도면을 다시 그리지 않아 번쩍임 없음(hb-fix-3 ②)」. 「바뀐 방만 갈아 끼움 · 바뀐 게 없으면 다시 안 그림」은 **스펙에 없음**(지금 스펙은 통째 다시 받기). SPEC-010 은 갱신 · 신호 받기 규칙 없음(줄 59 「기준 정보 1시간 동기화」뿐).

### 7-3. 고칠 자리 전수

| # | 무엇 | 어디 | 효과 | 위험 · 크기 |
|---|---|---|---|---|
| H1 | 도면 자리 놓기를 `htmx:load`(settle 뒤) → **`htmx:afterSwap`**(끼운 직후 · 그리기 전)로 | `day.js:12625-12637`(원내 현황 `hbOnHtmxLoad`) | 20ms 흩어진 그림이 없어짐 — 통째 교체여도 같은 자리면 눈에 안 띔 | S · afterSwap 의 `e.detail.target` 은 outerHTML 이면 옛 요소 — 새 요소는 `document.querySelector(HB)` 로 다시 찾아야 함 |
| H2 | 판 번호로 건너뛰기 — 가진 판 ≥ 신호 판이면 안 받음(시술 현황 `signalDecision` 재사용) | 서버: 조각에 `data-day-hb-version`(=`board_events.current_version`) · `hospital_board_side.html:11` 의 `hx-trigger` 를 day.js 처리로(`htmx:sseBeforeMessage` 에서 판 비교 후 `htmx.trigger`) | 연결 직후 중복 1번 · 같은 판 재신호가 사라짐 | M · `reservation`(다른 날짜) 신호는 판 번호를 올리는지 확인 필요(`board_events.py` `reservation_changed` — 이번에 안 읽음) |
| H3 | 「바뀐 방만 갈아 끼우기」 — 응답을 받아 방 칸마다 비교(예 서버가 칸마다 `data-day-hb-sig` = 내용 해시) · 다른 칸만 교체 · 같으면 그대로 | `hospital_board_plan.html:18`(칸 머리에 서명) · `day.js` 에 `htmx:beforeSwap` 에서 `shouldSwap=false` 후 칸 단위 교체 · 사이드는 지금처럼 | 사용자 바람(바뀐 방만 · 안 바뀌면 안 그림) 그대로 | M · n분 글자는 매번 바뀌므로 서명에서 뺄지(분 글자는 화면 계산 · SPEC-011 줄 227) — §8 Q7-1 |
| H4 | 원내 현황이 `reservation`(다른 날짜) 신호는 무시 | `reservations_streams.py:129` 는 공용 — 원내 현황 전용 스트림 인자 추가 또는 day.js 에서 이벤트 data 로 구분 | 오늘과 무관한 다시 받기 제거 | S · 지금 이벤트 이름이 둘 다 `reservation` 이라 구분 값이 data 에 없음(`_reservation_event` 는 version 만) |
| R1 | 시술실 관리 자리 놓기도 `htmx:afterSwap` 로 | `day.js:12526-12529`(`rsOnHtmxLoad`) | 방 누르기 · 저장 뒤 번쩍임 감소 | S |
| R2 | 시술실 관리 방 누르기 · 탭 = **사이드만** 받기(원내 현황 hb-fix-3 ② 방식) · 도면은 고른 칸 테두리만 JS 로 | `day.js:11831-11840` `go()` 대상 분리 · `routers/room_settings.py` 사이드 조각 응답 · `room_settings_side.html` | 편집 선택 · 도면 줌 · 스크롤 유지 · 번쩍임 없음 | M · 저장 뒤엔 도면이 바뀔 수 있어 전체 교체 유지 · 「저장 안 한 값」 확인(`guard`)과 엮임 |

시술실 관리가 「왜 동기화 신호를 받는지」 → **받지 않는다**(위 grep). 받게 할지 = §8 Q7-2.

---

## 8. 정할 것

| # | 질문 | 선택지 | 추천 |
|---|---|---|---|
| Q2-1 | 국가번호 목록 폭 규칙 범위 | A 예약 상세 28px 콤보만 / B 모든 콤보 / C 글자 줄이기 | **A** — 파급 1곳 · 「목록 = 등록 창과 같은 목록」(spec 1036) 유지 |
| Q3-1 | 두 칸 사이 간격 | 지금 `is-line` 4px / 8px | 시안 E2 값 확인 뒤(스펙 1040 「같은 간격」만 있음) — 모르면 지금 4px 유지 |
| Q4-1 | 내국인일 때 발음 줄 | ① 내국인은 줄 없음(성명(여권) 줄과 같이 외국인만) ② 내국인도 `이름/발음` 한 줄 ③ 내국인은 발음만 한 칸 | **①** — 내국인은 이름이 한글이라 발음 뜻이 약하고, 성명 줄 규칙(U-3 · OQ-D83)과 같게 |
| Q4-2 | 보기 줄 글자 꼴 | `{성명} / {발음}`(빈 발음 = `—`) 한 값 / 두 칸 정렬 | 사용자 말(「한 줄 두 칸」) 기준 수정 = 두 칸 · 보기 = `{성명} / {발음 또는 —}` |
| Q4-3 | 앱(읽기 전용) 예약 상세에도 발음 | 넣음 / 안 넣음 | 웹과 같은 줄이 맞음(SPEC-003 개정) — 이번 범위에 넣을지는 앱 빌드 일정과 같이 |
| Q4-4 | 머리 이름 = 외국인 `name_pronunciation → name`(spec 290) vs 코드 `name` | 스펙대로 고침 / 스펙을 코드로 | 이번 버그 밖 — 함께 정하지 않으면 OQ 로만 남김 |
| Q5-1 | 예약 일시 시작만 — 앱도 같이 | 웹만 / 웹 + 앱 | 웹 + 앱(같은 글자 규칙) · 서버 `end` 값과 ext `end` 는 그대로 |
| Q5-2 | 스펙 개정 | SPEC-007 U-4 · 고침 19 R1 「바꾸지 않는 글자」 문장 뒤집기 | 사용자 결정(이번 요청)이 뒤집는 것 — 개정 문장에 「12-09 사용자」 남김 |
| Q6 | 이건학 계정 둘 | A 데이터(원장 계정으로 배정) / B 붙은 원장 배지 = 직무 이름 / 둘 다 | **A** 먼저(코드 결함 아님) · 혼동이 계속되면 B(SPEC-011 줄 142 개정) |
| Q7-1 | 원내 현황 갱신 단위 | H1 만 / H1 + H2 / H1 + H2 + H3(바뀐 방만) | **H1 + H2 + H3** — 사용자 바람이 「바뀐 방만 · 안 바뀌면 안 그림」. n분은 서명에서 빼고 화면이 시각으로 계산(SPEC-011 줄 227 허용) |
| Q7-2 | 시술실 관리가 동기화 신호를 받게 할지 | 안 받음(지금) / 받되 편집 중엔 미룸 | **안 받음** — 편집 화면 · 사용자 바람이 「선택 · 스크롤 유지」. R1 + R2 로 번쩍임만 없앰 |
| Q7-3 | 시술실 관리 「동기화될 때마다」 장면 재현 | 사용자에게 어떤 조작 · 몇 초 간격인지 확인 | 코드상 자동 다시 그림 없음 — 방 누르기 · 저장 때인지 한 줄 확인 |
| Q7-4 | dev 신호 빈도 실측 | 측정 / 생략 | 고친 뒤 검수 때 dev 스트림을 몇 분 받아 「신호 수 vs 실제 교체 수」로 확인 권장 |

## 9. 확인 안 됨 목록

- #2 · #3 의 px 수치는 스크린샷에서 잰 추정(표시 배율 1.49 · 레티나 2 가정). 원인 판정은 코드로 확인됨.
- #2 예약 등록 창 국가번호 목록 꺾임 여부(화면 미확인).
- #4 KOS 가 `phoneticName = ""`(지우기)를 받는지 — 실물 호출 안 함.
- #5 SPEC-003(앱) 해당 문장 — 안 읽음.
- #6 관리자 묶음의 「이건학 · A-룸9 시술 중」 표시 — 스크린샷 07 범위 밖.
- #7 dev 에서 실제 신호 간격 · 시술실 관리 「동기화 때」 장면.
