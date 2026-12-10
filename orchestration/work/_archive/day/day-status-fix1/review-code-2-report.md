# 리뷰 리포트 — day-status-fix1 / code 2 (2026-12-09)

대상 = `CENTURION_DAY` `kknaksss/day-status-fix1` · `bb877843` 위 미커밋 변경(수정 15 · 새 파일 10). 기준 = Issue #355 contract v2 · SPEC-000 개정 ⑳(+ 고침 1) · SPEC-011 고침 6 · `_RESUME.md` §2 C1 ~ C5 · C 기본값 · 검수 2 처분 · `code-2-be-instructions.md` · `code-2-be-report.md`. read-only — 리포 파일은 건드리지 않았다.

## 판정: **PASS(WARN 5)**

FAIL 은 없다. SPEC 항목은 다 맞았다. 표 둘 · enum 셋 · 기본 행 9개 · aliases · is_default · 명령 인자 · 종료 코드 · 1 파일 = 1 tx · 그 달 import 만 교체 · manual 건너뜀 · dry-run · 출력 수만 · 규칙 6 · 데모 근무표. WARN 5개는 「dry-run 이 초록인데 실제 실행이 실패하는 자리」 하나, 「빈 파일이 그 달을 조용히 지우는 자리」 하나, 시험 공백 둘, 운영 절차 하나다. 지금 명동점 12월 실데이터로는 W1 · W2 가 일어나지 않는다(아래 수치).

## 검증 수치(직접 1회 재실행)

| 묶음 | 결과 |
|---|---|
| `scripts/test.sh --pure` — `test_staff_roster_rules` · `test_hospital_board_rules` · `tests/scripts/test_seed_demo_roster` | **59 passed** |
| `scripts/test.sh`(격리 인프라) — `test_staff_roster_db` · `migrations/test_staff_work_day_migration` · `migrations/test_alembic` · `test_hospital_board_db` · `test_constraints` · `test_column_snapshot` · `test_models` · `tests/architecture` 전부 | **625 passed** (127s) |
| `ruff check` · `ruff format --check` — 바뀐 · 새 py 25 | **0 · 25 formatted** |
| `mypy`(레포 설정 · 전체) | **Success · 1027 files** |
| 실 JSON 변환(명동점 12월 · DB 없음 · `parse_file` + `convert` + 기본 유형) | 칸 **521** · 이름 30 · 매핑 30/30 · 계정 id 30 개 모두 다름 · 종일 507 · 오후 복지 반차 11 · 오전 반차 1 · 오후 반차 1 · 직접 입력 1 · **확인 필요 0** (보고서 수와 같음) |
| 실명 · 계정 id grep(원천 이름 120 · id 190 을 바뀐 파일 25 + `git diff` 에 대조 · 출력 없이) | **id 0 · 실명 0**. 맞은 것은 일반어(직무 글자)뿐이고, 남은 1건은 「계정의」 안에 우연히 든 두 글자다(이름 아님) |

무관한 실패: 없음.

## FAIL
없음.

## WARN

### W1 — 이름 둘이 같은 계정(같은 직원)을 가리키면 dry-run 은 「0 · 0」 초록인데, 실제 실행은 `IntegrityError` 로 종료 2
- 자리: `backend/day/policies/staff_roster.py:120-137`(`_accounts` 는 「같은 noticeName · 다른 계정」만 막고, 「다른 noticeName · 같은 계정」은 막지 않음) · `backend/day/services/staff_roster.py:184-191`(같은 (직원, 날짜) 둘을 셈에 넣음)
- 근거: SPEC-000 개정 ⑳ 「`--dry-run` = … 못 찾은 직원 수 · 확인 필요 note 수」 · 「다시 돌리면 같은 결과」. dry-run 의 쓸모는 실행이 통과할지 미리 보는 것인데, 이 경우엔 미리 보지 못한다. 한 날짜에 두 이름이 한 직원으로 모이면 살아 있는 행 유일(`uq_staff_work_day_hospital_id_staff_id_work_date`) 위반이 commit 때 터진다. rollback 되므로 **쓴 것은 없다**(안전). 다만 화면에는 「근무표 넣기 실패: IntegrityError」만 남는다.
- 지금 데이터: 매핑 30행 · 계정 id 30개가 모두 달라 일어나지 않는다. 짝 계정 정리(D2)나 매핑을 손으로 고칠 때 생길 수 있다.
- 고칠 방향: `_accounts` 에서 같은 계정 id 를 두 이름이 쓰면 `RosterInputError`(종료 1)로 막는다. 아니면 `import_roster` 에서 (staff, date) 겹침을 「확인 필요」로 세어 종료 2 로 보낸다. 시험 1개를 더한다.

