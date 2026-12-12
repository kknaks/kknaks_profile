# day-happycall-schedule — frontend 고침 4(사용자 피드백 2 F1 ~ F6 화면) 결과 보고

## 상태: done(커밋 없음 · 파이썬 업무 파일 0 · 로컬 스택 손대지 않음)

- 워커: day frontend · task_9e20d96c01e8 · 2026-12-12 · 근거 `user-feedback-2.md` · `contract-fb2.md` · F6 와이어(work-settings-crud.html 로컬 사본)
- `be-fix-9-report.md` 는 아직 없음 → 이 트리의 backend 코드(이미 들어온 `ShiftTypeIn` · `shift_type_payload` · `StaffRowData.team/badge` · `StaffGroupData`)에 맞춤: 몸통 `{name, category, start, end, short_label}` · 사용 여부 `{is_active}` · 응답 `isActive` · 칸 글자 `label`.

## 처분
| # | 처분 | 파일 |
|---|---|---|
| F1 | 원인 = 「직원」 탭 주소는 기본값이라 `tab=` 이 없음 → `htmx:configRequest` 갈고리(hb-fix-4 W3)가 지금 탭(`cust`)을 다시 붙여 고객 탭을 또 받음. 사이드 탭 단추(`#hospital-board-side .day-res-side__tabs`)는 갈고리에서 뺌. 예약 현황 탭 전환(공지 / 예약 ↔ 고객 현황 ↔ 직원 현황)도 실측 확인 | `js/hospital-board.js` |
| F2 | 직원 줄 이름 옆 `badge` = `<span class="day-badge day-badge--solid day-badge--gray">`(스케줄 상세와 같은 마크업 · 없으면 안 그림) · 팀 없는 묶음(`name` 빈 글) = 머리 없이. 묶음 순서 · 이름 = 서버(`staff_groups`) | `templates/partials/hospital_board_side.html` |
| F3 | 원인 = 토스트 자리는 popover(top layer) — 토스트가 뜬 **뒤** 모달이 `showModal`(예약 모달 상태 바꿈 → 모달 다시 받기 · 확인 창)되면 나중 연 모달이 위. `boot.js` 에 `<dialog open>` 관찰 → 토스트가 있으면 `raiseToasts()`(hide → show 로 맨 위). z-index 전수: fixed 층(예약 모달 `.day-res-bk` 60 · 중복 65 · 메뉴 70 · 에이전시 54 ~ 65 · 팁 90 · 끌기 유령 1000) 은 전부 top layer 아래라 토스트(top layer)가 늘 위 · top layer 끼리(dialog · 토스트 popover)만 순서 문제 → 위 관찰로 모든 dialog(예약 · 고객 정보 · 해피콜 설정 · 시술실 · 확인 창) 공통 해결 | `js/boot.js` · `js/ui/toast.js`(`raiseToasts` 내보냄) |
| F4 | 원내 현황 탭 「직원 현황 \| 고객 현황」 · 예약 현황 「공지 / 예약 \| 고객 현황 \| 직원 현황」(`#res-side-tab-here` id 그대로 · 새 `#res-side-tab-staff`). 예약 「직원 현황」 = **원내 현황 조각 재사용**: 새 모듈이 탭이 보일 때 `GET /hospital-board?tab=staff`(HX 조각)에서 `[data-day-hb-staff]` 만 떼어 끼움 · [자리 비움] / [복귀] = 같은 POST(CSRF) → 응답 조각에서 다시 떼어 끼움 · 실패 = 공용 토스트. htmx 로 안 받는 이유 = 원내 현황 라우트가 `HX-Replace-Url` 을 붙여 예약 현황 주소를 바꿔 버림. 예약 조각이 다시 그려지면(폴링) 앞 값 먼저 놓고 다시 읽음 | `templates/partials/reservations_parts.html` · `js/res-staff.js`(새) · `js/names.js` 끝 한 줄 |
| F5 | 표 머리 옅은 회색(`--ms-gray-100` · 시안 값) · 왼쪽 정렬(「같이 볼 팀」 머리 = 칩 칸 시작) · 줄 높이 = 입력 상자 없앰으로 48px(cc-list-table 그대로). 줄 순서는 서버 sort_order(backend) | `styles/schedule.css` · `templates/work_settings.html` |
| F6 | 와이어 그대로 — 평소 = 글자 · 칸 근무 유형 · 시작 · 끝 · 출근 · 뱃지 · 사용 여부(`day-switch` · 누르면 바로 PUT …/active · 응답 `isActive` 로 흐림 토글) · [수정] / 위 오른쪽 [등록](`ms-btn--gray --ss`). 모달 없음: `<template>` 입력 행 한 벌 — [등록] = 표 맨 아래 · [수정] = 그 행 숨기고 바로 아래 같은 자리 · 행 끝 [취소] [저장] · 한 행만(그동안 [수정] · [등록] 꺼짐 · 끌기 막음). 뱃지 칸 = [구분 `ui.combobox` 8개] [뱃지 문구] [견본 — 구분 색 + 문구 바로] · 시각 = `ui.combobox`(「선택」 = 빈 값 + 00:00 ~ 23:30 · `type=time` 없음) · 쉼 3종 = 시작 · 끝 · 출근 뱃지 숨김 · 이름 빔 = [저장] 꺼짐(글자 없음) · Enter 저장 · Esc 취소 · 저장 = POST /types/new · PATCH /types/{id}(scWrite — 409 · 422 = 기존 오류 토스트 · 입력 그대로) → 성공이면 표 구획 다시 읽기(GET /settings/work 에서 `[data-sc-types-sec]` 교체). 비활성 행 = 글자 `--day-text-disabled` + 견본 · 뱃지 흐림. 템플릿 `short` 표 지움 → `t.label`(short_label · 없으면 이름 · 공백 = 두 줄) · 색 = group → 클래스 표(JS `SC_GRP` 와 같은 CSS 클래스 이름표 — 데이터 아님) | `templates/work_settings.html` · `js/schedule-settings.js` · `styles/schedule.css` |
| F6 물감 | 스케줄 등록 물감 = `isActive !== false` 만 · 칸 고르기 팝오버도 같음(지금 칸 값이면 남김) · 칸 글자 = 서버 `label`(JS `SC_SHORT` 표 지움) | `js/schedule.js` |
| 글자 표 | `직원 현황` · `고객 현황`(user-feedback-2 F4) · `뱃지` · `뱃지 문구`(F6 와이어) 4개 — 근거 = 원천 문서 | `backend/tests/architecture/schedule_copy.py` |
| 시험 | 탭 글자(원내 · 예약) · 직원 뱃지 · 근무 설정 표(글자 · 스위치 · [수정] · 행 값) · 입력 행 템플릿(시각 49개 · 구분 8개 · 저장 꺼짐) · JSON 칸(category · isActive · shortLabel · label) · names.js 끝 | `backend/tests/day/web/test_{hospital_board,reservations,schedule,happycall}_screen.py` |
| 고정본 | 예약 화면 브라우저 시험 고정본 다시 씀(`DAY_UPDATE_FIXTURES=1`) | `scripts/frontend/tests/fixtures/reservations-{page,fragment}.html` |
| 생성물 | build-js · build-css | `static/day.js` · `static/day.css` |

