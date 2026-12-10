# day-status-fix1 code 1 — frontend 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리 변경만)

## 수행 — 바꾼 파일
| 묶음 | 파일 | 내용 |
|---|---|---|
| A4 · A1 | templates/partials/reservations_detail.html | 고객 칸 첫 줄 = 외국인 「성명(여권)/발음」 · 그 밖(내국인 · 국적 빈 고객 OQ-D90) 「이름/발음」 · 보기 `{이름} / {발음 또는 —}`(외국인 이름 = 지금 passport_name 값 그대로) · 수정 = kv_pair 두 칸 `name` · `name_pronunciation`(빈칸 허용) |
| A5 | reservations_detail.html | 예약 일시 = `{{ rv.date }} {{ rv.start }}`(서버 end 그대로) |
| A3 · A4 ② | partials/reservations_book.html | 새 고객 줄 = 이름*/한글 발음 → 연락처 → SNS → 생년월일/성별 → 국적*(한 칸 전체) · 배치만(form 이름 · 검사 그대로) |
| A3 · A4 ③ | partials/customer_info_editor.html | 본명/한국어 발음 · 국가번호/휴대폰 · SNS 종류/아이디 = `cc-profile-pair--half`(반반) · 우편번호/주소 compact 그대로 · 국가번호 글 인풋 그대로(OQ-D91) |
| A3 · A6 · A2 | styles/app.css → static/day.css(빌드) | `.day-res-dt__kv.is-pair > .day-res-dt__v` = grid minmax(0,1fr) ×2(간격 4px 그대로 OQ-D93) · `.day-input--ss` padding-inline 8px(= 28px 콤보 · 생년월일 자리 글 다 보임) · `.day-res-bk__ct` 반반 · `.day-res-bk__newc .day-combo__trigger` 12px(= 글 칸) · `.cc-profile-pair--half` · `.day-combo__opt > span` nowrap |
| A2 | static/day.js placePop | 콤보 목록 = minWidth 트리거 폭 · 폭 = 글자만큼 · maxWidth 화면 −24 · 왼쪽 맞춤 그대로(넓어진 목록이 오른쪽을 넘을 때만 왼쪽으로 당김) — 공용 부품 한 곳 |
| B1 | partials/hospital_board_plan.html · hospital_board_detail.html | 붙은 직원 배지 = `a.badge`(직무 이름 · 빈 글 = 배지 없이 이름만) · 방 상세 시술 원장 = `t.doctor_badge`(고정 「원장」 폐기) |
| B3 ② | routers/hospital_board.py · hospital_board_main.html | 판 읽기 전에 `board_events.current_version` → `#hospital-board-main[data-day-hb-version]` |
| B3 ④ | routers/reservations_streams.py · hospital_board.py | `reservation_stream_events(..., board_only=True)` — 원내 현황 스트림은 `type=reservation`(다른 날짜) 메시지를 안 보냄 · 예약 현황 스트림 그대로 · 이벤트 data 꼴 그대로 |
| B3 ① ② ③ | static/day.js 원내 현황 | ① 자리 놓기 = `htmx:afterSwap`(끼운 직후 · settle 전) ② `data-day-hb-refresh` 요청 = 신호 판 ≤ 가진 판이면 preventDefault ③ 받은 조각을 칸마다 견줌(n분 `.day-elapsed` 글자 · is-selected/is-focus · style · htmx 진행 클래스 뺌) — 도면 모양(열·줄·방 목록·순서) 같으면 바뀐 방 칸만 갈아 끼우고 바로 자리 놓기 · 머리 · 사이드는 바뀌었을 때만 · 스크롤 유지 · 모양 다르면 통째 교체 |
| B4 | static/day.js 시술실 관리 | 방 누르기(칸 · 목록 줄 · 칩) · 사이드바 탭 = 같은 구역이면 사이드만 갈아 끼우고 도면은 고른 칸 표시(클래스 · 손잡이)만 고침(캔버스 · 줌 · 위치 그대로) · 새 방 자리처럼 칸 구성이 다르면 도면 판만 교체 + 즉시 자리 · 열린 창 유지 · 구역 탭 = 통째 교체 + 사이드 스크롤 유지 · 저장 뒤 · 되돌리기 = 통째 교체(그대로) · 자리 놓기 = afterSwap · 확인 창(guard) 먼저 그대로 |
| 테스트 | tests/day/web/test_day_status_fix1_screen.py(새 · 20) · test_reservation_detail_screen.py · test_reservation_fix3_screen.py(계약 변경 반영) | |
| 승인 받은 범위 밖 1줄 | tests/architecture/test_screen_copy.py | 근거 표 `"발음"`(SPEC-007 고침 21 A4) 한 줄 — 코디 허락(12-09) |

