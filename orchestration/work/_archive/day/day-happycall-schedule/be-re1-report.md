# be-re1 결과 — 백엔드: 확정본 중복 제거 · 0052 · 구분 6

상태: **done** · 브랜치 `kknaksss/day-happycall-schedule-re1`(origin/dev 50d6f0f1) 워크트리에 변경만 남김(commit · push · PR 없음). 스택 재시작 없음. 로컬 DB 쓰기 없음(시험 스키마만).

## 0. frontend 에 넘길 API 실제 꼴

### `GET /manage/schedule?month=YYYY-MM` (`data-sc-data` JSON)
```jsonc
{
  "month": "2026-12", "days": ["2026-12-01", …],
  "types": [ { "id", "name", "group", "kind", "start", "end", "sort", "isDefault",
               "category", "isActive", "shortLabel", "label",
               "deleted": false } ,
             // 칸이 가리키는 지운 유형만 뒤에 붙음: "deleted": true, "isActive": false
           ],
  "panels": [ { "team", "editable", "state": null, "version": null, "staff": [...],
                "cells": { "<staffId>": ["<typeId>" | null, …] } } ],   // 행 없는 칸 = null
  "isChief", "canRegister", "canEdit",
  "confirmed": null | { "at": "2026-12-12T08:00:00+00:00", "token": "2026-12-12T08:00:00+00:00/537" }
}
```
- `confirmed` = 그 달 근무표 행이 있으면 `{at, token}` · 없으면 `null`(패널 `[]` · `canEdit` false → 화면은 D7 안내 문구). 번호(`number`) 없음.
- `at` = 그 달 근무표 살아 있는 행 `max(created_at)`(= 마지막 확정 · 저장 시각). `token` = `"<at ISO>/<살아 있는 행 수>"` — 화면은 그대로 되돌려 보내기만(뜯지 않음).
- 지운 유형 칸(코디 지시 꼴): `cells` 값 = 그 유형 id 그대로 · `types[]` 에 그 유형이 `deleted: true · isActive: false` 로 실림(이름 · label · group · kind · 시각 = 유형 행 값).
- 행 없는 칸 = `null`(화면이 기본 ∧ 휴무로 표시).
- `deleted` 키는 등록 화면 · 근무 설정 JSON 의 유형에도 생김(늘 `false`).

### `POST /manage/schedule/{month}/confirmations` (조회 [저장])
- 몸통 `{ "token": "<confirmed.token>", "cells": [ {"staffId", "date", "shiftTypeId": id | null} ] }` — **바꾼 칸만**. `number` 를 보내면 400(필드 금지).
- `shiftTypeId: null` = 「종일」(기본 ∧ 출근). 안 보낸 칸 · 행 없는 칸 = 그대로.
- 토큰 다름(그새 저장 · 근무표 없는 달) = 409 `schedule_stale`. 쓰지 않는 유형 새 칸 = 422 그대로.
- 응답 `{ "revision": null, "at": "<ISO>" }` — `number` 키 없음.

### `POST /manage/schedule/{month}/confirm` (총괄 [확정])
- 몸통 그대로 · 응답 `{ "revision": null, "at" }`(번호 없음). 근무표 행이 이미 있는 달 = 409 `schedule_month_confirmed`.

### 근무 설정
- `categories` = `["work", "half_am", "half_pm", "day_off", "leave", "substitute_off"]`(enum 순서 그대로 · 6). `welfare_half_*` 로 추가 · 고침 = 422(구분 밖).
- `templates/work_settings.html` categories · tone 두 값: **손대지 않음**(frontend 몫 — 워크트리에서 frontend 가 이미 고친 상태 확인).

## 1. 바꾼 파일