## 검증(직렬)
| 명령 | 결과 |
|---|---|
| build-js · build-css | 통과 |
| `scripts/test.sh --pure backend/tests/day/web + test_screen_copy + test_web_rules` | **591 passed** |
| `npm --prefix scripts/frontend run check` | 통과 · node **285/285** |
| ruff check · format · mypy(바꾼 시험 파일) | 통과 |
| 헤드리스 Chromium(1440×900) 실측 — 아래 「스크린샷」 서버 | F1: 원내 직원→고객→직원 = 직원 열림 · 예약 공지→고객→직원 · 직원→공지→직원 · 직원→고객 모두 바뀜 · 예약 직원 현황 줄 3 · F6: 등록 중 [등록] · [수정] 꺼짐 · 이름 넣으면 [저장] 켜짐 · 비우면 꺼짐 · 휴가 고르면 시각 · 출근 숨김 · [취소] 뒤 입력 행 0 · [등록] 켜짐 · [수정] 처음 값(오전 반차 · 15:00 · half_am) · 페이지 오류 0 |

## 스크린샷 (`qa-shots/fb2-*.png`)
- **로컬 11440 스택은 못 씀**: 12:30 KST 경 uvicorn `--reload` 가 backend/ 아래 파일 바뀜(내 시험 파일 수정 포함)으로 다시 띄우다 `Waiting for connections to close`(SSE)에서 멈춤. 재시작 금지라 손 안 댐 → 코디 답(「정적 렌더로 충분 · 스택 계속 건드리지 마」)대로 **시험 가짜 데이터 앱**(scratchpad 스크립트 · DB 없음 · 별 포트 · 끝나고 내림 · 같은 day.js · day.css)으로 찍음.
- `fb2-F1-board-cust-then-staff.png` · `fb2-F2-F4-board-staff.png` · `fb2-F4-reservations-staff.png` · `fb2-F3-toast-over-modal.png`(토스트 뒤 showModal → 토스트가 어두운 배경 위) · `fb2-F5-F6-work-settings.png`(평소) · `fb2-F6-create-category-open.png` · `fb2-F6-create.png` · `fb2-F6-edit.png` · `fb2-F6-inactive.png`(오후 복지 반차 끔)
- 실물(F2 팀 묶음 · F6 저장 · 물감) = 코디 재시작 · migrate 뒤 QA 몫.

## 주의 · 코디 확인
1. 와이어 예시 「야간 22:00 · 07:00」 은 backend 검사(`start < end`)에서 422 — 밤 근무 허용 여부는 backend/사용자 결정(화면은 그대로 보냄).
2. F3 재현 자체(예약 모달 상태 바꿈)는 KOS 쓰기라 안 함 — 같은 순서(토스트 → showModal)를 화면에서 재현해 확인.
3. 「같이 볼 팀」 표 첫 칸 폭은 시안(≈28%)보다 넓음(지금 표 그대로) — 피드백 범위 밖이라 안 바꿈.
4. 범위 밖 경로 2개: `scripts/frontend/tests/fixtures/reservations-*.html`(고정본 재생성 — 시험이 요구) · `tests/architecture/schedule_copy.py`(글자 4개 · H5 때 허용된 표).
