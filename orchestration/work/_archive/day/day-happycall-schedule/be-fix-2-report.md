# day-happycall-schedule — backend 고침 2 결과 보고 (infra 시험 실패 2)

## 상태: done — 둘 다 **시험 준비 문제**(코드 변경 없음)

## 1. `test_staff_schedule_migration.py::test_0050_up_처음_값_묶음_종류_표_down_up` — live = {}
- 근거: 0047 은 기본 근무 유형 9행을 **그 migration 이 돌 때 있던 병원에만**(`INSERT … SELECT … FROM hospital h`) 넣는다. 시험은 0049 까지 올린 **뒤에** 병원을 만들었으므로 그 병원에는 근무 유형 행이 없다 → 0050 이 바꿀 행이 0개 → `live == {}`. 0050 은 스펙대로 「있는 행의 묶음 · 종류 바꿈 · 「직접 입력」 지움」만 하고 행을 새로 넣지 않는다(새 병원 기본 행 = `ensure_shift_types` · OQ-00-9) — 코드는 맞다.
- 고침: 시험 `_seed` 가 0047 얼린 값(`DEFAULTS`)으로 그 병원 9행을 넣어 「0047 때 있던 병원」을 흉내 낸다(`_defaults_0047()` — migration 파일을 읽음).

## 2. `test_schedule_db.py::test_팀_제출_총괄_병합_충돌_확정_근무일` — MissingGreenlet
- 근거(로그 :147 · 시험 :190): `keep = rows[...].id` 를 `await session.rollback()` **뒤에** 읽었다. rollback 은 세션의 ORM 행을 만료시키고, 만료 속성 접근은 동기 지연 읽기 → async 세션에서 `MissingGreenlet`. 서비스 코드 경로가 아니다(시험이 쥔 ORM 객체).
- 고침: `keep` 을 rows 를 읽은 직후(rollback 전)로 옮김.

## 변경 파일
- `backend/tests/migrations/test_staff_schedule_migration.py`
- `backend/tests/day/test_schedule_db.py`

## 검증
- `scripts/test.sh --workers 1 backend/tests/migrations/test_staff_schedule_migration.py backend/tests/day/test_schedule_db.py -q` → **6 passed**(첫 실행은 내 시험 SQL 의 f-string 빠짐으로 1 failed → 고쳐 다시 1회)
- ruff · mypy(두 파일) 통과
