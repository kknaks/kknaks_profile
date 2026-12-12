# day-happycall-schedule — backend 고침 6 결과 보고 (데모 근무표 스크립트 로컬 실행)

## 상태: done — 실제 로컬 실행 성공 · 변환은 dry-run 만

## 원인 1 — 「attached to a different loop」(코디 보고 오류)
- `scripts/seed_demo_roster.py` 가 `asyncio.run` 을 **두 번** 불렀다: 후보 읽기(`demo_roster_candidates`) · `--apply` 넣기(`run_demo_roster`). 엔진은 `common.db` 모듈 전역이라 첫 루프에 묶이고 두 번째 루프의 세션이 그 연결을 쓰다 죽음.
- 고침: DB 일은 `asyncio.run` **한 번**(`_with_db`) 안에서 후보 읽기 → (`--apply`) 넣기 · 끝에 `dispose_engine`. 경로 검사 · JSON 파일 쓰기는 루프 밖(동기).
- `runtime.schedule_convert` 는 이미 `asyncio.run` 한 번 + `dispose_engine` — 같은 위험 없음(변경 없음).

## 원인 2 — 고친 뒤 실행해 보니 변환 dry-run 이 「못 찾은 유형 1」(종료 2)
- 근거(로컬 DB 읽기): 이 데모 병원은 근무 유형을 0050 **뒤에** 기본 8행으로 받아 옛 「직접 입력」 행이 아예 없다. 데모 넣기가 시각 꼴 note(`11시~18시30분`) 칸을 `shift_type_id` NULL · `shift_name` 「직접 입력」으로 썼고, 변환은 스펙대로 그 칸을 「못 찾은 유형」으로 셈.
- dev · prod 의 실제 12월 행은 0050 이 지운 「직접 입력」 행을 가리키므로 변환이 「직접 입력 → 종일」로 처리한다 — 로컬 e2e 입력이 그 꼴과 다르게 만들어지던 것.
- 고침(`services/demo_roster.py` · 데모 넣기만): 옛 「직접 입력」 행이 하나도 없는 병원이면 넣을 때 **지운** 「직접 입력」 행을 하나 둔다(0050 이 기존 병원에 남긴 모양 그대로 · 고르는 목록에 안 나옴) · note 변환은 그 이름을 자리 값으로 알아본다. 변환 규칙은 그대로.

## 실제 실행(로컬 · 데모 병원 db347709 · 2026-12)
| 명령 | 결과 |
|---|---|
| `seed_demo_roster.py --apply --dry-run` | 칸 537 · 넣을 537 · 지울 0 · 못 찾은 직원 0 · 확인 필요 note 0 · 종료 0 |
| `seed_demo_roster.py --apply`(첫 성공) | 넣음 537 · 종료 0(이때는 원인 2 전 — 「직접 입력」 1칸 유형 NULL) |
| `seed_demo_roster.py --apply`(원인 2 고친 뒤 다시) | 칸 537 · 넣음 537 · **지움(그 달 import) 537**(앞 실행 행 교체) · 못 찾은 직원 0 · 확인 필요 note 0 · **종료 0** |
| `python -m runtime.schedule_convert … --dry-run`(backend 에서) | 대상 직원 A **25** · 날 D 31 · 확정 칸 **775** · 출근 칸 W **457** · 휴무로 채움 **318** · 직접 입력→종일 **1** · 대상 밖 행 X **80** · 못 찾은 유형 **0** · 지금 살아 있는 행 **537**(= W + X) · 그 달 이미 있음 0 · 휴무/종일 없음 0 · **종료 0** · 변환 실행은 안 함 |
- 참고: `python -m runtime.schedule_convert` 는 `backend/` 에서 돌려야 한다(레포 루트에서는 `runtime` 모듈을 못 찾음 — api 컨테이너 기준 명령이라 그대로).
- 로컬 DB 에 쓴 것: 이 병원 12월 `import` 행(537 넣고 앞 537 지움) · 지운 「직접 입력」 근무 유형 1행.

## 변경 파일
- `scripts/seed_demo_roster.py` · `backend/day/services/demo_roster.py` · 시험 `backend/tests/day/test_demo_roster_db.py`(새)

## 검증
- `scripts/test.sh --workers 1 test_demo_roster_db.py test_demo_roster_rules.py tests/scripts/test_seed_demo_roster.py` → **48 passed**
- ruff · ruff format · mypy(1096 files) 통과
