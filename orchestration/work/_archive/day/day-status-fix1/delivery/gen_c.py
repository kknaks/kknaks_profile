import json, sys
BASE = sys.argv[1]      # fetched origin/main (full SHA)
SPECSHA = sys.argv[2]   # PR #987 SPEC commit (개정 2)
VER = sys.argv[3] if len(sys.argv) > 3 else "v1"
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery/"

SRC = ("[계약 원천] mediness draft PR #987 브랜치 kknaksss/day-status-fix1-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-000 개정 ⑳(+ 고침 1 — 검수 review-doc-2 W1 ~ W4 · 742fcc31) · DAY-SPEC-011 고침 6 · 미머지(구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-000 은 개정 ⑩ 「근무표(출근) 표는 만들지 않는다」 · DAY-SPEC-011 은 규칙 6 「출근 = 전원」이라 이 계약의 근거가 아니다. 사용자 결정 2026-12-09(day-status-fix1 `_RESUME.md` §2 「C. 근무표 · 원내 현황 출근」 C1 ~ C5 · C 기본값 — 「같은 PR · 버그」 · 「enum + 관계」): Issue 하나(BE 만 · 웹 화면 변경 없음 · 앱 해당 없음) · 코드 기준 CENTURION_DAY origin/dev 4a507d0c(day-status-fix1 #352 · #353 Code PR 과 같은 바탕 — 겹치는 파일 rebase) · 코드 자리 = staff-roster-research.md.")

