# day-happycall-schedule — backend 해피콜/리마인드 H1 · H2 · H3 · H4 결과 보고

## 상태: done (DB 시험 실행만 pending)

- 워커: day backend · task_4a164bb7085c · 2026-12-11 · 워크트리 `CENTURION_DAY/day-happycall-schedule` · **커밋 없음**
- 계약 SoT: DAY-SPEC-014(고침 1 · 2) · DAY-SPEC-000 ㉖ · DAY-SPEC-012 고침 8(+1 · 2) · OQ-HC-* = 기본값대로
- 스케줄 백엔드(S1~S3) 변경은 지우거나 바꾸지 않음 — 맞물림 셋만 **덧붙임**(아래 「스케줄 코드에 덧붙인 곳」) · 프론트 경로(templates · js · styles · static) 안 건드림

## 수행 — 파일 · 모듈

### H1 데이터 · 설정
| 파일 | 내용 |
|---|---|
| `migrations/versions/20261211_0051_happycall.py`(새 · 0050 다음 · downgrade 있음) | enum `happycall_kind` · `happycall_target` · 표 다섯(`happycall_type` · `happycall_cycle`(1~99 check · 살아 있는 (종류, n) 유일) · `happycall_type_item`(**id PK + 부분 유일** — ㉖ 고침 1) · `happycall_line`(살아 있는 (방문, 주기) 유일 · 보낸 사람 · 시각 함께 check · (병원, 연락 날짜) 살아 있는 행 인덱스) · `happycall_line_task`(`visit_task` FK 만)) |
| `day/models/happycall.py`(새) · `models/__init__.py` · `enums/visit.py`(`HappycallKind` · `HappycallTarget` — Taut 공유 enum 모듈) · `identifiers.py` | 모델 다섯 |
| `day/policies/happycall.py`(새 · 순수) | 저장 검사(400 · 이름 50 · 설명 500 · 주기 1~99 · 중복 · 진료항목 = 그 병원 살아 있는 것) · 주기 글자(시안 `cycleText` — 이어진 날 `a~b일`) · 태그 `방문 후 N일 이후` / `방문 N일 전` · 대상 글자 · D+n 뱃지 색 · 기한 지남 |
| `day/services/happycall_settings.py`(새) | 목록 · 진료항목 찾기(검색 옵션 다섯 · 서버 거르기 · ILIKE) · 만들기 · 고치기 · 지우기(설정 메뉴 권한 잠근 채 확인 · event_log). **끔 · 삭제 · 구분 바꿈(OQ-HC-2) = 체크 안 된 앞날 줄(오늘 포함 — OQ-HC-25) 지움** · 켬 · 구분 바꿈 = `active_since` = 저장 시각 · 뺀 주기 · 진료항목 = 행만 소프트 딜리트(줄 남음) |

### H2 해피콜 생성 · H3 리마인드 (생성 함수 하나 — `day/emr/sync_happycall.py` 새)
- `apply_schedules` 가 부르므로 emr participant 자리(Taut — participant 는 services · policies 를 못 부름).
- `on_discharge(visit, at)` — 그날 한 시술(procedure ∧ done ∧ 진료항목) · 사용 중 ∧ `active_since ≤ 귀가 시각` 해피콜 종류 · `all` / `selected` · 살아 있는 주기마다 줄(방문일 + n) + `happycall_line_task` · **멱등 = `ON CONFLICT DO NOTHING`(부분 유일 · 경쟁 = 이미 있음) + 있으면 건너뜀(작업 연결 그대로 — OQ-HC-8)**.
- `drop_unsent(visits, kind)` — 체크 안 된 그 구분 줄 소프트 딜리트(체크된 줄 = 기록).
- `on_flow(before, after)` — 귀가 단계(`procedure_done` · `completed` — OQ-HC-7) 처음 = 만듦 · 그 앞으로 = 지움.
- `judge_remind(hospital, states)` — 취소 · 노쇼 · KOS 삭제 = 안 보낸 리마인드 줄 지움 · `reserved` = 사용 중 리마인드(없으면 아무것도 안 함) · `selected` = 희망 시술(+구성) · 미리 만든 작업(취소 아님) 진료항목 · 줄 없음 → 만듦(지난 날짜면 안 만듦 — OQ-HC-20) · 안 보낸 줄 = 날짜 다시 계산(지난 날짜가 돼도 그대로 — 기한 지남) · 보낸 줄 = 그대로 · `received` · `completed` = 그대로 · 사라짐 표시(창 밖)는 여기 안 옴.
- `drop_type_future(type, today)` — 설정 끔 · 삭제.

