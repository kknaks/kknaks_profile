# 근무표(`staff_work_day`) · 12월 명동점 넣기 · 원내 현황 출근 연결 — 착수 전 조사

- 조사자: day researcher(task_ca6450733505) · 2026-12-09
- 코드 기준: CENTURION_DAY **`origin/dev` `4a507d0c`**(`4a507d0cae390ea99961a2c51fa038ad93a341c2`) — `git show` · `git grep` 만
- 스펙 기준: mediness-mediness **`origin/main` `667bc495`** · 진행 중 draft = 워크트리 `day-status-fix1-spec` HEAD `fd907a67`(PR #987)
- dev DB: `day_dev` 읽기 전용(`default_transaction_read_only=on`) · SELECT 만 · 터널은 끝나고 닫음 · **prod 는 안 봄**
- 원천 데이터: `~/.config/day/reference/2026-12-07-staff-schedule/` — 이 리포트에는 **구조 · 키 이름 · 개수 · 값 꼴만** 적음(이름 · 계정 id · 이메일 0)
- 계획 원문: `staff-roster-paste.md`(같은 폴더) · 질문 6 은 코디 추가 지시(12-09)대로 「데모 근무표 만들 때 필요한 것」으로 답함

## 요약 표

| # | 답 한 줄 | 확인 |
|---|---|---|
| 1 | 칸 관례는 계획과 맞음 — `Timestamps` · `live_unique` · `Date`(=`board_card_order.board_date`) · `Time`(병원 현지 시계 = `hospital_operation_timetable`). **값이 정해진 enum = PG native enum(`pg_enum`)**이 관례라 `kind` · `source` 는 문자열이 아니라 PG enum 두 개. alembic head = **`0045_interpreter_language`**(dev DB 도 0045) → 새 파일 `2026121x_0046_staff_work_day.py` · revision `0046_staff_work_day` | 확인됨 |
| 2 | KOS 계정 id → staff 경로는 **`external_ref`(entity_type=`"staff"` · vendor · hospital_id · external_id) 하나**. 매핑 JSON 의 계정 id = KOS `get-accounts` `data[].id`(24자 hex) = 동기화가 `external_ref.external_id` 에 넣는 값과 같은 원천. 역방향 조회 함수가 이미 2개 있음(`Refs.lookup` · `board_charts._kos_staff`). 한 사람이 KOS 계정 둘이면 DAY staff 도 둘 — 매핑이 고른 한 행만 출근 · **다른 활성 행은 근무표가 있는 날 원내 현황에서 사라짐**(12월 매핑 30명 중 활성 짝 계정 1명) | 확인됨 |
| 3 | `runtime/backfill.py` 꼴: argparse → `day.public` 함수 → 요약 줄만 출력 · 종료 코드 0/1/2 · `run(argv, out, err, runner=…, now=…)` 시험 자리 · 세션은 서비스가 `session_factory()` 로 열고 단계마다 commit. 이번 명령은 「파일 하나 = transaction 하나」가 자연스러움(계획의 「못 찾은 직원 1명 → 안 씀」과 맞음) | 확인됨(꼴) · 트랜잭션 단위는 정할 것 |
| 4 | 12월 JSON: 31일 · 하루 13~20명 · 합 521칸 · `note` 15칸 · note 값 5종 = **계획 변환 표로 전부 덮임**. 이름 30개 = 매핑 30행이 전부 덮음. ⚠ **계획 「31개 · 6명 사용자 확인」 ≠ 파일 「30행 · 4행 『일치 (사용자 확인)』」**. 날마다 `memo`(자유 글 11줄 · 5일)는 계획에 자리 없음. 11월은 note 12종(덮이지 않는 꼴 다수) · 매핑 밖 이름 2 | 확인됨 |
| 5 | 출근 명단 = `HospitalBoardPolicy.listed_staff()` **한 곳**(`policies/hospital_board.py:257`) — 직원 탭 묶음(`:271`) · 직원 방 칸(`:380`)이 이것을 씀. 자리 비움 쓰기(`services/hospital_board.py:110` `_target`) · 붙은 직원 · 방 상세 · 호출 · 앱은 안 씀. 기준 날짜 = 오늘(병원 현지 · 설정 `hospital_zone` 하나) | 확인됨 |
| 6 | (코디 지시로 바뀐 질문) dev DB 병원 = **1곳(데모)** · 살아 있는 staff 85 · 원내 현황 출근 후보 60 · 85 전부 KOS `external_ref` 있음(24자 hex — 실 JSON 과 같은 꼴) · 직무 14종. 데모 JSON 은 실 JSON 과 **같은 키 구조**로 만들면 같은 넣기 명령이 그대로 돎 · 생성 스크립트 자리 후보 = `scripts/`(seed_demo_* 옆) | 확인됨(수) · 만드는 법은 정할 것 |
| 7 | SPEC-000 개정 ⑩ 이 **「근무표(출근) 표는 만들지 않는다」**고 적어 둠 → 이번 계획은 그 결정을 뒤집는 개정(main 끝 = ⑱ · PR #987 이 ⑲ 씀 → **⑳**). SPEC-011 규칙 6 「출근 = 전원 — 근무표 표 · 칸을 만들지 않는다」(main `:300` · draft `:318`) + 같은 말이 draft 에 6곳. PR #987 고침 5 와 **같은 줄은 안 건드리지만 같은 파일 · 같은 frontmatter · 같은 §5 OQ 표**를 건드림 | 확인됨 |
| 8 | 기획(FEAT-001~006) 칸은 계획 테이블에 거의 다 자리 있음. 자리 없는 말 = **월 상태**(계획이 일부러 뺌 — 별도 표라 이 테이블은 안 바뀜) · **근무 유형 id/분류**(근무 기록의 「반차 · 복지 반차 수」를 이름 글자로만 셈 — 유형 이름을 고치면 셈이 흔들림) · 「엑셀 반영 = 화면 고친 것도 덮음 · 지난 날짜는 그대로」(계획의 `import` 만 교체와 다름) | 확인됨(대조) · 판단은 정할 것 |
| 9 | 겹치는 파일 = `policies/hospital_board.py`(진행 중: 머리 docstring `:6-7` · `:66-68` · `:138-175` · `:449` / 근무표: docstring `:12` · `__init__ :116` · `listed_staff :257-266`) · `dtos/hospital_board.py`(다른 클래스) · `tests/day/test_hospital_board_rules.py`. 같은 함수는 없음. **day-status-fix1 먼저 머지 → 근무표는 그 위 dev 최신에서** 추천 | 확인됨 |

## 정할 것

| # | 무엇 | 선택지 | 추천(근거) |
|---|---|---|---|
| D1 | 매핑 수 차이 — 계획 「31개 · 6명 사용자 확인」 vs 파일 30행 · 4행 | ① 파일이 정본(30) ② 사용자가 말한 31번째 · 확인 2명이 파일 밖에 있음 | 사용자에게 한 줄 확인. 12월 근무표의 이름은 30개라 30행이면 넣기는 막히지 않음(§4) |
| D2 | 같은 사람 KOS 계정 둘(활성 · 다른 직무)일 때 원내 현황 | ① 매핑이 고른 행만 출근(다른 행 안 보임) ② 실명 같은 활성 행도 같이 출근 | ①(PR #987 고침 5 가 「같은 사람 직원 행 둘 = 데이터 · 합치지 않음」으로 정함 — 같은 원칙). 단 짝 행 1명이 그날 안 보이는 것을 스펙 예시 줄에 적기 |
| D3 | 날마다 `memo`(공지 자유 글 · 5일 · 11줄 · 그중 3줄은 직원 이름 포함) | ① 버림 ② 어딘가 저장 | ① — 계획 테이블은 「직원 × 날짜」라 담을 칸이 없음. 버린다는 것을 스펙에 적기 |
| D4 | `kind` · `source` 칸 꼴 | ① PG enum 2개(`staff_work_kind` · `staff_work_source` — 이름 제안) ② 문자열 | ①(`_columns.py:7-8` 관례 · `external_ref.entity_type` 만 「열린 enum」이라 문자열) |
| D5 | 넣기 명령 transaction | ① 파일 전체 한 번(교체 = 그 달 `import` 행 소프트 딜리트 + 새 행) ② 날마다 commit | ① — 「못 찾은 직원 1명이면 안 씀」 · 다시 돌리기 같은 결과와 맞음. 521행이면 한 번에 충분 |
| D6 | 「다시 돌리면 그 달 `import` 행만 교체」 범위 — 지난 날짜도 바꾸나 | ① 그 달 전체 ② 오늘 이후만(기획 FEAT-002 규칙) | 이번엔 ①(처음 넣기 · 수동 명령) · 다음 주 엑셀 올리기 때 기획 규칙대로 다시 정함 |
| D7 | 다음 주 UI 를 위해 지금 넣을지 — 근무 유형 분류(종일 · 반차 · 복지 반차 · 직접 입력) | ① 지금 칸 없음(이름 스냅샷만) ② `shift_type_id` NULL FK 를 지금 ③ 분류 enum 칸을 지금 | 사용자 판단. 계획 목표가 「다음 주 테이블을 안 바꿈」이면 ③ 이 가장 싸다(근무 기록 반차 수를 이름 글자 대신 셈). ② 는 마스터 표가 없어 지금 못 검 |
| D8 | 데모 근무표 만드는 법(질문 6) | ① 데모 직원 중 일부를 날마다 무작위 출근(씨앗 고정) ② 전원 출근 + 몇 명만 빠짐 ③ 직무별 비율을 실 12월 꼴에 맞춤 | ③ — 실 12월 꼴(원장 1~5 · 실장 2~5 · 코디 2~5 · 간호 3~4 · 관리 2~4 · 반차 note 몇 칸)로 · 씨앗 고정 · 계정 id 는 dev DB `external_ref` 에서 읽어 JSON 을 로컬에만 씀(레포에 계정 id 를 커밋하지 않음) |
| D9 | 데모 JSON 생성 스크립트 자리 | ① `scripts/seed_demo_roster.py`(seed_demo_board 옆 · `day.public` 만) ② 레포 밖(`~/.config/day/…`) | ① — 이미 `scripts/seed_demo_*.py` 가 데모 전용 시드 자리. 다만 출력 JSON(계정 id 포함)은 커밋하지 않음 |
| D10 | 원내 현황이 근무표를 읽는 조건에 「월 확정」이 들어갈 때(다음 주) | 지금은 「행이 있으면 바로 보임」 | 계획대로 다음 주 UI 때. 규칙 6 문장에 「월 상태 생기면 다시 정함」을 OQ 로 남기기 |
| D11 | 근무표가 있는 날 · 근무표에 없는 **활성 직원이 상담 · 시술에 붙으면**(예: 추가 출근을 안 넣음) | ① 직원 탭에 안 보임(지금 계획) ② 붙은 사람은 출근 명단에 더함 | 사용자 판단 — 지금 `busy` 는 `listed_staff` 와 따로 계산돼 방 칸 고객 블록에는 이름이 나오지만 직원 탭 · 직원 방에는 없게 됨(§5) |

---

## 1. 모델 관례

근거: `origin/dev:backend/day/models/_columns.py:1-80`

- `Timestamps`(`:66-71`) = `created_at` · `updated_at`(DB 기본 `now()`) · `deleted_at`(NULL = 살아 있음).
- `live_unique(table, *cols)`(`:74-`) = `deleted_at IS NULL` 부분 유일 인덱스 · 이름 `uq_<테이블>_<칸…>` · ON CONFLICT 때 `index_where` 필요.
- enum: **「값이 정해진 enum 은 PostgreSQL native enum」**(`:7-8` · `pg_enum()` `:23-31` · 스키마 = `DB_SCHEMA`). 문자열 enum 은 「열린 enum」 하나뿐 — `external_ref.entity_type`(`models/customer.py:157-160`).
- id = `uuid_pk()` · FK = `fk("표.칸", nullable=…)`.

가장 비슷한 기존 모델 둘과 계획 칸:

| 계획 칸 | 계획 꼴 | 비슷한 기존 칸 | 근거 |
|---|---|---|---|
| `id` | (계획에 없음) | `uuid_pk()` — 날짜 한 칸 표라도 `staff_away` 는 uuid PK | `models/staff.py:118` |
| `hospital_id` · `staff_id` | FK | `staff_away.hospital_id` · `staff_id` | `models/staff.py:119-120` |
| `work_date` | 병원 현지 날짜 | `board_card_order.board_date: Mapped[date] = mapped_column(Date)`(하루 · 병원) | `models/task.py:272` |
| `kind` | work · day_off · leave · substitute_off | PG enum(`room_type.occupant_kind` = `pg_enum(OccupantKind, "occupant_kind")`) | `models/room.py:52` · `:99` |
| `shift_name` | text NULL | `room.memo` `Text` · 이름 칸은 보통 `String` | `models/room.py:129` |
| `start_time` · `end_time` | NULL | `hospital_operation_timetable.start_time: Mapped[time \| None] = mapped_column(Time)` — **주석 「병원 현지 시계 시간(UTC 규칙의 예외)」** | `models/hospital.py:86-88` · `room.py:222-223` |
| `original_work_date` | NULL | `customer.birth_date` `Date` NULL | `models/customer.py:84` |
| `note` | NULL | `Text` | |
| `source` | import · manual | PG enum(D4) | |
| 유일 | (hospital_id, staff_id, work_date) 살아 있는 행 | `live_unique("staff_work_day", "hospital_id", "staff_id", "work_date")` | `_columns.py:74` · 사용 예 `models/room.py:172` |

- 「병원 현지 날짜」의 기준 = 설정 `hospital_zone` **하나**(병원별 칸 아님) — `common/config.py:325` · 오늘 창 `queries/board.py:87-91`.
- alembic: 파일 끝 = `backend/migrations/versions/20261208_0045_interpreter_language.py` · 이름 관례 `YYYYMMDD_00NN_<짧은_이름>.py` · revision 문자열 = `"00NN_<이름>"`(`20261208_0042_staff_away.py` `revision: str = "0042_staff_away"` · `down_revision = "0041_room_type"`). docstring 에 스펙 개정 번호 · 「데이터를 넣지 않는다」 · downgrade 설명. PG enum 은 migration 에서 `postgresql.ENUM(..., create_type=False)` + 따로 만듦(`20261207_0041_room_type.py:3` · `:31`).
- dev DB `day_dev.alembic_version` = `0045_interpreter_language`(확인됨).
- 새 표를 넣을 때 함께 바뀌는 시험(staff_away 선례): `tests/day/test_column_snapshot.py:186`(COLUMNS) · `tests/day/test_models.py:90`(표 묶음) · `tests/day/test_constraints.py:584` + `tests/day/constraint_request_rows.py:142`(FK 행) · `tests/migrations/test_alembic.py:125`(head) · `tests/migrations/test_staff_away_migration.py`(migration 시험 꼴) · `models/__init__.py`(전부 import).

## 2. KOS 계정 id → DAY staff 연결 경로

- **칸은 `external_ref` 하나뿐** — 「외부 CRM id 를 담는 유일한 테이블」(`models/customer.py:146-170`). `staff` 표에는 KOS id 칸이 없음(`models/staff.py:54-75`). 유일 = (hospital_id, vendor, entity_type, external_id) 살아 있는 행(`:151`).
- 값을 넣는 곳 = 기준 정보 동기화: `emr/kos/__init__.py:303-305` 가 `account/v2/queries/get-accounts`(`:93` `PATH_ACCOUNTS`)를 읽고 `mapper.staff()`(`emr/kos/mapper.py:234-254`)가 **`row["id"]`** 를 `external_id` 로 씀.
- 원천 JSON: `scripts/fetch_accounts.py` 가 **같은 `get-accounts`** 를 받아 `data/myeongdong-accounts.json` 에 저장 · `scripts/map_accounts.py:7` 이 `a["id"]` 를 매핑 `account.id` 로 씀 → **매핑 JSON 의 계정 id = DAY `external_ref.external_id`(entity_type `staff`) 와 같은 값.** 꼴 = 24자 hex 30개 전부(확인). accounts 파일의 `userId` 는 다른 값(95개 중 `id == userId` 0) — **`userId` 를 쓰면 안 됨.**
- `entity_type == "staff"` 로 external_ref 를 읽는 곳(전수 · `git grep` @ `4a507d0c`):
  - 외부 id → staff(역방향 · 이번 명령에 필요한 쪽): `emr/sync_references.py:208-226` `Refs.lookup(entity_type, external_ids, id_type=…)`(살아 있는 연결 · 쓰지 않음 · 묶음 조회) · `services/board_charts.py:131-145` `_kos_staff`
  - staff → 외부 id(정방향): `services/board_transactions.py:227-291` `_ext`(여러 서비스가 부름: `board_calls.py:115` · `:312` · `board_charts.py:385` · `:416` · `board_quick_start.py:87` · `board_room_assign.py:398` · `:602` · `board_tasks.py:379` · `board_transactions.py:291` · `:299`) · `queries/room_settings.py:174` `external_ids` · `services/ext_catalog.py:51` `external_ids` · `memo_writes.py:166` · `reservation_care_writes.py:213` · `:253` · `reservation_write_base.py:136` · `reservation_writes.py:126`
  - 목록 조건으로 씀: `queries/staff_role_management.py:92` · `services/agency_reads.py:125` · `services/ext_catalog.py:136` · `services/reservation_request_ext.py:165`
- vendor 는 병원 연결 설정에서 정함(`emr/factory.py` · `board_charts.py:128` 위 `vendor_of` 꼴). 명동점 prod = kos.
- **한 사람 행이 둘인 경우**(원천 데이터 수만):
  - KOS 계정 95개 중 같은 실명(`realName`)을 쓰는 묶음 6개. 12월 매핑 30명 중 **5명**이 실명이 같은 다른 계정을 가짐 — 그 다른 계정 4개는 **비활성**(원내 현황은 이미 `is_active` 로 거름) · **1개는 활성**(원장 계정 ↔ 다른 직무 계정).
  - DAY 는 「KOS 직원 계정 1개 = staff 1행」(`models/staff.py:55`)이라 그 1명은 staff 행이 둘. 근무표는 매핑이 고른 계정 쪽 행에만 `work` 가 생김 → **근무표가 있는 날 다른 활성 행은 원내 현황 출근에서 빠짐**(D2). 지금(전원 출근)은 두 행 다 보임.
  - 매핑 `candidates` 가 2개인 행 2개(둘 다 활성 후보) — 하나는 「일치 (사용자 확인)」, 하나는 「일치」. 고른 계정은 매핑에 이미 하나로 정해져 있음.
  - 같은 이름(`name`) 계정 묶음 1개(관리 · 행정 직무)는 매핑과 무관.
- 「매핑 JSON 의 계정이 DAY prod 에 staff 행 · external_ref 로 있는지」는 **확인 안 됨 — prod 필요**(dev 에는 명동점 병원이 없음 · §6).

## 3. 넣기 명령 꼴(`runtime.backfill`)

근거: `origin/dev:backend/runtime/backfill.py:1-137`

- 위치 · 실행: `backend/runtime/<이름>.py` · `python -m runtime.backfill`(api 컨테이너 안 · 앱과 같은 설정). 모듈 docstring 에 사용법 · 출력 원칙(「값 · 이름 · KOS id 없음」 `:21`) · 종료 코드(`:23-24`).
- 구조: `parser()`(argparse · `--hospital` required `:57` · `--dry-run` `:72`) → `run(argv, out, err, runner=None, now=utc_now) -> int`(`:77-117` · `runner` = 시험용 자리) → `_main()`(로그 설정 · 끝에 `close_redis` · `dispose_engine` `:120-129`) → `main()`(`SystemExit`).
- 경계: `runtime` 은 **`day.public` 만 import**(`:40-48` · `tests/architecture/test_import_boundaries.py:3-5`). 입력 검증 함수 · 실행 함수 · 요약 형식 함수 · 입력 오류 예외를 `day/public.py` 에 내보냄(`public.py:51-64`).
- 종료 코드: `0` 끝남 · `1` 인자 · 입력 오류(`BackfillInputError` · argparse) · `2` 실행 실패(예외 **이름만** 출력 `:109-111`) 또는 확인 필요(`summary.incomplete` `:114-116`). 계획의 「못 찾은 직원 1명 → 안 씀 · 종료 코드 2」는 이 「확인 필요 = 2」와 같은 자리.
- dry-run: 「읽고 DB 는 쓰지 않는다」(`:16`) — 서비스 안에서 `if self.options.dry_run:` 으로 쓰기 전에 빠짐(`services/emr_backfill.py:255` · `:343` · `:406`).
- 트랜잭션: 서비스가 `async with self.deps.session_factory() as session:` 으로 열고 단계마다 `await session.commit()`(`services/emr_backfill.py:350` · `:376` · `:409` · `:419`). 이번 명령은 KOS 호출이 없어 파일 전체 한 transaction 이 가능(D5).
- 시험 꼴: `tests/day/emr/test_backfill*.py`(7개) — `run(argv, out, err, runner=가짜)` 로 종료 코드 · 출력 줄을 봄 · DB 쪽은 서비스 직접. 근무표 명령도 `runtime` 진입 시험 1 + 서비스 시험(DB) 이 같은 꼴.
- 비슷한 수동 명령 다른 예: `scripts/seed_demo_board.py`(레포 루트 `scripts/` · `sys.path` 에 `backend` 추가 · `day.public` 만 · `--dry-run`).

## 4. 원천 JSON 구조

| 파일 | 최상위 키 | 본문 꼴 |
|---|---|---|
| `myeongdong-schedule-2026-12.json` | `branch` · `month`(「2026-12」) · `source` · `roles` · `days` | `roles` = 직군 키 5개(`doctor` · `counselor` · `coordinator` · `nurse` · `skin`) → 한국어 이름. `days[]` 31개 = `{date: "YYYY-MM-DD", doctor[], counselor[], coordinator[], nurse[], skin[], memo[]}` · 사람 = `{name, lang?[], note?}` |
| `myeongdong-staff-map-2026-12.json` | `branch` · `month` · `accountsTotal` · `rows` | `rows[]` 30개 = `{role, roleLabel, noticeName, days, status, account{id, name, roleName, active}, candidates[{…}]}` |
| `myeongdong-accounts.json` | `data` | 95개 = `{activate, createdAt, email, id, mfaMethods, name, realName, role, roleId, roleName, updatedDateTimeUtc, userId}` — 이메일 포함 · 밖으로 내지 않음 |

12월 수치(확인됨):

- 날짜 2026-12-01 ~ 12-31 · 근무 0명인 날 없음 · 하루 **13 ~ 20명** · 합 **521칸**(= 매핑 `days` 합 521).
- 직군별 하루 인원: 원장 1~5 · 상담실장 2~5 · 코디 2~5 · 간호 3~4 · 피부 2~4.
- 같은 날 같은 이름 두 번 0 · 한 이름이 두 직군 0 · 매핑 `role` ≠ 근무표 직군 0.
- `lang`(상담 · 코디만) 값 4종 — 계획 테이블에 담지 않음(직원 `interpreting_languages` 가 따로 있음 · 이번 범위 밖).
- **`note` 15칸 · 값 5종 — 계획 변환 표로 전부 덮임**:

| note 값 꼴 | 칸 수 | 계획 변환 |
|---|---|---|
| 오후복반 | 11 | 「오후 복지 반차」 |
| 오전반차 | 1 | 「오전 반차」 |
| 오후반차 | 1 | 「오후 반차」 |
| 「HH시~HH시MM분」 꼴 | 1 | 「직접 입력」 11:00~18:30 |
| 추가출근 | 1 | 「종일」 + note |
| (없음) | 506 | 「종일」 |

- 이름: 근무표에 나오는 이름 **30개 → 매핑 30행이 전부 덮음**(못 찾는 이름 0). 매핑 `status` = 「일치」 26 · 「일치 (사용자 확인)」 4 · 계정 전부 활성.
  - ⚠ **계획 문장 「이름 31개 · 6명 사용자 직접 확인」과 파일이 다름**(D1). HANDOFF.md 도 「30명 전부」.
- **날마다 `memo`**: 31일 중 5일에 1~4줄(합 11줄 · 가장 긴 줄 31자 · 3줄은 직원 이름 포함) — 계획 테이블에 자리 없음(D3).
- **11월 파일과 차이**(넣을 대상 아님 · 참고): 30일 · 하루 15~21명 · 537칸 · note 25칸 **12종**(「N분 일퇴」 · 「N시 퇴근」 · 「늦출/시간확인」 · 「오전복반」 · 「~ 휴게 30분」 등 — 계획 표로 덮이지 않는 꼴 다수) · 이름 31개 중 **12월 매핑 밖 2개**. 11월을 같은 명령으로 넣으면 막힘(종료 2) — 이번 범위는 12월만이라 문제 아님.

## 5. 원내 현황 「출근」 규칙 6 — 코드 자리 전수

근거: `origin/dev:backend/day/policies/hospital_board.py`(488줄)

- **출근 명단 = `listed_staff()` 한 곳**(`:257-266`): `is_active` ∧ `not is_system` ∧ `job_role_id in self.roles`.
  - ⚠ `self.roles`(`:116`) = `extra.job_roles` = **그 병원 살아 있는 직무 전부**(`queries/hospital_board.py:32-36`) — 「배치 직무」가 아님. 계획 문장 「기존 거르기 유지: 활성 · 시스템 아님 · **배치 직무**」는 코드와 다름 → 코드 그대로면 「살아 있는 직무가 있는 직원」. 배치 직무는 직원 방 칸에서만 따로 거름(`room_staff` `:371-385` `wanted = kind.job_role_ids`).
- `listed_staff()` 를 쓰는 곳(**바뀌면 함께 바뀜**):
  1. 직원 탭 묶음 · 카드 — `staff_groups()` `:268-302`(`:271`) → `page()` `:418`
  2. 직원 방 칸 직원 줄 — `room_staff()` `:371-385`(`:380`) → `cell()` `:398` → 도면
- `listed_staff()` 를 **안 쓰는 곳(바뀌면 안 됨 / 그대로)**:
  - 자리 비움 · 복귀 쓰기 — `services/hospital_board.py:110-123` `_target`(그 병원 · 활성 · 시스템 아님만). 근무표 밖 직원도 서버는 받음(화면에 줄이 없어 누를 수는 없음).
  - 붙은 직원 · 응대 중 — `_attach` `:150` · `_busy` `:183-191`(방문 기준 · 명단과 무관). → 근무표에 없는 직원이 상담 · 시술에 붙으면 **방 칸 고객 블록 · 방 상세에는 이름이 나오고, 직원 탭 · 직원 방에는 없음**(D11).
  - 호출 배지 — `calling()` `:193-205`(배지는 명단 안 사람에게만 붙음).
  - 이름표 — `page()` `staff_names` · `staff_job_names` `:421-427`(전 직원 · 그대로).
  - 방 상세 — `room_detail()` `:452-479`(고객 기준).
- 다른 화면 · 앱: `git grep` 으로 `listed_staff` · `HospitalBoardPolicy` 사용처는 `services/hospital_board.py:28` · `:51-66` 뿐. `app/lib` 에 hospital-board · away 사용 0. `services/reservation_request_ext.py:151` `_listed_staff` 는 **이름만 같은 다른 함수**(대행사 요청 원장 · 상담 검사) — 근무표와 무관 · 안 바꿈. 시술 현황 · 예약 현황 · 호출 대상 목록 · 채팅의 직원 목록(`is_system_account` 를 쓰는 25개 파일)은 「출근」 판정을 쓰지 않음.
- 날짜 기준: 원내 현황은 **오늘만** — `_policy()` 가 `today(now)`(`services/hospital_board.py:55` · `queries/board.py:87-91` · 설정 `hospital_zone`) → `queries.extras(..., start)`(`:65`). 근무표 조회도 같은 `start` 의 현지 날짜 하나로 읽으면 됨. 판정 재료를 넣는 자리 = `HospitalBoardExtraData`(`dtos/hospital_board.py:37-45`)에 칸 하나 + `queries/hospital_board.py:24-97` `extras()` 에 SELECT 하나.
- ⚠ 쿼리 수 고정 시험: `tests/day/test_hospital_board_db.py:167-176` `assert len(one) == len(many) == 4` — `extras()` 에 쿼리를 더하면 이 수가 바뀜(같이 고침).
- 판정 시험 자리: `tests/day/test_hospital_board_rules.py`(정책 단위).

## 6. 데모 근무표 만들 때 필요한 것(코디 지시 12-09로 바뀐 질문)

전제(사용자 결정 · `staff-roster-paste.md` 끝): dev · local = 데모 근무표를 우리가 짠다(KOS 데모 지점 직원 · 가짜 JSON · 같은 넣기 명령) · 실 근무표(명동점 12월)는 prod 용.

dev DB(`day_dev` · 읽기 전용 · 12-09 확인):

- 병원 **1곳**(데모 지점) — 명동점 병원 · 직원은 dev 에 없음 → 실 JSON 을 dev 에 넣는 확인은 불가능(결정대로 prod 전용).
- 살아 있는 staff **85** · 원내 현황 출근 후보(활성 · 시스템 아님 · 살아 있는 직무) **60** · 시스템 계정 1.
- staff 85 전부 `external_ref`(entity_type `staff` · vendor `kos`) 1개씩 — **24자 hex**(실 매핑 JSON 계정 id 와 같은 꼴) · 한 staff 에 연결 둘 0.
- 직무 14종(살아 있음) · 직무별 staff 수(합 85 / 활성 · 시스템 아님 기준):

| 직무(태그) | 전체 | 활성 · 시스템 아님 |
|---|---|---|
| 경영지원(admin) | 16 | 14 |
| 관리자(태그 7개 전부) | 13 | 8 |
| 마케팅(admin) | 8 | 7 |
| 피부관리(skincare) | 7 | 4 |
| 간호(nurse) | 7 | 6 |
| 코디(call_counselor · counselor · coordinator) | 7 | 5 |
| 원장(doctor) | 6 | 3 |
| 상담총괄실장(counselor · admin) | 5 | 3 |
| 상담실장(counselor) | 4 | 2 |
| 마취과(없음) | 3 | 2 |
| 촬영팀(없음) | 3 | 1 |
| CS팀(call_counselor) | 3 | 2 |
| 대표원장(doctor · admin) | 2 | 2 |
| ADMIN(admin 외 4) | 1 | 1 |

(「활성 · 시스템 아님」 열 합 = 60 = 원내 현황 출근 후보 60.)

실 JSON 과 같은 꼴로 만드는 법(사실 · 선택은 D8 · D9):

- 넣기 명령이 읽는 최소 키 = 실 JSON 의 `days[].date` · 직군 배열 · 사람 `name` · `note` + 매핑의 `noticeName` → `account.id`. 데모 JSON 은 **같은 키**로 만들면 같은 명령 · 같은 변환 표가 그대로 돎(직군 키 5개는 명령이 직군을 쓰지 않으면 `doctor` 등 어느 것이든 무방 — 명령이 직군을 쓰는지는 정할 것).
- 이름 대신 쓸 값: 데모 staff 의 `name`(DAY 표시 이름)을 쓰면 매핑 파일이 필요 · 아니면 데모 JSON 에 계정 id 를 바로 넣는 꼴(실 꼴과 달라짐). **실 꼴 그대로 = 근무표 JSON + 매핑 JSON 두 벌.**
- 계정 id 원천 = dev DB `external_ref.external_id`(entity_type `staff` · 데모 병원). 데모 KOS 계정 id 라도 공개 레포에 커밋하지 않는 쪽이 안전(공개 레포 규칙) → 생성 스크립트는 레포, 출력 JSON 은 로컬/`~/.config/day/`.
- 실 12월 꼴 숫자(가짜 근무표가 닮을 대상): 하루 13~20명 · 직군별 원장 1~5 · 상담 2~5 · 코디 2~5 · 간호 3~4 · 관리 2~4 · note 약 3%(복지 반차 대부분 · 반차 · 직접 시각 · 추가 출근 각 1).
- 데모 직원으로 원내 현황 차이를 보이려면: 출근 후보 60 중 **일부만 `work`**(그날 근무표가 있으면 나머지는 사라져야 함) + **근무표가 없는 날 하나**(전원 출근 갈래 확인).
- 생성 스크립트 자리: `scripts/seed_demo_board.py` · `seed_demo_connection.py` 가 데모 전용 시드 선례(레포 루트 `scripts/` · `day.public` 만 · `--dry-run`). KOS 데모 테넌트 가드(`emr/kos/demo/`)는 **KOS 에 쓰는** 시드용 — 근무표 생성은 KOS 를 안 건드려 가드 대상 아님(확인됨: `emr/kos/demo/` 파일 5개 모두 보드 시드).
- local: 로컬 스택 DB 의 데모 staff 는 dev 와 같은 KOS DEMO 를 동기화해 같은 계정 id 를 가짐(메모리 기록 · **이번에 로컬 DB 는 안 봄 — 확인 안 됨**).

## 7. 스펙

- **SPEC-000**(main `667bc495`):
  - 넣을 자리 = **§3 04 직원 · 계정 · 로그인 · 역할**(`:1123`~) · `#### staff_away`(`:1215-1233`) 다음에 `#### staff_work_day`. §1 표 4행(`:210` 「자리 비움 `staff_away`(개정 ⑩)」)에 한 마디.
  - ⚠ **개정 ⑩ 원문이 「근무표(출근) 표는 만들지 않는다(출근 = 전원 출근 가정)」**(`:94`) — 이번 계획은 이것을 뒤집는 개정. 머리 개정 줄 · ⑩ 줄에 「→ 개정 ⑳ 에서 만듦」 같은 줄긋기 필요.
  - 번호: main 끝 = **⑱**(`:73-75` · 12-09 번호 다시 매김) · PR #987 draft 가 **⑲**(`customer.name_pronunciation`)를 씀 → 근무표 = **⑳**(PR #987 이 먼저 머지되는 전제).
  - 쓰기 갈래: DAY 전용 쓰기 목록(`:292` — 「개정 ⑩ 자리 비움도 같다」)에 넣기 명령 · 다음 주 화면 쓰기를 더할지.
- **SPEC-011**(main `:300` = draft `:318`) 규칙 6 원문: 「**출근 = 전원** — 근무표 표 · 칸을 만들지 않는다(결정 2026-12-08).」
  - 같은 말이 draft 에 **6곳** — frontmatter sources(`:15`) · 범위 밖 표 「오늘 출근(근무표) — 스케줄 표 없음 · 전원 출근 가정」(`:60`) · 직원 방 칸 표(`:122`) · 직원 탭 줄(`:158`) · 가짜 근무표 대체 표(`:246`) · 규칙 6(`:318`). 개정 범위 = 이 6곳 + 예시 표에 「근무표 있는 날 · 없는 날 · 짝 계정(D2) · 근무표 밖 직원이 붙음(D11)」 줄 + §5 OQ(월 상태 · D10).
  - 개정 이름 = **고침 6**(draft 끝이 고침 5).
- **PR #987(고침 5)과 겹치는 줄**(draft `git diff origin/main`): frontmatter `sources`(`:5` 에 줄 추가) · 머리 고침 줄(`:6`) · 「붙은 직원」 표(`:139-160`대) · 직원 탭 묶음(`:199`) · 갱신(`:229-241`) · 예시 표(`:296-308`) · 규칙 4 · 10(`:313-326`) · §5 OQ-HB-3 · OQ-HB-15(`:341` · `:353`). **규칙 6 줄(`:318`) 자체는 안 건드림** — 다만 바로 옆 줄(규칙 4 · 10)과 예시 표 · OQ 표가 같은 덩어리라 #987 머지 전에 쓰면 충돌. SPEC-000 은 #987 이 ⑲ 머리 줄 · 03 `customer` 한 줄만 고침 → 04 표와는 안 겹침, 번호만 맞물림.

## 8. 다음 주 UI 기획 대조(`plan/manyfast-feature-spec.txt` FEAT-001~006)

| 기획의 말(줄) | 계획 칸 | 담김? |
|---|---|---|
| 근무표 칸 = 비어 있음 · 근무 · 휴무 · 휴가 · 대체 휴무(`:89`) | 비어 있음 = 행 없음 · `kind` 4값 | ○ |
| 근무 유형 이름 · 시작 · 끝을 저장할 때 같이 저장(`:220` · `:267`) | `shift_name` · `start_time` · `end_time` | ○ |
| 「직접 입력」 시각 · 30분 단위(`:192` · `:218`) | `shift_name`=「직접 입력」 + 시각 | ○(30분 검사는 코드) |
| 반차 · 복지 반차 = 근무로 셈(`:46` · `:310`) | `kind=work` + `shift_name` | ○ |
| 대체 휴무 「대휴 8/17」 · 원래 근무한 날(`:39` · `:122` · `:219`) | `original_work_date` | ○ |
| 화면에서 고친 근무 {k}건(`:104-105`) | `source=manual` | ○ |
| 날짜 옮기기 — 원래 칸 비움 · 새 칸에 이 근무(`:190` · `:196`) | `work_date` 수정(살아 있는 행 유일) | ○ |
| 비활성 직원 → 다음 날부터 근무 지움(`:50`) | `deleted_at` | ○ |
| 휴진일(`:37` · `:57`) | 병원 정보(다른 표) | 이 표 밖 · 맞음 |
| 통역 언어 칩(`:41`) | `staff.interpreting_languages` | 이 표 밖 · 맞음 |
| **월 상태 「작성 중」 · 「확정」**(`:31` · `:154` · `:160`) | 없음 | ✗ — 계획이 일부러 뺌. 별도 표(병원 × 달)라 **이 테이블 칸은 안 바뀜** |
| **근무 기록 「반차 · 복지 반차 · 직접 입력」 수**(`:303`) · 반차 ≠ 복지 반차(`:262`) | `shift_name` 글자로만 가름 | △ — 반차 · 복지 반차 유형 이름을 고칠 수 있고(`:247`) 고쳐도 넣은 근무는 옛 이름을 지킴(`:267`) → 이름 글자로 세면 흔들림. 분류 칸이 없으면 다음 주에 칸 추가가 생김(D7) |
| 엑셀 반영 = 오늘 이후 통째로 · 화면 고친 것도 덮음 · 지난 날짜 그대로(`:114`) | 넣기 명령 = 그 달 `import` 만 교체 · `manual` 그대로 | 다름 — 명령은 1회용 수동 도구라 이번엔 문제 아님(D6) · 다음 주 엑셀 올리기는 기획 규칙대로 |
| 근무 창은 「엑셀로 값이 들어간 칸」에서만(`:213`) | `source` 로 가를 수 있음 | ○ |
| note(원문 메모) | 계획 `note` | 기획에 화면 없음 · 계획이 더 많이 담음(문제 없음) |

- **「확정하면 이 달 근무가 보입니다」**(`:160` — 「예약 현황 · 시술 현황 · 상담 채팅」에 보임)와의 관계: 기획은 **「작성 중」 달은 다른 화면에 안 보임**을 뜻함. 단 `:116` · `:164` 는 「확정한 달도 다시 올리면 저장하자마자 보임(잠정)」. 이번 계획은 월 상태가 없어 **넣으면 원내 현황에 바로 보임** — 다음 주 월 상태 표가 생기면 규칙 6 에 「그 달이 확정일 때만」 조건을 더하는 일이 생김(테이블 칸은 안 바뀜 · 판정만). 기획에 「원내 현황」은 확정 대상 화면 목록에 없음(예약 현황 · 시술 현황 · 상담 채팅만) — 확인 안 됨(기획 쪽에 물을 것 · D10).

## 9. 진행 중 작업(day-status-fix1)과 충돌

- 그 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` · HEAD = `4a507d0c`(이 조사와 같은 바탕) · 미커밋 28파일 +623/−108(+ 새 시험 2).
- 겹치는 파일과 자리(`git diff -U0` @ 그 워크트리):

| 파일 | 진행 중 작업이 건드리는 곳 | 근무표가 건드릴 곳 | 같은 함수? |
|---|---|---|---|
| `backend/day/policies/hospital_board.py` | 머리 docstring `:6-7`(배지 줄 추가) · 상수 `:66-68` 삭제 · `role_badge` 추가 `:138` · `_person` · `_attach` `:140-175` · `procedure_line` `:449` | 머리 docstring `:12`(「출근 = 전원(규칙 6)」) · `__init__` `:116` 근처(근무표 집합) · `listed_staff` `:257-266` | 아님 — 다만 docstring 은 몇 줄 차이 · `__init__` 는 진행 중 작업이 안 건드림 |
| `backend/day/dtos/hospital_board.py` | `AttachedStaffData.badge` 주석 `:53` · `ProcedureLineData.doctor_badge` `:147` | `HospitalBoardExtraData` `:37-45` 에 칸 하나 | 아님 |
| `backend/tests/day/test_hospital_board_rules.py` | `:158-161` · 끝에 64줄 추가(`:347`~) | 끝에 규칙 6 시험 추가 | 끝 덧붙이기가 서로 부딪침(쉬운 충돌) |
| `backend/day/queries/hospital_board.py` · `tests/day/test_hospital_board_db.py` | 안 건드림 | `extras()` · 쿼리 수 4 | — |
| 스펙 `spec-011` · `spec-000`(PR #987) | §7 표 | §7 | 같은 덩어리 · 번호 맞물림 |

- 순서 제안: **day-status-fix1(코드 #352 · #353 · 스펙 #987)을 먼저 dev · main 에 머지 → 근무표는 그 머지 뒤 `origin/dev` 최신에서 새 워크트리 · 스펙은 #987 머지 뒤 ⑳ · 고침 6.** 이유: 근무표 쪽 변경이 더 작고(판정 한 함수 + 조회 하나) 새 표 · migration 이 따로라, 뒤에 오는 쪽이 docstring · 시험 끝 덧붙이기 충돌만 풀면 됨. 반대 순서면 진행 중 작업(검수 · E2E 대기)이 다시 흔들림.

## 검증

- 질문 1~9 모두 답 + 근거(`파일:줄` @ `4a507d0c` · 스펙 `667bc495` · draft `fd907a67` · 원천 파일 경로). 확인 못 한 것은 「확인 안 됨」: 명동점 계정 30개가 prod 에 staff · external_ref 로 있는지(§2) · 로컬 DB(§6) · 기획에서 원내 현황이 확정 대상인지(§8).
- 결정하지 않음 — 갈리는 것은 「정할 것」 D1 ~ D11.
- 실명 · 계정 id · 이메일 · 전화 0 — 작성 뒤 원천 파일의 이름 · 실명 · 계정 id · userId · 이메일 407개를 이 리포트에 grep: 사람 이름 0 · 24자 hex 0 · 이메일 0(걸린 것은 일반 낱말 「총괄」 · 「시스템」(시스템 계정 이름)뿐).
