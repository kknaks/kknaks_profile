# 리뷰 리포트 — day-db-lock-survey 2차 / code (2026-12-08)

- 대상: 브랜치 `kknaksss/day-db-lock-fix` 커밋 `1c04335f`(PR #337) 중 be-2 변경분(W-1 · W-2). 읽기만 했다.
- 범위: review-1의 W-1 · W-2가 닫혔는지와 새 결함이 있는지만 봤다. 1차에서 확인한 곳은 다시 보지 않았다.

## 판정: PASS

W-1 · W-2 모두 닫혔다. 새 결함은 찾지 못했다. W-3은 지시대로 그대로 두었다(수용).

## 직접 돌린 검증

| 명령 | 결과 |
|---|---|
| `scripts/test.sh -q tests/day/board/test_prescription_unread.py tests/day/emr/test_sync_same_value_writes.py tests/day/emr/test_sale_sync_rules.py tests/day/emr/test_prescription_check_time.py tests/devtools/test_verification_formal.py` | **58 passed** |
| `uv run mypy` (레포 루트) | **Success · 902 files** |
| `scripts/check.sh --pure` (ruff · format · mypy · **taut audit/check** · frontend · pure 시험) | **All requested checks passed** · 증거 `.local/checks/20261207-235908-51866` |

격리 인프라 전체(`check.sh` 무인자)와 정형 평가는 다시 돌리지 않았다. be-2 §6의 수치(3801 passed · `accepted: true`)를 인용한다.

## W-1 — 닫힘

- 흐름 확인:
  1. 어댑터 `emr/kos/__init__.py:340~349` 가 `schedule_sale` 예외 행의 외부 id를 모은다. **값만 싣고 DB에 손대지 않는다.** taut-check 통과로 어댑터 역할 규칙도 지킨다.
  2. `normalized.py:545` `sales_skipped_external_ids` → `emr_sync.py:299 · :393` `RunResult.sales_unread`(마지막 응답 것)
  3. `tasks/emr.py:135` → `sales_message(unread=)`(`emr_sale_sync.py:139~` · 있을 때만 · 정렬 · 중복 제거)
  4. `run_sales_message:388` 이 문자열만 걸러 읽는다 → `run_sales(unread=)` → `apply_prescriptions(hospital_checked=True, unread=)`
- 반영(`sync_schedule_sales.py:88~107`):
  - unread 방문을 이번 `sales` 방문과 **한 번의 `lock_visits`** 로 함께 잠근다. 정렬된 한 묶음이라 순서 원칙을 유지한다.
  - 그 뒤 `sales` 에 없는 것만 `prescriptions_read_ok = NULL` 로 바꾼다. `WHERE read_ok IS NOT NULL` 이라 바뀔 때만 쓴다. `updated_at` 은 유지한다.
  - 날짜 최신화 · 백필(`hospital_checked=False`)은 `unread` 를 무시한다.
- 판정:
  - `known` 은 `read_ok is True` 를 요구한다(`services/customers.py`). 그래서 NULL이면 병원 시각이 신선해도 known이 거짓이다.
  - `recorded` 갈래는 `checked is None or known` 이다. 방문 시각이 있으니 `checked` 는 None이 아니고 known은 거짓이다. 그래서 처방이 있어도 **unavailable** 이다. 「처방 없음」 단정이 사라졌다. 옛 판은 `max_age` 뒤 unavailable 이었으니 그보다 이르거나 같다.
- 다시 보일 때:
  - 저장된 `read_ok=None` 은 새 값(True/False)과 `is not` 이므로 쓰기 대상이다.
  - 순서 가드 `observed_at > max(방문, 병원)` 는 새 회차라 통과한다. 방문 시각과 값을 다시 쓰고 원래 판정으로 돌아온다.
  - 새 시험 `test_prescription_unread.py:76~128` 이 화면 끝까지 확인한다: 처방 없음 → unread 회차 →「불러오지 못했어요」 · `read_ok` NULL → 다시 보이면 「처방 없음」. be가 대조군(NULL 쓰기 제거 시 실패)도 확인했다.
- 배포 순서(옛 · 새 섞임):
  - 새 worker가 옛 메시지(`unread` 없음)를 받으면 `()` 다. W-1 보정만 빠지고 나머지는 1차 동작과 같다.
  - 옛 worker가 새 메시지를 받으면 모르는 키라 무시한다(`message.get` 꼴).
  - 메시지 모양은 `unread` 가 있을 때만 바뀐다. task name은 그대로다. **안전.**
- 경계 사례(문제없음):
  - 모든 행의 참조 뽑기가 실패하면 `result.sales` 가 비어 메시지를 내지 않는다(`tasks/emr.py:123`). 병원 시각도 오르지 않아 방문 시각이 늙고 unavailable 이 된다. 옛 판과 같다.
  - 오래된 메시지는 `published_at` 검사(`run_sales`)로 통째 버린다. 그래서 unread NULL 쓰기에 따로 관측 시각 가드가 없어도 된다.

## W-2 — 닫힘

- `emr/sync_tasks.py` `lock_row_visits(session, hospital, rows) -> int`:
  - 상한을 넘으면 `WARNING "emr visit lock skipped hospital=%s visits=%d limit=%d"` 한 줄을 남긴다. **병원 id · 수만 있고 실명 · 연락처 등은 없다.**
  - 잡지 못한 수를 돌려준다.
- `sync_kos_keys.py:649~650` 이 `counts.missing["visit_lock_skipped"]` 로 센다. `_add` 는 0이면 넣지 않으므로(`:177~179`) 평소 셈 모양이 바뀌지 않는다.
- 시험: 상한 0에서 다른 tx가 잠금을 쥐어도 기다리지 않음 · `missing == {"visit_lock_skipped": 1}` · WARNING 한 줄(`test_sync_same_value_writes.py`). 통과했다.
- `SKILL.md` 문장 추가와 `sync_kos_keys.py` storage hash 갱신은 `test_verification_formal` 20 passed로 확인했다.

## 새 결함

없음.

## 직원이 실물에서 만날 자리

- KOS 일정 한 행이 깨진 날, 그 방문의 처방전 버튼은 바로 「불러오지 못했어요」가 된다. 옛 판은 약 수십 초 뒤 같은 상태였다. 행이 고쳐지면 다음 10초 회차에 원래 판정으로 돌아온다.

## 참고

- 백필이 300방문을 넘으면 묶음마다 WARNING 한 줄이 남는다. 달 단위라 양은 적다.
