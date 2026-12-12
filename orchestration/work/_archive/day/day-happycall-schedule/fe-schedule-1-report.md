# day-happycall-schedule — frontend 스케줄 화면 S4 결과 보고

## 상태: done(커밋 없음 · 전체 `scripts/check.sh` 인프라 부분은 pending)

- 워커: day frontend · task_8557bf2c6cfd · 2026-12-11
- 워크트리: `CENTURION_DAY/day-happycall-schedule` · 브랜치 `kknaksss/day-happycall-schedule` · base `e10ee459` · **커밋 없음**
- 계약 SoT: 시안 `reference/2026-12-03-day-design/pages/manage/schedule/*` + `STAFF-SCHEDULE.md` · DAY-SPEC-013 · BE 리포트 §FE 계약(그대로 소비 · 백엔드 코드 수정 0)

## 수행 — 템플릿 · 조각 · 정적 파일

| 파일 | 내용 |
|---|---|
| `templates/schedule.html`(새) | 조회 — `day-page-head`(「스케줄 조회」 · ‹ `YYYY년 M월` › = `<a href="/manage/schedule?month=…">` · 오른쪽 자리 `data-sc-head-right`) + 판 조각 |
| `templates/schedule_register.html`(새) | 등록 — 머리 「스케줄 등록」 · 달 글자만(달 이동 없음 · OQ-SC-5) + 판 조각 |
| `templates/partials/schedule_board.html`(새) | 판(`day-content sc-content` · `sc-body` › `sc-bar` · `sc-main` / `day-res-side sc-side`) · `data-sc-page="view|register"` · **`data-sc-data='{{ schedule_json|tojson }}'`** |
| `templates/work_settings.html`(새) | 근무 설정 — 시안 `renderSettings` 표를 **서버가 그림**: 근무 유형(이름 · 시작 · 끝 · 출근 뱃지 · 칸 견본) · 같이 볼 팀(줄 = 총괄실장 · 실장 · 코디 · 간호 · 관리 · 칩 `aria-pressed`) |
| `templates/partials/staff_settings_detail.html` | 직무 줄 아래 `팀` · `직급` 콤보(값 = `team_options` · `rank_options` + 빈 값) · `can_edit_placement` 이면 form 안에 `team_before` · `rank_before` · 못 고치면(또는 `language_stale`) 콤보 꺼짐 |
| `templates/icons.html` | **변경 없음** — `stethoscope` 가 이미 있고 시안 레일 「관리」 svg path 와 글자 단위 같음(확인함) |
| `js/schedule.js`(새 · 내보냄 `scWrite`) | 시안 `schedule.js` 를 모듈로 — 잔디 · 출근 인원 · 칩 · 물감 · 칠하기/끌기/미리 보기 · 팝오버(종류 · 충돌) · 바뀐 칸만 갱신 · 접기 · 좌우 스크롤 같이 · 오른쪽(출근일 · 제출 · 충돌 · 상세) · 쓰기 5종 |
| `js/schedule-settings.js`(새) | 근무 설정 고침 — 시작 · 끝 `<input type="time">`(둘 다 채움/비움일 때 바로 저장) · 줄 끌기(순서) · 같이 볼 팀 칩(누르면 바로 저장) |
| `js/names.js` | 끝 두 줄 `export * from "./schedule.js";` · `import "./schedule-settings.js";`(모듈 둘 = 줄 둘) |
| `js/runtime.js` | `runtime.write`(새 · 주인 있는 fetch — 상태 · JSON · 본문 글자 · `X-Day-Error`) 추가. 기존 `exchange` 는 그대로 |
| `js/staff-settings.js` | 상세 [저장] 켜짐 조건에 팀 · 직급(`team_before`/`rank_before` 와 다름) 더함 |
| `styles/schedule.css`(새) · `styles/app.css` | 시안 `schedule.css` 를 `sc-` 접두 · 토큰만으로(새 색 0) · `@import "./schedule.css";` 진입 맨 끝 한 줄. 상세는 `hospital-board.css` `day-hb-*` 재사용 |
| `static/day.js` · `static/day.css` | `scripts/build-js.sh` · `scripts/build-css.sh` 생성물(손 수정 0) |
| `backend/tests/day/web/test_schedule_screen.py`(새) | 화면 시험 15(DB 없음 · 서비스 가짜) |