### 코드
| 파일 | 바뀜 |
|---|---|
| `day/services/schedule_confirm.py` | 확정 버전 · 칸 쓰기 없앰. `write_confirmed`(총괄 [확정] — 그 달 근무표 전부 교체 · 달 `confirmed`) · 새 `write_changed`(조회 [저장] — 바꾼 칸만) · 새 행 `created_at = at`. 시각 덮기(`times` · 변환 전용) 지움. 기본 행 docstring 6 |
| `day/services/schedule_writes.py` | `_month` 409 = 달 `confirmed` **또는** 근무표 행 있음(C5) · `_no_new_inactive` 확정본 대신 근무표 칸(조회 [저장]만 · C4) · `confirm` 응답 번호 없음(C7) · `save_confirmed(token)` = 토큰 비교 → 바꾼 칸만(C3 · D3) · 달 행 없어도 됨 |
| `day/services/schedule_reads.py` | `view_page` = 근무표(C2) · `confirmed = {at, token}` · 근무표에만 있는 직원 · 지운 유형 → `types` 에 `deleted` |
| `day/queries/schedule.py` | `confirmed_months` = 근무표 행 있는 달(C6) · 새 `work_mark`(행 수 · `max(created_at)`) · `work_days`(칸 → 유형 id) · `deleted_shift_types` · `_type` 에 `deleted` · `all_shift_types`(변환 전용) 지움 |
| `day/policies/schedule.py` | `work_day_changes` 조회 [저장] 길 = 보낸 칸만 · 새 `work_token` · `blank_cells`(빈 칸 → 종일 채우기 버그의 재료) 지움 |
| `day/policies/work_shifts.py` | `DEFAULT_SHIFT_TYPES` 복지 반차 두 줄 · `AM_W/PM_W` · `CATEGORY_PAIRS` 두 줄 · `LEGACY_CUSTOM` 지움 · docstring |
| `day/enums/staff.py` | `WorkShiftGroup` 4 · `WorkShiftCategory` 6 · `ScheduleVersionKind` = `SUBMIT` 하나 |
| `day/models/schedule.py` | `uq_schedule_version_confirm_number` 지움 · check = `kind = 'submit' AND team IS NOT NULL AND team <> 'doctor'` · `staff_id` 주석 |
| `day/dtos/schedule.py` | 새 `ScheduleConfirmedData(at, token)` · `ScheduleViewData.confirmed` 꼴 · `ShiftTypeData.deleted` · `ConvertSummaryData` 지움 · docstring |
| `day/presentation/schedule.py` | `confirmed` = `{at, token}` · 유형 `deleted` |
| `day/schemas/schedule.py` | `ConfirmationIn.number` → `token`(1~100자 · example 있음) · 구분 설명 6 |
| `day/routers/schedule.py` | 조회 [저장] 인자 · 쓰기 응답 `number` 는 값 있을 때만(팀 제출) · docstring |
| `day/public.py` | 변환 export 넷 지움 |
| `day/services/schedule_convert.py` · `runtime/schedule_convert.py` | **지움**(D4) |
| `day/services/demo_roster.py` · `day/policies/demo_roster.py` | 시각 꼴 note = 「종일」 + 그 시각(지운 「직접 입력」 행 안 만듦 · `_ensure_legacy_custom` 지움) · 스케줄이 쓴 근무표 행(`source = schedule`)이 있는 달 = 거절(C10) · docstring |
| `scripts/seed_demo_roster.py` | 복반 note → 반차(`HALF_NOTES`) · docstring(변환 → 조회가 바로 읽음) |
| `migrations/versions/20261212_0052_schedule_confirm_drop.py` | **새** — §2 |

### 시험
| 파일 | 바뀜 |
|---|---|
| `tests/day/test_schedule_db.py` | 확정 번호 → 근무표 · 확정 뒤 버전 = 제출본뿐 · 토큰 409(옛 토큰 · 그새 저장) · 바꾼 칸만(안 보낸 칸 · 같은 값 칸 id 그대로) · 새: 근무표만 있는 달(조회 · 지운 유형 `deleted` · 행 없는 칸 null · 등록 대상 달 건너뜀 · 등록 쓰기 409 · [저장] 바꾼 칸만 · 달 행 0) · 근무표 없는 달(빈 판 · 저장 409) · 12월 변환 시험 둘 지움 |
| `tests/day/test_schedule_rules.py` | `work_day_changes` 두 길 · `work_token` · 구분 6 · 몸통 `token`(number 거절) |
| `tests/day/test_work_shift_types_db.py` | 기본 6행 · 구분 목록 · 일반 유형 예 = 「대체 휴무」 · 조회 [저장] 토큰 |
| `tests/day/test_demo_roster_rules.py` | 기본 6 = 0050 값 − 복지 반차(0052) · 시각 note = 「종일」 · 옛 복지 반차 유형(반차 묶음) 표기 |
| `tests/day/test_demo_roster_db.py` | 시각 note = 종일 + 시각 · 「직접 입력」 안 만듦 · 스케줄 근무표 있는 달 거절 |
| `tests/day/constraint_schedule_rows.py` | 확정 번호 유일 케이스 지움 |
| `tests/day/web/test_schedule_screen.py` | 조회 `confirmed` 꼴 · 유형 `deleted` (frontend 가 같은 파일 구분 목록 줄을 고친 것 그대로 둠) |
| `tests/day/web/test_work_settings_api.py` | 유형 `deleted` · 구분 6 밖(`welfare_half_am`) 422 |
| `tests/migrations/test_alembic.py` | head = `0052_schedule_confirm_drop` |
| `tests/migrations/test_schedule_confirm_drop_migration.py` | **새** — §2 두 길 |

