# day-happycall-schedule — frontend 해피콜/리마인드 화면 H5 결과 보고

## 상태: done(커밋 없음 · 브라우저 실물 · 인프라 시험은 pending)

- 워커: day frontend · task_78d4fac478f0 · 2026-12-11 · 워크트리 `CENTURION_DAY/day-happycall-schedule` · base `e10ee459` · **커밋 없음**
- 계약 SoT: 시안 `pages/manage/manage-happycall.*` · `pages/customer/happycall.*` · `HAPPYCALL.md` §2 · DAY-SPEC-014 · BE 리포트 §FE 계약(그대로 소비 · 백엔드 코드 수정 0)
- 범위 넓힘(코디 답 A): `tests/architecture/` 의 `schedule_copy.py` · `happycall_copy.py`(새) · `test_screen_copy.py`(등록 · 금지 목록 허용 파일)

## 수행 — 파일

| 파일 | 내용 |
|---|---|
| `templates/happycall_settings.html`(새) | 제목 `해피콜/리마인드` + [등록] · 표(구분 · 이름 · 주기 · 대상 · 사용 여부 · [수정] · 만든 순서 · 0개 = 머리만) · 모달(폭 720 · 이름* · 구분 콤보 · 사용 여부 스위치 · 설명 · 주기 숫자 칸 28 + [추가] + 태그 · 진료항목 라디오 · 검색 옵션 콤보 + 검색창 한 줄 · 보기 탭 [전체 \| 선택] · `n개 선택` · 표만 스크롤) · [삭제] 확인 창(`ui.confirm_modal` · 제목 비움 OQ-HC-6) · `data-hcs-data='{{ happycall_json }}'` |
| `templates/customer_happycall.html`(새) | 전체 페이지(제목 `고객관리` = 시안 `<title>`) + 아래 조각 |
| `templates/partials/customer_happycall_list.html`(새 · HX 조각 `#hc-main`) | 제목 `고객 관리` · 필터 한 줄(타입 `전체·해피콜·리마인드` · 방문일 = 고객 달력 `date_range` · 시술명 · 상담실장 · 발송 여부 · [검색] [지우기] · hx-get + push-url) · 표 7열 · 0건 카드 · 오른쪽 `day-res-side`(탭 `기간 요약` · 도넛 · 숫자 넷 · 해피콜별/리마인드별 막대 · 미발송 카드 `day-rq-card`) + 상세 칸 · `data-hc-data` |
| `templates/partials/customer_happycall_detail.html`(새) | 사이드 「상세」 — 원내 현황 상세 마크업(아래 대조) · `data-hc-detail-data` |
| `js/happycall-settings.js`(새) | 모달 열기 · 값 채움 · 구분 따라 주기 글자 · 태그(숫자 순 · 중복 · 0 막음) · 검색(GET `/manage/happycall/items` · 200ms 미룸 · 서버 거르기) · 보기 탭 · 전체 체크(보이는 줄 기준 · 반쯤) · 저장 막힘(빨간 테두리 · 포커스) · POST · PUT · DELETE → 다시 읽기 · 배경 누름 닫기 |
| `js/happycall.js`(새) | 발송 체크 PUT · DELETE → `#hc-main` 다시 읽기(열린 상세 다시 열기) · 실패 = 체크 되돌림 · 고객 이름 = 링크 + 클릭 가로채기(⌘·Ctrl·Shift 는 링크 그대로) → 탭 `상세` 생김 · `기간 요약` 탭 · [닫기] = 사라짐 · 미발송 카드 → 줄 스크롤 + 카드 · 줄 `is-on` · 방문일 달력 바깥 누름 닫힘 |
| `js/names.js` | 끝 두 줄 `import "./happycall-settings.js";` · `import "./happycall.js";`(화면 둘 = 모듈 둘) |
| `js/schedule.js`(S4) | 줄임 글자 표를 `Map` 으로(JS 키 `종일:` 이 문구 검사에 글자로 잡혀서 · 동작 같음) |
| `styles/happycall.css`(새) · `styles/app.css` | 시안 두 CSS(`hcs-` · `hc-`) · 토큰만 · `@import "./happycall.css";` 맨 끝 |
| `static/day.js` · `day.css` | build-js · build-css 생성물 |
| `tests/day/web/test_happycall_screen.py`(새) | 화면 시험 14 |
| `tests/day/web/test_schedule_screen.py`(S4) | names.js · app.css 검사를 「맨 끝」 → 「차례」로(뒤에 해피콜이 붙어서) |
| `tests/architecture/schedule_copy.py` · `happycall_copy.py`(새) · `test_screen_copy.py` | 근거 표 등록 · `고객 이름` · `조건에 맞는 고객이 없어요` 허용 파일에 `customer_happycall_list.html`(SPEC-014 §2 · 시안 happycall.html:99 · :106) |