## 장면별 대응 표

| 시안 장면 | 라우트 | 서버 상태(schedule_json) | 화면 | 확인 방법 |
|---|---|---|---|---|
| `#V1` 총괄 조회 보기 | `GET /manage/schedule?month=` | `confirmed{number,at}` · `canEdit=true` | 머리 오른쪽 `확정 vN` · 시각 · [수정] · 칩 `확정` `vN` · 칸 클릭 = 상세 · ‹ › 달 이동 | pytest(전체 페이지 · JSON) + jsdom |
| `#V1` 팀장 · 팀원 조회 | 같음 | `canEdit=false` | [수정] 없음 · 출근일 = 자기 팀 | jsdom(분기) |
| 확정본 없는 달(OQ-SC-6) | 같음 | `confirmed=null` · `panels=[]` | 패널 · 버튼 없음 · 글자 없음 | pytest |
| `#V1-edit` | 같음(화면 안 상태) | — | [취소] [저장] · 물감 · 칠하기 · 팝오버(총괄) · 확정본과 다른 칸 빨간 점 · [저장] = `POST …/confirmations {number, 바뀐 칸만}` → 다시 읽기 | jsdom(몸통 대조) |
| `#R1-pending`(작성 중 · 같이 볼 팀 미제출) | `GET /manage/schedule/register` | 내 패널 `version=null` · 남 패널 `state=pending` | [임시저장] [확정 제출] · 내 칩 `미제출` · 남 패널 빈 칸 · 읽기만 | pytest(상태별 JSON) |
| `#R1-submitted` | 같음 | 내 패널 `state=submitted` | [수정] · 물감 꺼짐 · 칸 클릭 = 상세 | pytest + 코드 경로 |
| `#R1` 수정 중 | 같음 | 내 패널 `state=editing`(작업본) 또는 [수정] 누름 | 칠하기 · 마지막 제출본과 다른 칸 빨간 점 · 칩 끝 `수정 중` · 오른쪽 `제출` 목록 · [임시저장] = `PUT …/teams/{team}/draft {revision, 그 팀 칸 전부}`(받은 revision 이어 씀) · [확정 제출] = `POST …/submissions {baseNumber, 칸}` → 다시 읽기 | jsdom(몸통 · revision 3→4) |
| `#R2` 총괄 조정 | 같음 | `role=chief` | 모든 패널 편집 · 물감 없이 칸 클릭 = 종류 팝오버 + 상세 · 원장 패널 칩 없음 · [임시저장] = `PUT …/chief-draft {revision, bases, cells 전부, picks}` · [확정] = `POST …/confirm` → 그 달 조회로 이동 | jsdom |
| `#R3` 충돌 | 같음 | `merge` · `conflicts` · `auto` | 알림 줄(`{팀} vN 제출` · `자동 반영 n` · `충돌 n` · [충돌 해결]) · 파란 점 · 빨간 테두리 · 오른쪽 탭 `충돌` 목록 · [확정] 꺼짐 · 충돌 팝오버(`처음 제출 v{기준}` · `총괄 조정` · `{팀} vN` · [적용]) · 목록 고르기 · [전부 총괄 것] · [전부 vN] | jsdom(고른 뒤 [확정] 켜짐 · picks 몸통) |
| 근무 설정 | `GET /settings/work` | `work` | 근무 유형 표 · 같이 볼 팀 표 · 시각 칸 · 줄 끌기 · 칩 | pytest(표 · 칩) + jsdom(PUT 몸통) |
| 직원 상세 팀 · 직급 | `GET /settings/staff/{id}`(HX 조각) | `can_edit_placement` 등 | 콤보 둘 · 먼저 읽은 값 · 못 고치면 꺼짐 | pytest(HX 조각 둘) |
| 실패 | 쓰기 전부 | — | 403 = 권한 없음 조각으로 `#day-page` 바꿈 · 409 `schedule_stale` = 다시 읽기(OQ-SC-28) · 그 밖 = 서버 토스트 조각(스케줄 코드 = 글자 비움 → 보이는 것 없음 · OQ-SC-17) | jsdom(403 · 400 · 409 stale · 409 conflicts_open) |