## 2. migration 0052 요약 (`0052_schedule_confirm_drop` · Revises `0051_happycall`)
upgrade:
1. `schedule_version_cell`(확정 버전 칸) · `schedule_version WHERE kind = 'confirm'` DELETE → 인덱스 `uq_schedule_version_confirm_number` DROP → enum `schedule_version_kind` = `('submit')`(0050 `_retype` 길 · 제출 인덱스 · check 는 앞뒤로 지우고 다시) → check `ck_schedule_version_ck_schedule_version_kind_team`(0050 `create_table` 이 이름 규칙으로 붙인 실제 이름) = `kind = 'submit' AND team IS NOT NULL AND team <> 'doctor'`.
2. `work_shift_group` 4값 — `welfare_half_am → half_am` · `welfare_half_pm → half_pm`(이름 · 시각 · 뱃지 문구 · 사용 여부 그대로) · check `ck_work_shift_type_kind_group` 다시.
3. 근무표 정리(D6 · 멱등):
   - (a) 지운 「직접 입력」 유형을 가리키는 살아 있는 행 → 그 병원 「종일」(기본 ∧ `work` · 살아 있음) id · `shift_name` 「종일」 · 시각 = 행 값 그대로.
   - (b) 살아 있는 행이 있는 (병원 × 달)마다 대상 직원(살아 있음 · 활성 · 시스템 아님 · 팀 있음) × 그 달 모든 날 중 행 없는 칸 = 그 병원 「휴무」(기본 ∧ `off` ∧ `day_off`) 행(`kind` = 유형 종류 · 시각 NULL · `source = import`). `NOT EXISTS` 로 멱등.
downgrade = enum 둘 · 인덱스 · check 를 0051 꼴로. 지운 확정 버전 · 옮긴 구분 · (a)(b) 행은 되돌리지 않음(docstring 에 「되돌릴 수 없는 데이터」).

두 경로 시험(실제 PostgreSQL · `test_schedule_confirm_drop_migration.py` 2 passed):
- **prod 길** 0049 → 0050 → 0051 → 0052: 0047 꼴 9행 + 「직접 입력」 칸(11:00~18:30) → 그 칸 「종일」 · 시각 그대로 · 대상 직원(팀 있는 1명) 31칸 = 있던 2 + 휴무 29 · 팀 없는 직원 안 채움 · 복지 반차 = `half_am/half_pm`(문구 「오전 복반」 그대로) · enum 4값 · off ⇔ work check 살아 있음.
- **dev 길** 0051 + 스케줄 데이터(확정 버전 · 제출본 · 칸 · 병합 기준) → 0052: 확정 버전 · 칸 지움 · 제출본 · 칸 1 · 병합 기준 남음 · enum = submit · 확정 인덱스 없음 · 제출 인덱스 있음(중복 409) · 팀 NULL 거절 · `'confirm'` 라벨 없음 · 12월 빈 칸 휴무 → **down**(enum 둘 6값 · 확정 인덱스 되살아남) → **up 다시 = 근무표 행 그대로(id 까지 · 멱등)**.
- dev 실측(537행 · 직원 34)에 적용될 수: (a) 1행 · (b) = 대상 직원 × 31 − 그 직원들의 살아 있는 행(34 명이 모두 대상이면 1054 − 537 = 517 휴무). 로컬 · dev DB 에는 돌리지 않음(코디 몫).

