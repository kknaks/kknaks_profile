# day-room-settings (Delivery #335) frontend — WP-2 화면 결과 보고

- 워크트리 `CENTURION_DAY/day-room-settings` · 브랜치 `kknaksss/day-room-settings` · base origin/dev `6536b08f` · 커밋 없음(미커밋 · backend 미커밋 위에 이어 지음)
- 정본: DAY-SPEC-010 §2 · §3 · 시안 `settings-rooms-v4.html` · backend 계약 `be-1-report.md` §4 · §6-1

## 상태: done — backend 파일은 손대지 않음

## 수행 — 변경 파일

| 파일 | 무엇 |
|---|---|
| `backend/day/routers/room_settings.py`(새 · 558줄) | 화면 라우터 `/settings/rooms` — GET 화면(주소 `zone` · `tab` · `room`(id · `new`) · `type`(id · `new`)) · POST `/zones` · `/zones/order` · `/zones/{id}` · `/new` · `/order` · `/place` · `/types` · `/types/{id}` · `/types/{id}/delete` · `/{room_id}`(맨 끝) · GET `/changes/{event_id}`(→ `room_settings.read_write` · be §6-1). 권한 = 기존 설정 `Admin` · `WritableAdmin`(OQ-RS-9). 방 삭제 · 방 구역 옮기기 · 구역 기본 · 구역 삭제 경로 없음 |
| `backend/day/main.py` | 라우터 등록 한 줄 |
| `backend/day/menu.py` | 설정 헤더 탭 셋째 「시술실 관리」 → `/settings/rooms` |
| `templates/room_settings.html`(새) | 전체 페이지 |
| `templates/partials/room_settings_main.html`(새) | 조각 `#room-settings` — 머리 · 도면 · 사이드바 · 창 |
| `templates/partials/room_settings_board.html`(새) | 도면 · 모눈 · 방 칸 평문 · 손잡이 · 「도면에 놓지 않은 방」 칩 · 새 방 칸 |
| `templates/partials/room_settings_side.html`(새) | 탭 「구역 / 방 | 룸 설정」 · 구역 탭 · 방 목록 · 방 상세 · 룸 타입 목록 · 타입 상세(혼합 = 두 줄) |
| `templates/partials/room_settings_dialogs.html`(새) | 구역 추가 · 수정 창 · 타입 삭제 창 · 버리기 확인 · 끌기 쓰기용 숨은 form 3 |
| `templates/partials/staff_settings_write_result.html` | 제목 `write_title` 인자 하나 추가(없으면 기존 「직무 추가」 · 「배정 직무 변경」 그대로) |
| `static/day.js`(+550줄 · 파일 끝 IIFE 하나) | 도면 칸 자리 · 줄 높이 · 끌기 · 순서 저장 · 버리기 확인 · 검사 · 실패 뒤 다시 받기 |
| `styles/app.css`(+214줄) → `static/day.css`(빌드) | 시안 `rb-*` 레이아웃 클래스 → `day-rs-*`(값 · 토큰 그대로) |
| `tests/day/web/test_room_settings_screen.py`(새 · 14) | 화면 · 라우트 시험(서비스만 가짜 · DB 없음) |
| `tests/architecture/room_settings_copy.py`(새) · `test_screen_copy.py`(1줄 바꿈) | 화면 문구 근거 표(시안 · SPEC) — `test_screen_copy.py` 700줄 상한 안 지키려 설정 표를 합친 `SETTINGS_COPY` 로 읽음 |
| `scripts/frontend/tests/room-settings.test.mjs`(새 · 4) | 끌기 · 겹침 · 칸 계산 · 가로 · 세로 입력 · 줄이기 규칙 |

## 장면 ↔ 템플릿 · JS