## 장면별 대응 표

| 시안 장면 | 라우트 | 화면 | 확인 |
|---|---|---|---|
| 설정 목록 | `GET /manage/happycall` | 표 · 사용/미사용 뱃지 · [수정] | pytest |
| 설정 0개(`#empty`) | 같음 | 표 머리만 | pytest |
| [등록] 모달 | (화면 안) → `POST /manage/happycall` | 처음 값(해피콜 · 켬 · 모든 시술) · 막힘 · 태그 · 선택 → 검색 · 체크 · 저장 몸통 | jsdom |
| [수정] 모달 | → `PUT /manage/happycall/{id}` | 값 채움 · 고른 것 있으면 보기 `선택` · [삭제] 보임 | jsdom |
| [삭제] | 확인 창 → `DELETE` | 제목 비움 · [취소] [삭제] | pytest + jsdom |
| 고객관리 목록(오늘) | `GET /customers/happycall`(HX = 조각) | H1 연락기한 열 없음 · H2 방문일 + `D+n`(색 = 회/파/빨) · H3 필터 `방문일` · H4 `타입` 열 칩 `{이름} · {주기}` · 빈 값 `없음` · 발송 = 체크 + 직원 + `MM.DD HH:MM` | pytest |
| 기간 고름 | `?start=&end=` | 요약 머리 `MM.DD (요일) ~ MM.DD (요일)` · 달력 글자 | pytest |
| 0건 | 같음 | `조건에 맞는 고객이 없어요` | pytest |
| 기간 요약 | (같은 조각) | 도넛 `n%` · 숫자 넷(기한 지남 > 0 강조) · 종류별 막대(그 구분 없으면 블록 없음) · 미발송 카드(기한 지남 먼저 · `기한 지남`/`오늘`) | pytest |
| 체크 켬 · 끔 | `PUT` · `DELETE …/sent` | 조각 다시 읽기 · 실패 = 되돌림 | jsdom |
| 상세 | `GET /customers/happycall/visits/{id}` | `방문 상세` [닫기] · 고객 · 연락 · 직원 메모 · 시술 내역 · 동의 파랑 / 미동의 빨강 · 메모 0 = `직원 메모가 없어요` · 빈 값 `없음` · 특이사항·주민·여권 없음 | pytest + jsdom |

## 원내 현황 「상세」 마크업 재사용 확인(클래스 diff)

`customer_happycall_detail.html` 이 쓰는 `day-*` 27개 =
- `hospital_board_detail.html` 과 같은 것 22: `day-res-req` · `day-res-req__title` · `day-res-req__list` · `day-hb-detail` · `day-hb-det-title` · `day-hb-det-sub` · `day-hb-sec` · `day-hb-kv0` · `day-hb-right` · `day-hb-proc` · `day-hb-pn` · `day-hb-memo` · `day-hb-doc` · `day-hb-none` · `day-res-in-card` · `day-res-in-card__kv` · `day-res-in-card__kvs` · `day-res-dt__tag` · `day-badge` · `--solid` · `--primary` · `--gray`
- 고객 카드 = `reservations_parts.inhouse_card` 에서 4: `day-res-in-card__t` · `__name` · `__sub` · `__full`
- 그 밖 1: `day-badge--red`(미동의 뱃지 — SPEC-014 「미동의 빨강」)
- 원내 현황에만 있고 안 쓴 것: `day-hb-kvs` · `day-hb-left` · `day-hb-sep` · `day-hb-slot(--flat)`(방 · 점유 · 고객 사이 점선 — 해당 없음)
- 시험 `test_상세_클래스는_원내_현황_상세_부품만` 이 이 diff 를 지킨다. 새 CSS 0(상세 규칙은 `hospital-board.css` 그대로).

## 근거 표(코디 요청 A) — 추가 글자 수

- **105 글자** = `SCHEDULE_COPY` 55(S4 스케줄 · 근무 설정 · 직원 상세 팀/직급) + `HAPPYCALL_COPY` 50(H5).
- 근거 = 시안 파일:줄(예 `pages/manage/schedule/schedule.js:266` `확정 v` · `pages/customer/happycall.js:353` `전화`·`보조`·`언어`·`마케팅 수신`·`정보성 수신` · `pages/manage/manage-happycall.html:64` 표 머리) — 주석 줄은 빼고 마크업 · 글자 리터럴 줄을 골랐다. 시안에 없는 3 = SPEC 줄: `팀` · `직급` · `코디`(spec-013:470 OQ-SC-29 결정 단어) · 제목 `관리`·`설정`·`고객관리` = 시안 `<title>` 줄.
- 시안 · 스펙 어디에도 없는 글자 = 0(비워 둔 자리: 삭제 확인 제목 · 실패 안내 · 팀/직급 빈 값).