### W2 — 사람 칸이 0인 파일(빈 `days` · 꼴이 다른 내보내기)이 그 달 import 행을 전부 지우고 종료 0
- 자리: `backend/day/policies/staff_roster.py:108-117`(직군 값이 list 가 아니면 조용히 건너뜀) · `backend/day/services/staff_roster.py:214-218`(그 달 import 소프트 딜리트)
- 근거: SPEC-000 개정 ⑳ 「그 달 … import 행을 소프트 딜리트하고 새 행을 넣는다」. 쓰인 그대로이긴 하다. 하지만 원천 내보내기 꼴이 바뀌어 사람이 dict 로 묶이면(예 `{"doctor": {...}}`) 칸이 0이 된다. 이때 못 찾은 직원 · 확인 필요가 모두 0이라 바로 실행된다. 그 결과 그 달 근무표가 사라지고, 원내 현황은 말없이 「전원 출근」으로 돌아간다. 「조용히 통과하는 자리」다.
- 고칠 방향: `parse_file` 에서 칸이 0이면 `RosterInputError("no people in file")`(종료 1)로 막는다. 직군 값이 list 도 dict 도 아닌 낯선 꼴이면 오류로 보는 것도 검토한다(지금은 `branch` · `source` 같은 문자열 키 때문에 건너뛰어야 하므로 list 아닌 **dict** 만 오류로 보면 된다).

### W3 — 규칙 6 조회의 거르기(종류 · 삭제 · 날짜 · 병원)를 지키는 DB 시험이 없다
- 자리: `backend/day/queries/hospital_board.py:100-112`. `backend/tests/day/test_hospital_board_db.py:176` 은 쿼리 수(4 → 5)만 센다.
- 근거: SPEC-011 고침 6 ① 「그날(병원 현지) `kind = work` 살아 있는 행」 · 케이스 표(행 0 · 휴무 · 휴가 행만 = 전원). 순수 시험(`test_hospital_board_rules`)은 `working` 집합을 손으로 넣기 때문에, `kind == WORK` · `deleted_at IS NULL` · `work_date` · `hospital_id` 조건 가운데 하나가 빠져도 초록이다. 예를 들어 kind 조건이 빠지면, 휴무 행만 있는 날 그 휴무 직원만 「출근」으로 보이고 나머지는 사라진다. 그래도 시험은 통과한다.
- 고칠 방향: `infra` 시험 하나를 더한다. 오늘 work 행 · 오늘 day_off 행 · 지운 work 행 · 어제 work 행 · 다른 병원 work 행을 넣고, `extras(...).working` == {오늘 work 직원} 인지 본다. `day_start` 를 UTC 15:00(= KST 0시)로 줘서 날짜 경계도 함께 본다.

### W4 — 「근무표가 있어도 비활성 · 시스템 · 직무 없음 거르기 유지」 단언이 빈 단언이다
- 자리: `backend/tests/day/test_hospital_board_rules.py:452-453`
- 근거: SPEC-011 고침 6 ① 「거르기(활성 · 시스템 아님 · 살아 있는 직무) 유지」. 시험 세계(`STAFF`, 같은 파일 `:39-52`)에는 비활성 · 시스템 · 직무 없는 직원이 없다. 단언에 넣은 `StaffId(uuid4())` 는 세계 밖의 id 라 처음부터 나올 수 없다. 주석이 말하는 성질을 이 단언은 확인하지 않는다. 코드는 `and` 하나라 지금 동작은 맞다.
- 고칠 방향: 비활성 직원 · 시스템 직원 · 직무 없는 직원(`:364` `LOOSE` 꼴)을 세계에 더하고 `working` 에 넣은 뒤, `listed_staff()` 에서 빠지는지 단언한다.

