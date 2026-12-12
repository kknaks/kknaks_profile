# day-happycall-schedule — backend 고침 9 결과 보고 (피드백 2 : F6 데이터 · API · F2 데이터)

## ★ frontend 가 맞출 것 (경로 · 오류 · 데이터 칸)

### API (JSON 몸통 · `X-CSRF-Token` · 권한 = `WritableAdmin` 근무 설정 쓰기와 같음)
| 경로 | 몸통 | 성공 |
|---|---|---|
| `POST /settings/work/types/new` | `{name, category, start, end, short_label}` | **201** + 그 줄 |
| `PATCH /settings/work/types/{id}` | `{name, category, start, end, short_label}` | **200** + 그 줄 |
| `PUT /settings/work/types/{id}/active` | `{is_active}` | **200** + 그 줄 |
| `PUT /settings/work/types`(그대로) | 줄 순서 끌기용(시각 고치기는 PATCH) | 200 + 표 |

- 몸통 규칙: `name` 앞뒤 공백 제거 · 1~40자 · `category` 8값(`work` `half_am` `half_pm` `welfare_half_am` `welfare_half_pm` `day_off` `leave` `substitute_off`) · `start`/`end` = `"HH:MM"`(00/30분) 또는 null · 쉼 셋(`day_off` `leave` `substitute_off`)은 시각 **무시하고 null 저장** · 그 밖 = 둘 다 있거나 둘 다 null · 시작 < 끝 · `short_label` 0~20자 · 빈 글/공백 = null · 다른 칸 넣으면 거절. 몸통 일부 생략 가능(`start`/`end`/`short_label` 기본 null).
- 새 줄 = 맨 끝(살아 있는 줄 `sort_order` 최대+1) · `is_active` true. 삭제 API 없음.
- **오류** (화면 쓰기 = 스케줄 쓰기와 같은 꼴: 공용 토스트 조각 + HTTP + 헤더 `X-Day-Error`, `scWrite` 가 그대로 처리):
  - 몸통 꼴 틀림(이름 빔 · 구분 8 밖 · 30분 단위 아님 · 하나만 · 시작≥끝 · 모르는 칸) → **422** (FastAPI 검사 JSON 본문 · `X-Day-Error` 없음 · 토스트 조각 없음 — 화면이 미리 막는 값들)
  - 같은 병원 살아 있는 같은 이름 → **409** · `X-Day-Error: conflict`(JSON 이면 `code: conflict` · `field: name`) · 토스트 글자 = 공용 「요청이 올바르지 않습니다」(`conflict` 기본 글자 「반영 중」은 안 씀)
  - 없는 유형 · 다른 병원 · 지운 유형 → **404** `not_found`
  - 쓰지 않는 유형으로 **새로 칠한** 스케줄 칸(팀 저장 · 제출 · 총괄 저장 · [확정] · 조회 [저장]) → **422** · `X-Day-Error: invalid_request` · 토스트 「요청이 올바르지 않습니다」. 이미 그 유형이던 칸(작업본 · 초안 · 최신 제출본 · 최신 확정본에 있던 같은 칸 같은 유형)은 그대로 통과.

### 근무 유형 한 줄 JSON (`types[]` — 근무 설정 · 스케줄 조회 · 등록 화면 JSON 공통 + API 응답)
`{id, name, group, kind, start, end, sort, isDefault, category, isActive, shortLabel, label}` (+ 근무 설정 표 · API 응답에만 `attendance`)
- `category` = 구분 8값 · `isActive` = 사용 여부(false = **등록 물감에서만 빼기** — 칠한 칸 · 셈 · 확정본 · 원내 현황은 그대로 그 유형으로 그림) · `shortLabel` = 저장값(null 가능) · `label` = 뱃지 안 문구(= shortLabel 없으면 name · 공백 = 두 줄).
- 근무 설정 JSON 에 `categories`: 구분 8값 순서 목록 더함.
- 템플릿(서버 렌더)용 `work.types[i]`(ShiftTypeData): `is_active` · `short_label` · `label` · `category`(WorkShiftCategory · `.value`) 칸/속성.

### F2 원내 현황 직원 탭 (`data.staff_groups`)
- 묶음 `g`: `g.team`(StaffTeam · 팀 없는 묶음 = None) · `g.name` = 「원장」「상담실장」「코디」「간호」「관리」(팀 없는 묶음 = **빈 글** — 묶음 머리 없이 그리면 됨) · `g.rows`. 순서 = 원장 | 상담실장 | 코디 | 간호 | 관리 | (팀 없음). 빈 팀 묶음은 안 나옴.
- 줄 `p`: 기존 칸 + `p.team` · `p.badge`(팀장 · 부팀장 · 대표원장 · 총괄원장 · 총괄실장 · 없으면 None — 스케줄 상세와 같은 함수).
- 묶음 안 순서 = 직급(대표 → 총괄 → 팀장 → 부팀장 → 팀원 → 없음) → 이름.
- 팀 없는 직원 규칙 확인(지금 규칙 그대로): 출근 명단 = 오늘 근무표(`staff_work_day` kind=work) 행이 하나라도 있으면 그 직원만(확정본 = 근무표 대상 = 팀 있는 직원만 → 팀 없는 직원 안 보임) · 하나도 없으면(확정 안 된 달) 직무 있는 활성 직원 전원 → 팀 없는 직원은 **맨 끝 묶음(name "")** 으로.