C = {
 "idempotency_key": "day/day-status-fix1-c-staff-roster",
 "title": "C. 근무표 · 원내 현황 출근 — work_shift_type · staff_work_day(migration 0046) · 넣기 명령 runtime.staff_roster · 출근 = 그날 근무표 · 데모 근무표 (DAY-SPEC-000 개정 ⑳ · 011 고침 6)",
 "product_id": "day", "document_root": "products/day", "contract_version": 2 if VER=="v2" else 1, "risk_level": "L3",
 "target_specs": ["DAY-SPEC-000", "DAY-SPEC-011"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[C1] DAY-SPEC-000 §3 04 `work_shift_type`: id · hospital_id FK · name · group PG enum(`work` · `half` · `welfare_half` · `off` · 타입 이름 제안 `work_shift_group`) · start_time · end_time(time NULL · 병원 현지 시계) · sort_order · `aliases`(text[] NOT NULL 기본 '{}' · 같이 읽는 표기 — 고침 1) · `is_default`(bool NOT NULL 기본 false · 「기본」 — 고침 1) · Timestamps · live_unique(hospital_id, name) · 기본 행 9개(종일 · 직접 입력 = work · 오전/오후 반차 = half · 오전/오후 복지 반차 = welfare_half · 휴무 · 휴가 · 대체 휴무 = off · 시각 전부 NULL · 처음 표기 = 오전 반차 「오전반차 · 오전반」 · 오후 반차 「오후반차 · 오후반」 · 오전 복지 반차 「오전복반」 · 오후 복지 반차 「오후복반」 · 대체 휴무 「대휴」 · 나머지 빈 목록 · is_default 전부 false · migration 이 그때 있는 병원마다 넣음 · 새 병원 = OQ-00-9 기본값).",
  "[C2] DAY-SPEC-000 §3 04 `staff_work_day`: id · hospital_id · staff_id FK · work_date(date · 병원 현지 날짜) · kind PG enum(`work` · `day_off` · `leave` · `substitute_off` · 이름 제안 `staff_work_kind`) · shift_type_id FK → work_shift_type NULL · shift_name · start_time · end_time(스냅샷) · original_work_date(substitute_off 만) · note(원문) · source PG enum(`import` · `manual` · 이름 제안 `staff_work_source`) · Timestamps · live_unique(hospital_id, staff_id, work_date) · migration `2026121x_0046_staff_work_day.py` revision `0046_staff_work_day`(down = `0045_interpreter_language` · downgrade = 두 표 · enum 셋 드롭) · models/__init__ import.",
  "[C3] DAY-SPEC-000 §3 04 「근무표 넣기 명령」: `python -m runtime.staff_roster --hospital <uuid> --file <json> [--dry-run]`(`runtime.backfill` 꼴 · `day.public` 만) · 파일 = 근무표 JSON + 계정 매핑 JSON 최상위 키 합침(`month` · `days[].date` · 직군 배열 사람 `{name, note?}` · `rows[].noticeName` → `account.id`) · 계정 연결 = `external_ref`(entity_type `staff` · 그 병원 vendor) 역방향(`Refs.lookup` — 새 매핑 없음 · `userId` 아님) · 파일에 있는 사람만 kind=work · source=import · note 변환 = 그 병원 살아 있는 유형의 이름 또는 `aliases` 와 글자가 같은 유형(고침 1 · off 묶음이면 확인 필요) · 결과 = 변환 표(없음 · 추가출근 = 「종일」 · 오전반차 / 오후반차 = 「오전 반차」 / 「오후 반차」 · 오후복반 = 「오후 복지 반차」 · 「H시[M분]~H시[M분]」(분 있어도 없어도) = 「직접 입력」 + 그 시각 · 반차 시각 비움 · 원문 note 늘) · `memo` · 직군 키 · `lang` 저장 안 함 · 파일 하나 = transaction 하나 · 그 달 그 병원 살아 있는 import 행 소프트 딜리트 + 새 행 · manual 행 그대로(같은 칸 manual 있으면 건너뜀) · 못 찾은 직원 또는 변환 표 밖 note ≥ 1 → 안 씀 · 종료 2 · dry-run = 수만 · 출력 = 수만(이름 · 계정 id · note 글자 없음) · 종료 0 / 1(입력) / 2.",
  "[C4] DAY-SPEC-011 규칙 6 · 고침 6: 출근 명단 한 곳(`HospitalBoardPolicy.listed_staff()`)에서 — 오늘(병원 현지 · `hospital_zone`) 그 병원 살아 있는 `kind = work` 행이 1개 이상이면 그 staff 만 · 0개면 전원 · 기존 거르기(활성 · 시스템 아님 · 살아 있는 직무) 유지 · 직원 탭 묶음 · 직원 방 칸만 바뀜 · 자리 비움 쓰기 대상 · 붙은 직원 · 응대 중 · 호출 · 방 상세 · 이름표 = 그대로(D11 — 근무표 밖 직원이 붙으면 방 칸 고객 블록 · 방 상세엔 이름 · 직원 탭 · 직원 방엔 없음) · 같은 사람 직원 행 둘 = 근무표가 고른 행만(D2 · 합치지 않음) · 조회 = `HospitalBoardExtraData` 에 칸 하나 + `queries/hospital_board.extras()` 에 SELECT 하나(쿼리 수 고정 시험 같이).",
  "[C5] DAY-SPEC-000 「데모 근무표」: `scripts/seed_demo_roster.py`(레포 루트 · `day.public` 만) — 데모 병원 직원(활성 · 시스템 아님 · 직무 있음) `external_ref` 계정 id 로 C3 파일 꼴 한 달 JSON · 이름 = 가짜 표기(직군 + 번호) · 실 12월 꼴 직무 비율(하루 13 ~ 20명 · 원장 1 ~ 5 · 상담 2 ~ 5 · 코디 2 ~ 5 · 간호 3 ~ 4 · 관리 2 ~ 4 · note 약 3%) · 씨앗 고정 · 출력 JSON 커밋 안 함(로컬 경로) · dev · local 만 — prod 실 근무표는 배포 뒤 사용자 지시 때.",
  "[BE ↔ 웹 계약] 원내 현황 응답 · 조각 모양 변경 없음(명단 사람만 바뀜) · 앱 해당 없음 · 명령 출력 줄 형식 = 구현(수만)."],
 "acceptance": [
  "A1(C1 · C2 migration): alembic upgrade 0045 → 0046 · downgrade 0046 → 0045 · 다시 upgrade — 표 둘 · enum 셋 · live_unique · FK · 기본 행 9개(병원마다 · aliases 처음 표기 · is_default false) 확인 · head 시험 · 칸 스냅샷 · 표 묶음 · FK 행 시험(staff_away 선례 파일들) — 바꾼 시험만.",
  "A2(C3 넣기 명령): 서비스 시험(DB) — note 변환 표 6갈래(유형 찾기 = 이름 · aliases · 시각 꼴 분 있음 / 없음 · off 묶음 표기 「대휴」 = 확인 필요) · memo 버림 · manual 행 그대로 · 같은 칸 manual 건너뜀 · 다시 돌리면 같은 결과(살아 있는 행 묶음 같음) · 못 찾은 직원 1명 → 0행 · 종료 2 · 변환 표 밖 note → 종료 2 · dry-run = DB 안 씀 · 수만 · 입력 오류 = 종료 1 / runtime 진입 시험(`run(argv, out, err, runner=…)`) — 출력에 이름 · 계정 id · note 글자 없음.",
  "A3(C4 원내 현황): 정책 시험 — 근무표 있는 날 = work 직원만 · 없는 날(행 0 · 휴무만) = 전원 · 반차 = 출근 · 짝 계정 = 고른 행만 · 근무표 밖 직원이 붙음 = 방 칸 · 상세엔 이름 · 직원 탭 · 직원 방엔 없음 · 내일 근무표만 있음 = 오늘 전원(병원 현지 날짜 `work_date`) · 자리 비움 쓰기 대상 그대로 / DB 시험 쿼리 수 고정 값 고침 — 바꾼 시험만(test_hospital_board_rules · test_hospital_board_db).",
  "A4(완료 조건 · 로컬 실물): 로컬 스택 — migration up/down · `scripts/seed_demo_roster.py` 로 데모 근무표 JSON(로컬) → 넣기 명령 `--dry-run`(수) → 실행 → 다시 돌리기(같은 결과 · 같은 행 수) · 매핑에 없는 가짜 이름 한 줄 넣은 사본 → 종료 2 · DB 0행 변화 · 로컬 원내 현황 명단이 날짜마다 바뀜(근무표 있는 이틀 · 없는 날 하나 캡처) — 증거 = 명령 출력(수) · 화면 캡처.",
  "A5: 바꾼 파일 · 그 테스트만 · ruff · 아키텍처 import 경계(runtime · scripts = `day.public` 만)."],
 "non_goals": [
  "공개(open) KOS 경로 · KOS 쓰기 — 없음(넣기 명령은 KOS 를 읽지도 쓰지도 않음 · 계정 연결 = 이미 동기화된 `external_ref`).",
  "근무 스케줄 화면 · 근무 유형 화면 · 고치기 · 엑셀 올리기 · 월 확정(작성 중 · 확정) — 다음 근무 스케줄 몫(OQ-00-10 · 00-11 · OQ-HB-16).",
  "원내 현황 반차 · 근무 시각 표시 · 상담사 고르기 · 원장 호출 목록 등 다른 화면의 출근 판정.",
  "같은 사람 두 직원 행 합치기 · 이름 추정(데이터).",
  "레포 · 시험 · 로그 · 리포트에 실명 · 계정 id(데모 계정 id 포함) — 출력 JSON 커밋 금지.",
  "prod 명동점 12월 실 근무표 넣기 · dev → prod 배포 · SPEC PR #987 머지 — 이 Delivery 밖(사람 gate · 사용자 지시 때).",
  "전체 테스트 스위트 반복 — 바꾼 파일 · 그 테스트만."],
 "review_surface": [SRC,
  "위험 L3 근거: migration(새 표 둘 · PG enum 셋 · 기본 행 데이터) · prod 에서 사람이 돌리는 데이터 쓰기 명령(그 달 import 행 교체).",
  "동작 변화: 근무표가 있는 날 원내 현황 직원 탭 · 직원 방에서 근무표 밖 직원이 사라짐(짝 계정 한 행 포함) · 근무표가 없으면 지금 그대로(배포 직후 동작 변화 없음).",
  "기본값으로 구현하는 OQ: DAY-SPEC-000 OQ-00-9(새 병원 기본 행 = 넣기 명령이 먼저 넣음) · 00-10(그 달 전체 교체) · 00-12(매핑 30행 정본 · prod dry-run 으로 확인) · DAY-SPEC-011 OQ-HB-16(월 확정 없음 = 넣으면 바로 읽음)."],
 "execution": {
  "code_surface": [
   "backend/day/models/staff.py(새 모델 둘 · `staff_away` 옆) · backend/day/models/_columns.py(`pg_enum` · `live_unique` · `Timestamps` 재사용) · backend/day/models/__init__.py",
   "backend/migrations/versions/2026121x_0046_staff_work_day.py(선례 20261208_0042_staff_away.py · 20261207_0041_room_type.py PG enum `create_type=False`)",
   "backend/runtime/staff_roster.py(꼴 = runtime/backfill.py) · backend/day/public.py(입력 검증 · 실행 · 요약 · 입력 오류 내보냄) · 새 서비스(근무표 넣기 — `services/` · 계정 연결 = emr/sync_references.py `Refs.lookup`)",
   "backend/day/policies/hospital_board.py(`__init__` :116 근처 · `listed_staff` :257-266 · 머리 docstring :12) · backend/day/dtos/hospital_board.py(`HospitalBoardExtraData` :37-45) · backend/day/queries/hospital_board.py(`extras()` :24-97)",
   "scripts/seed_demo_roster.py(선례 scripts/seed_demo_board.py)",
   "tests: backend/tests/day/test_column_snapshot.py · test_models.py · test_constraints.py · constraint_request_rows.py · tests/migrations/test_alembic.py(head) · 새 migration 시험(test_staff_away_migration.py 꼴) · 넣기 서비스 · runtime 진입 시험(tests/day/emr/test_backfill*.py 꼴) · test_hospital_board_rules.py · test_hospital_board_db.py(쿼리 수 4 → 5)"],
  "domain_candidates": ["work_shift_type", "staff_work_day"],
  "dependencies": ["day-status-fix1 B(#353)와 `policies/hospital_board.py` · `test_hospital_board_rules.py` 같은 파일(다른 함수) — B 먼저 머지 뒤 rebase 권장", "SPEC PR mediness#987 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 모델 둘 · migration 0046(기본 행) · 모델 · 제약 시험", "P2 넣기 서비스 · runtime.staff_roster · public · 서비스 · 진입 시험", "P3 원내 현황 출근 명단(조회 하나 · listed_staff) · 정책 · DB 시험", "P4 scripts/seed_demo_roster.py · 로컬 실물(A4) — up/down · dry-run · 실행 · 다시 · 종료 2 · 화면"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(migration · 모델 · 제약 · 넣기 · runtime · hospital_board rules · db)", "로컬 alembic upgrade / downgrade / upgrade", "로컬 넣기 명령 dry-run · 실행 · 다시 돌리기 · 못 찾은 직원 종료 2", "로컬 원내 현황 날짜별 명단 캡처"],
  "predeploy": ["prod 배포 직후엔 근무표 행 없음 = 지금 그대로(전원) · 명동점 실 근무표는 사용자 지시 때 `--dry-run` 먼저(못 찾은 직원 0 확인) 뒤 실행"],
  "rollback": ["넣은 근무표 되돌리기 = 그 달 `import` 행 소프트 딜리트(원내 현황 = 전원으로 돌아감)", "Code PR revert + alembic downgrade 0046 → 0045(두 표 · enum 드롭 — 넣은 근무표 사라짐)"],
  "open_questions": ["DAY-SPEC-000 OQ-00-9 ~ 00-12 · DAY-SPEC-011 OQ-HB-16(기본값대로)", "넣기 서비스 · 출력 줄 이름 · 데모 JSON 출력 경로 = 구현에서 정하고 Issue 에 적음"]}}

if VER == "v2":
    C["scope_delta"] = "검수 review-doc-2 W1 ~ W4(코디 결정 · 사용자 위임 · mediness #987 742fcc31): work_shift_type 에 aliases(text[] · 같이 읽는 표기 · 기본 행 처음 표기) · is_default(bool · 기본 false) 칸을 migration 0046 에 더함 · 넣기 명령 note 변환 = 이름 · 표기로 유형 찾기(결과 같음 · off 묶음 = 확인 필요) · 시각 꼴 H시[M분]~H시[M분] · 변환 밖 note 종료 2 · manual 칸 건너뜀 확정 · A3 에 내일 근무표만 있음 갈래 더함."
json.dump(C, open(OUT + "c-staff-roster-request-" + VER + ".json", "w"), ensure_ascii=False, indent=1)
print("ok")