## 검증 — 명령과 결과(각 1회 · 직렬)

| 명령 | 결과 |
|---|---|
| `uv run pytest -q backend/tests/day/web/test_schedule_screen.py backend/tests/architecture/test_web_rules.py` | **43 passed**(화면 15 + 웹 규칙 28 — 인라인 스크립트 0 · style 0 · 템플릿 클래스가 빌드 CSS 에 있음 · innerHTML 0 · names.js · app.css 규칙) |
| `npm --prefix scripts/frontend run check`(= check.sh 의 프런트 부분: CSS/JS 재빌드 대조 · ESLint(names.js 밖 import 금지 포함) · Stylelint · Prettier · node 시험) | 통과 · node 시험 **285/285** |
| `scripts/build-js.sh` · `scripts/build-css.sh` | day.js 576.3KB · day.css 253.0KB(생성물 지문 일치) |
| `uv run ruff check` · `ruff format --check` · `mypy`(시험 파일) | 통과 |
| jsdom 실제 동작 확인(빌드된 day.js + 서버가 그린 페이지 · 시험 밖 임시 · scratchpad `smoke.mjs`) | 조회 · 팀장 · 총괄 · 근무 설정 · 실패 갈래 5묶음 통과 |
| grep `<script` · `style=`(새 · 바꾼 템플릿) | 0 |

- 중간에 잡은 것: ① 등록 판의 `data-sc-page` 가 `view` 로 나오던 것(`active_tab` 은 컨텍스트에 없음) → 템플릿이 `sc_page` 를 넘기게 고침(시험이 잡음). ② `runtime.exchange` 를 바꿨더니 기존 node 시험 `chart-customer-payment-refresh` 1건이 깨짐(가짜 응답에 `text()` 없음 · HEAD 기준 통과 확인) → `exchange` 원복 · 새 `runtime.write` 로 분리 → 285/285.
- **pending**: 전체 `scripts/check.sh`(격리 PG · Redis 인프라 · docker 금지라 안 돌림) · 브라우저 실물(qa). 도구 설치: 이 워크트리에 `npm --prefix scripts/frontend ci --ignore-scripts`(node_modules · gitignore) — nvm 기본 Node 20.20 은 요구(≥22.15) 미달이라 Homebrew Node 25 로 돌림.

## 계약 대조 — 같음 / 다름

| 항목 | 같음 / 다름 |
|---|---|
| 라우트 · 쓰기 몸통 · 키(`schedule_json` · `work_json` 꼴 · `staffId/date/shiftTypeId` · `revision` · `baseNumber` · `bases` · `picks` · `number`) | 같음(백엔드 변경 요청 없음) |
| `X-CSRF-Token` · JSON · 오류 `X-Day-Error` · 403 화면 | 같음(쓰기에 `HX-Request: true` 를 붙여 403 이 조각으로 옴) |
| **`schedule_json` 싣는 곳** | BE 안 = `<script type="application/json">` → **다름: 판 속성 `data-sc-data='…'`**. 이유 = `test_web_rules` 가 몸 있는 `<script>` 를 전부 막음(예외 없음) · 같은 꼴 선례 `base.html hx-headers='{{ …|tojson }}'` · 작은따옴표 · 꺾쇠 안전은 시험으로 확인 |
| 근무 설정 `work_json` | 표를 서버가 그려 `work`(DTO)만 씀 · `work_json` 은 저장 응답 꼴로만 사용 |
| 팝오버 위치 | 시안 CSS 앵커 → `ui/pop.js placePop`(결정 S15 · 칸 왼쪽 맞춤 `data-day-pop-align="start"`) |
| 상세 부품 | `hospital-board.css` `day-hb-*` 재사용 · `.day-res-side:has(.day-hb-grp)` 규칙은 `overscroll-behavior` 뿐이라 같이 걸려도 무해(조사 Q5-2) |

