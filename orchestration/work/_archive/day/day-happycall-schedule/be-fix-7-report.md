# day-happycall-schedule — backend 고침 7 결과 보고 (총괄원장 처음 직급 = 총괄)

## 상태: done — 코드 · 0050 · 시험 반영 · 로컬 DB UPDATE 0행(대상 직원 없음)

## 변경
- `backend/day/enums/staff.py:85` — `INITIAL_PLACEMENT["총괄원장"]` = `(DOCTOR, CHIEF)`
- `backend/migrations/versions/20261211_0050_staff_schedule.py:63` — `PLACEMENT` 얼린 값 `("총괄원장", "doctor", "chief")` (0050 직접 수정 · 새 migration 없음)
- `backend/tests/day/test_schedule_rules.py` — 처음 값 표 기대값 CHIEF(:222) · 뱃지 `badge(CHIEF, "총괄원장") == "총괄원장"` 한 줄(:256) · 권한 `require_chief(_actor(DOCTOR, CHIEF))` 한 줄(:94)
- grep(`총괄원장` · `INITIAL_PLACEMENT` · `OQ-SC-21`): 위 세 곳 + `presentation/schedule.py` 뱃지 표(안 바꿈)뿐. 0050 migration 시험은 총괄원장 값을 직접 보지 않음(대조는 `test_처음_값_표는_migration_0050_과_같다` 가 함).

## 권한 판정 확인(팀 무관)
- `policies/schedule.py`: `is_chief` = `is_admin or rank is CHIEF` (팀 안 봄) → `require_chief`(초안 · 병합 · 확정) · `can_open`(team 있음 ∨ CHIEF/OWNER) · `viewer_row`(CHIEF 줄) · `own_team`(총괄 = 원장) 전부 팀과 무관.
- `editable_team` 은 LEAD/DEPUTY 만 → 원장팀 CHIEF 가 팀 제출 편집자가 되지 않음(기존 규칙 그대로).

## 로컬 DB (deploy/local.env · 127.0.0.1 · schema day_dev)
- `UPDATE staff SET rank='chief' FROM job_role WHERE 공백 뺀 job_role.name = '총괄원장'` → **0행**.
- 이유: 로컬 DB 에 직무 이름 「총괄원장」 직원이 없음(job_role 에 「총괄」 든 이름은 「상담총괄실장」 하나뿐 · 원장 6 · 대표원장 2). 다른 행은 건드리지 않음. 스택 재시작 없음.

## 검증
- `scripts/test.sh --workers 1 backend/tests/day/test_schedule_rules.py` → **25 passed**
- `scripts/test.sh --workers 1 backend/tests/migrations/test_staff_schedule_migration.py` → **1 passed** (0050 바뀜)
- ruff format · ruff check · mypy(세 파일) 통과

## 주의
- dev/prod 미반영(0050 미배포라 배포 때 새 값으로 채워짐).