## 검증
- `PYTHONPATH=.:backend uv run pytest` 새 시험 + 바뀐 템플릿을 그리는 화면 시험(detail · fix3 · book · hospital_board · room_settings · reservation_stream) + tests/architecture = **499 passed**
- `npm --prefix scripts/frontend run check`(CSS 재현 build --check · ESLint · Stylelint · Prettier · node 시험 209) = 통과
- CSS 다시 빌드 1회(day.css) · ruff check/format 통과 · mypy(바꾼 router · 새 시험) = 내 코드 0 — 하위 묶음 실행 때만 나는 `opencc` 스텁 경고 1건(무관)
- 바꾼 템플릿 인라인 `<script` 0 · `style=` 0 · day.js `innerHTML` 0
- scripts/frontend/node_modules 를 `npm ci` 로 깔았음(gitignore)

## 계약 대조
- 이름 = 코디 확정(code-1-contract-names.md): `customer.name_pronunciation` · `customer_form.name_pronunciation` · `doctor_badge` · 판 번호 · board_only = frontend 라우터 · 칸 서명 = day.js 비교 — backend 값과 맞춤(확인).
- 화면 글자 = SPEC 글자만(「성명(여권)/발음」 · 「이름/발음」 · 「—」 · 「발음」 aria) · 새 글자 지은 것 없음.

## 다른 점 · 코디가 확인할 것
1. B4 「사이드 조각 응답」을 새 경로로 만들지 않았다 — 같은 GET 조각을 받아 day.js 가 사이드만 갈아 끼우고 도면엔 고른 칸 표시만 옮긴다. 고른 칸 · 타입 흐림 · 손잡이 판정을 JS 로 다시 만들지 않으려고(서버 규칙 하나) 이렇게 함. 화면 결과는 SPEC-010 개정 ⑥ 그대로.
2. A2 목록 폭: 넓어진 목록이 화면 오른쪽을 넘으면 그때만 왼쪽으로 당김(「오른쪽 넘침 없음」이 우선).

## 사용자가 실물에서 만날 자리
- 예약 상세: 고객 칸 첫 줄이 모든 고객에게 생김 · 예약 일시 끝 시각 없음 · 두 칸 줄 오른쪽 시작선 하나 · 입력 글자 8px 들여쓰기.
- 등록 창: 이름/한글 발음 · 생년월일/성별 짝 · 국적 한 칸 전체 · 연락처 · SNS 반반.
- 고객 차트 편집: 세 짝 반반.
- 모든 콤보 목록: 글자 한 줄 · 트리거보다 넓어질 수 있음.
- 원내 현황: 배지 = 직무 이름 · 같은 판/다른 날짜 신호에 다시 안 그림 · 바뀐 방만 바뀜.
- 시술실 관리: 방 누르기에 줌 · 위치 · 목록 스크롤 그대로.

## 미결(pending — 실행 못 함 · 사유)
- A 완료 조건 A5 공용 콤보 쓰는 화면 전부 렌더 캡처 · B 완료 조건 A3 신호 수 vs 교체 수 측정 · 번쩍임 녹화 · B4 실물 화면 확인 — 로컬 스택 · 사용자 포트 금지(지시서 §3) → QA 몫.