## 시안과 다르게 한 곳

1. 「보는 사람」 셀렉트 없음(스펙) — 로그인 직원 값으로 장면이 정해짐 · 장면 해시 없음.
2. 그리기 = DOM 노드(문자열 HTML 없음) — `day.js` innerHTML 금지 규칙. 칸 키 = 직원 id(`data-sc-key`).
3. [확정 제출] · [확정] · 조회 [저장] 뒤 = **서버 다시 읽기**(시안은 화면 안에서 버전 +1). [확정] 은 그 달 조회 화면으로 이동. [임시저장]은 화면 그대로(받은 revision 만 이어 씀).
4. 조회 [저장]에 바뀐 칸이 없으면 요청 없이 보기로 돌아감.
5. 팀장 빨간 점 = 제출본이 있을 때만(작성 중 첫 판은 비교할 제출본 없음).
6. 근무 설정 표 = 서버 렌더 · 고치는 부품(시각 `<input type="time">` · 줄 끌기 · 저장 버튼 없음 = 바꾸면 저장)은 **시안에 없음**(OQ-SC-9 기본값) — 시안 보강 필요.
7. 팀 이름 글자(원장 · 실장 · 코디 · 간호 · 관리)는 `schedule_json` 에 없어 JS 상수 · 근무 설정 템플릿에 둠(결정 단어).
8. 시각 표시 = `Asia/Seoul` 고정(`schedule_json` 에 병원 시간대 없음 · agency.js 선례).
9. 충돌 팝오버 첫 줄 = `처음 제출 v{baseNumber}`(OQ-SC-14 기본값 · 기준 없음 = 줄 없음) · 목록 [전부 vN] 의 N = 마지막 병합 번호(`merge.number`).
10. 시안 손 CSS 중 「보는 사람」 · CSS 앵커 규칙 뺌 · 같은 선택자 두 번(`.sc-scroll` · `.sc-detail`)은 하나로(stylelint).

## 이슈 · 코디가 확인할 것

1. **[BE 위험] 총괄 초안 · [확정] 몸통 = 화면 패널 칸만** — 패널 = 원장 + 「총괄실장」 같이 볼 팀. 운영이 그 줄에서 팀을 끄면 그 팀 칸을 안 보냄 → BE 「안 보낸 칸 = 빈 칸으로 채움」이면 그 팀 제출값이 빈 칸이 됨. 총괄 패널을 설정과 무관하게 전 팀으로 두거나, 안 보낸 팀은 그대로 두는 쪽으로 BE 확인 필요.
2. 사용자 확인(글자): 직원 상세 팀 · 직급 콤보의 **빈 값 줄 글자 없음 · 자리표시 없음**(OQ-SC-29) · 근무 설정 시각 칸 `aria-label` = 열 머리 `시작` · `끝`.
3. names.js 는 브리프의 「한 줄」 대신 **두 줄**(모듈 둘 — 화면별 모듈을 합치지 않는 규칙).
4. 생성물(`static/day.js` · `day.css`)은 지금 트리 기준. 같은 트리에서 해피콜이 JS · CSS · 템플릿을 더 바꾸면 **마지막에 build-js / build-css 를 다시** 돌려야 지문이 맞음.
5. 헤더 탭 · 레일(manage_tabs)은 BE 메뉴 시험 몫 — 이 화면 시험은 `required_web_view` 를 바꿔 끼워 탭 줄은 보지 않음.
6. 조회 화면의 「자기 팀」 = `panels[0]`(조회 JSON 에 `team` 없음 · BE 「패널 순서 = [내 팀] + 같이 볼 팀」 에 기댐).
7. 실물 확인(qa): 1440×900 상세 스크롤 0 · 팝오버 자리 · 끌기 · 좌우 스크롤 같이 · sticky 머리는 브라우저에서만 확인 가능.