| 입구 | 자리 |
|---|---|
| ① | `emr/sync_schedules.py` `apply_schedules` — `_apply_consultations` 뒤 · `reconcile_absent=False` 로 돌아가는 자리 **앞** `_happycall()`(작업까지 다 쓴 뒤 — W5): 앞 행 `before.flow_step` ↔ 쓴 `flow_step`(hold_step 이면 같음) → `on_flow` · 쓴 값 → `judge_remind`. `refs.mark_absent`(창 밖 사라짐)는 그 뒤라 줄을 건드리지 않음(FR3) |
| ② | `services/board_tasks.home()` — `_flow` 뒤 같은 transaction `on_discharge` · `services/board_home.undo_home()` — `_flow` 뒤 `drop_unsent(해피콜)` |
| ③ | `services/write_stage.apply()` 끝 `_replay_happycall` — 재생 차이 `visit.set` 에 `flow_step` 이 있으면 지금 단계로 `on_discharge`(멱등) 또는 `drop_unsent` · `happycall_*` 는 `VISIT_TABLES` 밖(손대지 않음) — 조작 savepoint 되돌림에 사라진 줄을 확인 재생에서 다시 만든다(N3) |

### H3 소켓 미래 날짜 = 한 건 다시 읽기
| 파일 | 내용 |
|---|---|
| `emr/normalized_signal.py` · `emr/kos/schedule_socket.py` | `updated` 신호에 `visit_external_id` · `reserved_start_at`(mapper 로 그 둘만 · payload 저장 없음 · 못 읽으면 None = 회차만 — OQ-HC-21) |
| `services/schedule_listener.py` | 일정 날짜(병원 현지) ≠ 오늘 → **회차 대신** `refresh_future_visit` 태스크 발행(쓰기 확인 발행은 그대로 · 발행 실패 = 회차로 떨어뜨림) · 리스너는 DB 안 씀 |
| `services/schedule_future_visit.py`(새) · `tasks/emr.py` `day.emr.refresh_future_visit` · `schedule_signal_marks.REFRESH_FUTURE_VISIT` | KOS 상세 한 건(transaction 밖) → `ext_sync.save_visit_snapshot(..., snapshot_started_at=읽기 시작)` = **옛 스냅샷 가드 켬**(N1 · 고객 행 포함 — 새 고객 예약 OK · F1) → `apply_schedules` → 리마인드 판정. 가드 걸림 = `guarded`(오류 아님). **404 = `mark_gone`**: 방문 잠금 · 열린 쓰기 있으면 손대지 않음 · `deleted_at` + `drop_unsent(리마인드)` 한 transaction(FR1 예외 하나 · OQ-HC-24). 겹침 = Redis 잠금 + 「한 번 더」 표시 — **읽는 중 온 이벤트는 끝난 뒤 한 번 더 읽음** |
| `services/ext_sync.py` | `save_visit_snapshot(*, snapshot_started_at=None)` 인자 추가 — 주면 가드 켬(기존 호출 그대로) |