### W5 — prod 에서 실행하는 방법이 어디에도 적혀 있지 않다. `docker cp` 로 하면 막힐 수 있다
- 자리: `backend/runtime/staff_roster.py:1-16`(「api 컨테이너 안에서 돈다」뿐) · `docs/development/deployment.md`(언급 없음) · `deploy/compose.yaml:24-39`(볼륨 없음) · `deploy/Dockerfile:23`(`USER day`)
- 근거: 범위 표 C5 「prod = 명동점 12월 실 근무표(배포 뒤 · 사용자 지시 때)」 · 브리프 2번 「컨테이너 · 파일 경로가 실제로 되나」. 확인 결과는 다음과 같다.
  - **된다**: `docker compose -p day-prod -f /opt/day/prod/compose.yaml --env-file /etc/day/prod/compose.env exec -T api python -m runtime.staff_roster --hospital <uuid> --file /dev/stdin --dry-run < merged.json`. WORKDIR 이 `/app/backend` 이고 `read_text("/dev/stdin")` 가 동작한다.
  - **막힐 수 있다**: `docker cp` 로 넣은 파일은 root 소유가 되고 모드는 그대로 따라온다. 계정 id 가 든 파일이라 0600 으로 두면 `day` 사용자가 못 읽는다(「file not readable」 · 종료 1).
  - 원천은 파일 두 개(`schedule` · `staff-map`)다. 이 둘의 최상위 키를 합친 한 파일을 손으로 만들어야 한다(`jq -s '.[0] * .[1]'` 꼴). 두 파일 모두 `month` · `branch` 키를 가지는데 값이 같아 지금은 문제없다.
  - VM 에 닿는 길(run-command · SSH)은 레포 밖 운영 몫이다.
- 고칠 방향: `runtime/staff_roster.py` 머리말이나 `deployment.md` 에 다음 세 가지를 적는다. ① 합치기 한 줄 ② `exec -T … --file /dev/stdin < merged.json` ③ dry-run → 실행 순서. 레포에 비밀값이나 실명을 적지 않는다.

## 확인한 것(문제 없음)

- **migration 0046**(`backend/migrations/versions/20261209_0046_staff_work_day.py`):
  - enum 3개 이름은 SPEC 제안과 같다.
  - `"group"` 은 따옴표로 감쌌다(`:115`).
  - 기본 행 9개(이름 · 묶음 · aliases · 순서)는 SPEC 표 · 검수 2 처분과 같다. `is_default` · 시각은 server default 로 false · NULL 이다. 코드 정본 `DEFAULT_SHIFT_TYPES` 와 같은지 migration 시험이 지킨다.
  - live_unique 둘 · FK 셋이 있다.
  - down 은 인덱스 → 표 → enum 순서로 깨끗이 지운다(시험이 down → up 까지 돈다).
  - prod up: 새 표만 만들고 기존 표는 건드리지 않는다. 병원 수만큼 `INSERT … SELECT` 9번 · 잠금은 짧다. 병원 여럿이어도 맞다(시험 = 병원 둘).
- **넣기 명령**:
  - 1 파일 = 1 tx: `get_async_session` 은 자동 commit 이 없다. commit 은 `:234` 한 번뿐이다. dry-run · 확인 필요 경로는 commit 없이 닫혀 rollback 된다.
  - 병원별 advisory xact lock 을 건다. 기본 행 보충(`ensure_shift_types`)도 같은 tx 안에서 한다.
  - 그 달 `source = import` 행만 교체하고 manual 은 보존 · 건너뛴다(시험 있음).
  - 다시 돌리면 같은 살아 있는 행이 남는다(시험 있음).
  - 못 찾은 직원(매핑 없음 · ref 없음 · 다른 병원 · 지운 직원)이나 변환 밖 note(off 묶음 · 「직접 입력」 글자 · 거꾸로 시각 포함)는 종료 2 이고 0행이 바뀐다.
  - 출력 · 오류 글자는 수 · 예외 이름뿐이다. 이름 · 계정 id · note 가 나오지 않음을 시험이 단언한다.
  - 계정 연결은 `Refs.lookup("staff")` 를 쓴다. 살아 있는 ref · 그 병원 vendor 범위다.
  - `work_date` 는 파일 날짜 그대로(병원 현지 날짜)이고, 달 밖 날짜는 종료 1 이다.
- **규칙 6**:
  - `listed_staff()` 한 곳에 `and (not working or s.id in working)` 를 더했다(`policies/hospital_board.py:266-275`). 직원 탭 · 직원 방 두 곳만 이 명단을 쓰고, 붙은 직원 · 방 상세 · 자리 비움 판정은 그대로다(D11 · 시험 있음).
  - 짝 계정은 고른 행만 나온다(D2).
  - 날짜는 `today(now)` 의 `day_start` 를 `hospital_zone` 으로 돌려 구한다. 원내 현황 「오늘」과 같은 기준이라 KST 자정 경계가 맞다.
  - 쿼리 수는 5개로 고정이다.
