# day-status-fix1 code 2 — backend 결과 보고 (Delivery #355 C 근무표 · 원내 현황 출근)

## 상태: done

기준 = branch `kknaksss/day-status-fix1` 커밋 `bb877843` 위 · 커밋 · push 안 함. 웹 화면 · 앱 파일 안 건드림. 로컬 스택 · 사용자 포트 안 씀(시험 = `scripts/test.sh` 격리 인프라).
SPEC = mediness#987 `742fcc31`(개정 ⑳ 고침 1 — 검수 2 처분과 같음) · 칸 이름 SPEC-000 ⑳ 그대로.

## 수행 — 파일

### C1 · C2 migration · 모델
- 새 `backend/migrations/versions/20261209_0046_staff_work_day.py` — revision `0046_staff_work_day`(down `0045_interpreter_language`). PG enum 셋 `work_shift_group` · `staff_work_kind` · `staff_work_source` · 표 `work_shift_type`(… `aliases` text[] NOT NULL 기본 `'{}'` · `is_default` bool NOT NULL 기본 false · live_unique(hospital_id, name)) · `staff_work_day`(live_unique(hospital_id, staff_id, work_date) · FK hospital · staff · work_shift_type). 기본 행 9개 = 그때 있는 병원마다 날 SQL INSERT(`"group"` 따옴표 · aliases = 처분 값 · 시각 NULL). downgrade = 인덱스 · 표 둘 · enum 셋 드롭.
- `backend/day/models/staff.py` — `WorkShiftType` · `StaffWorkDay` · `models/__init__.py` · `enums/staff.py`(`WorkShiftGroup` · `StaffWorkKind` · `StaffWorkSource`) · `identifiers.py`(`WorkShiftTypeId` · `StaffWorkDayId`).
- 새 병원 기본 행(OQ-00-9 기본값) = `services/staff_roster.ensure_shift_types` — 넣기 명령이 같은 transaction 에서 유형 0개면 먼저 9개.

### C3 넣기 명령
- 새 `backend/day/policies/staff_roster.py`(순수) — `DEFAULT_SHIFT_TYPES`(정본 · migration 얼린 값과 같음을 시험이 지킴) · `parse_file`(꼴 검사 → `RosterInputError` 종료 1: month 없음 · 꼴 · 밖 날짜 · 한 날 같은 이름 둘 · 사람 꼴 · rows 같은 noticeName 다른 계정) · `convert`(note 변환: 없음 · 추가출근 = 종일 · 「H시[M분]~H시[M분]」 = 직접 입력 + 시각(시작 < 끝) · 근무 묶음 유형 이름 · aliases 같은 글자 = 그 유형 · off 묶음 · 「직접 입력」 글자만 · 그 밖 = 확인 필요). 직군 키 · `lang` · `memo` 버림.
- 새 `backend/day/services/staff_roster.py` — `import_roster`: 병원 · 연결(vendor) 확인 → 병원별 advisory xact lock → `Refs.lookup("staff")` + 그 병원 살아 있는 직원 → 못 찾은 이름 수 · 확인 필요 note 수 · manual 칸 건너뜀 · 지울 import 수 계산 → dry-run 또는 확인 필요면 쓰지 않음 → (유형 없으면 기본 행) 그 달 import 행 소프트 딜리트 + 새 행(kind work · source import · 이름 · 시각 스냅샷 · 원문 note) · commit 한 번. `format_summary` = 수만. `demo_candidates`(데모 근무표 재료 · 읽기만).
- 새 `backend/day/dtos/staff_roster.py` · `backend/day/public.py` 내보냄(`RosterFile` · `RosterInputError` · `RosterOptionsData` · `RosterSummaryData` · `RosterCandidateData` · `parse_roster_options` · `read_roster_file` · `run_staff_roster` · `format_roster_summary` · `demo_roster_candidates`).
- 새 `backend/runtime/staff_roster.py` — `python -m runtime.staff_roster --hospital <uuid> --file <json> [--dry-run]` · `run(argv, out, err, runner=…)` · 종료 0 / 1(인자 · 입력) / 2(확인 필요 · 실행 실패 = 예외 이름만). 출력 줄(수만):
  ```
  근무표 넣기 2026-12 · 씀
  칸 521 · 넣음 521 · 지움(그 달 import) 0 · 건너뜀(manual) 0
  못 찾은 직원 0 · 확인 필요 note 0
  ```
  (dry-run = 「근무표 dry-run … · 안 씀」 · 확인 필요면 stderr 「근무표 확인 필요 — …」)