### H4 고객관리
| 파일 | 내용 |
|---|---|
| `queries/happycall.py`(새) | 보이는 줄(기간 없음 = 연락 날짜 오늘 · 기간 = 방문일 기간 ∧ 연락 날짜 ≤ 오늘 · 방문 · 줄 · 종류 살아 있음 · 정렬 방문일 → 연락 날짜) · 시술명(해피콜 = 줄 작업 · 리마인드 = 희망 시술 + 작업 — OQ-HC-15) · 상담실장(상담 → `consultation_info_counselor_id` — D8) · 유입(방문 → 고객 — D9) · 상담실장 콤보(OQ-HC-16) |
| `services/happycall_list.py`(새) | 묶음(같은 방문 · 같은 연락 날짜) · 칩 · D+n · 기한 지남 · 필터(타입 · 기간 · 시술명 · 상담실장 · 발송) · 기간 요약 · 체크(켬 = 로그인 직원 + 서버 시각 · 이미 체크된 줄 안 덮음 · 끔 = 지움 — OQ-HC-17) · 방문 상세(고객 · 연락 · 직원 메모 중요 먼저 · 시술 내역 · 특이사항 · 주민 · 여권 번호 없음) |
| `routers/happycall.py` · `routers/customer_happycall.py`(새) · `schemas/happycall.py` · `presentation/happycall.py` · `dtos/happycall.py` · `main.py` | 라우트(아래 FE 계약) |
| `menu.py` · `web.py` · `services/sessions.py` | 「관리」 탭 끝 `해피콜/리마인드`(`happycall` — 보임 = 설정 메뉴 권한 · OQ-HC-1 · 레일 「관리」 링크 = 보이는 첫 탭 그대로) · 고객 레일 탭 `고객` · `고객관리`(`customer_happycall`) · `web.py` 고객 레일 고정 분기 고침(`active_tab or "customer"`) |

### 스케줄 코드에 덧붙인 곳(맞물림 — 지우거나 바꾼 것 없음)
- `menu.py` `MANAGE_TABS` 끝 한 줄 · `HREFS` 두 줄 · `CUSTOMER_TABS` 한 줄 · 고객 탭 판정 `in dict(CUSTOMER_TABS)`.
- `services/sessions.me` — `manage_tabs` 에 `("happycall",)`(설정 메뉴 권한일 때) 덧붙임 · `can_manage_settings` 계산을 한 번만 하도록 변수로(값 같음).

## 검증
| 명령 | 결과 |
|---|---|
| 새 · 바꾼 시험 + 소켓 · 리스너 기존 시험 + `tests/architecture`(1회) | 580 passed · 11 skipped(infra) · **2 failed = 프론트 워커 진행 중 템플릿**(`test_screen_copy` — `schedule.html` · `work_settings.html` 문구 · `test_web_rules` — `day-settings-placement` 클래스) — 내 파일 아님 |
| `uv run pytest -q tests/day`(마지막 1회) | **2308 passed · 1211 skipped · 0 failed** |
| `uv run mypy`(전체) | 내 파일 0 · 남은 3 = `tests/day/web/test_schedule_screen.py`(프론트 워커 파일) |
| `ruff check` · `ruff format` | 통과 |
| `taut check` | diagnostics 0 |

### pending — 격리 시험 DB 없음(docker 금지)
- `tests/day/test_happycall_db.py`(입구 ① 판정 함수 · ③ 재생 멱등 · 되돌림 · 적용 시작 · 선택 · 끔 오늘 포함 · 리마인드 생성 / 다시 반영 / 날짜 변경 / 보낸 줄 / 취소 · 노쇼 · KOS 삭제 / 지난 날짜 / 희망 시술 나중 · 사용 중 없음 · 목록 묶음 · 체크 · 기간 요약 · 상세) · `tests/migrations/test_happycall_migration.py` · `test_alembic.py`(HEAD 0051 · `alembic check`) · `test_enum_labels.py`(75) — `scripts/test.sh` 로 한 번 돌려 주세요. 실제 PG 에서 한 번도 안 돌았다.
- 소켓 미래 한 건 전체 흐름(가짜 어댑터 · 404 · 한 번 더)은 pure 시험이 리스너 분기 · 신호 해석만 지킴 — `refresh_future_visit` 은 DB · Redis 시험 없음(pending).

## FE 계약

공통: 쓰기 = JSON 몸통 + `X-CSRF-Token` → 결과 JSON · 실패 = HTTP + `X-Day-Error: <code>`(400 `invalid_request` · 404 `not_found` · 422 몸통 꼴) · 403 = 권한 없음 화면 · 시각 = UTC ISO · 날짜 = `YYYY-MM-DD`.