## 검증(직렬)

| 명령 | 결과 |
|---|---|
| `uv run pytest -q` 해피콜 화면 14 + 스케줄 화면 15 + `test_screen_copy` · `test_agency_screen_copy` · `test_web_rules` | **59 passed** |
| `scripts/test.sh --pure backend/tests/architecture backend/tests/day/web`(정적 검사 포함 · 인프라 없음 · 1회) | **943 passed** |
| `npm --prefix scripts/frontend run check`(재빌드 대조 · ESLint · Stylelint · Prettier · node) | 통과 · node **285/285** |
| build-js · build-css | day.js 593.5KB · day.css 262.5KB |
| ruff · ruff format · mypy(새 · 바꾼 시험 5) | 통과 |
| jsdom 실동작(scratchpad · 커밋 안 함) | 설정 등록 · 수정/삭제 · 목록(상세 · 체크 · 실패 되돌림 · 카드) 통과 · S4 스모크 5묶음 다시 통과 |

- 중간에 잡은 것: ① htmx `swap: "innerHTML"` 글자가 `day.js innerHTML 금지` 시험에 걸림 → 비우고 `beforeend`. ② node 시험 `controllers` 1건 — 시험 도구가 「이름 없는 document input 리스너」를 하나만 집는데 새 모달의 것이 잡힘 → 이름 있는 함수로(동작 같음). ③ `test_screen_copy` 근거 표 → 코디 답 A 로 표 등록.
- pending: 브라우저 실물(qa — 모달 720 · 표만 스크롤 · 사이드 높이 · 달력 모양) · infra 시험(BE 쪽 그대로).

## 계약 대조

| 항목 | 같음 / 다름 |
|---|---|
| 라우트 · 몸통 · JSON 키 · HX 조각 | 같음(백엔드 변경 요청 없음) |
| `happycall_json` · `detail_json` 싣는 곳 | `<script>` 대신 판 속성(`data-hcs-data` · `data-hc-data` · `data-hc-detail-data`) — S4 와 같은 이유(인라인 스크립트 시험) |
| 목록 · 요약 · 상세 그리기 | 서버(Jinja · DTO) — JSON 은 실어만 둠. JS 는 쓰기 · 열기만 |
| 진료항목 검색 | 서버 거르기(BE 경로) — 열 때 전체 한 번 + 입력마다 200ms 뒤 |

## 시안과 다른 곳

1. 타입 필터 `전체 · 해피콜 · 리마인드` · 칩 `{이름} · {주기}` · 상담실장 빈 값 `없음` · 기간 = 연락 날짜 ≤ 오늘(SPEC-014 「시안과 다른 곳」 그대로).
2. 방문일 달력 = 기존 고객 달력 동작(두 번 누르기) — **시안의 끌기 · 미리 띠(`hc-preview` · `hc-band-*`)는 옮기지 않음**(시안이 「코드 달력에 없음 · 시안에서 더함」이라 적은 것). 모양 CSS 는 옮김.
3. 체크 · 저장 · 삭제 뒤 = 서버 다시 읽기(시안은 화면 안 메모리).
4. 고객 이름 링크 href = 상세 조각 경로(JS 없을 때 상세가 열림) · 클릭은 가로채기.
5. 시술명 칸 빈 값 · 유입 경로 빈 값 = `없음`(시안 = 값 그대로 · 브리프 「빈 값 없음」).
6. 사이드 탭 = 원내 현황 사이드와 같은 `day-tabs`(시안의 `day-tabs--header` · `data-day-tabs` 는 지금 CSS · JS 에 없어 안 씀) · 기간 요약 · 상세 두 패널을 숨김으로 바꿈.
7. 모달 [삭제] = 확인 창을 거침(SPEC 「확인 창」) · 시안은 바로 지움.

## 이슈 · 코디가 확인할 것

1. 사용자 확인 글자: [삭제] 확인 창 제목 비움(OQ-HC-6) · 확인 창 버튼 `취소` · `삭제`(시안 단어).
2. 「선택」인데 진료항목 0개 저장 = 막지 않음(OQ-HC-5 기본값).
3. 저장 400(이름 50자 · 주기 범위 등) = 서버 토스트 조각만 · 칸 빨간 테두리는 앞단 막힘 두 개(이름 · 주기 0개)만.
4. 시각 표시 = 서버 Jinja 필터(병원 현지) — 체크 칸 `MM.DD HH:MM` · 메모 `YYYY.MM.DD HH:MM`.
5. names.js 는 두 줄(모듈 둘).