## 3. grep 0 확인
`git grep -nE "welfare_|WELFARE_|schedule_convert|ScheduleVersionKind\.CONFIRM|kind = 'confirm'|confirm_number|ConvertSummary|12월 변환|LEGACY_CUSTOM"` (backend · scripts · docs · .github · deploy · .agents — frontend 파일(js · static · templates) · migration 0047 · 0050 본문 · 0052 자신 제외) → 남은 것은 모두 의도:
- `tests/migrations/test_staff_schedule_migration.py:140-141 · 188 · 218` — 0050 시점 단언(그대로 두라는 지시).
- `tests/day/test_demo_roster_rules.py:56` — 0047 얼린 값(`welfare_half`)에서 거르는 줄.
- `tests/day/web/test_work_settings_api.py:126` — 뺀 구분 422 음성 시험 값.
- 남은 확인 1: `tests/architecture/schedule_copy.py:73` `"확정 v"`(시안 글자 근거 목록) — 화면 글자는 frontend 몫이라 손대지 않음. frontend 가 `확정 v` 글자를 JS 에서 빼면 이 줄도 빼야 하는지 코디 · frontend 판단(지금 architecture 400 passed).
- 일반 `confirm`(쓰기 큐 `confirm` 칸 등) · `kind`(근무 종류)는 범위 밖이라 그대로.

## 4. 시험 결과(직렬 · `scripts/test.sh --workers 1`)
| 묶음 | 결과 |
|---|---|
| `test_schedule_db.py` | 6 passed |
| `test_demo_roster_db.py` · `test_demo_roster_rules.py` · `test_schedule_rules.py` · `test_work_shift_types_db.py` | 79 passed |
| `web/test_schedule_screen.py` · `web/test_work_settings_api.py` · `test_schedule_rules.py` | 57 passed |
| `migrations/test_schedule_confirm_drop_migration.py` | 2 passed |
| `migrations/test_alembic.py` · `test_staff_schedule_migration.py` · `test_enum_labels.py` · `test_models.py` · `test_column_snapshot.py` · `test_constraints.py` · `test_hospital_board_db.py` | 248 passed |
| `tests/architecture` | 400 passed |
| `tests/scripts/test_seed_demo_roster.py` | 3 passed |
- ruff check · format --check · mypy(strict) — 바꾼 파이썬 27개 전부 통과. Taut audit + check(스냅샷 미러) = complete · diagnostics 0.
- 정형 검증 영수증: 바꾼 파일 중 `source-map.json` 이 고정한 파일 없음 · 오류 코드 추가 · 변경 없음 → 재동기화 안 함.
- 전체 `check.sh` 는 안 돌림(코디).

## 5. 계약 준수 · 주의
- D1 근무표 구조 그대로(칸 추가 없음) · D2 번호 없는 `{at, token}` · D3 바꾼 칸만(빈 칸 종일 채우기 없앰) · D4 변환 명령 · 서비스 삭제 · D5 6 구분 · D6 0052 이관 + 화면 안전망(코디 지시 꼴: 지운 유형 = `types` `deleted` · 행 없는 칸 = null) · D7 백엔드는 `confirmed: null` · 빈 패널만(문구는 frontend) · 해피콜 · 원내 현황 · 예약 현황 코드 안 건드림(원내 현황 = 근무표 `kind = work` 그대로 · 시험 통과).
- `schedule_month.status` 는 [확정] 때 계속 `confirmed` 로 씀 · 확정 판정 = 근무표 행 있음 **또는** `status`(둘 중 하나).
- 토큰은 `max(created_at)` + 행 수 — 같은 마이크로초에 두 번 쓰지 않는 한 저장마다 바뀜(쓰기마다 새 행 `created_at = 요청 시각`).
- `WorkShiftCategory` 순서는 그대로(work · half_am · half_pm · day_off · leave · substitute_off) — 계약 글의 「휴무 · 대체 휴무 · 휴가」 순서로 바꾸지 않음(화면 순서가 필요하면 frontend 템플릿 목록이 정함).
- 데모 근무표는 출근 칸만 넣음(행 없는 칸 = 조회에서 null → 휴무로 보임). 0052 뒤 새로 넣는 데모 달은 (b) 채우기가 다시 돌지 않음.
- 스펙(SPEC-013 · SPEC-000 · Delivery 배포 메모 「12월 변환」 줄)은 planner 몫 — 손대지 않음.