### C4 원내 현황 규칙 6
- `backend/day/queries/hospital_board.py` `extras()` SELECT 하나 더(오늘 = `day_start` 의 `hospital_zone` 날짜 · 그 병원 살아 있는 `kind = work` staff_id) · `dtos/hospital_board.py` `HospitalBoardExtraData.working`(frozenset · 기본 빈) · `policies/hospital_board.py` `listed_staff()` 한 곳 — 기존 거르기 ∧ (근무표 0 이면 전원 · 아니면 그 직원만). 붙은 직원 · 방 상세 · 자리 비움 쓰기 대상 · 호출 · 이름표 그대로(D11).

### C5 데모 근무표
- 새 `scripts/seed_demo_roster.py --hospital <uuid> --month YYYY-MM --out <레포 밖 경로> [--skip-day N]… [--seed]` — `day.public` 만 · 직원(활성 · 시스템 아님 · 직무 있음) 외부 계정 id → 넣기 파일 꼴 · 이름 = 「원장01」 꼴 가짜 · 직군 = 태그(doctor → nurse → skincare → coordinator → counselor 먼저 맞는 것 · 그 밖 직무는 안 나옴) · 하루 13 ~ 20 · 직군 범위 실 12월 꼴 · note ≈ 3%(반차 둘 · 직접 시각 · 추가출근 각 1 + 나머지 복지 반차) · 씨앗 고정 `20261209` · **레포 안 경로면 거절(종료 1)** · 출력 수만. `--skip-day` = 근무표 없는 날(원내 현황 「없으면 전원」 확인용).
- 주의: `is_demo` 로 거르기는 아키텍처 시험(`test_demo_flag`)이 막아 넣지 않음 — dev · local 전용은 스크립트 사용 규칙(문서 · 사람)으로.

## 검증 (바꾼 · 새 시험만 · 각 1회 — 시험 버그 고친 파일만 다시)
| 묶음 | 결과 |
|---|---|
| DB 없음: `test_staff_roster_rules`(새) · `test_hospital_board_rules`(규칙 6 새 3) | **56 passed** |
| `tests/scripts/test_seed_demo_roster`(새) | **3 passed** |
| 격리 인프라: migration 0046(새 · up 병원 둘 = 기본 행 9 · 코드 정본 일치 · 칸 유일 · 지운 행 옆 새 행 · enum 막음 · down 표 · enum 없음 · up) · `test_alembic`(HEAD 0046 · alembic check 차이 없음) · `test_staff_roster_db`(새) · `test_hospital_board_db`(쿼리 수 4 → 5) · `test_constraints`(유일 사례 2 추가) · `test_column_snapshot` · `test_models` | **228 passed** + 1 실패(시험 버그 — 같은 파일 경로) → 고친 `test_staff_roster_db` **8 passed** |
| `tests/architecture` 전부(import 경계 · 구조 · 파일 크기 · is_demo) | **395 passed**(위 seed 3 포함 398) |
| ruff check · format · mypy strict — 만진 25 파일 | **0** |

넣기 시험 범위: dry-run = 쓰지 않음 · 수 · 실행 note 변환(종일 · 오후 복지 반차 · 직접 입력 11:00~18:30 · 추가출근 = 종일 + note) · 다시 돌리기 = 같은 살아 있는 행 · manual 그대로 + 같은 칸 건너뜀 · 못 찾은 직원(매핑 없음 · 연결 없음) = 0행 변화 · 변환 밖 · off 표기 · 「직접 입력」 글자 · 거꾸로 시각 = 확인 필요 · 유형 없는 병원 = 기본 행 먼저 · runtime 종료 0/1/2 · 출력에 이름 · 계정 id · note 글자 없음 · 데모 재료 = 활성 · 직무 있는 직원만.

