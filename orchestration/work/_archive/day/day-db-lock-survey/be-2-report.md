# day-db-lock-survey backend 2차 결과 보고 — 검수 review-1 W-1 · W-2

## 상태: done (같은 워크트리 · 미커밋)

## 1. W-1 — 회차에서 빠진 오늘 방문은 「불러오지 못했어요」 (안 a)

**길(어댑터 역할 규칙 지킴)**: 어댑터는 값만 싣고 DB 는 participant(`sync_schedule_sales`)가 쓴다.

| 단계 | 파일 | 내용 |
|---|---|---|
| 어댑터 | `emr/kos/__init__.py` `fetch_schedules` | `schedule_sale` 예외 때 `sales_skipped += 1` 과 함께 그 행의 외부 id(있을 때)를 모은다 |
| 값 | `emr/normalized.py` `NormalizedSchedulesData.sales_skipped_external_ids` | 새 칸(기본 `()`) |
| 일정 회차 | `services/emr_sync.py` `RunResult.sales_unread` | 회차가 받은 응답의 그 id 들 |
| 발행 | `tasks/emr.py` → `emr_sale_sync.sales_message(unread=)` | 메시지 `"unread"`(있을 때만 · 정렬 · 중복 제거 — 없으면 메시지 모양 전과 같음) |
| 구매 회차 | `emr_sale_sync.run_sales_message` → `run_sales(unread=)` → `apply_prescriptions(hospital_checked=True, unread=)` | |
| 반영 | `emr/sync_schedule_sales.py` `apply_prescriptions` | `unread` 방문(이번 `sales` 에 없는 것만)을 같은 `lock_visits` 에 넣어 잠근 뒤 `prescriptions_read_ok = NULL` — `WHERE read_ok IS NOT NULL` 이라 **바뀔 때만** 쓴다. 방문 시각 · 병원 시각은 건드리지 않는다 |

**판정**: `known` 은 `read_ok is True` 를 요구하므로 NULL 이면 병원 시각이 신선해도 known 거짓 → 처방 있음이어도 · 없어도 **unavailable**(방문 시각이 있으므로 「처음 본 방문 → recorded」 갈래도 안 탐). 다시 보이면 `read_ok`(NULL ≠ True)가 바뀐 것이라 그 회차가 방문 시각 · 값을 다시 쓰고(순서 가드 `observed_at > max(방문, 병원)` 통과) 원래 판정으로 돌아온다. 옛 판과 비교: 옛 판도 그 방문은 `max_age` 뒤 unavailable — 이제는 바로 unavailable(더 보수적 · 「처방 없음」 단정은 없음). 날짜 최신화 · 백필(`hospital_checked=False`)은 `unread` 를 보지 않는다.

## 2. W-2 — 상한 초과 잠금 생략을 세고 경고

- `emr/sync_tasks.py` `lock_row_visits(session, hospital, rows) -> int` — 잠그지 못한 방문 수(0 = 잠갔거나 없음). 상한 초과면 `WARNING emr visit lock skipped hospital=<id> visits=<n> limit=300` 한 줄(병원 id · 수만)
- `emr/sync_kos_keys.py` `Applier.apply` — `counts.missing["visit_lock_skipped"] = n` (`_log_result` 의 결과 줄 · 백필 tally `missing.visit_lock_skipped` 에 실린다)
- `SKILL.md`(verify-day-chart) 해당 문장에 「`visit_lock_skipped` 로 세며 WARNING 한 줄」 덧붙임
- W-3 은 그대로(지시대로).

## 3. 시험

| 시험 | 무엇 |
|---|---|
| `tests/day/board/test_prescription_unread.py`(새 · infra) | 화면 끝까지: 처방 없음 확인 → 다음 회차에서 그 방문만 `unread` · 병원 시각 신선 → **「처방 여부를 불러오지 못했어요」** · `read_ok` NULL → 다시 보이면 「처방 없음」. **대조군**: NULL 쓰기를 빼면 이 시험이 실패함을 확인 후 되돌림 |
| `tests/day/emr/test_sync_same_value_writes.py` 새 1건 | 상한 0 으로 바꾸면 다른 tx 가 방문 잠금을 쥐어도 기다리지 않고 쓰며 `missing == {"visit_lock_skipped": 1}` · WARNING 줄 정확히 한 줄 |
| 같은 파일 기존 (e) | 새 반환값(`== 0`)으로 고침 |
| `tests/day/emr/test_sale_sync_rules.py` | 어댑터: 참조 뽑기가 터지면 `sales_skipped_external_ids` = 그 일정 id 전부(정상이면 `()`) · 메시지 `unread` 정렬 · 중복 제거 · 없으면 칸 없음 |

## 4. 검증 — 수치

- 새/고친 시험 `scripts/test.sh -q test_prescription_unread.py test_sync_same_value_writes.py` → **9 passed**
- `scripts/test.sh --pure -q` → **2708 passed**(정형검증 hash 포함)
- `uv run mypy` → Success (902 files) · `ruff check backend scripts` 통과 · `ruff format --check` 통과(946 files)
- 정형검증 hash: `sync_kos_keys.py` storage hash 만 다시 drift → 같은 방식으로 갱신(허락 유지 · 다른 파일 · 함수 hash 는 그대로)
- 전체 `scripts/check.sh`(정적 + taut + frontend + 격리 인프라 전체 · `tests/day/emr` 포함) · `verification_formal evaluate`: §6

## 5. 계약

- 화면 · API 모양 변경 없음. 처방 3상태: 정상 경로 같음 · W-1 경우 「처방 없음」 단정 없어짐(사용자 결정 「지금과 같다」 쪽으로).
- 구매 태스크 메시지: `"unread"` 칸이 **있을 때만** 붙는다. 옛 메시지(칸 없음)는 `()` 로 읽혀 전과 같다 · 새 메시지를 옛 worker 가 받아도 모르는 칸이라 무시된다(배포 순서 무관). task name 은 그대로.

## 6. check.sh · 정형 평가

- `scripts/check.sh` → **All requested checks passed · 3801 passed**(정적 · mypy · ruff · format · taut audit/check · frontend · 격리 인프라 전체) · 증거 `.local/checks/20261207-234204-36808`
- `verification_formal evaluate --run-dir .local/verification/chart-formal-333-2` → **accepted: true · database_bridge_executed: true**