## 구현 (변경 파일)
- 데이터: `models/staff.py`(`is_active` bool not null default true · `short_label` text) · **0050 에 더함**(새 migration 없음): 칸 둘 + 기본 이름 줄 순서(종일 1 · 오전 반차 3 · 오후 반차 4 · 오전 복지 반차 5 · 오후 복지 반차 6 · 휴무 7 · 대체 휴무 8 · 휴가 9) · 뱃지 문구(`SHIFT_LAYOUT` 얼린 표) · downgrade = 칸 지움 + 0047 순서로.
- 값: `enums/staff.py` `WorkShiftCategory` · `policies/work_shifts.py`(기본 행에 뱃지 문구 · 새 순서 · `CATEGORY_PAIRS`) · `services/schedule_confirm.py`(새 병원 기본 행에 문구) · `policies/demo_roster.py`(튜플 칸 하나 더).
- F6 API: `schemas/schedule.py`(`ShiftTypeIn` · `ShiftTypeActiveIn`) · `dtos/schedule.py`(`ShiftTypeData` += `is_active` · `short_label` · `label` · `category` / `ShiftTypeInputData`) · `queries/schedule.py`(`shift_type` 한 줄) · `services/schedule_settings.py`(추가 · 고침 · 사용 여부 — 병원 잠금 · 관리자 확인 · 이름 409 · event_log `schedule.shift_type.create|edit|active`) · `routers/work_settings.py`(경로 셋) · `presentation/schedule.py`(줄 JSON · `shift_type_payload` · `categories`) · `errors.py`(`ScheduleShiftTypeNameTaken` 409 conflict · `ScheduleShiftTypeInactive` 422 invalid_request — **`common/error_codes.py` 영수증 파일 안 건드리려 기존 코드 재사용**) · `web_errors.py`(두 오류 = 공용 토스트).
- 비활성 서버 검사: `policies/schedule.py` `new_inactive_cells` · `services/schedule_writes.py` `_no_new_inactive`(팀 저장 · 제출 · 총괄 저장/[확정] · 조회 [저장] 네 길 · 쓰지 않는 유형 칸을 보냈을 때만 그 달 칸을 더 읽음).
- 물감 목록: 물감은 화면 JS 가 `types` 로 만든다(grep: 서버에 물감 목록 따로 없음) → 등록 · 조회 [수정] JSON `types[].isActive` 로 걸러야 함(frontend). 서버 판정은 위 검사.
- F2: 뱃지 함수를 `policies/schedule.staff_badge` 로 옮김(`presentation/schedule.badge` 는 그것을 부름 — 값 같음) · `queries/hospital_board.py` 쿼리 1개 더(직원 팀 · 직급 → 5→6개) · `dtos/hospital_board.py`(`StaffGroupData.team` — `job_role_id` 대신 · `StaffRowData.team/badge` · extra `placement`) · `policies/hospital_board.py`(팀 다섯 묶음 · 직급 → 이름 · 옛 직무 태그 묶음 `TAG_ORDER` 지움).
- 영수증(정형 검증 source-map) 묶인 파일 변경 0(확인 — `queries/board.py` 의 `BoardStaffData` 안 건드리고 extra 로 실음).

## 시험 (직렬 `scripts/test.sh --workers 1`)
- 새 `tests/day/test_work_shift_types_db.py` **3 passed** — 기본 줄 순서 · 문구 · 구분 / 추가 맨 끝 · 고침(쉼으로) · 사용 여부 · 같은 이름 409(추가 · 고침) · 없는 유형 404 · event_log / 비활성 = 칠한 칸 그대로 · 새 칸 422(팀 저장 · 제출 · 총괄 · 조회 [저장]).
- 새 `tests/day/web/test_work_settings_api.py` **11 passed** — 201 · 응답 칸 전부 · 쉼 시각 무시 · 빈 문구 null · 사용 여부 · 422 일곱 꼴 · 409 `X-Day-Error: conflict`(글자 「반영 중」 아님) · 404.
- `test_staff_schedule_migration.py`(0050 왕복 + 줄 순서 · 문구 · 사용 중 · down 칸 없음 · 0047 순서) **1 passed** · `test_alembic.py` **7 passed**
- `test_schedule_rules.py` **27 passed**(+ 비활성 새 칸 · 구분 짝) · `test_demo_roster_rules.py` **44 passed**(0047 → 0050 기본 행 짝 시험에 순서 · 문구 더함)
- F2: `test_hospital_board_rules.py` **18 passed**(새 팀 묶음 · 직급 · 뱃지 · 팀 없음 끝 / 옛 태그 순 시험 → 팀 순) · `test_hospital_board_db.py` **6 passed**(쿼리 6) · `web/test_hospital_board_screen.py` **9 passed**
- 그 밖 확인: `test_schedule_db.py` 6 · `test_demo_roster_db.py` 1 · `web/test_schedule_screen.py` 16(frontend 파일 — 실행만) · `test_enum_labels.py` 1 · `tests/architecture` **400 passed**
- ruff format · ruff check · mypy(바꾼 27 파일) 통과. 로컬 스택 · DB 손 안 댐(0050 은 코디가 재시작 · migrate 때).

## 주의 · 미결
- 422 몸통 오류는 FastAPI 기본 JSON(토스트 조각 없음) — 화면이 입력 단계에서 막는 전제.
- 409 같은 이름 토스트 글자 = 공용 「요청이 올바르지 않습니다」(새 글자 안 지음). 「같은 이름」 안내가 필요하면 글자 근거 + `board_messages` 키가 필요.
- 근무 유형 이름을 바꾸면 이미 확정된 칸 스냅샷 이름(`shift_name`)은 그대로(확정 때 값) · 구분을 바꾸면 그 뒤 확정부터 새 종류.
- 비활성 「종일」도 빈 칸 채우기에는 그대로 쓰임(물감에서만 빠짐 — 계약대로).