- **A · B(`bb877843`)와 겹친 곳**: `policies/hospital_board.py` 의 바뀐 곳은 docstring 한 줄과 `listed_staff` 한 줄뿐이다. B 가 고친 `staff_groups` 직무 순서 · 배지는 건드리지 않았다. 같은 파일 시험 59개가 통과한다.
- **데모 근무표**(`scripts/seed_demo_roster.py`):
  - `day.public` 만 쓴다.
  - 씨앗은 `20261209` 로 고정이고, 후보는 `external_id` 순으로 정렬해 다시 만들면 같은 파일이 나온다(시험 있음).
  - 레포 안 `--out` 은 거절한다(종료 1 · 시험 있음).
  - 이름은 「원장01」 꼴 가짜다. 커밋되는 계정 id 는 0이다(시험은 무작위 hex).
- **계층**: router 변경이 없다. 서비스가 세션을 직접 쓴다. `day.public` 은 DTO · 값 · 예외만 내보낸다. `tests/architecture` 395+ 가 통과한다.

## 직원(사용자)이 실물에서 만날 자리

1. **배포 직후**: 근무표 행이 없으므로 원내 현황은 지금과 같다(전원).
2. **prod 에 12월 근무표를 넣은 날부터**: 직원 탭 · 직원 방에는 그날 근무표에 있는 사람만 나온다. 원천 근무표는 직군 다섯(원장 · 간호 · 관리 · 코디 · 상담)만 담는다. 그래서 **근무표에 없는 직원**(예 데스크 · 경영지원 · 통역 등 직무가 있는 활성 직원)은 그날 직원 탭에서 사라진다. SPEC 고침 6 케이스 「나머지 직원은 안 보임」 그대로지만, 현장에서는 「사람이 없어졌다」로 보일 수 있다. 사용자 보고 때 미리 말해 두는 것을 권한다.
3. **짝 계정**: 매핑이 고르지 않은 쪽 직원 행은 근무표가 있는 날 직원 탭에서 빠진다. 그 계정으로 상담 · 시술에 붙으면 방 칸 · 방 상세에는 이름이 나온다(D2 · D11).
4. **반차 · 복지 반차 · 직접 입력**: 하루 내내 출근으로 보인다(반차 표시는 범위 밖).
5. **넣기**: 먼저 dry-run 으로 「못 찾은 직원 0 · 확인 필요 note 0」을 확인한 뒤 실행한다. 원천 11월 파일은 `month` 가 `2026-12` 로 잘못 적혀 있어 「date outside month」 종료 1 로 막힌다(가드가 동작함 · 참고).
6. **근무표가 없는 날(달 경계 · 1월 1일 등)**: 다시 전원이 나온다.

## 참고(기존 부채 · 작은 것)

- `migration 0046:117` — `FROM hospital h` 에 `deleted_at IS NULL` 조건이 없어, 지운 병원에도 기본 행 9개가 들어간다. FK 는 맞고 해도 없다. SPEC 의 「그때 있는 병원마다」를 어떻게 읽느냐의 문제라 고칠지는 선택이다.
- `gen_random_uuid()` 를 쓰는 첫 migration 이다. PG 13 이상에서는 내장 함수다(로컬 · 시험 = PG 16). prod Azure PG 의 major 버전이 13 이상인지 배포 전에 한 번 확인한다.
- `queries/hospital_board.py:2` 머리말이 아직 「판 밖 재료 넷만」이다. 바로 아래 문단은 다섯으로 고쳤다. 글자 하나 차이다.
- `day.public` 이 `policies` 의 `RosterFile` · `RosterInputError` 를 내보낸다. 아키텍처 시험은 통과하고 값 객체 · 예외라 규칙 위반은 아니다. 정리하려면 `dtos` · `errors` 로 옮긴다.
- CRM 연결이 없는 병원은 종료 1 이다. SPEC 종료 1 목록 밖이고 구현에서 정했다. 보고서대로 Issue 에 적을 것.
- `seed_demo_roster.py` 에는 dev · local 전용 가드가 없다. 읽기만 하고 출력은 레포 밖이라 위험은 낮다. `--skip-day` 에 달 밖 숫자를 주면 조용히 무시한다.
