# schema-min-1 결과 보고 (planner) — 겹치는 확정본만 없애기 + 구분 복지 반차 빼기

## 상태: done — read-only 설계 문서만 (코드 · 스펙 · DB 쓰기 0 · commit/push 0 · 시험 안 돌림)

- 코드 기준 = `CENTURION_DAY/day-happycall-schedule` `kknaksss/day-happycall-schedule-re1` @ `50d6f0f1`(= origin/dev) · 스펙 = SPEC-013(mediness#993 head `7170ce31`).
- 설계 기준 = 코디 12-12 08:38 「설계 기준 확정: 겹치는 확정본만 없앤다」(앞 두 메시지 대체) + 08:36 「구분 줄이기」(휴가 남김). 「표 하나로」 안은 쓰지 않았다.

## 0. 요약 — 지금 표 9개 → 바꾼 표 9개 (행 · 칸만 줄어듦)

### 0-1. 바뀌는 표 · 칸 (짧게)
| 표 | 바뀜 |
|---|---|
| `schedule_version` | **`kind = confirm` 행 없앰**(확정본 = 근무표와 겹침). 표 · 칸은 남김(팀 제출본 `submit` 만). 인덱스 `uq_schedule_version_confirm_number` 지움 · check `ck_schedule_version_kind_team` → `kind = 'submit' AND team IS NOT NULL AND team <> 'doctor'`. `staff_id` 주석 「NULL = 12월 변환」 없앰(칸은 그대로 NULL 허용 — 바꾸지 않음) |
| `schedule_version_cell` | **확정 버전의 칸 행 없앰**. 표 · 칸 그대로(제출본 칸) |
| `staff_work_day` | **구조 그대로**(칸 추가 없음). 확정 · 조회 [저장]의 **유일한** 쓰는 곳 · 조회 · 달 확정 판정의 읽는 곳 |
| `schedule_month` | 표 · 칸 그대로. `status` 는 [확정] 때 계속 `confirmed` 로 씀 — 단 **확정 판정 읽기 = 근무표 행 있음**(12월처럼 달 행 없이 근무표만 있는 달도 확정으로 보이게 · §2-2) |
| `schedule_draft` · `schedule_draft_cell` · `schedule_draft_base` · `schedule_conflict` · `schedule_share` | **그대로**(겹치지 않음 · FK 는 늘 제출본만 가리켜 확정 행을 지워도 안 깨짐 — §2-4) |
| `work_shift_type` | 구분 enum `work_shift_group` 에서 `welfare_half_am` · `welfare_half_pm` 뺌 → 기존 행 = `half_am` · `half_pm` 으로 옮김(이름 · 시각 · 뱃지 문구 그대로) · 휴가 남김 (§6) |
| 12월 변환 | `runtime/schedule_convert.py` · `services/schedule_convert.py` **지움** |

### 0-2. 화면 동작별 읽기 / 쓰기 (바뀐 뒤)
| 화면 동작 | 읽기 | 쓰기 |
|---|---|---|
| 조회 | `staff_work_day` 그 달 살아 있는 행(+ 명단 · 행에만 있는 직원) · 확정 표시 = 행 있음 · 시각 = 행 `max(created_at)` | — |
| 조회 [수정]→[저장] | stale 토큰 = 그 달 행 `max(created_at)`(화면이 받은 값과 다르면 409 `schedule_stale`) | `staff_work_day` **바꾼 칸만**(그 칸 살아 있는 행 soft-delete → 새 행 `source = schedule`) · 버전 없음 |
| 등록 대상 달 | 다음 달부터 근무표 행 **없는** 첫 달 | — |
| 팀 [임시저장] | 달 확정(근무표 행 있음) → 409 · `schedule_draft` | 그대로(`schedule_month` open 만들기 · 작업본) |
| 팀 [확정 제출] + 3방향 병합 | 그대로(`schedule_version` submit · `schedule_draft_base` · `schedule_draft_cell` · `schedule_conflict`) | 그대로 |
| 총괄 [임시저장] | 그대로 + 비활성 새 칸 검사의 「이미 칠한 칸」 = 작업본 · 제출본 · (확정본 대신) 근무표 | 그대로 |
| 총괄 [확정] | 충돌 0 · 근무표 그 달 행 없음(있으면 409) | `staff_work_day` 그 달 전체(첫 확정) · `schedule_month.status = confirmed` · 작업본 · 충돌 지움(그대로) · **확정 버전 · 칸 안 만듦** |
| 원내 현황 오늘 출근 | `staff_work_day kind = work`(그대로 — 이 표엔 확정 행만 있음) | — |
| 근무 설정 근무 유형 · 같이 볼 팀 | 그대로 · 구분 선택 8 → 6 | 그대로 |

### 0-3. 사용자 확인 필요
| # | 무엇 | 추천 |
|---|---|---|
| Q1 | 조회 `확정 vN` 의 **번호** — 확정 버전이 없으면 번호가 없다(근무표 칸 추가 금지 기본) | 번호 빼고 `확정` + 마지막 저장 시각(시안 `#V1` · SPEC-013 §2 칩 표 글자 바뀜). 번호를 꼭 남기면 `schedule_month` 에 칸 하나(`confirmed_number`) — 단 12월(달 행 없음)은 번호 없음 |
| Q2 | 근무표에 **행이 없는 칸**(옛 `import` 달 = 출근일만 행) 조회 표시 | 보여 줄 때만 「휴무」(기본 ∧ 휴무) · DB 안 씀 · [수정]에서 안 건드리면 그대로 |
| Q3 | **지운 유형**(옛 「직접 입력」)을 가리키는 행 | 행 스냅샷 이름 · 시각 그대로 보임(「종일」로 안 바꿈) — 조회 JSON 에 그 칸 스냅샷을 같이 줌 |
| Q4 | 조회 [저장] 범위 | **바꾼 칸만** 씀. 지금 코드는 달 전체를 다시 만들며 빈 칸을 「종일」로 채움 → 12월에 그대로 두면 행 없던(휴무) 칸이 전부 「종일」로 바뀜. 스펙 §3 「조회 [저장] = 바뀐 칸만 다시 씀」과도 맞음 |

---

## 1. 전수조사

### 1-1. 범위 · 방법
- `git grep -nE "schedule_month|schedule_version|schedule_draft|schedule_conflict|schedule_share|staff_work_day|ScheduleMonth|ScheduleVersion|ScheduleDraft|ScheduleConflict|ScheduleShare|StaffWorkDay"` = **587줄 · 37파일**(코드 + 시험 + migration). 줄마다 표 = **부록 A**(587행 전부 · 표 · 읽기/쓰기 · 둘러싼 함수 · 화면 동작).
- 프론트(`backend/day/js/schedule.js` · 템플릿)는 표 이름을 안 쓴다 — API 값(`confirmed.number` · `submitted[]` · `bases` · `conflicts` · `merge`)으로 닿는다(§1-3).
- 읽기/쓰기 칸은 줄 글자로 가른 값(`정의` = import · 선언 · 주석 · `참조` = 타입 · 이름만). 함수 · 화면 동작 칸은 둘러싼 `def` 로 붙였다.

### 1-2. 파일 × 표 요약 (운영 코드)
| 파일 | 표 | 읽기/쓰기 | 화면 동작 |
|---|---|---|---|
| `day/models/schedule.py` | month · version · version_cell · draft · draft_cell · draft_base · conflict · share | 정의 | — |
| `day/models/staff.py:182` | staff_work_day | 정의 | — |
| `day/queries/schedule.py` | month(`month_row` · `confirmed_months`) · version(`latest_version` · `versions` · `versions_by_id` · `next_number`) · version_cell(`version_cells`) · draft · draft_cell · draft_base · conflict · share | 읽기 | 조회 · 등록 · 모든 쓰기의 앞 읽기 |
| `day/services/schedule_reads.py` | month · version · version_cell · draft · draft_cell · draft_base · conflict · share | 읽기 | 조회(`view_page`) · 등록(`register_page` · `_chief_page` · `_last_merge` · `_conflict`) |
| `day/services/schedule_writes.py` | month(`_month` 만들기 · 409) · version · version_cell(`_new_version`) · draft · draft_cell · draft_base · conflict | 읽기 · 쓰기 | 팀 [임시저장] · [확정 제출]+병합 · 총괄 [임시저장] · [확정] · 조회 [저장] |
| `day/services/schedule_confirm.py` | version · version_cell(확정 vN) · staff_work_day(`_existing` 읽기 · soft-delete · add) · month(`status = confirmed`) | 읽기 · 쓰기 | 총괄 [확정] · 조회 [저장] · 12월 변환 |
| `day/services/schedule_convert.py` · `runtime/schedule_convert.py` · `day/public.py:70-72,110` | month(만들기) · staff_work_day(읽기) · (write_confirmed 로 version · version_cell · staff_work_day 쓰기) | 읽기 · 쓰기 | 12월 변환(runtime CLI) |
| `day/services/schedule_settings.py:139-148` · `day/routers/work_settings.py:22,108` | share | 읽기 · 쓰기 | 근무 설정 같이 볼 팀 |
| `day/services/demo_roster.py` | month(그 달 있음 = 거절) · staff_work_day(`import` 교체 · `manual` 건너뜀) | 읽기 · 쓰기 | 데모 근무표(dev · local) |
| `day/queries/hospital_board.py:106-110` | staff_work_day(`kind = work` 오늘) | 읽기 | 원내 현황 오늘 출근 |
| `day/dtos/schedule.py` · `day/presentation/schedule.py` · `day/schemas/schedule.py` | version(ScheduleVersionData) · conflict(Data · Pick) | — | 화면 JSON |
| `day/enums/staff.py` · `day/identifiers.py` · `day/models/__init__.py` | 전부 | 정의 | — |
| `common/error_codes.py:72-73` · `day/errors.py:415,422` · `day/web_errors.py:43-44,243-244` · `day/routers/board_messages.py:76-77` | month(`schedule_month_confirmed`) · conflict(`schedule_conflicts_open`) | — | 409 토스트 |
| migration 0047 · 0049 · 0050 | staff_work_day(0047) · 0050 = 새 표 여덟(데이터 없음) | DDL | — |
| 시험 14파일 | 부록 A | | |

### 1-3. 확정본(`kind = confirm`)을 읽거나 쓰는 곳 — 이번에 고칠 자리 전부
| # | 자리 | 지금 | 바꾼 뒤 |
|---|---|---|---|
| C1 | `services/schedule_confirm.py:118-185` `write_confirmed` | 확정 vN(`next_number` CONFIRM) + 칸 + 근무표 맞춤 + `status = confirmed` | 근무표만(첫 확정 = 그 달 전체 추가) + `status = confirmed` · 버전 · 칸 안 만듦 · 새 `write_changed_cells`(조회 [저장] — 바꾼 칸만) |
| C2 | `services/schedule_reads.py:126-152` `view_page` | 최신 확정 버전 · 그 칸 | 근무표 그 달 행 · 확정 표시 = 행 있음 · `confirmed` = `{at, token}` |
| C3 | `services/schedule_writes.py:506-548` `save_confirmed` | 받은 번호 = 최신 확정 번호 · 마지막 확정 칸 + 바뀐 칸 → 달 전체 v+1 | 토큰 = 근무표 `max(created_at)` · 바뀐 칸만(C1) · `schedule_month` 행 없어도 됨(12월) |
| C4 | `services/schedule_writes.py:81-85` `_no_new_inactive` | 「이미 칠한 칸」에 최신 확정 칸 | 근무표 그 달 행의 `shift_type_id` |
| C5 | `services/schedule_writes.py:96-107` `_month` | `status == confirmed` → 409 | 근무표 그 달 행 있음 → 409(`status` 도 같이 봄 — 둘 중 하나) |
| C6 | `queries/schedule.py:165-176` `confirmed_months` | `schedule_month.status = confirmed` | 근무표 행 있는 달(`date_trunc('month', work_date)` distinct · `>= after`) |
| C7 | `services/schedule_writes.py:475-499` `confirm` | `write_confirmed` 결과 버전 번호를 응답 `number` | 응답 `number` 없음 → `{at}`(화면은 조회로 이동만 — `confirmChief` 가 번호를 안 씀) |
| C8 | `services/schedule_convert.py` · `runtime/schedule_convert.py` · `public.py` | 12월 변환 | 지움 |
| C9 | `js/schedule.js:311-321,546-551,1266` | 칩 `확정` `vN` · `확정 vN` · 저장 몸통 `number` | Q1 · 몸통 `token` |
| C10 | `services/demo_roster.py:169-179` | 그 달 `schedule_month` 있으면 거절 | 그대로(달 표 남음) + 「그 달 `schedule` 행 있으면 거절」 한 줄(12월 변환이 없어져 데모 행이 곧 조회 값) |

### 1-4. 화면이 보여 주는 「버전」
| 화면 자리 (`js/schedule.js`) | 값 | 출처(바꾼 뒤) |
|---|---|---|
| 조회 칩 `확정` + `vN`(:311-321) · 버튼 줄 `확정 vN` + 시각(:546-551) | 최신 확정 번호 · 시각 | 시각 = 근무표 · 번호 = Q1 |
| 등록 패널 칩 `vN` `제출 완료` 시각 · 팀장 「제출」 목록 · 알림 줄 `{팀} vN` · 충돌 `v{N}` | 제출 번호 · 시각 | 그대로(`schedule_version` submit) |
| 확정 이력(v1, v2 … 목록) | — | 화면에 없음(변경 이력 탭 = SPEC-013 §1 범위 밖) → 확정 버전 없애도 잃는 화면 없음 |

---

## 2. 설계 (칸 단위)

### 2-1. `staff_work_day` — 구조 그대로
- 칸 추가 없음. 쓰기 = 총괄 [확정](달 전체 · 첫 확정) · 조회 [저장](바꾼 칸만) · 데모 근무표(dev).
- 선택(칸 아님 · 인덱스): 달 확정 판정 · 조회가 `(hospital_id, work_date)` 범위로 읽음 → `ix_staff_work_day_hospital_date (hospital_id, work_date) WHERE deleted_at IS NULL`. 지금 유일 인덱스 `(hospital_id, staff_id, work_date)` 로도 hospital_id 앞머리는 탐. 병원당 달 행 수 = 직원 × 31 이라 없어도 됨 — 추천 = 안 넣음(최소).

### 2-2. 달 확정 판정 = 근무표
- `confirmed` ⇔ 그 병원 · 그 달 살아 있는 `staff_work_day` 행이 하나라도 있음.
- `schedule_month.status` 는 남기고 [확정] 때 계속 `confirmed` 로 쓴다(표 · 칸 그대로 원칙). 읽는 곳(C5 · C6)은 근무표 기준 — 둘이 다른 경우 = 12월(달 행 없음 · 근무표 있음)뿐이고 근무표 쪽이 맞다. `status` 칸은 이번 뒤 읽는 곳이 없어짐 → 나중에 지워도 됨(이번 범위 밖 · 메모).
- 위험: 근무표 행이 **일부만** 있는 달도 확정이 된다. 지금 쓰는 길은 [확정](달 전체) · 데모 근무표(dev)뿐 — SPEC-000 에 「근무표 쓰기 = 스케줄 확정만」 한 줄로 지킴.

### 2-3. `schedule_version` · `schedule_version_cell` — 제출본만
| 칸 | 바뀜 |
|---|---|
| `kind` | 칸 · enum `schedule_version_kind`(submit · confirm) 그대로 — check 가 `submit` 만 허용. (대안: 칸 · enum 을 지우고 `uq_schedule_version_submit_number` 의 `WHERE kind='submit'` 를 빼기 — 깔끔하지만 쿼리 6곳 · 모델 · 시험이 더 바뀜) |
| `team` | 늘 NOT NULL 이 됨(check 로) — 칸 정의는 그대로 |
| `staff_id` | 그대로(NULL 허용) · 주석만(「NULL = 12월 변환」 없앰) |
| 인덱스 `uq_schedule_version_confirm_number` | 지움 |
| `schedule_version_cell.shift_name` · `start_time` · `end_time` | 그대로(제출본 스냅샷 — 화면은 안 쓰지만 「깨지는 칸만」 원칙이라 건드리지 않음) |

### 2-4. 그대로 두는 표 — 확정 행을 지워도 안 깨지는 근거
| 표 | 버전 참조 | 근거 |
|---|---|---|
| `schedule_draft_base.schedule_version_id` | 팀 제출본 | `_stage_chief`(:410-413) · `_merge_into_chief`(:278-280) 가 submit 버전만 넣음 |
| `schedule_draft_cell.merge_version_id` | 팀 제출본 | `_merge_into_chief`(:246) |
| `schedule_conflict.schedule_version_id` | 팀 제출본 | `_merge_into_chief`(:265) |
| 3방향 병합 기준 B | `schedule_draft_base` → 제출본 칸 | 확정본을 안 읽음 — 바뀔 것 없음 |
| `schedule_month` | — | 팀 · 총괄 쓰기가 `open` 행을 계속 만듦 · `schedule_version.schedule_month_id` · `schedule_draft.schedule_month_id` FK 그대로 |

### 2-5. 12월처럼 근무표만 있고 스케줄 기록이 없는 달
| 화면 | 동작 |
|---|---|
| 조회 | 근무표 행 있음 → 확정된 달(`확정` · Q1) · 시각 = 행 `max(created_at)` · 패널 = 명단 + 행에만 있는 직원(OQ-SC-8 그대로) · 칸 = 행 `shift_type_id` · 행 없는 칸 = Q2 · 지운 「직접 입력」 유형 행 = Q3 · 총괄 [수정] 보임 |
| 등록 | 그 달은 확정 → 등록 대상 달에서 빠짐(다음 달로) · 그 달 쓰기 API 를 바로 부르면 409 `schedule_month_confirmed` |
| [수정] → [저장] | 총괄만 · `schedule_month` 행 없어도 됨 · 바꾼 칸만 씀(Q4) · 안 건드린 `import` 행 · 행 없는 칸 그대로 · 보낸 빈 칸 = 「종일」(기본 ∧ 출근 — 지금 규칙) |
| 원내 현황 | 변화 없음 |

---

## 3. migration 0052 안
- 앞 = `0051_happycall`. dev = 0050 · 0051 적용 · prod = 0049(→ 0050 · 0051 · 0052 를 이어 돈다 — prod 의 스케줄 표는 0050 이 막 만든 빈 표라 지울 행 없음).

### upgrade
1. `DELETE FROM schedule_version_cell WHERE schedule_version_id IN (SELECT id FROM schedule_version WHERE kind = 'confirm')` → `DELETE FROM schedule_version WHERE kind = 'confirm'`(soft-delete 아닌 지움 — 확정본은 근무표가 정본 · 지운 행도 남길 까닭 없음).
2. `DROP INDEX uq_schedule_version_confirm_number` · check `ck_schedule_version_kind_team` 지우고 `kind = 'submit' AND team IS NOT NULL AND team <> 'doctor'` 로 다시.
3. 구분(§6): `UPDATE work_shift_type SET "group" = 'half_am' WHERE "group" = 'welfare_half_am'` · `half_pm` 도 같게 → `work_shift_group` 타입 바꾸기(0050 `_swap` 와 같은 길 — 새 타입 4값 · 칸 옮김 · 옛 타입 지움 · 이름 되돌림).
4. 근무표 · 달 표 · 나머지 표 = 손대지 않음.

### 데이터 손실
| 잃는 것 | 화면 영향 |
|---|---|
| 확정 버전 · 칸 전부(v1, v2 … · 12월 변환 v1 기록 · 누가 확정 `staff_id`) | 없음 — 지금 확정 상태는 근무표에 그대로 · 확정 이력 화면 없음 · `확정 vN` 번호만 사라짐(Q1) |
| 복지 반차 구분 값 | 없음 — 유형 행 이름 · 시각 · 뱃지 문구 남음 · 근무표 행은 `kind`(work) · 유형 id 만 들어 그대로. 뱃지 색은 같은 반차 색(지금도 `am` / `pm` 같은 색) |
| 그 밖(제출본 · 작업본 · 충돌 · 같이 볼 팀 · 근무표 · 달) | 없음 |

### downgrade
- check · 인덱스를 0050 꼴로 되돌림 · `work_shift_group` 에 복지 반차 두 값 되돌림(옮긴 유형 행은 반차 구분 그대로). 지운 확정 버전은 되살리지 않음(docstring 에 「되돌릴 수 없는 데이터」).

---

## 4. 바뀌는 파일

### API
| API | 바뀜 |
|---|---|
| `GET /manage/schedule?month=`(조회 JSON) | `confirmed` = `{at, token}`(번호 = Q1) · 지운 유형 칸 스냅샷(Q3) · 행 없는 칸 표시(Q2) |
| `POST /manage/schedule/{month}/confirmations` | 몸통 `number` → `token` · 409 `schedule_stale` 그대로 · 바꾼 칸만(Q4) · 응답 `number` 없음 |
| `POST /manage/schedule/{month}/confirm` | 몸통 그대로 · 응답 `number` 없음(화면 안 씀) |
| 팀 · 총괄 작업본 · 제출 API · 등록 화면 JSON | 그대로 |
| `python -m runtime.schedule_convert` | 없앰 |

### 코드
| 파일 | 바뀜 |
|---|---|
| `backend/day/services/schedule_confirm.py` | C1 — `write_confirmed` 버전 없이 · 바꾼 칸만 쓰는 함수 · 모듈 docstring(12월 변환 줄) |
| `backend/day/services/schedule_reads.py` | C2 — `view_page` 근무표 · `_version` 조회 쪽 |
| `backend/day/services/schedule_writes.py` | C3 · C4 · C5 · C7 |
| `backend/day/queries/schedule.py` | C6 `confirmed_months` · 새 `work_days(hospital, month)` · `work_token` · `month_confirmed` · `all_shift_types` 주석(조회 스냅샷용) |
| `backend/day/policies/schedule.py` | `work_day_changes`(첫 확정 · 바꾼 칸 두 길) · `blank_cells` 조회 [저장]에서 안 씀 · `register_month` 그대로(입력만 바뀜) |
| `backend/day/services/schedule_convert.py` · `backend/runtime/schedule_convert.py` | 지움 |
| `backend/day/public.py:70-72,110` | convert export 지움 |
| `backend/day/dtos/schedule.py` | `ScheduleViewData.confirmed` 꼴(`at` · `token`) · `ConvertSummaryData` 지움 · `ScheduleWriteResultData.number` 조회 쪽 |
| `backend/day/presentation/schedule.py` | `view_payload` `confirmed` · 칸 스냅샷 |
| `backend/day/schemas/schedule.py:100` | 조회 [저장] 몸통 `number` → `token` |
| `backend/day/routers/schedule.py:109-118` | 조회 [저장] 인자 · docstring |
| `backend/day/models/schedule.py:67-101` | `ScheduleVersion` 인덱스 · check · 주석 |
| `backend/day/enums/staff.py` | `ScheduleVersionKind` docstring(`confirm` 안 씀) · §6 |
| `backend/day/js/schedule.js` | C9 · Q2 · Q3 표시 · §6 |
| `backend/day/static/day.js` | 번들 다시 만듦 |
| `backend/day/services/demo_roster.py` · `scripts/seed_demo_roster.py` | C10 · docstring(12월 변환 입력 → 조회가 바로 읽음) |
| `backend/migrations/versions/2026121x_0052_….py` | 새 |
| 에러 코드 · 토스트(`error_codes` · `errors` · `web_errors` · `board_messages`) | 그대로(`schedule_month_confirmed` 뜻 = 「그 달 근무표 있음」) |

### 시험
| 파일 | 바뀜 |
|---|---|
| `backend/tests/day/test_schedule_db.py` | 확정 버전 단언 → 근무표 · 12월 변환 시험 지움 · 새: 근무표만 있는 달 조회 · 등록 409 · 등록 대상 달 건너뜀 · [수정] 바꾼 칸만 · 행 없는 칸 · 지운 유형 칸 · 토큰 409 · [확정] 뒤 확정 버전 0 |
| `backend/tests/day/constraint_schedule_rows.py` · `test_constraints.py` | `schedule_version` check(confirm 거절) |
| `backend/tests/day/test_models.py` · `test_column_snapshot.py` | 인덱스 · check 이름 |
| `backend/tests/day/web/test_schedule_screen.py` | 조회 JSON `confirmed` · 칩 글자(Q1) · [저장] 몸통 · §6 구분 목록 |
| `backend/tests/day/test_demo_roster_db.py` | 거절 조건 · 변환 길 지움 |
| `backend/tests/day/test_schedule_rules.py` | `work_day_changes` · §6 |
| `backend/tests/migrations/test_staff_schedule_migration.py` | 0050 시점 단언 그대로 · 새 `test_schedule_confirm_drop_migration.py`(0052 upgrade = 확정 행 지움 · submit 남음 · 복지 → 반차 · enum 4값 / downgrade) |
| `backend/tests/migrations/test_alembic.py` | head = 0052 |
| `backend/tests/day/test_hospital_board_db.py` | 그대로(확인) |

---

## 5. 스펙 영향 (이번엔 고치지 않음 — 코디 지시 때 planner 한 커밋)
- SPEC-013: §2 용어 「확정본」(= 근무표) · 칩 표 `확정 vN`(Q1) · §3 「확정 → staff_work_day」 1 · 2(버전 없음 · 첫 확정 / 바뀐 칸) · 「12월 변환」 절 · 배포 메모 지움 · 케이스 표(12월 = 근무표 그대로 · v1 / v2 줄) · API 표 조회 [저장] 몸통 · 데이터 표 `schedule_version` 줄(제출본만) · Q2 · Q3 줄 · 구분 8 → 6.
- SPEC-000: §3 04 `schedule_version.kind` 설명 · 「달 확정 = 근무표 행 있음」 · `work_shift_group` 4값.
- Delivery #370: 다음 재결속(contract_version 5) scope delta — 12월 변환 · 확정 버전 줄(P1 · P2 · P3 · A3 · A5 · WP-S*).

---

## 6. 구분 줄이기 — 복지 반차 둘만 뺌 (휴가 남김)

### 6-1. 바꾼 값
| 자리 | 지금 | 바꾼 뒤 |
|---|---|---|
| `WorkShiftGroup` / DB `work_shift_group` | work · half_am · half_pm · welfare_half_am · welfare_half_pm · off | work · half_am · half_pm · off |
| `WorkShiftCategory`(화면 「구분」) | 8 | 6 — 출근 · 오전 반차 · 오후 반차 · 휴무 · 대체 휴무 · 휴가 |
| `StaffWorkKind` | 그대로 | 그대로 |
| 기본 유형 다섯(D1) | 그대로 | 그대로 |
| 기존 「오전/오후 복지 반차」 유형 행 | group welfare_* | group `half_am` / `half_pm` · 이름 · 시각 · `short_label` 「오전 복반」 · `aliases` · 사용 여부 그대로(병원이 등록한 일반 유형으로 남음) |
| 근무표 · 제출본 · 작업본 칸 | 유형 id · kind `work` | 그대로(옮길 것 없음 — group 은 유형 행에만 있음) |

### 6-2. 기본 행
- `policies/work_shifts.DEFAULT_SHIFT_TYPES`: **추천 = 새 병원 기본에서 복지 반차 두 줄 뺌 · 기존 병원 행은 남김**(§6-1). 순서 5 · 6 비워 둠. `AM_W` · `PM_W` 지움.
- 주의(dev 만): 새 병원에 데모 근무표를 넣으면 씨앗 note 「오전복반」 · 「오후복반」이 유형을 못 찾음 → `seed_demo_roster.py` note 를 반차로 바꾸거나 데모가 복지 반차 유형을 하나 넣게(지운 「직접 입력」 넣는 길과 같게).

### 6-3. 바뀌는 파일
| 파일 | 바뀜 |
|---|---|
| `backend/day/enums/staff.py:28-62` | `WorkShiftGroup` 4값 · `WorkShiftCategory` 6값 · docstring |
| `backend/day/policies/work_shifts.py:20-56` | `DEFAULT_SHIFT_TYPES` 두 줄 · `AM_W` · `PM_W` · `CATEGORY_PAIRS` 두 줄 |
| `backend/day/templates/work_settings.html:12-13` | `tone` · `categories` 두 값 뺌 |
| `backend/day/js/schedule.js:17-22` · `backend/day/js/schedule-settings.js:13-18` | group → 색 표 두 줄 |
| `backend/day/static/day.js` | 번들 |
| `backend/day/schemas/schedule.py:158` | `category` 설명 「화면 값 8」 → 6 |
| `backend/migrations/versions/…_0052_….py` | §3 upgrade 3 |
| `scripts/seed_demo_roster.py:14,57,115` | 복반 note(§6-2 주의) |

### 6-4. 시험
| 파일 | 바뀜 |
|---|---|
| `backend/tests/day/test_work_shift_types_db.py:133-141,195` | 기본 행 표 · 구분 목록 · 「오전 복지 반차」를 일반 유형 예로 쓰는 시험(대체 휴무 등으로) |
| `backend/tests/day/web/test_schedule_screen.py:479-482` | 구분 선택 목록 |
| `backend/tests/day/test_demo_roster_rules.py:49,76-78,120,137` | 복반 note |
| `backend/tests/day/test_schedule_rules.py` | `CATEGORY_PAIRS` · 색 묶음 |
| `backend/tests/migrations/test_staff_schedule_migration.py:140-165` | 0050 시점 그대로 · 0052 시험에 「복지 → 반차 · 4값 · 기존 행 남음」 |
| `backend/tests/architecture/schedule_copy.py:29,38,41` | 시안 글자 근거(「복반」 · 「오전/오후 복지 반차」 — 기존 병원 유형 이름으로 남으니 줄 확인만) |

---

## 부록 A. grep 전부 (587줄)

표 칸: month = `schedule_month` · version = `schedule_version` · version_cell · draft = `schedule_draft` · draft_cell · draft_base · conflict · share = `schedule_share` · work_day = `staff_work_day`. 읽기/쓰기 = 줄 글자로 가른 값(정의 = import · 선언 · 주석 · 참조 = 타입 · 이름만).

| 파일:줄 | 표 | 읽기/쓰기 | 함수 | 화면 동작 | 줄 |
|---|---|---|---|---|---|
| `backend/common/error_codes.py:72` | month | 참조 | ErrorCode |  | `SCHEDULE_MONTH_CONFIRMED = "schedule_month_confirmed"` |
| `backend/common/error_codes.py:73` | conflict | 참조 | ErrorCode |  | `SCHEDULE_CONFLICTS_OPEN = "schedule_conflicts_open"` |
| `backend/day/dtos/schedule.py:10` | conflict | 정의 |  |  | `ScheduleConflictPick,` |
| `backend/day/dtos/schedule.py:68` | version | 참조 | ScheduleVersionData |  | `class ScheduleVersionData:` |
| `backend/day/dtos/schedule.py:87` | version | 참조 | SchedulePanelData |  | `version: ScheduleVersionData \| None = None` |
| `backend/day/dtos/schedule.py:92` | conflict | 참조 | ScheduleConflictData |  | `class ScheduleConflictData:` |
| `backend/day/dtos/schedule.py:103` | conflict | 참조 | ScheduleConflictData |  | `picked: ScheduleConflictPick \| None` |
| `backend/day/dtos/schedule.py:133` | version | 참조 | ScheduleViewData |  | `confirmed: ScheduleVersionData \| None = None` |
| `backend/day/dtos/schedule.py:154` | version | 참조 | ScheduleRegisterData |  | `submitted: tuple[ScheduleVersionData, ...] = ()` |
| `backend/day/dtos/schedule.py:160` | conflict | 참조 | ScheduleRegisterData |  | `conflicts: tuple[ScheduleConflictData, ...] = ()` |
| `backend/day/enums/staff.py:42` | work_day | 정의 | StaffWorkKind |  | `"""근무표 칸 종류(`staff_work_day.kind` · `work_shift_type.kind`) — 반차도 `work`."""` |
| `backend/day/enums/staff.py:121` | month | 정의 | ScheduleMonthStatus |  | `class ScheduleMonthStatus(StrEnum):` |
| `backend/day/enums/staff.py:122` | month | 정의 | ScheduleMonthStatus |  | `"""`schedule_month.status` — `open` 등록 중 · `confirmed` 첫 확정 뒤(등록 쓰기 끝)."""` |
| `backend/day/enums/staff.py:128` | version | 정의 | ScheduleVersionKind |  | `class ScheduleVersionKind(StrEnum):` |
| `backend/day/enums/staff.py:129` | version | 정의 | ScheduleVersionKind |  | `"""`schedule_version.kind` — `submit` 팀 [확정 제출] · `confirm` 확정본."""` |
| `backend/day/enums/staff.py:135` | draft | 정의 | ScheduleDraftScope |  | `class ScheduleDraftScope(StrEnum):` |
| `backend/day/enums/staff.py:136` | draft | 정의 | ScheduleDraftScope |  | `"""`schedule_draft.scope` — `team` 팀 작업본 · `chief` 총괄 초안."""` |
| `backend/day/enums/staff.py:143` | draft_cell | 정의 | ScheduleMergeMark |  | `"""`schedule_draft_cell.merge_mark` — `auto` 팀 재제출이 자동 반영한 칸(파란 점)."""` |
| `backend/day/enums/staff.py:148` | conflict | 정의 | ScheduleConflictPick |  | `class ScheduleConflictPick(StrEnum):` |
| `backend/day/enums/staff.py:149` | conflict | 정의 | ScheduleConflictPick |  | `"""`schedule_conflict.picked` — 총괄이 고른 쪽."""` |
| `backend/day/enums/staff.py:156` | share | 정의 | ScheduleViewer |  | `"""`schedule_share.viewer` — 같이 볼 팀 표의 보는 사람 줄(`chief` = 직급 총괄)."""` |
| `backend/day/errors.py:415` | month | 정의 | ScheduleMonthConfirmed |  | `class ScheduleMonthConfirmed(ServiceError):` |
| `backend/day/errors.py:422` | conflict | 정의 | ScheduleConflictsOpen |  | `class ScheduleConflictsOpen(ServiceError):` |
| `backend/day/identifiers.py:55` | conflict | 정의 |  |  | `ScheduleConflictId = NewType("ScheduleConflictId", UUID)` |
| `backend/day/identifiers.py:56` | draft | 정의 |  |  | `ScheduleDraftId = NewType("ScheduleDraftId", UUID)` |
| `backend/day/identifiers.py:57` | month | 정의 |  |  | `ScheduleMonthId = NewType("ScheduleMonthId", UUID)` |
| `backend/day/identifiers.py:58` | share | 정의 |  |  | `ScheduleShareId = NewType("ScheduleShareId", UUID)` |
| `backend/day/identifiers.py:59` | version | 정의 |  |  | `ScheduleVersionId = NewType("ScheduleVersionId", UUID)` |
| `backend/day/identifiers.py:62` | work_day | 정의 |  |  | `StaffWorkDayId = NewType("StaffWorkDayId", UUID)` |
| `backend/day/models/__init__.py:98` | conflict | 정의 |  |  | `ScheduleConflict,` |
| `backend/day/models/__init__.py:99` | draft | 정의 |  |  | `ScheduleDraft,` |
| `backend/day/models/__init__.py:100` | draft_base | 정의 |  |  | `ScheduleDraftBase,` |
| `backend/day/models/__init__.py:101` | draft_cell | 정의 |  |  | `ScheduleDraftCell,` |
| `backend/day/models/__init__.py:102` | month | 정의 |  |  | `ScheduleMonth,` |
| `backend/day/models/__init__.py:103` | share | 정의 |  |  | `ScheduleShare,` |
| `backend/day/models/__init__.py:104` | version | 정의 |  |  | `ScheduleVersion,` |
| `backend/day/models/__init__.py:105` | version_cell | 정의 |  |  | `ScheduleVersionCell,` |
| `backend/day/models/__init__.py:116` | work_day | 정의 |  |  | `StaffWorkDay,` |
| `backend/day/models/__init__.py:238` | conflict | 참조 |  |  | `"ScheduleConflict",` |
| `backend/day/models/__init__.py:239` | draft | 참조 |  |  | `"ScheduleDraft",` |
| `backend/day/models/__init__.py:240` | draft_base | 참조 |  |  | `"ScheduleDraftBase",` |
| `backend/day/models/__init__.py:241` | draft_cell | 참조 |  |  | `"ScheduleDraftCell",` |
| `backend/day/models/__init__.py:242` | month | 참조 |  |  | `"ScheduleMonth",` |
| `backend/day/models/__init__.py:243` | share | 참조 |  |  | `"ScheduleShare",` |
| `backend/day/models/__init__.py:244` | version | 참조 |  |  | `"ScheduleVersion",` |
| `backend/day/models/__init__.py:245` | version_cell | 참조 |  |  | `"ScheduleVersionCell",` |
| `backend/day/models/__init__.py:248` | work_day | 참조 |  |  | `"StaffWorkDay",` |
| `backend/day/models/schedule.py:15` | conflict | 정의 |  |  | `ScheduleConflictPick,` |
| `backend/day/models/schedule.py:16` | draft | 정의 |  |  | `ScheduleDraftScope,` |
| `backend/day/models/schedule.py:18` | month | 정의 |  |  | `ScheduleMonthStatus,` |
| `backend/day/models/schedule.py:19` | version | 정의 |  |  | `ScheduleVersionKind,` |
| `backend/day/models/schedule.py:25` | conflict | 정의 |  |  | `ScheduleConflictId,` |
| `backend/day/models/schedule.py:26` | draft | 정의 |  |  | `ScheduleDraftId,` |
| `backend/day/models/schedule.py:27` | month | 정의 |  |  | `ScheduleMonthId,` |
| `backend/day/models/schedule.py:28` | share | 정의 |  |  | `ScheduleShareId,` |
| `backend/day/models/schedule.py:29` | version | 정의 |  |  | `ScheduleVersionId,` |
| `backend/day/models/schedule.py:44` | month | 정의 |  |  | `SCHEDULE_MONTH_STATUS = pg_enum(ScheduleMonthStatus, "schedule_month_status")` |
| `backend/day/models/schedule.py:45` | version | 정의 |  |  | `SCHEDULE_VERSION_KIND = pg_enum(ScheduleVersionKind, "schedule_version_kind")` |
| `backend/day/models/schedule.py:46` | draft | 정의 |  |  | `SCHEDULE_DRAFT_SCOPE = pg_enum(ScheduleDraftScope, "schedule_draft_scope")` |
| `backend/day/models/schedule.py:48` | conflict | 정의 |  |  | `SCHEDULE_CONFLICT_PICK = pg_enum(ScheduleConflictPick, "schedule_conflict_pick")` |
| `backend/day/models/schedule.py:52` | month | 정의 | ScheduleMonth |  | `class ScheduleMonth(Timestamps, Base):` |
| `backend/day/models/schedule.py:55` | month | 정의 | ScheduleMonth |  | `__tablename__ = "schedule_month"` |
| `backend/day/models/schedule.py:57` | month | 참조 | ScheduleMonth |  | `live_unique("schedule_month", "hospital_id", "month"),` |
| `backend/day/models/schedule.py:58` | month | 참조 | ScheduleMonth |  | `CheckConstraint("extract(day from month) = 1", name="ck_schedule_month_first_day"),` |
| `backend/day/models/schedule.py:61` | month | 정의 | ScheduleMonth |  | `id: Mapped[ScheduleMonthId] = uuid_pk()` |
| `backend/day/models/schedule.py:64` | month | 정의 | ScheduleMonth |  | `status: Mapped[ScheduleMonthStatus] = mapped_column(SCHEDULE_MONTH_STATUS, nullable=False)` |
| `backend/day/models/schedule.py:67` | version | 정의 | ScheduleVersion |  | `class ScheduleVersion(Timestamps, Base):` |
| `backend/day/models/schedule.py:70` | version | 정의 | ScheduleVersion |  | `__tablename__ = "schedule_version"` |
| `backend/day/models/schedule.py:74` | version | 참조 | ScheduleVersion |  | `"uq_schedule_version_submit_number",` |
| `backend/day/models/schedule.py:75` | month | 참조 | ScheduleVersion |  | `"schedule_month_id",` |
| `backend/day/models/schedule.py:82` | version | 참조 | ScheduleVersion |  | `"uq_schedule_version_confirm_number",` |
| `backend/day/models/schedule.py:83` | month | 참조 | ScheduleVersion |  | `"schedule_month_id",` |
| `backend/day/models/schedule.py:90` | version | 참조 | ScheduleVersion |  | `name="ck_schedule_version_kind_team",` |
| `backend/day/models/schedule.py:92` | version | 참조 | ScheduleVersion |  | `CheckConstraint("number >= 1", name="ck_schedule_version_number"),` |
| `backend/day/models/schedule.py:95` | version | 정의 | ScheduleVersion |  | `id: Mapped[ScheduleVersionId] = uuid_pk()` |
| `backend/day/models/schedule.py:97` | month | 정의 | ScheduleVersion |  | `schedule_month_id: Mapped[ScheduleMonthId] = fk("schedule_month.id", nullable=False)` |
| `backend/day/models/schedule.py:98` | version | 정의 | ScheduleVersion |  | `kind: Mapped[ScheduleVersionKind] = mapped_column(SCHEDULE_VERSION_KIND, nullable=False)` |
| `backend/day/models/schedule.py:104` | version_cell | 정의 | ScheduleVersionCell |  | `class ScheduleVersionCell(Timestamps, Base):` |
| `backend/day/models/schedule.py:107` | version_cell | 정의 | ScheduleVersionCell |  | `__tablename__ = "schedule_version_cell"` |
| `backend/day/models/schedule.py:109` | version | 정의 | ScheduleVersionCell |  | `schedule_version_id: Mapped[ScheduleVersionId] = fk(` |
| `backend/day/models/schedule.py:110` | version | 참조 | ScheduleVersionCell |  | `"schedule_version.id", nullable=False, primary_key=True` |
| `backend/day/models/schedule.py:120` | draft | 정의 | ScheduleDraft |  | `class ScheduleDraft(Timestamps, Base):` |
| `backend/day/models/schedule.py:123` | draft | 정의 | ScheduleDraft |  | `__tablename__ = "schedule_draft"` |
| `backend/day/models/schedule.py:127` | draft | 참조 | ScheduleDraft |  | `"uq_schedule_draft_team",` |
| `backend/day/models/schedule.py:128` | month | 참조 | ScheduleDraft |  | `"schedule_month_id",` |
| `backend/day/models/schedule.py:134` | draft | 참조 | ScheduleDraft |  | `"uq_schedule_draft_chief",` |
| `backend/day/models/schedule.py:135` | month | 참조 | ScheduleDraft |  | `"schedule_month_id",` |
| `backend/day/models/schedule.py:141` | draft | 참조 | ScheduleDraft |  | `name="ck_schedule_draft_scope_team",` |
| `backend/day/models/schedule.py:145` | draft | 정의 | ScheduleDraft |  | `id: Mapped[ScheduleDraftId] = uuid_pk()` |
| `backend/day/models/schedule.py:147` | month | 정의 | ScheduleDraft |  | `schedule_month_id: Mapped[ScheduleMonthId] = fk("schedule_month.id", nullable=False)` |
| `backend/day/models/schedule.py:148` | draft | 정의 | ScheduleDraft |  | `scope: Mapped[ScheduleDraftScope] = mapped_column(SCHEDULE_DRAFT_SCOPE, nullable=False)` |
| `backend/day/models/schedule.py:154` | draft_cell | 정의 | ScheduleDraftCell |  | `class ScheduleDraftCell(Base):` |
| `backend/day/models/schedule.py:157` | draft_cell | 정의 | ScheduleDraftCell |  | `__tablename__ = "schedule_draft_cell"` |
| `backend/day/models/schedule.py:161` | draft_cell | 참조 | ScheduleDraftCell |  | `name="ck_schedule_draft_cell_merge_version",` |
| `backend/day/models/schedule.py:165` | draft | 정의 | ScheduleDraftCell |  | `schedule_draft_id: Mapped[ScheduleDraftId] = fk(` |
| `backend/day/models/schedule.py:166` | draft | 참조 | ScheduleDraftCell |  | `"schedule_draft.id", nullable=False, primary_key=True` |
| `backend/day/models/schedule.py:172` | version | 정의 | ScheduleDraftCell |  | `merge_version_id: Mapped[ScheduleVersionId \| None] = fk("schedule_version.id", nullabl…` |
| `backend/day/models/schedule.py:177` | draft_base | 정의 | ScheduleDraftBase |  | `class ScheduleDraftBase(Base):` |
| `backend/day/models/schedule.py:180` | draft_base | 정의 | ScheduleDraftBase |  | `__tablename__ = "schedule_draft_base"` |
| `backend/day/models/schedule.py:181` | draft_base | 참조 | ScheduleDraftBase |  | `__table_args__ = (CheckConstraint("team <> 'doctor'", name="ck_schedule_draft_base_team…` |
| `backend/day/models/schedule.py:183` | draft | 정의 | ScheduleDraftBase |  | `schedule_draft_id: Mapped[ScheduleDraftId] = fk(` |
| `backend/day/models/schedule.py:184` | draft | 참조 | ScheduleDraftBase |  | `"schedule_draft.id", nullable=False, primary_key=True` |
| `backend/day/models/schedule.py:187` | version | 정의 | ScheduleDraftBase |  | `schedule_version_id: Mapped[ScheduleVersionId] = fk("schedule_version.id", nullable=False)` |
| `backend/day/models/schedule.py:192` | conflict | 정의 | ScheduleConflict |  | `class ScheduleConflict(Timestamps, Base):` |
| `backend/day/models/schedule.py:195` | conflict | 정의 | ScheduleConflict |  | `__tablename__ = "schedule_conflict"` |
| `backend/day/models/schedule.py:197` | draft · conflict | 참조 | ScheduleConflict |  | `live_unique("schedule_conflict", "schedule_draft_id", "staff_id", "work_date"),` |
| `backend/day/models/schedule.py:200` | conflict | 정의 | ScheduleConflict |  | `id: Mapped[ScheduleConflictId] = uuid_pk()` |
| `backend/day/models/schedule.py:201` | draft | 정의 | ScheduleConflict |  | `schedule_draft_id: Mapped[ScheduleDraftId] = fk("schedule_draft.id", nullable=False)` |
| `backend/day/models/schedule.py:204` | version | 정의 | ScheduleConflict |  | `schedule_version_id: Mapped[ScheduleVersionId] = fk("schedule_version.id", nullable=False)` |
| `backend/day/models/schedule.py:208` | conflict | 정의 | ScheduleConflict |  | `picked: Mapped[ScheduleConflictPick \| None] = mapped_column(SCHEDULE_CONFLICT_PICK)` |
| `backend/day/models/schedule.py:211` | share | 정의 | ScheduleShare |  | `class ScheduleShare(Timestamps, Base):` |
| `backend/day/models/schedule.py:214` | share | 정의 | ScheduleShare |  | `__tablename__ = "schedule_share"` |
| `backend/day/models/schedule.py:215` | share | 참조 | ScheduleShare |  | `__table_args__ = (live_unique("schedule_share", "hospital_id", "viewer"),)` |
| `backend/day/models/schedule.py:217` | share | 정의 | ScheduleShare |  | `id: Mapped[ScheduleShareId] = uuid_pk()` |
| `backend/day/models/staff.py:31` | work_day | 정의 |  |  | `StaffWorkDayId,` |
| `backend/day/models/staff.py:153` | work_day | 참조 | WorkShiftType |  | ``kind` = 이 유형으로 확정한 칸의 `staff_work_day.kind`(`off` 묶음 ⇔ `work` 아님 — check).` |
| `backend/day/models/staff.py:182` | work_day | 정의 | StaffWorkDay |  | `class StaffWorkDay(Timestamps, Base):` |
| `backend/day/models/staff.py:188` | work_day | 정의 | StaffWorkDay |  | `__tablename__ = "staff_work_day"` |
| `backend/day/models/staff.py:189` | work_day | 참조 | StaffWorkDay |  | `__table_args__ = (live_unique("staff_work_day", "hospital_id", "staff_id", "work_date"),)` |
| `backend/day/models/staff.py:191` | work_day | 정의 | StaffWorkDay |  | `id: Mapped[StaffWorkDayId] = uuid_pk()` |
| `backend/day/presentation/schedule.py:11` | conflict | 정의 |  |  | `ScheduleConflictData,` |
| `backend/day/presentation/schedule.py:15` | version | 정의 |  |  | `ScheduleVersionData,` |
| `backend/day/presentation/schedule.py:71` | version | 참조 | _version | 화면 버전 칩 | `def _version(item: ScheduleVersionData \| None) -> dict[str, Any] \| None:` |
| `backend/day/presentation/schedule.py:96` | conflict | 참조 | _conflict | 등록 화면(총괄) 충돌 | `def _conflict(item: ScheduleConflictData) -> dict[str, Any]:` |
| `backend/day/queries/hospital_board.py:4` | work_day | 참조 |  |  | `판 밖 재료 = 직무 · 상담 원장 · DAY 시작 기록 · 오늘 자리 비움 · 오늘 근무표(`staff_work_day` |
| `backend/day/queries/hospital_board.py:22` | work_day | 정의 |  |  | `from day.models import Consultation, EventLog, JobRole, Staff, StaffAway, StaffWorkDay` |
| `backend/day/queries/hospital_board.py:106` | work_day | 읽기 | extras | 원내 현황 — 오늘 출근 | `select(StaffWorkDay.staff_id).where(` |
| `backend/day/queries/hospital_board.py:107` | work_day | 읽기 | extras | 원내 현황 — 오늘 출근 | `StaffWorkDay.hospital_id == hospital_id,` |
| `backend/day/queries/hospital_board.py:108` | work_day | 읽기 | extras | 원내 현황 — 오늘 출근 | `StaffWorkDay.work_date == work_date,` |
| `backend/day/queries/hospital_board.py:109` | work_day | 읽기 | extras | 원내 현황 — 오늘 출근 | `StaffWorkDay.kind == StaffWorkKind.WORK,` |
| `backend/day/queries/hospital_board.py:110` | work_day | 읽기 | extras | 원내 현황 — 오늘 출근 | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:12` | draft | 정의 |  |  | `ScheduleDraftScope,` |
| `backend/day/queries/schedule.py:14` | month | 정의 |  |  | `ScheduleMonthStatus,` |
| `backend/day/queries/schedule.py:15` | version | 정의 |  |  | `ScheduleVersionKind,` |
| `backend/day/queries/schedule.py:23` | draft | 정의 |  |  | `ScheduleDraftId,` |
| `backend/day/queries/schedule.py:24` | month | 정의 |  |  | `ScheduleMonthId,` |
| `backend/day/queries/schedule.py:25` | version | 정의 |  |  | `ScheduleVersionId,` |
| `backend/day/queries/schedule.py:31` | conflict | 정의 |  |  | `ScheduleConflict,` |
| `backend/day/queries/schedule.py:32` | draft | 정의 |  |  | `ScheduleDraft,` |
| `backend/day/queries/schedule.py:33` | draft_base | 정의 |  |  | `ScheduleDraftBase,` |
| `backend/day/queries/schedule.py:34` | draft_cell | 정의 |  |  | `ScheduleDraftCell,` |
| `backend/day/queries/schedule.py:35` | month | 정의 |  |  | `ScheduleMonth,` |
| `backend/day/queries/schedule.py:36` | share | 정의 |  |  | `ScheduleShare,` |
| `backend/day/queries/schedule.py:37` | version | 정의 |  |  | `ScheduleVersion,` |
| `backend/day/queries/schedule.py:38` | version_cell | 정의 |  |  | `ScheduleVersionCell,` |
| `backend/day/queries/schedule.py:58` | version | 참조 | DraftCellRow |  | `merge_version_id: ScheduleVersionId \| None` |
| `backend/day/queries/schedule.py:154` | month | 참조 | month_row | 등록·조회 — 달 행 | `) -> ScheduleMonth \| None:` |
| `backend/day/queries/schedule.py:155` | month | 읽기 | month_row | 등록·조회 — 달 행 | `statement = select(ScheduleMonth).where(` |
| `backend/day/queries/schedule.py:156` | month | 읽기 | month_row | 등록·조회 — 달 행 | `ScheduleMonth.hospital_id == hospital,` |
| `backend/day/queries/schedule.py:157` | month | 읽기 | month_row | 등록·조회 — 달 행 | `ScheduleMonth.month == month,` |
| `backend/day/queries/schedule.py:158` | month | 읽기 | month_row | 등록·조회 — 달 행 | `ScheduleMonth.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:169` | month | 읽기 | confirmed_months | 등록 대상 달 | `select(ScheduleMonth.month).where(` |
| `backend/day/queries/schedule.py:170` | month | 읽기 | confirmed_months | 등록 대상 달 | `ScheduleMonth.hospital_id == hospital,` |
| `backend/day/queries/schedule.py:171` | month | 읽기 | confirmed_months | 등록 대상 달 | `ScheduleMonth.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:172` | month | 쓰기 | confirmed_months | 등록 대상 달 | `ScheduleMonth.status == ScheduleMonthStatus.CONFIRMED,` |
| `backend/day/queries/schedule.py:173` | month | 참조 | confirmed_months | 등록 대상 달 | `ScheduleMonth.month >= after,` |
| `backend/day/queries/schedule.py:181` | month | 참조 | latest_version | 조회·등록 — 최신 버전 | `month: ScheduleMonthId,` |
| `backend/day/queries/schedule.py:182` | version | 참조 | latest_version | 조회·등록 — 최신 버전 | `kind: ScheduleVersionKind,` |
| `backend/day/queries/schedule.py:184` | version | 참조 | latest_version | 조회·등록 — 최신 버전 | `) -> ScheduleVersion \| None:` |
| `backend/day/queries/schedule.py:185` | version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `statement = select(ScheduleVersion).where(` |
| `backend/day/queries/schedule.py:186` | month · version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `ScheduleVersion.schedule_month_id == month,` |
| `backend/day/queries/schedule.py:187` | version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `ScheduleVersion.kind == kind,` |
| `backend/day/queries/schedule.py:188` | version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `ScheduleVersion.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:191` | version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `statement = statement.where(ScheduleVersion.team == team)` |
| `backend/day/queries/schedule.py:192` | version | 읽기 | latest_version | 조회·등록 — 최신 버전 | `return await session.scalar(statement.order_by(ScheduleVersion.number.desc()).limit(1))` |
| `backend/day/queries/schedule.py:196` | month · version | 참조 | versions | 등록 — 제출 목록 | `session: AsyncSession, month: ScheduleMonthId, kind: ScheduleVersionKind` |
| `backend/day/queries/schedule.py:197` | version | 참조 | versions | 등록 — 제출 목록 | `) -> tuple[ScheduleVersion, ...]:` |
| `backend/day/queries/schedule.py:200` | version | 읽기 | versions | 등록 — 제출 목록 | `select(ScheduleVersion)` |
| `backend/day/queries/schedule.py:202` | month · version | 읽기 | versions | 등록 — 제출 목록 | `ScheduleVersion.schedule_month_id == month,` |
| `backend/day/queries/schedule.py:203` | version | 읽기 | versions | 등록 — 제출 목록 | `ScheduleVersion.kind == kind,` |
| `backend/day/queries/schedule.py:204` | version | 읽기 | versions | 등록 — 제출 목록 | `ScheduleVersion.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:206` | version | 읽기 | versions | 등록 — 제출 목록 | `.order_by(ScheduleVersion.number.desc())` |
| `backend/day/queries/schedule.py:212` | version | 참조 | versions_by_id | 총괄 충돌·알림 번호 | `session: AsyncSession, ids: set[ScheduleVersionId]` |
| `backend/day/queries/schedule.py:213` | version | 참조 | versions_by_id | 총괄 충돌·알림 번호 | `) -> dict[ScheduleVersionId, ScheduleVersion]:` |
| `backend/day/queries/schedule.py:216` | version | 읽기 | versions_by_id | 총괄 충돌·알림 번호 | `rows = await session.scalars(select(ScheduleVersion).where(ScheduleVersion.id.in_(ids)))` |
| `backend/day/queries/schedule.py:222` | month | 참조 | next_number | 버전 번호 | `month: ScheduleMonthId,` |
| `backend/day/queries/schedule.py:223` | version | 참조 | next_number | 버전 번호 | `kind: ScheduleVersionKind,` |
| `backend/day/queries/schedule.py:227` | version | 읽기 | next_number | 버전 번호 | `statement = select(func.coalesce(func.max(ScheduleVersion.number), 0)).where(` |
| `backend/day/queries/schedule.py:228` | month · version | 읽기 | next_number | 버전 번호 | `ScheduleVersion.schedule_month_id == month, ScheduleVersion.kind == kind` |
| `backend/day/queries/schedule.py:231` | version | 읽기 | next_number | 버전 번호 | `statement = statement.where(ScheduleVersion.team == team)` |
| `backend/day/queries/schedule.py:236` | version | 참조 | version_cells | 버전 칸 읽기 | `session: AsyncSession, version_ids: list[ScheduleVersionId]` |
| `backend/day/queries/schedule.py:237` | version | 참조 | version_cells | 버전 칸 읽기 | `) -> dict[ScheduleVersionId, CellMap]:` |
| `backend/day/queries/schedule.py:242` | version_cell | 참조 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.schedule_version_id,` |
| `backend/day/queries/schedule.py:243` | version_cell | 참조 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.staff_id,` |
| `backend/day/queries/schedule.py:244` | version_cell | 참조 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.work_date,` |
| `backend/day/queries/schedule.py:245` | version_cell | 참조 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.shift_type_id,` |
| `backend/day/queries/schedule.py:247` | version_cell | 읽기 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.schedule_version_id.in_(version_ids),` |
| `backend/day/queries/schedule.py:248` | version_cell | 읽기 | version_cells | 버전 칸 읽기 | `ScheduleVersionCell.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:251` | version | 참조 | version_cells | 버전 칸 읽기 | `out: dict[ScheduleVersionId, CellMap] = {vid: {} for vid in version_ids}` |
| `backend/day/queries/schedule.py:253` | version | 참조 | version_cells | 버전 칸 읽기 | `out[ScheduleVersionId(vid)][(StaffId(staff), day)] = (` |
| `backend/day/queries/schedule.py:261` | month | 참조 | draft | 작업본 읽기 | `month: ScheduleMonthId,` |
| `backend/day/queries/schedule.py:262` | draft | 참조 | draft | 작업본 읽기 | `scope: ScheduleDraftScope,` |
| `backend/day/queries/schedule.py:266` | draft | 참조 | draft | 작업본 읽기 | `) -> ScheduleDraft \| None:` |
| `backend/day/queries/schedule.py:267` | draft | 읽기 | draft | 작업본 읽기 | `statement = select(ScheduleDraft).where(` |
| `backend/day/queries/schedule.py:268` | month · draft | 읽기 | draft | 작업본 읽기 | `ScheduleDraft.schedule_month_id == month,` |
| `backend/day/queries/schedule.py:269` | draft | 읽기 | draft | 작업본 읽기 | `ScheduleDraft.scope == scope,` |
| `backend/day/queries/schedule.py:270` | draft | 읽기 | draft | 작업본 읽기 | `ScheduleDraft.deleted_at.is_(None),` |
| `backend/day/queries/schedule.py:273` | draft | 읽기 | draft | 작업본 읽기 | `statement = statement.where(ScheduleDraft.team == team)` |
| `backend/day/queries/schedule.py:280` | draft | 참조 | draft_cells | 작업본 칸 읽기 | `session: AsyncSession, draft_id: ScheduleDraftId` |
| `backend/day/queries/schedule.py:284` | draft_cell | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleDraftCell.staff_id,` |
| `backend/day/queries/schedule.py:285` | draft_cell | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleDraftCell.work_date,` |
| `backend/day/queries/schedule.py:286` | draft_cell | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleDraftCell.shift_type_id,` |
| `backend/day/queries/schedule.py:287` | draft_cell | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleDraftCell.merge_mark,` |
| `backend/day/queries/schedule.py:288` | draft_cell | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleDraftCell.merge_version_id,` |
| `backend/day/queries/schedule.py:289` | draft_cell | 읽기 | draft_cells | 작업본 칸 읽기 | `).where(ScheduleDraftCell.schedule_draft_id == draft_id)` |
| `backend/day/queries/schedule.py:295` | version | 참조 | draft_cells | 작업본 칸 읽기 | `ScheduleVersionId(version) if version is not None else None,` |
| `backend/day/queries/schedule.py:302` | draft | 참조 | draft_bases | 병합 기준 읽기 | `session: AsyncSession, draft_id: ScheduleDraftId` |
| `backend/day/queries/schedule.py:303` | version | 참조 | draft_bases | 병합 기준 읽기 | `) -> dict[StaffTeam, ScheduleVersionId]:` |
| `backend/day/queries/schedule.py:305` | draft_base · version | 읽기 | draft_bases | 병합 기준 읽기 | `select(ScheduleDraftBase.team, ScheduleDraftBase.schedule_version_id).where(` |
| `backend/day/queries/schedule.py:306` | draft_base | 읽기 | draft_bases | 병합 기준 읽기 | `ScheduleDraftBase.schedule_draft_id == draft_id` |
| `backend/day/queries/schedule.py:309` | version | 참조 | draft_bases | 병합 기준 읽기 | `return {team: ScheduleVersionId(vid) for team, vid in rows.all()}` |
| `backend/day/queries/schedule.py:313` | draft | 참조 | conflicts | 충돌 읽기 | `session: AsyncSession, draft_id: ScheduleDraftId` |
| `backend/day/queries/schedule.py:314` | conflict | 참조 | conflicts | 충돌 읽기 | `) -> tuple[ScheduleConflict, ...]:` |
| `backend/day/queries/schedule.py:316` | conflict | 읽기 | conflicts | 충돌 읽기 | `select(ScheduleConflict)` |
| `backend/day/queries/schedule.py:318` | draft · conflict | 읽기 | conflicts | 충돌 읽기 | `ScheduleConflict.schedule_draft_id == draft_id, ScheduleConflict.deleted_at.is_(None)` |
| `backend/day/queries/schedule.py:320` | conflict | 읽기 | conflicts | 충돌 읽기 | `.order_by(ScheduleConflict.work_date, ScheduleConflict.staff_id)` |
| `backend/day/queries/schedule.py:331` | share | 읽기 | shares | 같이 볼 팀 읽기 | `select(ScheduleShare.viewer, ScheduleShare.teams).where(` |
| `backend/day/queries/schedule.py:332` | share | 읽기 | shares | 같이 볼 팀 읽기 | `ScheduleShare.hospital_id == hospital, ScheduleShare.deleted_at.is_(None)` |
| `backend/day/routers/board_messages.py:76` | month | 참조 |  |  | `"schedule_month_confirmed",` |
| `backend/day/routers/board_messages.py:77` | conflict | 참조 |  |  | `"schedule_conflicts_open",` |
| `backend/day/routers/work_settings.py:22` | share | 정의 |  |  | `from day.schemas.schedule import ScheduleShareIn, ShiftTypeActiveIn, ShiftTypeIn, Shift…` |
| `backend/day/routers/work_settings.py:108` | share | 참조 | save_share | 근무 설정 — 같이 볼 팀 저장 | `async def save_share(body: ScheduleShareIn, view: WritableAdmin, session: Db) -> Response:` |
| `backend/day/schemas/schedule.py:15` | conflict | 정의 |  |  | `from day.enums.staff import ScheduleConflictPick, ScheduleViewer, StaffTeam, WorkShiftC…` |
| `backend/day/schemas/schedule.py:41` | conflict | 참조 | SchedulePickIn |  | `picked: ScheduleConflictPick = Field(description="고른 쪽", examples=["chief"])` |
| `backend/day/schemas/schedule.py:127` | share | 정의 | ScheduleShareIn |  | `class ScheduleShareIn(BaseModel):` |
| `backend/day/services/demo_roster.py:38` | month | 정의 |  |  | `ScheduleMonth,` |
| `backend/day/services/demo_roster.py:40` | work_day | 정의 |  |  | `StaffWorkDay,` |
| `backend/day/services/demo_roster.py:133` | work_day | 읽기 | _manual_cells | 데모 근무표(dev) | `select(StaffWorkDay.staff_id, StaffWorkDay.work_date).where(` |
| `backend/day/services/demo_roster.py:134` | work_day | 읽기 | _manual_cells | 데모 근무표(dev) | `StaffWorkDay.hospital_id == hospital_id,` |
| `backend/day/services/demo_roster.py:135` | work_day | 읽기 | _manual_cells | 데모 근무표(dev) | `StaffWorkDay.source == StaffWorkSource.MANUAL,` |
| `backend/day/services/demo_roster.py:136` | work_day | 읽기 | _manual_cells | 데모 근무표(dev) | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/day/services/demo_roster.py:137` | work_day | 읽기 | _manual_cells | 데모 근무표(dev) | `StaffWorkDay.work_date.between(first, last),` |
| `backend/day/services/demo_roster.py:145` | work_day | 읽기 | _import_scope | 데모 근무표(dev) | `StaffWorkDay.hospital_id == hospital_id,` |
| `backend/day/services/demo_roster.py:146` | work_day | 읽기 | _import_scope | 데모 근무표(dev) | `StaffWorkDay.source == StaffWorkSource.IMPORT,` |
| `backend/day/services/demo_roster.py:147` | work_day | 읽기 | _import_scope | 데모 근무표(dev) | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/day/services/demo_roster.py:148` | work_day | 읽기 | _import_scope | 데모 근무표(dev) | `StaffWorkDay.work_date.between(first, last),` |
| `backend/day/services/demo_roster.py:172` | month | 참조 | import_roster | 데모 근무표(dev) | `.select_from(ScheduleMonth)` |
| `backend/day/services/demo_roster.py:174` | month | 읽기 | import_roster | 데모 근무표(dev) | `ScheduleMonth.hospital_id == options.hospital_id,` |
| `backend/day/services/demo_roster.py:175` | month | 읽기 | import_roster | 데모 근무표(dev) | `ScheduleMonth.month == first,` |
| `backend/day/services/demo_roster.py:176` | month | 읽기 | import_roster | 데모 근무표(dev) | `ScheduleMonth.deleted_at.is_(None),` |
| `backend/day/services/demo_roster.py:201` | work_day | 참조 | import_roster | 데모 근무표(dev) | `.select_from(StaffWorkDay)` |
| `backend/day/services/demo_roster.py:222` | work_day | 쓰기 | import_roster | 데모 근무표(dev) | `update(StaffWorkDay)` |
| `backend/day/services/demo_roster.py:227` | work_day | 쓰기 | import_roster | 데모 근무표(dev) | `StaffWorkDay(` |
| `backend/day/services/schedule_confirm.py:1` | work_day | 정의 |  |  | `"""확정본 쓰기(DAY-SPEC-013 §3 「확정 → staff_work_day」) — 총괄 [확정] · 조회 [저장] · 12월` |
| `backend/day/services/schedule_confirm.py:6` | work_day | 참조 |  |  | `2. `staff_work_day` 를 확정본으로 맞춘다 — 첫 확정 = 그 달 살아 있는 행 전부 교체 · 그 뒤 = 다른` |
| `backend/day/services/schedule_confirm.py:21` | month · version | 정의 |  |  | `from day.enums.staff import ScheduleMonthStatus, ScheduleVersionKind, StaffWorkSource` |
| `backend/day/services/schedule_confirm.py:25` | month | 정의 |  |  | `ScheduleMonth,` |
| `backend/day/services/schedule_confirm.py:26` | version | 정의 |  |  | `ScheduleVersion,` |
| `backend/day/services/schedule_confirm.py:27` | version_cell | 정의 |  |  | `ScheduleVersionCell,` |
| `backend/day/services/schedule_confirm.py:28` | work_day | 정의 |  |  | `StaffWorkDay,` |
| `backend/day/services/schedule_confirm.py:99` | work_day | 읽기 | _existing | 확정 → 근무표 차이 | `select(StaffWorkDay).where(` |
| `backend/day/services/schedule_confirm.py:100` | work_day | 읽기 | _existing | 확정 → 근무표 차이 | `StaffWorkDay.hospital_id == hospital,` |
| `backend/day/services/schedule_confirm.py:101` | work_day | 읽기 | _existing | 확정 → 근무표 차이 | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/day/services/schedule_confirm.py:102` | work_day | 읽기 | _existing | 확정 → 근무표 차이 | `StaffWorkDay.work_date.between(month, last),` |
| `backend/day/services/schedule_confirm.py:120` | month | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `month_row: ScheduleMonth,` |
| `backend/day/services/schedule_confirm.py:127` | version | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `) -> ScheduleVersion:` |
| `backend/day/services/schedule_confirm.py:131` | version | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `number = await queries.next_number(session, month_row.id, ScheduleVersionKind.CONFIRM, …` |
| `backend/day/services/schedule_confirm.py:132` | version | 쓰기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `version = ScheduleVersion(` |
| `backend/day/services/schedule_confirm.py:134` | month | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `schedule_month_id=month_row.id,` |
| `backend/day/services/schedule_confirm.py:135` | version | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `kind=ScheduleVersionKind.CONFIRM,` |
| `backend/day/services/schedule_confirm.py:146` | version_cell | 쓰기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `ScheduleVersionCell(` |
| `backend/day/services/schedule_confirm.py:147` | version | 참조 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `schedule_version_id=version.id,` |
| `backend/day/services/schedule_confirm.py:163` | work_day | 쓰기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `update(StaffWorkDay)` |
| `backend/day/services/schedule_confirm.py:164` | work_day | 읽기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `.where(StaffWorkDay.id.in_([existing[key][0] for key in drop]))` |
| `backend/day/services/schedule_confirm.py:168` | work_day | 쓰기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `StaffWorkDay(` |
| `backend/day/services/schedule_confirm.py:183` | month | 쓰기 | write_confirmed | 총괄 [확정]·조회 [저장]·12월 변환 → 근무표 | `month_row.status = ScheduleMonthStatus.CONFIRMED` |
| `backend/day/services/schedule_convert.py:1` | work_day | 정의 |  |  | `"""12월 변환(DAY-SPEC-013 §3 「12월 변환」) — 지금 근무표(`staff_work_day` 살아 있는 행)를 확정` |
| `backend/day/services/schedule_convert.py:5` | month | 참조 |  |  | `1. `schedule_month`(그 달 · `confirmed`) · 확정 버전 v1(`staff_id` NULL = 변환 · 시각 = 실행 시각).` |
| `backend/day/services/schedule_convert.py:11` | month | 참조 |  |  | `안 씀(확인 필요) = 그 달 `schedule_month` 이미 있음 · 행 유형을 못 찾음 · 「휴무」 · 「종일」 없음.` |
| `backend/day/services/schedule_convert.py:27` | month | 정의 |  |  | `from day.enums.staff import ScheduleMonthStatus` |
| `backend/day/services/schedule_convert.py:30` | month · work_day | 정의 |  |  | `from day.models import Hospital, ScheduleMonth, StaffWorkDay` |
| `backend/day/services/schedule_convert.py:62` | work_day | 읽기 | convert | 12월 변환(runtime) | `select(StaffWorkDay).where(` |
| `backend/day/services/schedule_convert.py:63` | work_day | 읽기 | convert | 12월 변환(runtime) | `StaffWorkDay.hospital_id == hospital,` |
| `backend/day/services/schedule_convert.py:64` | work_day | 읽기 | convert | 12월 변환(runtime) | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/day/services/schedule_convert.py:65` | work_day | 읽기 | convert | 12월 변환(runtime) | `StaffWorkDay.work_date.between(month, days[-1]),` |
| `backend/day/services/schedule_convert.py:118` | month | 쓰기 | convert | 12월 변환(runtime) | `month_row = ScheduleMonth(hospital_id=hospital, month=month, status=ScheduleMonthStatus…` |
| `backend/day/services/schedule_reads.py:17` | conflict | 정의 |  |  | `ScheduleConflictData,` |
| `backend/day/services/schedule_reads.py:22` | version | 정의 |  |  | `ScheduleVersionData,` |
| `backend/day/services/schedule_reads.py:29` | draft | 정의 |  |  | `ScheduleDraftScope,` |
| `backend/day/services/schedule_reads.py:31` | version | 정의 |  |  | `ScheduleVersionKind,` |
| `backend/day/services/schedule_reads.py:35` | month · version | 정의 |  |  | `from day.identifiers import ScheduleMonthId, ScheduleVersionId, StaffId, WorkShiftTypeId` |
| `backend/day/services/schedule_reads.py:36` | version · conflict | 정의 |  |  | `from day.models import ScheduleConflict, ScheduleVersion` |
| `backend/day/services/schedule_reads.py:75` | version | 참조 | _version | 화면 버전 칩 | `def _version(row: ScheduleVersion \| None) -> ScheduleVersionData \| None:` |
| `backend/day/services/schedule_reads.py:76` | version | 참조 | _version | 화면 버전 칩 | `return ScheduleVersionData(row.number, row.team, row.created_at) if row is not None els…` |
| `backend/day/services/schedule_reads.py:102` | version | 참조 | _panel |  | `version: ScheduleVersion \| None = None,` |
| `backend/day/services/schedule_reads.py:128` | version | 참조 | view_page | 조회 화면 | `await queries.latest_version(session, row.id, ScheduleVersionKind.CONFIRM) if row else …` |
| `backend/day/services/schedule_reads.py:172` | version | 참조 | register_page | 등록 화면 | `submits = await queries.versions(session, row.id, ScheduleVersionKind.SUBMIT) if row el…` |
| `backend/day/services/schedule_reads.py:173` | version | 참조 | register_page | 등록 화면 | `latest: dict[StaffTeam, ScheduleVersion] = {}` |
| `backend/day/services/schedule_reads.py:187` | draft | 참조 | register_page | 등록 화면 | `draft = await queries.draft(session, row.id, ScheduleDraftScope.TEAM, team) if row else…` |
| `backend/day/services/schedule_reads.py:240` | version | 참조 | register_page | 등록 화면 | `ScheduleVersionData(v.number, v.team, v.created_at) for v in submits if v.team is team` |
| `backend/day/services/schedule_reads.py:247` | version | 참조 | _last_merge | 등록 화면(총괄) 알림 줄 | `known: Mapping[ScheduleVersionId, ScheduleVersion],` |
| `backend/day/services/schedule_reads.py:249` | conflict | 참조 | _last_merge | 등록 화면(총괄) 알림 줄 | `conflict_rows: Iterable[ScheduleConflict],` |
| `backend/day/services/schedule_reads.py:254` | version | 참조 | _last_merge | 등록 화면(총괄) 알림 줄 | `merged \|= {c.schedule_version_id for c in conflict_list}` |
| `backend/day/services/schedule_reads.py:265` | version | 읽기 | _last_merge | 등록 화면(총괄) 알림 줄 | `1 for c in conflict_list if c.schedule_version_id == last.id and c.picked is None` |
| `backend/day/services/schedule_reads.py:270` | version · conflict | 참조 | _conflict | 등록 화면(총괄) 충돌 | `def _conflict(c: ScheduleConflict, version: ScheduleVersion) -> ScheduleConflictData:` |
| `backend/day/services/schedule_reads.py:273` | conflict | 참조 | _conflict | 등록 화면(총괄) 충돌 | `return ScheduleConflictData(` |
| `backend/day/services/schedule_reads.py:288` | month | 참조 | _chief_page | 등록 화면(총괄) | `month_id: ScheduleMonthId \| None,` |
| `backend/day/services/schedule_reads.py:292` | version | 참조 | _chief_page | 등록 화면(총괄) | `latest: dict[StaffTeam, ScheduleVersion],` |
| `backend/day/services/schedule_reads.py:293` | version | 참조 | _chief_page | 등록 화면(총괄) | `submitted_cells: dict[ScheduleVersionId, policy.CellMap],` |
| `backend/day/services/schedule_reads.py:297` | draft | 참조 | _chief_page | 등록 화면(총괄) | `await queries.draft(session, month_id, ScheduleDraftScope.CHIEF)` |
| `backend/day/services/schedule_reads.py:303` | conflict | 참조 | _chief_page | 등록 화면(총괄) | `conflicts: tuple[ScheduleConflictData, ...] = ()` |
| `backend/day/services/schedule_reads.py:318` | version | 참조 | _chief_page | 등록 화면(총괄) | `wanted = set(base_ids.values()) \| {c.schedule_version_id for c in conflict_rows}` |
| `backend/day/services/schedule_reads.py:325` | version | 참조 | _chief_page | 등록 화면(총괄) | `conflicts = tuple(_conflict(c, known[c.schedule_version_id]) for c in conflict_rows)` |
| `backend/day/services/schedule_settings.py:35` | share | 정의 |  |  | `from day.models import EventLog, ScheduleShare, WorkShiftType` |
| `backend/day/services/schedule_settings.py:139` | share | 읽기 | save_share | 근무 설정 — 같이 볼 팀 저장 | `select(ScheduleShare)` |
| `backend/day/services/schedule_settings.py:141` | share | 읽기 | save_share | 근무 설정 — 같이 볼 팀 저장 | `ScheduleShare.hospital_id == hospital,` |
| `backend/day/services/schedule_settings.py:142` | share | 읽기 | save_share | 근무 설정 — 같이 볼 팀 저장 | `ScheduleShare.viewer == viewer,` |
| `backend/day/services/schedule_settings.py:143` | share | 읽기 | save_share | 근무 설정 — 같이 볼 팀 저장 | `ScheduleShare.deleted_at.is_(None),` |
| `backend/day/services/schedule_settings.py:148` | share | 쓰기 | save_share | 근무 설정 — 같이 볼 팀 저장 | `session.add(ScheduleShare(hospital_id=hospital, viewer=viewer, teams=list(chosen)))` |
| `backend/day/services/schedule_writes.py:17` | conflict | 정의 |  |  | `ScheduleConflictPick,` |
| `backend/day/services/schedule_writes.py:18` | draft | 정의 |  |  | `ScheduleDraftScope,` |
| `backend/day/services/schedule_writes.py:20` | month | 정의 |  |  | `ScheduleMonthStatus,` |
| `backend/day/services/schedule_writes.py:21` | version | 정의 |  |  | `ScheduleVersionKind,` |
| `backend/day/services/schedule_writes.py:26` | conflict | 정의 |  |  | `ScheduleConflictsOpen,` |
| `backend/day/services/schedule_writes.py:27` | month | 정의 |  |  | `ScheduleMonthConfirmed,` |
| `backend/day/services/schedule_writes.py:31` | version | 정의 |  |  | `from day.identifiers import HospitalId, ScheduleVersionId, StaffId, WorkShiftTypeId` |
| `backend/day/services/schedule_writes.py:33` | conflict | 정의 |  |  | `ScheduleConflict,` |
| `backend/day/services/schedule_writes.py:34` | draft | 정의 |  |  | `ScheduleDraft,` |
| `backend/day/services/schedule_writes.py:35` | draft_base | 정의 |  |  | `ScheduleDraftBase,` |
| `backend/day/services/schedule_writes.py:36` | draft_cell | 정의 |  |  | `ScheduleDraftCell,` |
| `backend/day/services/schedule_writes.py:37` | month | 정의 |  |  | `ScheduleMonth,` |
| `backend/day/services/schedule_writes.py:38` | version | 정의 |  |  | `ScheduleVersion,` |
| `backend/day/services/schedule_writes.py:39` | version_cell | 정의 |  |  | `ScheduleVersionCell,` |
| `backend/day/services/schedule_writes.py:46` | conflict | 참조 |  |  | `type Picks = Mapping[policy.CellKey, ScheduleConflictPick]` |
| `backend/day/services/schedule_writes.py:57` | month | 참조 | _no_new_inactive | 등록·조회 쓰기 — 비활성 새 칸 422 | `row: ScheduleMonth \| None,` |
| `backend/day/services/schedule_writes.py:61` | draft | 참조 | _no_new_inactive | 등록·조회 쓰기 — 비활성 새 칸 422 | `drafts: Iterable[ScheduleDraft \| None],` |
| `backend/day/services/schedule_writes.py:81` | version | 참조 | _no_new_inactive | 등록·조회 쓰기 — 비활성 새 칸 422 | `confirmed = await queries.latest_version(session, row.id, ScheduleVersionKind.CONFIRM)` |
| `backend/day/services/schedule_writes.py:98` | month | 참조 | _month | 등록 쓰기 — 달 확정 409 · 달 만들기 | `) -> ScheduleMonth \| None:` |
| `backend/day/services/schedule_writes.py:101` | month | 참조 | _month | 등록 쓰기 — 달 확정 409 · 달 만들기 | `if row is not None and row.status is ScheduleMonthStatus.CONFIRMED:` |
| `backend/day/services/schedule_writes.py:102` | month | 참조 | _month | 등록 쓰기 — 달 확정 409 · 달 만들기 | `raise ScheduleMonthConfirmed(detail="schedule month already confirmed")` |
| `backend/day/services/schedule_writes.py:104` | month | 쓰기 | _month | 등록 쓰기 — 달 확정 409 · 달 만들기 | `row = ScheduleMonth(hospital_id=hospital, month=month, status=ScheduleMonthStatus.OPEN)` |
| `backend/day/services/schedule_writes.py:110` | draft | 참조 | _replace_cells | 팀·총괄 작업본 저장 | `def _replace_cells(session: AsyncSession, draft: ScheduleDraft, cells: policy.CellMap) …` |
| `backend/day/services/schedule_writes.py:112` | draft_cell | 쓰기 | _replace_cells | 팀·총괄 작업본 저장 | `ScheduleDraftCell(` |
| `backend/day/services/schedule_writes.py:113` | draft | 참조 | _replace_cells | 팀·총괄 작업본 저장 | `schedule_draft_id=draft.id, staff_id=staff, work_date=day, shift_type_id=shift` |
| `backend/day/services/schedule_writes.py:119` | draft | 참조 | _clear_cells | 팀·총괄 작업본 저장 | `async def _clear_cells(session: AsyncSession, draft: ScheduleDraft) -> None:` |
| `backend/day/services/schedule_writes.py:121` | draft_cell | 쓰기 | _clear_cells | 팀·총괄 작업본 저장 | `delete(ScheduleDraftCell).where(ScheduleDraftCell.schedule_draft_id == draft.id)` |
| `backend/day/services/schedule_writes.py:146` | draft | 참조 | save_team_draft | 팀 [임시저장] | `draft = await queries.draft(session, row.id, ScheduleDraftScope.TEAM, team, lock=True)` |
| `backend/day/services/schedule_writes.py:151` | draft | 쓰기 | save_team_draft | 팀 [임시저장] | `draft = ScheduleDraft(` |
| `backend/day/services/schedule_writes.py:153` | month | 참조 | save_team_draft | 팀 [임시저장] | `schedule_month_id=row.id,` |
| `backend/day/services/schedule_writes.py:154` | draft | 참조 | save_team_draft | 팀 [임시저장] | `scope=ScheduleDraftScope.TEAM,` |
| `backend/day/services/schedule_writes.py:173` | month | 참조 | _new_version | 팀 [확정 제출] | `row: ScheduleMonth,` |
| `backend/day/services/schedule_writes.py:179` | version | 참조 | _new_version | 팀 [확정 제출] | `) -> ScheduleVersion:` |
| `backend/day/services/schedule_writes.py:180` | version | 참조 | _new_version | 팀 [확정 제출] | `number = await queries.next_number(session, row.id, ScheduleVersionKind.SUBMIT, team)` |
| `backend/day/services/schedule_writes.py:181` | version | 쓰기 | _new_version | 팀 [확정 제출] | `version = ScheduleVersion(` |
| `backend/day/services/schedule_writes.py:183` | month | 참조 | _new_version | 팀 [확정 제출] | `schedule_month_id=row.id,` |
| `backend/day/services/schedule_writes.py:184` | version | 참조 | _new_version | 팀 [확정 제출] | `kind=ScheduleVersionKind.SUBMIT,` |
| `backend/day/services/schedule_writes.py:194` | version_cell | 쓰기 | _new_version | 팀 [확정 제출] | `ScheduleVersionCell(` |
| `backend/day/services/schedule_writes.py:195` | version | 참조 | _new_version | 팀 [확정 제출] | `schedule_version_id=version.id,` |
| `backend/day/services/schedule_writes.py:210` | month | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `row: ScheduleMonth,` |
| `backend/day/services/schedule_writes.py:212` | version | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `version: ScheduleVersion,` |
| `backend/day/services/schedule_writes.py:217` | draft | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `draft = await queries.draft(session, row.id, ScheduleDraftScope.CHIEF, lock=True)` |
| `backend/day/services/schedule_writes.py:231` | draft_cell | 쓰기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftCell(` |
| `backend/day/services/schedule_writes.py:232` | draft | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `schedule_draft_id=draft.id, staff_id=staff, work_date=day, shift_type_id=value` |
| `backend/day/services/schedule_writes.py:237` | draft_cell | 쓰기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `update(ScheduleDraftCell)` |
| `backend/day/services/schedule_writes.py:239` | draft_cell | 읽기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftCell.schedule_draft_id == draft.id,` |
| `backend/day/services/schedule_writes.py:240` | draft_cell | 읽기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftCell.staff_id == staff,` |
| `backend/day/services/schedule_writes.py:241` | draft_cell | 읽기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftCell.work_date == day,` |
| `backend/day/services/schedule_writes.py:261` | conflict | 쓰기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleConflict(` |
| `backend/day/services/schedule_writes.py:262` | draft | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `schedule_draft_id=draft.id,` |
| `backend/day/services/schedule_writes.py:265` | version | 참조 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `schedule_version_id=version.id,` |
| `backend/day/services/schedule_writes.py:274` | draft_base | 쓰기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `delete(ScheduleDraftBase).where(` |
| `backend/day/services/schedule_writes.py:275` | draft_base | 읽기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftBase.schedule_draft_id == draft.id, ScheduleDraftBase.team == team` |
| `backend/day/services/schedule_writes.py:279` | draft_base · version | 쓰기 | _merge_into_chief | 팀 [확정 제출] → 3방향 병합 | `ScheduleDraftBase(schedule_draft_id=draft.id, team=team, schedule_version_id=version.id)` |
| `backend/day/services/schedule_writes.py:305` | version | 참조 | submit_team | 팀 [확정 제출] | `latest = await queries.latest_version(session, row.id, ScheduleVersionKind.SUBMIT, team)` |
| `backend/day/services/schedule_writes.py:308` | draft | 참조 | submit_team | 팀 [확정 제출] | `working = await queries.draft(session, row.id, ScheduleDraftScope.TEAM, team)` |
| `backend/day/services/schedule_writes.py:311` | draft | 참조 | submit_team | 팀 [확정 제출] | `draft = await queries.draft(session, row.id, ScheduleDraftScope.TEAM, team, lock=True)` |
| `backend/day/services/schedule_writes.py:328` | month | 참조 | _latest_numbers | 총괄 — 팀 최신 제출 | `session: AsyncSession, row: ScheduleMonth \| None` |
| `backend/day/services/schedule_writes.py:329` | version | 참조 | _latest_numbers | 총괄 — 팀 최신 제출 | `) -> dict[StaffTeam, ScheduleVersion]:` |
| `backend/day/services/schedule_writes.py:330` | version | 참조 | _latest_numbers | 총괄 — 팀 최신 제출 | `latest: dict[StaffTeam, ScheduleVersion] = {}` |
| `backend/day/services/schedule_writes.py:333` | version | 참조 | _latest_numbers | 총괄 — 팀 최신 제출 | `for version in await queries.versions(session, row.id, ScheduleVersionKind.SUBMIT):` |
| `backend/day/services/schedule_writes.py:340` | version | 참조 | _check_bases | 총괄 첫 초안 stale | `bases: Mapping[StaffTeam, int \| None], latest: Mapping[StaffTeam, ScheduleVersion]` |
| `backend/day/services/schedule_writes.py:351` | month · draft | 참조 | _chief_kept | 총괄 — 몸통 밖 팀 값 | `session: AsyncSession, row: ScheduleMonth, draft: ScheduleDraft \| None` |
| `backend/day/services/schedule_writes.py:376` | month · draft | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `) -> tuple[ScheduleMonth, ScheduleDraft, policy.CellMap, dict[WorkShiftTypeId, ShiftTyp…` |
| `backend/day/services/schedule_writes.py:388` | draft | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `draft = await queries.draft(session, row.id, ScheduleDraftScope.CHIEF, lock=True)` |
| `backend/day/services/schedule_writes.py:396` | version | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `marks: dict[policy.CellKey, tuple[ScheduleMergeMark \| None, ScheduleVersionId \| None]…` |
| `backend/day/services/schedule_writes.py:400` | draft | 쓰기 | _stage_chief | 총괄 [임시저장]·[확정] | `draft = ScheduleDraft(` |
| `backend/day/services/schedule_writes.py:402` | month | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `schedule_month_id=row.id,` |
| `backend/day/services/schedule_writes.py:403` | draft | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `scope=ScheduleDraftScope.CHIEF,` |
| `backend/day/services/schedule_writes.py:411` | draft_base · version | 쓰기 | _stage_chief | 총괄 [임시저장]·[확정] | `ScheduleDraftBase(schedule_draft_id=draft.id, team=team, schedule_version_id=version.id)` |
| `backend/day/services/schedule_writes.py:425` | draft_cell | 쓰기 | _stage_chief | 총괄 [임시저장]·[확정] | `ScheduleDraftCell(` |
| `backend/day/services/schedule_writes.py:426` | draft | 참조 | _stage_chief | 총괄 [임시저장]·[확정] | `schedule_draft_id=draft.id,` |
| `backend/day/services/schedule_writes.py:483` | conflict | 참조 | confirm | 총괄 [확정] | `raise ScheduleConflictsOpen(detail="schedule conflicts left")` |
| `backend/day/services/schedule_writes.py:487` | draft | 쓰기 | confirm | 총괄 [확정] | `update(ScheduleDraft)` |
| `backend/day/services/schedule_writes.py:488` | month · draft | 읽기 | confirm | 총괄 [확정] | `.where(ScheduleDraft.schedule_month_id == row.id, ScheduleDraft.deleted_at.is_(None))` |
| `backend/day/services/schedule_writes.py:492` | conflict | 쓰기 | confirm | 총괄 [확정] | `update(ScheduleConflict)` |
| `backend/day/services/schedule_writes.py:494` | draft · conflict | 읽기 | confirm | 총괄 [확정] | `ScheduleConflict.schedule_draft_id == draft.id, ScheduleConflict.deleted_at.is_(None)` |
| `backend/day/services/schedule_writes.py:522` | version | 참조 | save_confirmed | 조회 [수정]→[저장] | `await queries.latest_version(session, row.id, ScheduleVersionKind.CONFIRM) if row else …` |
| `backend/day/web_errors.py:43` | conflict | 정의 |  |  | `ScheduleConflictsOpen,` |
| `backend/day/web_errors.py:44` | month | 정의 |  |  | `ScheduleMonthConfirmed,` |
| `backend/day/web_errors.py:243` | month | 참조 | handlers |  | `ScheduleMonthConfirmed: board_error_handler,` |
| `backend/day/web_errors.py:244` | conflict | 참조 | handlers |  | `ScheduleConflictsOpen: board_error_handler,` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:9` | work_day | 참조 |  | migration | `- 새 표 `staff_work_day`(직원 × 날짜 한 칸 · 유형 이름 · 시각 스냅샷 · 살아 있는 (병원, 직원, 날짜)` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:15` | work_day | 참조 |  | migration | `Revision ID: 0047_staff_work_day` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:26` | work_day | 참조 |  | migration | `revision: str = "0047_staff_work_day"` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:40` | work_day | 참조 |  | migration | `DAY_UNIQUE = "uq_staff_work_day_hospital_id_staff_id_work_date"` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:89` | work_day | 참조 | upgrade | migration | `"staff_work_day",` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:108` | work_day | 참조 | upgrade | migration | `"staff_work_day",` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:125` | work_day | 쓰기 | downgrade | migration | `op.drop_index(DAY_UNIQUE, table_name="staff_work_day")` |
| `backend/migrations/versions/20261209_0047_staff_work_day.py:126` | work_day | 쓰기 | downgrade | migration | `op.drop_table("staff_work_day")` |
| `backend/migrations/versions/20261210_0049_staff_roster_charty_merge.py:4` | work_day | 참조 |  | migration | `Revises: 0047_staff_work_day, 0048_consultation_doctor_calls` |
| `backend/migrations/versions/20261210_0049_staff_roster_charty_merge.py:11` | work_day | 참조 |  | migration | `"0047_staff_work_day",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:43` | month | 참조 | _enum | migration | `MONTH_STATUS = _enum("schedule_month_status", "open", "confirmed")` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:44` | version | 참조 | _enum | migration | `VERSION_KIND = _enum("schedule_version_kind", "submit", "confirm")` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:45` | draft | 참조 | _enum | migration | `DRAFT_SCOPE = _enum("schedule_draft_scope", "team", "chief")` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:47` | conflict | 참조 | _enum | migration | `PICK = _enum("schedule_conflict_pick", "chief", "team")` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:200` | month | 참조 | upgrade | migration | `"schedule_month",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:206` | month | 참조 | upgrade | migration | `sa.CheckConstraint("extract(day from month) = 1", name="ck_schedule_month_first_day"),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:209` | month | 참조 | upgrade | migration | `"uq_schedule_month_hospital_id_month",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:210` | month | 참조 | upgrade | migration | `"schedule_month",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:216` | version | 참조 | upgrade | migration | `"schedule_version",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:219` | month | 참조 | upgrade | migration | `_fk("schedule_month_id", "schedule_month.id", nullable=False),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:227` | version | 참조 | upgrade | migration | `name="ck_schedule_version_kind_team",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:229` | version | 참조 | upgrade | migration | `sa.CheckConstraint("number >= 1", name="ck_schedule_version_number"),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:232` | version | 참조 | upgrade | migration | `"uq_schedule_version_submit_number",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:233` | version | 참조 | upgrade | migration | `"schedule_version",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:234` | month | 참조 | upgrade | migration | `["schedule_month_id", "team", "number"],` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:239` | version | 참조 | upgrade | migration | `"uq_schedule_version_confirm_number",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:240` | version | 참조 | upgrade | migration | `"schedule_version",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:241` | month | 참조 | upgrade | migration | `["schedule_month_id", "number"],` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:246` | version_cell | 참조 | upgrade | migration | `"schedule_version_cell",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:247` | version | 참조 | upgrade | migration | `_fk("schedule_version_id", "schedule_version.id", nullable=False, primary_key=True),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:257` | draft | 참조 | upgrade | migration | `"schedule_draft",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:260` | month | 참조 | upgrade | migration | `_fk("schedule_month_id", "schedule_month.id", nullable=False),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:268` | draft | 참조 | upgrade | migration | `name="ck_schedule_draft_scope_team",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:272` | draft | 참조 | upgrade | migration | `"uq_schedule_draft_team",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:273` | draft | 참조 | upgrade | migration | `"schedule_draft",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:274` | month | 참조 | upgrade | migration | `["schedule_month_id", "team"],` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:279` | draft | 참조 | upgrade | migration | `"uq_schedule_draft_chief",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:280` | draft | 참조 | upgrade | migration | `"schedule_draft",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:281` | month | 참조 | upgrade | migration | `["schedule_month_id"],` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:286` | draft_cell | 참조 | upgrade | migration | `"schedule_draft_cell",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:287` | draft | 참조 | upgrade | migration | `_fk("schedule_draft_id", "schedule_draft.id", nullable=False, primary_key=True),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:292` | version | 참조 | upgrade | migration | `_fk("merge_version_id", "schedule_version.id", nullable=True),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:296` | draft_cell | 참조 | upgrade | migration | `name="ck_schedule_draft_cell_merge_version",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:300` | draft_base | 참조 | upgrade | migration | `"schedule_draft_base",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:301` | draft | 참조 | upgrade | migration | `_fk("schedule_draft_id", "schedule_draft.id", nullable=False, primary_key=True),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:303` | version | 참조 | upgrade | migration | `_fk("schedule_version_id", "schedule_version.id", nullable=False),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:305` | draft_base | 참조 | upgrade | migration | `sa.CheckConstraint("team <> 'doctor'", name="ck_schedule_draft_base_team"),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:308` | conflict | 참조 | upgrade | migration | `"schedule_conflict",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:310` | draft | 참조 | upgrade | migration | `_fk("schedule_draft_id", "schedule_draft.id", nullable=False),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:313` | version | 참조 | upgrade | migration | `_fk("schedule_version_id", "schedule_version.id", nullable=False),` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:321` | draft · conflict | 참조 | upgrade | migration | `"uq_schedule_conflict_schedule_draft_id_staff_id_work_date",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:322` | conflict | 참조 | upgrade | migration | `"schedule_conflict",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:323` | draft | 참조 | upgrade | migration | `["schedule_draft_id", "staff_id", "work_date"],` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:328` | share | 참조 | upgrade | migration | `"schedule_share",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:336` | share | 참조 | upgrade | migration | `"uq_schedule_share_hospital_id_viewer",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:337` | share | 참조 | upgrade | migration | `"schedule_share",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:361` | share | 참조 | downgrade | migration | `"schedule_share",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:362` | conflict | 참조 | downgrade | migration | `"schedule_conflict",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:363` | draft_base | 참조 | downgrade | migration | `"schedule_draft_base",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:364` | draft_cell | 참조 | downgrade | migration | `"schedule_draft_cell",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:365` | draft | 참조 | downgrade | migration | `"schedule_draft",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:366` | version_cell | 참조 | downgrade | migration | `"schedule_version_cell",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:367` | version | 참조 | downgrade | migration | `"schedule_version",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:368` | month | 참조 | downgrade | migration | `"schedule_month",` |
| `backend/migrations/versions/20261211_0050_staff_schedule.py:374` | work_day | 참조 | downgrade | migration | `"staff_work_day",` |
| `backend/tests/day/constraint_request_rows.py:24` | work_day | 정의 |  | 시험 | `StaffWorkDay,` |
| `backend/tests/day/constraint_request_rows.py:172` | work_day | 참조 | staff_work_day | 시험 | `async def staff_work_day(s: AsyncSession) -> tuple[object, object]:` |
| `backend/tests/day/constraint_request_rows.py:177` | work_day | 쓰기 | staff_work_day | 시험 | `StaffWorkDay(` |
| `backend/tests/day/constraint_schedule_rows.py:11` | draft | 정의 |  | 시험 | `ScheduleDraftScope,` |
| `backend/tests/day/constraint_schedule_rows.py:12` | month | 정의 |  | 시험 | `ScheduleMonthStatus,` |
| `backend/tests/day/constraint_schedule_rows.py:13` | version | 정의 |  | 시험 | `ScheduleVersionKind,` |
| `backend/tests/day/constraint_schedule_rows.py:24` | conflict | 정의 |  | 시험 | `ScheduleConflict,` |
| `backend/tests/day/constraint_schedule_rows.py:25` | draft | 정의 |  | 시험 | `ScheduleDraft,` |
| `backend/tests/day/constraint_schedule_rows.py:26` | month | 정의 |  | 시험 | `ScheduleMonth,` |
| `backend/tests/day/constraint_schedule_rows.py:27` | share | 정의 |  | 시험 | `ScheduleShare,` |
| `backend/tests/day/constraint_schedule_rows.py:28` | version | 정의 |  | 시험 | `ScheduleVersion,` |
| `backend/tests/day/constraint_schedule_rows.py:37` | month | 참조 | _month | 시험 | `async def _month(s: AsyncSession) -> ScheduleMonth:` |
| `backend/tests/day/constraint_schedule_rows.py:40` | month | 쓰기 | _month | 시험 | `s, ScheduleMonth(hospital_id=h.id, month=JAN, status=ScheduleMonthStatus.OPEN)` |
| `backend/tests/day/constraint_schedule_rows.py:44` | month | 참조 | schedule_month | 시험 | `async def schedule_month(s: AsyncSession) -> tuple[object, object]:` |
| `backend/tests/day/constraint_schedule_rows.py:48` | month | 쓰기 | schedule_month | 시험 | `ScheduleMonth(hospital_id=h.id, month=JAN, status=status)` |
| `backend/tests/day/constraint_schedule_rows.py:49` | month | 참조 | schedule_month | 시험 | `for status in (ScheduleMonthStatus.OPEN, ScheduleMonthStatus.CONFIRMED)` |
| `backend/tests/day/constraint_schedule_rows.py:55` | month · version | 참조 | _version | 시험 | `m: ScheduleMonth, kind: ScheduleVersionKind, team: StaffTeam \| None` |
| `backend/tests/day/constraint_schedule_rows.py:56` | version | 참조 | _version | 시험 | `) -> ScheduleVersion:` |
| `backend/tests/day/constraint_schedule_rows.py:57` | version | 쓰기 | _version | 시험 | `return ScheduleVersion(` |
| `backend/tests/day/constraint_schedule_rows.py:58` | month | 참조 | _version | 시험 | `hospital_id=m.hospital_id, schedule_month_id=m.id, kind=kind, team=team, number=1` |
| `backend/tests/day/constraint_schedule_rows.py:66` | version | 참조 | submit_number | 시험 | `_version(m, ScheduleVersionKind.SUBMIT, StaffTeam.NURSE),` |
| `backend/tests/day/constraint_schedule_rows.py:67` | version | 참조 | submit_number | 시험 | `_version(m, ScheduleVersionKind.SUBMIT, StaffTeam.NURSE),` |
| `backend/tests/day/constraint_schedule_rows.py:74` | version | 참조 | confirm_number | 시험 | `return _version(m, ScheduleVersionKind.CONFIRM, None), _version(` |
| `backend/tests/day/constraint_schedule_rows.py:75` | version | 참조 | confirm_number | 시험 | `m, ScheduleVersionKind.CONFIRM, None` |
| `backend/tests/day/constraint_schedule_rows.py:80` | month · draft | 참조 | _draft | 시험 | `s: AsyncSession, m: ScheduleMonth, scope: ScheduleDraftScope, team: StaffTeam \| None` |
| `backend/tests/day/constraint_schedule_rows.py:81` | draft | 참조 | _draft | 시험 | `) -> ScheduleDraft:` |
| `backend/tests/day/constraint_schedule_rows.py:83` | draft | 쓰기 | _draft | 시험 | `return ScheduleDraft(` |
| `backend/tests/day/constraint_schedule_rows.py:85` | month | 참조 | _draft | 시험 | `schedule_month_id=m.id,` |
| `backend/tests/day/constraint_schedule_rows.py:97` | draft | 참조 | team_draft | 시험 | `await _draft(s, m, ScheduleDraftScope.TEAM, StaffTeam.SKIN),` |
| `backend/tests/day/constraint_schedule_rows.py:98` | draft | 참조 | team_draft | 시험 | `await _draft(s, m, ScheduleDraftScope.TEAM, StaffTeam.SKIN),` |
| `backend/tests/day/constraint_schedule_rows.py:106` | draft | 참조 | chief_draft | 시험 | `await _draft(s, m, ScheduleDraftScope.CHIEF, None),` |
| `backend/tests/day/constraint_schedule_rows.py:107` | draft | 참조 | chief_draft | 시험 | `await _draft(s, m, ScheduleDraftScope.CHIEF, None),` |
| `backend/tests/day/constraint_schedule_rows.py:114` | draft | 참조 | conflict | 시험 | `d = await f.add(s, await _draft(s, m, ScheduleDraftScope.CHIEF, None))` |
| `backend/tests/day/constraint_schedule_rows.py:115` | version | 참조 | conflict | 시험 | `v = await f.add(s, _version(m, ScheduleVersionKind.SUBMIT, StaffTeam.NURSE))` |
| `backend/tests/day/constraint_schedule_rows.py:118` | conflict | 쓰기 | conflict | 시험 | `ScheduleConflict(` |
| `backend/tests/day/constraint_schedule_rows.py:119` | draft | 참조 | conflict | 시험 | `schedule_draft_id=d.id,` |
| `backend/tests/day/constraint_schedule_rows.py:122` | version | 참조 | conflict | 시험 | `schedule_version_id=v.id,` |
| `backend/tests/day/constraint_schedule_rows.py:133` | share | 쓰기 | share | 시험 | `ScheduleShare(hospital_id=h.id, viewer=ScheduleViewer.CHIEF, teams=[]) for _ in range(2)` |
| `backend/tests/day/constraint_schedule_rows.py:188` | month | 참조 | happycall_line | 시험 | `"schedule_month(hospital_id, month)": schedule_month,` |
| `backend/tests/day/constraint_schedule_rows.py:189` | month · version | 참조 | happycall_line | 시험 | `"schedule_version(schedule_month_id, team, number)": submit_number,` |
| `backend/tests/day/constraint_schedule_rows.py:190` | month · version | 참조 | happycall_line | 시험 | `"schedule_version(schedule_month_id, number)": confirm_number,` |
| `backend/tests/day/constraint_schedule_rows.py:191` | month · draft | 참조 | happycall_line | 시험 | `"schedule_draft(schedule_month_id, team)": team_draft,` |
| `backend/tests/day/constraint_schedule_rows.py:192` | month · draft | 참조 | happycall_line | 시험 | `"schedule_draft.schedule_month_id": chief_draft,` |
| `backend/tests/day/constraint_schedule_rows.py:193` | draft · conflict | 참조 | happycall_line | 시험 | `"schedule_conflict(schedule_draft_id, staff_id, work_date)": conflict,` |
| `backend/tests/day/constraint_schedule_rows.py:194` | share | 참조 | happycall_line | 시험 | `"schedule_share(hospital_id, viewer)": share,` |
| `backend/tests/day/test_column_snapshot.py:200` | month | 참조 |  | 시험 | `COLUMNS["schedule_month"] = ("id", "hospital_id", "month", "status", *_TIMES)` |
| `backend/tests/day/test_column_snapshot.py:201` | version | 참조 |  | 시험 | `COLUMNS["schedule_version"] = (` |
| `backend/tests/day/test_column_snapshot.py:202` | month | 참조 |  | 시험 | `"id", "hospital_id", "schedule_month_id", "kind", "team", "number", "staff_id", *_TIMES,` |
| `backend/tests/day/test_column_snapshot.py:204` | version_cell | 참조 |  | 시험 | `COLUMNS["schedule_version_cell"] = (` |
| `backend/tests/day/test_column_snapshot.py:205` | version | 참조 |  | 시험 | `"schedule_version_id", "staff_id", "work_date", "shift_type_id", "shift_name", "start_t…` |
| `backend/tests/day/test_column_snapshot.py:208` | draft | 참조 |  | 시험 | `COLUMNS["schedule_draft"] = (` |
| `backend/tests/day/test_column_snapshot.py:209` | month | 참조 |  | 시험 | `"id", "hospital_id", "schedule_month_id", "scope", "team", "revision", "saved_by_staff_…` |
| `backend/tests/day/test_column_snapshot.py:212` | draft_cell | 참조 |  | 시험 | `COLUMNS["schedule_draft_cell"] = (` |
| `backend/tests/day/test_column_snapshot.py:213` | draft | 참조 |  | 시험 | `"schedule_draft_id", "staff_id", "work_date", "shift_type_id", "merge_mark",` |
| `backend/tests/day/test_column_snapshot.py:216` | draft_base · version | 참조 |  | 시험 | `COLUMNS["schedule_draft_base"] = ("schedule_draft_id", "team", "schedule_version_id", *…` |
| `backend/tests/day/test_column_snapshot.py:217` | conflict | 참조 |  | 시험 | `COLUMNS["schedule_conflict"] = (` |
| `backend/tests/day/test_column_snapshot.py:218` | version · draft | 참조 |  | 시험 | `"id", "schedule_draft_id", "staff_id", "work_date", "schedule_version_id",` |
| `backend/tests/day/test_column_snapshot.py:221` | share | 참조 |  | 시험 | `COLUMNS["schedule_share"] = ("id", "hospital_id", "viewer", "teams", *_TIMES)` |
| `backend/tests/day/test_column_snapshot.py:234` | work_day | 참조 |  | 시험 | `COLUMNS["staff_work_day"] = (` |
| `backend/tests/day/test_constraints.py:587` | work_day | 참조 | row | 시험 | `"staff_work_day(hospital_id, staff_id, work_date)": request_rows.staff_work_day,` |
| `backend/tests/day/test_demo_roster_db.py:18` | work_day | 정의 |  | 시험 | `from day.models import CrmConnection, ExternalRef, StaffWorkDay, WorkShiftType` |
| `backend/tests/day/test_demo_roster_db.py:76` | work_day | 읽기 | test_옛_직접_입력_없는_병원도_시각_note_는_지운_직접_입력_유형으로_쓴다 | 시험 | `select(StaffWorkDay).where(` |
| `backend/tests/day/test_demo_roster_db.py:77` | work_day | 읽기 | test_옛_직접_입력_없는_병원도_시각_note_는_지운_직접_입력_유형으로_쓴다 | 시험 | `StaffWorkDay.hospital_id == hospital, StaffWorkDay.deleted_at.is_(None)` |
| `backend/tests/day/test_demo_roster_rules.py:40` | work_day | 참조 | test_기본_행_8개는_0047_얼린_값에서_0050_이_바꾼_값과_같다 | 시험 | `old = _migration("20261209_0047_staff_work_day.py")` |
| `backend/tests/day/test_hospital_board_db.py:22` | work_day | 정의 |  | 시험 | `from day.models import Consultation, EventLog, Room, RoomType, StaffAway, StaffWorkDay` |
| `backend/tests/day/test_hospital_board_db.py:221` | work_day | 참조 | cell | 시험 | `def cell(staff: StaffId, when: date, kind: StaffWorkKind, at: HospitalId) -> StaffWorkDay:` |
| `backend/tests/day/test_hospital_board_db.py:222` | work_day | 쓰기 | cell | 시험 | `return StaffWorkDay(` |
| `backend/tests/day/test_models.py:94` | work_day | 참조 |  | 시험 | `ROSTER_TABLES = {"work_shift_type", "staff_work_day"}` |
| `backend/tests/day/test_models.py:97` | month | 참조 |  | 시험 | `"schedule_month",` |
| `backend/tests/day/test_models.py:98` | version | 참조 |  | 시험 | `"schedule_version",` |
| `backend/tests/day/test_models.py:99` | version_cell | 참조 |  | 시험 | `"schedule_version_cell",` |
| `backend/tests/day/test_models.py:100` | draft | 참조 |  | 시험 | `"schedule_draft",` |
| `backend/tests/day/test_models.py:101` | draft_cell | 참조 |  | 시험 | `"schedule_draft_cell",` |
| `backend/tests/day/test_models.py:102` | draft_base | 참조 |  | 시험 | `"schedule_draft_base",` |
| `backend/tests/day/test_models.py:103` | conflict | 참조 |  | 시험 | `"schedule_conflict",` |
| `backend/tests/day/test_models.py:104` | share | 참조 |  | 시험 | `"schedule_share",` |
| `backend/tests/day/test_models.py:115` | draft_cell · draft_base | 참조 |  | 시험 | `NO_SOFT_DELETE = {"schedule_draft_cell", "schedule_draft_base", "happycall_line_task"}` |
| `backend/tests/day/test_schedule_db.py:4` | work_day | 참조 |  | 시험 | `확정 → `staff_work_day`(빈 칸 = 「종일」 work · 쉼 = 유형 kind · source schedule) · 원내 현황 출근 =` |
| `backend/tests/day/test_schedule_db.py:22` | conflict | 정의 |  | 시험 | `ScheduleConflictPick,` |
| `backend/tests/day/test_schedule_db.py:23` | month | 정의 |  | 시험 | `ScheduleMonthStatus,` |
| `backend/tests/day/test_schedule_db.py:31` | conflict | 정의 |  | 시험 | `ScheduleConflictsOpen,` |
| `backend/tests/day/test_schedule_db.py:32` | month | 정의 |  | 시험 | `ScheduleMonthConfirmed,` |
| `backend/tests/day/test_schedule_db.py:36` | month · work_day | 정의 |  | 시험 | `from day.models import JobRolePermission, ScheduleMonth, Staff, StaffWorkDay` |
| `backend/tests/day/test_schedule_db.py:152` | conflict | 참조 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `with pytest.raises(ScheduleConflictsOpen):` |
| `backend/tests/day/test_schedule_db.py:156` | conflict | 참조 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `picks = {(w.nurse, date(2027, 1, 2)): ScheduleConflictPick.CHIEF}` |
| `backend/tests/day/test_schedule_db.py:164` | work_day | 읽기 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `select(StaffWorkDay).where(` |
| `backend/tests/day/test_schedule_db.py:165` | work_day | 읽기 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `StaffWorkDay.hospital_id == w.hospital, StaffWorkDay.deleted_at.is_(None)` |
| `backend/tests/day/test_schedule_db.py:180` | month | 참조 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `with pytest.raises(ScheduleMonthConfirmed):` |
| `backend/tests/day/test_schedule_db.py:199` | work_day | 읽기 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `select(StaffWorkDay)` |
| `backend/tests/day/test_schedule_db.py:200` | work_day | 읽기 | test_팀_제출_총괄_병합_충돌_확정_근무일 | 시험 | `.where(StaffWorkDay.hospital_id == w.hospital, StaffWorkDay.deleted_at.is_(None))` |
| `backend/tests/day/test_schedule_db.py:237` | work_day | 쓰기 | test_12월_변환_dry_run_수 | 시험 | `StaffWorkDay(` |
| `backend/tests/day/test_schedule_db.py:251` | work_day | 쓰기 | test_12월_변환_dry_run_수 | 시험 | `StaffWorkDay(` |
| `backend/tests/day/test_schedule_db.py:275` | month | 읽기 | test_12월_변환_dry_run_수 | 시험 | `select(ScheduleMonth).where(ScheduleMonth.hospital_id == w.hospital)` |
| `backend/tests/day/test_schedule_db.py:277` | month | 참조 | test_12월_변환_dry_run_수 | 시험 | `assert month is not None and month.status is ScheduleMonthStatus.CONFIRMED` |
| `backend/tests/day/test_schedule_db.py:320` | work_day | 참조 | test_총괄이_몸통에_없는_팀은_제출값을_지키고_확정도_그_값 | 시험 | `제출값 유지 · `staff_work_day` 도 그 값(빈 칸 = 종일로 덮지 않음)."""` |
| `backend/tests/day/test_schedule_db.py:338` | work_day | 읽기 | test_총괄이_몸통에_없는_팀은_제출값을_지키고_확정도_그_값 | 시험 | `select(StaffWorkDay.kind).where(` |
| `backend/tests/day/test_schedule_db.py:339` | work_day | 읽기 | test_총괄이_몸통에_없는_팀은_제출값을_지키고_확정도_그_값 | 시험 | `StaffWorkDay.staff_id == w.nurse,` |
| `backend/tests/day/test_schedule_db.py:340` | work_day | 읽기 | test_총괄이_몸통에_없는_팀은_제출값을_지키고_확정도_그_값 | 시험 | `StaffWorkDay.work_date == date(2027, 1, 5),` |
| `backend/tests/day/test_schedule_db.py:341` | work_day | 읽기 | test_총괄이_몸통에_없는_팀은_제출값을_지키고_확정도_그_값 | 시험 | `StaffWorkDay.deleted_at.is_(None),` |
| `backend/tests/day/web/test_schedule_screen.py:26` | conflict | 정의 |  | 시험 | `ScheduleConflictData,` |
| `backend/tests/day/web/test_schedule_screen.py:31` | version | 정의 |  | 시험 | `ScheduleVersionData,` |
| `backend/tests/day/web/test_schedule_screen.py:38` | conflict | 정의 |  | 시험 | `ScheduleConflictPick,` |
| `backend/tests/day/web/test_schedule_screen.py:109` | version | 참조 | _row | 시험 | `confirmed=ScheduleVersionData(2, None, AT),` |
| `backend/tests/day/web/test_schedule_screen.py:120` | version | 참조 | _row | 시험 | `V1 = ScheduleVersionData(1, StaffTeam.COORDINATOR, AT)` |
| `backend/tests/day/web/test_schedule_screen.py:134` | version | 참조 | _row | 시험 | `ScheduleVersionData(1, StaffTeam.COUNSELOR, AT),` |
| `backend/tests/day/web/test_schedule_screen.py:158` | version | 참조 | _row | 시험 | `ScheduleVersionData(2, StaffTeam.COORDINATOR, AT),` |
| `backend/tests/day/web/test_schedule_screen.py:169` | conflict | 참조 | _row | 시험 | `ScheduleConflictData(` |
| `backend/tests/day/web/test_schedule_screen.py:401` | conflict | 읽기 | test_등록_총괄_병합_충돌_JSON | 시험 | `assert ScheduleConflictPick.CHIEF.value == "chief"` |
| `backend/tests/migrations/test_alembic.py:134` | work_day | 참조 | test_체인의_head_는_하나다 | 시험 | `@pytest.mark.parametrize("previous", ("0047_staff_work_day", "0048_consultation_doctor_…` |
| `backend/tests/migrations/test_staff_schedule_migration.py:28` | month | 참조 |  | 시험 | `"schedule_month",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:29` | version | 참조 |  | 시험 | `"schedule_version",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:30` | version_cell | 참조 |  | 시험 | `"schedule_version_cell",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:31` | draft | 참조 |  | 시험 | `"schedule_draft",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:32` | draft_cell | 참조 |  | 시험 | `"schedule_draft_cell",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:33` | draft_base | 참조 |  | 시험 | `"schedule_draft_base",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:34` | conflict | 참조 |  | 시험 | `"schedule_conflict",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:35` | share | 참조 |  | 시험 | `"schedule_share",` |
| `backend/tests/migrations/test_staff_schedule_migration.py:43` | work_day | 참조 | _defaults_0047 | 시험 | `path = Path(__file__).parents[2] / "migrations/versions/20261209_0047_staff_work_day.py"` |
| `backend/tests/migrations/test_staff_schedule_migration.py:101` | work_day | 참조 | _seed | 시험 | `f"INSERT INTO {s}.staff_work_day (id, hospital_id, staff_id, work_date, kind, source) "` |
| `backend/tests/migrations/test_staff_schedule_migration.py:181` | month | 참조 | test_0050_up_처음_값_묶음_종류_표_down_up | 시험 | `f"INSERT INTO {s}.schedule_month (id, hospital_id, month, status) "` |
| `backend/tests/migrations/test_staff_schedule_migration.py:187` | month · version | 참조 | test_0050_up_처음_값_묶음_종류_표_down_up | 시험 | `f"INSERT INTO {s}.schedule_version (id, hospital_id, schedule_month_id, kind, team, "` |
| `backend/tests/migrations/test_staff_schedule_migration.py:198` | month · version | 참조 | test_0050_up_처음_값_묶음_종류_표_down_up | 시험 | `f"INSERT INTO {s}.schedule_version (id, hospital_id, schedule_month_id, kind, "` |
| `backend/tests/migrations/test_staff_schedule_migration.py:204` | work_day | 읽기 | test_0050_up_처음_값_묶음_종류_표_down_up | 시험 | `await db.execute(text(f"UPDATE {s}.staff_work_day SET source = 'schedule'"))` |
| `backend/tests/migrations/test_staff_schedule_migration.py:211` | work_day | 읽기 | test_0050_up_처음_값_묶음_종류_표_down_up | 시험 | `assert await _one(db, f"SELECT source::text FROM {s}.staff_work_day") == "manual"` |
| `backend/tests/migrations/test_staff_work_day_migration.py:1` | work_day | 정의 |  | 시험 | `"""migration 0047 — `work_shift_type` · `staff_work_day`(DAY-SPEC-000 §3 04 개정 ⑳).` |
| `backend/tests/migrations/test_staff_work_day_migration.py:24` | work_day | 참조 |  | 시험 | `AFTER = "0047_staff_work_day"` |
| `backend/tests/migrations/test_staff_work_day_migration.py:32` | work_day | 참조 | _migration_defaults | 시험 | `path = Path(__file__).parents[2] / "migrations/versions/20261209_0047_staff_work_day.py"` |
| `backend/tests/migrations/test_staff_work_day_migration.py:60` | work_day | 참조 | _cell | 시험 | `f"INSERT INTO {schema}.staff_work_day "` |
| `backend/tests/migrations/test_staff_work_day_migration.py:117` | work_day | 쓰기 | test_0047_up_병원마다_기본_행_9개_칸_유일_down_up | 시험 | `await db.execute(text(f"UPDATE {schema}.staff_work_day SET deleted_at = now()"))` |
| `backend/tests/migrations/test_staff_work_day_migration.py:122` | work_day | 참조 | test_0047_up_병원마다_기본_행_9개_칸_유일_down_up | 시험 | `text(f"UPDATE {schema}.staff_work_day SET kind = 'half' WHERE deleted_at IS NULL")` |
| `backend/tests/migrations/test_staff_work_day_migration.py:128` | work_day | 참조 | test_0047_up_병원마다_기본_행_9개_칸_유일_down_up | 시험 | `for table in ("staff_work_day", "work_shift_type"):` |