| 라우트 | 템플릿(프론트) · active | 컨텍스트 · JSON |
|---|---|---|
| `GET /manage/happycall` | `happycall_settings.html` · `manage` / `happycall` · 설정 메뉴 권한 | `happycall_types`(DTO) · `happycall_json = {types: [{id, kind "happycall"\|"remind", name, description, isActive, target "all"\|"selected", cycles [n], items [treatmentItemId], cycleText, targetText}]}`(만든 순서) |
| `GET /manage/happycall/items?field=all\|item\|treatment\|machine\|medicine&q=` | JSON | `{items: [{id, title, code, treatment, machines [..], medicines [..], unit}]}` — 모달 표 `표기명/진료항목명` = `title` / 둘째 줄 `code`(OQ-HC-12) · 빈 값 null → 화면 `—` |
| `POST /manage/happycall` | JSON 201 | 몸통 `{kind, name, description?, isActive, target, cycles: [int], items: [id]}` → `{id}` · 400 field = `name` · `description` · `cycles` · `items` |
| `PUT /manage/happycall/{id}` | JSON | 같은 몸통 → `{id}` · 404 |
| `DELETE /manage/happycall/{id}` | JSON | `{id}` |
| `GET /customers/happycall?type=happycall\|remind&start=&end=&product=&counselor=<staffId>&sent=all\|sent\|unsent` | `customer_happycall.html`(HX = `partials/customer_happycall_list.html`) · `customer` / `customer_happycall` | `happycall`(DTO) · `happycall_json = {today, filters{type,start,end,product,counselor,sent}, rows: [Row], summary: {total, sent, unsent, overdue, happycall: [{typeId,name,total,sent}], remind: [...], unsentRows: [Row]}, counselors: [{id,name}]}` |
| Row | | `{visitId, dueDate, customerId, name, nationality, englishName, visitDay, chips: [{typeId, kind, name, cycle, sent}], badge "D+n"\|null, badgeTone "before"\|"today"\|"overdue"\|null, treatments: [{product, option}], counselor("없음" 빈 값), funnel, sent: {staffName, at}\|null, overdue, today}` — 한 줄 = (visitId, dueDate) |
| `PUT /customers/happycall/{visitId}/{dueDate}/sent` · `DELETE` 같은 경로 | JSON | `{visitId, dueDate, changed}` · 404 = 그 묶음 줄 없음 |
| `GET /customers/happycall/visits/{visitId}` | `partials/customer_happycall_detail.html` | `detail`(DTO) · `detail_json = {visitId, customerId, name, nationality, englishName, gender, age, chartNumber, isNew(초진 true), funnel, agency, doctor, counselor, phone, additionalPhone, snsType, snsAccount, email, language, interpreterLanguage, agreedMarketing, agreedInformational, memos: [{important, body, author, at}], history: [{visitId, visitDay, current, lines ["상품 – 옵션"]}]}` — 빈 값 null → 화면 `없음` |

- 글자 없는 곳(OQ-HC-6 삭제 확인 · OQ-HC-22 실패 안내)은 비움. 레일 「관리」 아이콘 · 「고객관리」 탭 글자는 menu 가 줌.

## 이슈 · 코디가 확인할 것
1. infra 시험 미실행(위 pending) — 특히 0051 up/down · `alembic check` · `apply_schedules` 끝의 판정이 실제 회차에서 추가 질의 수(사용 중 리마인드 있을 때 방문 묶음 질의 3~4번 / 회차)를 만드는지 확인.
2. 미래 한 건 태스크의 「한 번 더」는 Redis 표시(`day:future-visit:<병원>:<일정>:again` · 60초) — 리스너 묶음과 별개.
3. 입구 ③ 은 `write_stage.apply` 안에 둠 — 여권 스캔 등 다른 재생도 지나지만 `visit.flow_step` 바뀜이 없으면 아무것도 안 함.
4. 기간 요약 「종류별」 수는 줄 단위 · 위 네 숫자는 묶음(화면 줄) 단위.
5. 프론트 워커 파일 `tests/day/web/test_schedule_screen.py` mypy 3건 · architecture 2건은 그쪽 진행 중.