| 장면 | 템플릿 | JS(`day.js` 시술실 관리 IIFE) |
|---|---|---|
| S1 | board(`data-day-rs-at` 자리 · 칸 글자 = `presentation.room_cell_lines`) · side 구역 탭(이름 + 방 수) · 방 목록 | `layoutRooms` — grid 자리 · 줄 높이 56 ~ 120(판 높이 맞춤) |
| S2 | `?zone=` · 칩 줄(놓지 않은 방 있을 때만) | 칩 끌어 빈 칸 = `place` 1 × 1 |
| S3 · S10a/b | dialogs 구역 창(8 × 9 · 「기본」 disabled) | 열 때 reset · 저장 전 가로 · 세로 보정(OQ-RS-11) |
| S4 | `?room=new` — 서버가 `first_empty_cell` · 새 칸 · 목록 끝 줄 · 상세 `autofocus` · [저장] 켜짐 · 빈 칸 없으면 안 들어감 | 고름 전 버리기 확인 |
| S5 · S12a | 방 상세(이름 입력 · 구역 글자 · 룸 타입 콤보 + 요약 · 정원 콤보 · 크기 글자) · 고른 칸 강조 + 손잡이 | 칸 · 줄 누름 → `?room=` 다시 받기 |
| S6 · S7 | — | 옮기기 · 손잡이 크기 · 미리보기(빨간 테 = 겹침) · 놓는 순간 POST `/place` · 막히면 원래 자리 |
| S8 · S9 | `data-day-sort`(G9 끌어서 순서 재사용) | `day:sorted` → 순번 다시 매김 · POST `/order` · `/zones/order`(전부) |
| S10c | — | 놓인 방이 밖으로 나가면 저장 막음 · 걸린 입력 빨간 테 · 그 칸 `is-selected is-late`(창 닫으면 풂) |
| S11a ~ S11f | 룸 타입 목록(이름 · 종류 · 방 n) · 타입 상세 · 종류별 줄 · 칩(내원 상태 = 상태 색) · 삭제 막힘 글자 · 삭제 창 · 도면 강조 / 흐림 | 종류 바꾸면 줄 보임 / 숨김 · 칩 누름 |
| S11g · S12c | 버리기 확인 창 | 저장 안 한 값(새 방 · 새 타입 = 늘)이 있으면 고르기 · 탭 · 구역 탭 · 추가 · 빈 도면 누름 · 순서 끌기 전에 확인 |
| S12b | 이름 빈칸 = 빨간 테 · 저장 안 함 | Enter = 저장(켜졌을 때) · Esc = 되돌림(새 것 = 없던 일) |
| 저장 결과 | confirmed = 조각 다시 그림(`HX-Replace-Url`) · 그 밖 = `staff_settings_write_result.html`(제목 「시술실 관리」 · 3초 다시 보기 `/settings/rooms/changes/{id}` · confirmed 면 HX-Redirect) | 결과 모달 · 400 · 409 뒤 저장 전 값으로 다시 받기 |

## 검증

| 명령 | 결과 |
|---|---|
| `pytest -q tests/day/web/test_room_settings_screen.py` | 14 passed |
| `pytest -q -m "not infra" backend/tests/architecture backend/tests/day/web`(화면 규칙 · 문구 · 메뉴 회귀 포함) | 744 passed |
| `node --test tests/room-settings.test.mjs` · `staff-settings.test.mjs` | 4 pass · 3 pass |
| ruff check · format · mypy(만진 py) | 통과 |
| eslint(day.js · 새 시험) · stylelint · prettier --check · `build.mjs --check` | 통과(도구는 형제 워크트리 node_modules 임시 링크 · 끝나고 지움) |
| `check_structure()` · taut audit · check | 통과 · assurance complete · diagnostics 0 |
| 인라인 스크립트 · style 속성 | 0(시험이 지킴) |

**pending**: 브라우저 실렌더(DB 붙은 로컬 서버)는 안 띄움 — TestClient 전체 페이지 렌더로 대신 확인. 끌기 실제 손맛 · 장면 캡처 S1 ~ S12c 는 QA 몫. infra(실제 DB) 화면 e2e 없음 · 전체 `check.sh` 안 돌림(브리프).

## 시안과 다르게 한 곳

| 곳 | 한 것 | 이유 |
|---|---|---|
| 혼합 타입 상세 | 「배치 직원」 + 「내원 상태」 두 줄 | SPEC 결정(시안엔 없음) |
| 구역 창 「기본」 | disabled(추가 = 꺼짐 · 수정 = 지금 값) | SPEC 결정 — KOS 경로 없음 |
| 방 칸 끌기 · 순서 | 놓는 순간 서버 저장 · 결과가 다시 그림(시안 = 화면 안) | SPEC S6 · S8 · S9 |
| 클래스 이름 | 시안 `rb-*` → `day-rs-*` | 레포 `day-*` 규칙(값 그대로) |
| 사이드 탭 | 시안 `day-tabs--header` 클래스 뺌 | 빌드 CSS 에 없는 클래스(아키 시험) · 보이는 차이 없음 |
| 확인 창 「버리기」 | 시안 그대로(경고 아이콘 없음 — 공용 `confirm_modal` 안 씀) | 시안 구조 |
| 새 방 칸 | 끌기 · 손잡이 없음 | 저장 전엔 DB 에 없어 `place` 를 못 보냄 — 저장 뒤 끌기 |
| 결과 모달 | 기존 조각 재사용 + 제목 인자(`write_title`) | SPEC W5 · OQ-RS-18 |

## 이슈 · 코디가 확인할 것

1. 순서 끌기(방 목록 · 구역 탭)는 저장 안 한 상세 값이 있으면 버리기 확인을 거친다([닫기] = 원래 순서로). 시안은 확인 없이 진행한다.
2. 도면 끌어 놓기(옮기기 · 크기 · 칩)는 확인 없이 바로 저장하고 그 방을 고른다(시안 그대로). 다른 방 상세에 저장 안 한 값이 있으면 사라진다. 1번과 맞출지 사용자 확인 권함.
3. 커밋 · push · PR 안 함.
