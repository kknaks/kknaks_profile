## Delivery 마감 — 닫음

- **구현**: CENTURION_DAY#354 dev 스쿼시 머지 `62ae72a5`(head `e9f46908` · A #352 · B #353 · C #355 · D #357 한 PR) · **dev · prod 배포 2026-12-09 저녁**(prod migrate 0040 → 0047)
- **SPEC**: mediness#987 main 스쿼시 머지 `e6f7191a`
- **계약**: 같은 key · contract v3 재결속(baseline = main `e6f7191a` · 「계약 원천 = 미머지 PR」 줄 뗌 · scope_delta = 구현 중 바뀐 것) · plan `sha256:5069790067a8a4154ec038a065e15041420c1578014d8c7bc3096217c33a9890` · contract `sha256:5e6aa00674c74e12d3d9e2e764bfa985d03c1c56067c18fd0d009f2553a2595a` · 재승인 적용(사용자 위임)
- **시험**: 로컬 `./scripts/check.sh` 전체 exit 0 · 4304 passed(PR CI 는 프론트 300초 시간 초과)
- **review-delivery**: 기록 안 됨 — `--plan` exit 2 「delivery review requires a ready stable SPEC baseline」(DAY-SPEC-010 · 011 이 main 에서 draft → spec-baseline:pending). 우회하지 않음 · 사용자 12-10 「이슈 닫아야지」 · 코디 결정으로 review 기록 없이 닫음
- Acceptance 증거(pass 로 봄): 시험 file:line @ `62ae72a5` · QA 로컬 실물 — 요청 본문 그대로 아래
  - A1(C1 · C2 migration): `backend/tests/migrations/test_staff_work_day_migration.py:67` · `backend/tests/migrations/test_alembic.py:107` · `backend/tests/day/test_column_snapshot.py:227` · `backend/tests/day/test_constraints.py:629` · `backend/tests/day/test_models.py:114` · `backend/tests/day/test_enum_labels.py:28` · qa-2/qa-2-report.md #1 PASS(0047 · 기본 행 9 · enum 3)
  - A2(C3 넣기 명령): `backend/tests/day/test_staff_roster_rules.py:54` · `backend/tests/day/test_staff_roster_rules.py:64` · `backend/tests/day/test_staff_roster_rules.py:101` · `backend/tests/day/test_staff_roster_rules.py:136` · `backend/tests/day/test_staff_roster_rules.py:147` · `backend/tests/day/test_staff_roster_rules.py:167` · `backend/tests/day/test_staff_roster_db.py:114` · `backend/tests/day/test_staff_roster_db.py:127` · `backend/tests/day/test_staff_roster_db.py:157` · `backend/tests/day/test_staff_roster_db.py:189` · `backend/tests/day/test_staff_roster_db.py:204` · `backend/tests/day/test_staff_roster_db.py:236`
  - A3(C4 원내 현황): `backend/tests/day/test_hospital_board_rules.py:427` · `backend/tests/day/test_hospital_board_rules.py:437` · `backend/tests/day/test_hospital_board_rules.py:448` · `backend/tests/day/test_hospital_board_rules.py:454` · `backend/tests/day/test_hospital_board_db.py:125` · `backend/tests/day/test_hospital_board_db.py:208`
  - A4(완료 조건 · 로컬 실물): qa-2/qa-2-report.md #1 ~ #7 PASS — 데모 근무표 537칸 · dry-run 수만 · 실행 직원 탭 60 → 19 · 다시 돌리기 같은 해시 · manual 보존 · 못 찾은 직원 · 변환 밖 note 종료 2 · DB 변화 0 · 근무표 없는 날 = 전원(캡처 `0-넣기전-*` · `1-넣은뒤-*` · `2-근무표없는날-*`) · `backend/tests/scripts/test_seed_demo_roster.py:30`
  - A5: 로컬 ./scripts/check.sh 전체 exit 0 · 4304 passed(PR CI 는 프론트 300초 시간 초과 — 코디 기록)
- 데이터(이 계약 밖 · 사용자 지시): prod 명동점 12월 근무표 521칸 · dev 데모 근무표 537칸 · migration 번호 = 0047(SPEC-000 글 0046 은 spec-sync 몫)