## 실 데이터 확인(쓰기 없음 · DB 없음 · 명동점 12월 근무표 + 매핑 합침 → `parse_file` · `convert`)
- 날 31 · **칸 521** · 이름 30 · 매핑 있는 이름 30 / 매핑 행 30(못 찾을 이름 0 — prod 직원 · external_ref 존재는 prod `--dry-run` 몫 · OQ-00-12)
- note 칸 15 · **note 종류 5 · 전부 변환**: 종일 507(없음 506 + 추가출근 1) · 오후 복지 반차 11 · 오전 반차 1 · 오후 반차 1 · 직접 입력 1 · **확인 필요 0**
- 이름 · 계정 id 출력 없음(스크립트 = scratchpad · 레포 밖).

## 계약 대조
| SPEC | 결과 |
|---|---|
| 표 둘 칸 · enum 셋 · live_unique · FK · 기본 행 9 · aliases · is_default(고침 1) | 같음 |
| 명령 인자 · 파일 꼴 · Refs.lookup · 1 파일 = 1 tx · 그 달 import 만 교체 · manual 그대로 · 건너뜀 · 못 찾음 / 변환 밖 ≥ 1 = 안 씀 · 종료 2 · dry-run 수만 · 종료 1 갈래 · 출력 수만 · memo · lang 버림 | 같음 |
| 규칙 6 — listed_staff 한 곳 · 0개 = 전원 · 거르기 유지 · D11 · 짝 계정 = 고른 행만 · 조회 하나 · 쿼리 수 고정 | 같음 |
| 데모 근무표 — scripts/seed_demo_roster.py · day.public 만 · 가짜 이름 · 비율 · 씨앗 · 출력 커밋 안 함 | 같음(+ 레포 안 출력 거절) |
| 구현에서 정한 것(Issue 에 적을 것) | 서비스 이름 `services/staff_roster.py` · 출력 줄 위 꼴 · 데모 출력 경로 = `--out`(레포 밖 강제 · 예 `~/.config/day/demo-roster/2026-12.json`) · 병원별 advisory lock · 연결 없는 병원 = 종료 1 「hospital has no crm connection」 |

## 사용자가 실물에서 만날 자리
- 배포 직후: 근무표 행 없음 → 원내 현황 지금 그대로(전원).
- 근무표를 넣은 날: 직원 탭 · 직원 방에 그날 근무표 사람만. 근무표 밖 직원(짝 계정의 다른 행 포함)은 직원 탭 · 직원 방에서 사라지고, 상담 · 시술에 붙으면 방 칸 · 방 상세엔 이름이 나옴. 반차 · 복지 반차도 출근으로 셈.
- 넣기 = `python -m runtime.staff_roster --hospital … --file … --dry-run` 먼저(못 찾은 직원 0 · 확인 필요 0 확인) → 실행. 다시 돌리면 그 달 import 행 교체.
- 로컬 실물(A4 — 코디 QA): migration up → `scripts/seed_demo_roster.py --hospital <데모 병원> --month 2026-12 --out ~/.config/day/demo-roster/2026-12.json --skip-day <없는 날>` → 넣기 `--dry-run` → 실행 → 다시 → 가짜 이름 한 줄 더한 사본 = 종료 2.

## 이슈 · 코디가 확인할 것
- 미실행: 로컬 스택 A4 실물(지시대로 코디 QA 몫).
- `aliases` 겹침 검사(병원 안 이름 · 표기 중복)는 다음 근무 스케줄 화면 몫(SPEC 대로 이번엔 지킴 없음).
- B(#353)와 같은 파일 `policies/hospital_board.py` · `test_hospital_board_rules.py`(다른 함수 · 같은 워크트리 위에 쌓음).
