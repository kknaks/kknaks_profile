# day-happycall-schedule — backend 고침 1 결과 보고

## 상태: done (DB 시험 실행만 pending)

- 워커: day backend · task_dfdf67993fdd · 2026-12-11 · 커밋 없음
- 원인(프론트 리포트 85행): 총괄 화면 패널 = 원장 + 「총괄」 같이 볼 팀 → 끈 팀 칸은 화면이 안 보냄 → 서버가 「안 보낸 칸 = 빈 칸」으로 채워 그 팀 제출값이 빈 칸(확정 때 「종일」)으로 덮였다.

## 수행
| 파일 | 내용 |
|---|---|
| `backend/day/policies/schedule.py` | `keep_absent_teams(sent, month, roster, kept)` — 몸통에 직원이 하나라도 있는 팀 = 그 팀 칸 전부(안 보낸 칸 = 빈 칸 · 지금 규칙) · 직원이 하나도 없는 팀(원장 포함) = `kept` 값 그대로(없으면 빈 칸) |
| `backend/day/services/schedule_writes.py` | `_stage_chief`(총괄 [임시저장] · [확정] 공통) — 칸 검사를 `fill_missing=False` 로 한 뒤 `keep_absent_teams` · `kept` = `_chief_kept`: 지금 총괄 초안 칸 · 초안이 없으면 각 팀 최신 제출본 칸(원장 = 빈 칸). 팀장 쓰기 · 조회 [저장] 규칙은 그대로 |
| `backend/tests/day/test_schedule_rules.py` | 순수 시험 1(안 보낸 팀 = 지킨 값 · 지킨 값 없음 = 빈 칸 · 보낸 팀 = 안 보낸 칸 빈 칸) |
| `backend/tests/day/test_schedule_db.py` | infra 시험 1 — 간호 v1 제출(1/5 휴무) → 총괄이 원장 칸만 보내 저장 · 확정 → 등록 화면 간호 칸 유지 · `staff_work_day` 간호 1/5 = `day_off` |

## 검증
- `pytest -q tests/day/test_schedule_rules.py tests/day/test_schedule_db.py` → 24 passed · 5 skipped(infra — 격리 DB 없음 · docker 금지 → pending, `scripts/test.sh` 로 확인 필요)
- `ruff check`(바꾼 4 파일) 통과 · `mypy`(전체) Success 1087 files

## 주의
- 지킨 값의 병합 표시(자동 반영 점)는 초안이 있으면 그대로 남는다(칸 갈아 끼울 때 표시 옮김 — 앞 구현 그대로).
- 「몸통에 그 팀 직원이 하나라도 있음」 판정 = 보낸 칸의 직원이 지금 명단에서 그 팀인지. 화면이 패널을 켜 두고 빈 칸만 보낸 팀은 지금처럼 빈 칸.
