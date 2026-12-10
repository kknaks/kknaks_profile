# day-status-fix1 고침 3 — backend 결과 보고 (검수 2 WARN 5 + QA 2 출력 문구 + KOS local 해제)

## 상태: done

미커밋 C 위 · 커밋 안 함 · 로컬 스택 · 로컬 DB 안 건드림(시험 = `scripts/test.sh` 격리 인프라).

## 고친 것

| # | 자리 | 고침 | 시험 |
|---|---|---|---|
| W1 | `backend/day/policies/staff_roster.py` `_accounts` | 같은 계정 id 를 두 이름이 쓰면 `RosterInputError("rows has the same account for two names")`(종료 1 · dry-run 에서도 같은 자리에서 막힘). 같은 이름 · 같은 계정 두 줄은 그대로 됨 | `test_staff_roster_rules` `test_W1_…` |
| W2 | 같은 파일 `_people` · `parse_file` | 직군 값이 dict = `RosterInputError("role must be a list")` · 사람 칸 0 = `RosterInputError("no people in file")`(종료 1 — 빈 파일이 그 달 근무표를 지우지 않음). `branch` 같은 글자 키는 그대로 건너뜀 | `test_W2_…` 둘(빈 days · memo 만 · 빈 직군 · dict 직군 · 글자 키) · 기존 윤년 시험은 사람 1칸으로 고침 |
| W3 | `backend/tests/day/test_hospital_board_db.py`(새 시험) | 오늘 work · 오늘 day_off · 지운 work · 어제 work · 다른 병원 work → `extras(...).working == {오늘 work 직원}` · `day_start` = UTC 15:00(= KST 0시 → 현지 날짜 다음 날) · 이틀 전 = 빈 집합 | 새 1 |
| W4 | `backend/tests/day/test_hospital_board_rules.py` | 빈 단언 지우고 새 시험 — 비활성 · 시스템 · 직무 없는 직원을 세계에 더해 `working` 에 넣어도 `listed_staff()` · 직원 탭에서 빠짐 | 새 1 |
| W5 | `backend/runtime/staff_roster.py` 머리말 · `docs/development/deployment.md` 「근무표 넣기 (prod)」 새 절 | ① `jq -s '.[0] * .[1]' <근무표> <매핑> > merged.json` ② `docker compose -p day-prod -f /opt/day/prod/compose.yaml --env-file /etc/day/prod/compose.env exec -T api python -m runtime.staff_roster --hospital <uuid> --file /dev/stdin --dry-run < merged.json`(docker cp 0600 파일 못 읽음 주의) ③ 못 찾음 0 · 확인 필요 0 → `--dry-run` 빼고 실행 → merged.json 지움 · 출력 · 종료 코드 · 되돌리기. 비밀값 · 실명 0 | 문서 |
| QA 2 | `backend/day/services/staff_roster.py` `format_summary` | 안 쓴 실행(dry-run · 확인 필요 종료 2) = 「넣을 N · 지울(그 달 import) N」 · 쓴 실행 = 「넣음 N · 지움 N」 — SPEC-000 ⑳ dry-run 문구(「넣을 행 수 · 바뀔(지울) 행 수」) 안에서. 머리 줄 「· 안 씀 / 씀」 그대로 | `test_staff_roster_db` runtime 시험에 dry-run 출력 단언 |

## 검증 (바꾼 · 새 시험만 · 1회)
- `scripts/test.sh --pure` `test_staff_roster_rules` · `test_hospital_board_rules` → **62 passed**
- `scripts/test.sh`(격리 인프라) `test_hospital_board_db` · `test_staff_roster_db` → **14 passed**
- ruff check · format · mypy strict(바꾼 7 py) → **0**
- 실 12월 JSON 다시(DB 없음 · 변환만): 칸 521 · 이름 30/30 · note 5종 전부 변환 · 확인 필요 0 — W1 · W2 검사에 안 걸림

## KOS 데모 표시 local 로그인 해제 (코디 추가 지시)
- 로컬 스택 내려간 것 확인(포트 11440 LISTEN 없음) 뒤 · 앞과 같은 방식(`/private/tmp/day-status-fix1-be/release_local.py` · env 경로 읽기만 · `check_demo_tenant` 통과 뒤 · 새 로그인 없음)

| | 전체 | local | 다른 표시 |
|---|---|---|---|
| 전 | 4 | 1 | 3 |
| 후 | 3 | 0 | 3 |

- 해제 1 · 실패 0 · 다른 표시 3 그대로 → 빈 자리 2.

## 사용자가 실물에서 만날 자리
- 근무표 dry-run 출력 「넣을 · 지울」 · 실행 출력 「넣음 · 지움」.
- 빈 근무표 · 꼴이 다른 내보내기 · 한 계정을 두 이름이 쓰는 매핑 = 종료 1(아무것도 안 씀 · 그 달 근무표 그대로).
- prod 넣기 절차 = deployment.md 「근무표 넣기 (prod)」.

## 이슈
- 없음. (격리 시험 컨테이너 `day_test_3634a9a4b80f-*` 가 떠 있었음 — 다른 실행 것 · 손대지 않음)
