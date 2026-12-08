# day-db-lock-survey backend 3차 결과 보고 — origin/dev 리베이스 · 마이그레이션 0044 · PR #337 갱신

## 상태: done

- 브랜치 `kknaksss/day-db-lock-fix` = `origin/dev`(`ec663a8b`) 위 커밋 하나 **`f4342f0e`**(옛 `1c04335f`). `git push --force-with-lease` 결과는 §4.

## 1. 충돌 목록 · 해결

| 파일 | 충돌 | 해결 |
|---|---|---|
| `backend/day/emr/sync_schedule_customers.py` | import 줄 — dev(`d1daab4c` 고객 기본정보 편집)가 `from dataclasses import replace` 추가 · 우리는 `Mapping` 추가 | 둘 다 둠: `from collections.abc import Mapping, Sequence` + `from dataclasses import replace`. dev 의 보호 칸(`partner_guards.fields` → `replace(table, columns=…)`) 로직은 그대로 — 우리 `SyncTable.write` 는 칸이 모두 빠지면 `DO NOTHING` 이라 dev 의 칸 줄이기와 맞물린다 |
| `backend/tests/migrations/test_alembic.py` | `HEAD` 상수 — dev `0043_staff_languages` · 우리 `0041_prescriptions_checked` | `HEAD = "0044_prescriptions_checked"` |
| (자동 병합 · 확인함) `SKILL.md` · `source-map.json` · `emr/kos/__init__.py` · `normalized.py` · `queries/customers.py` · `emr_sync.py` · `ext_sync.py` · `test_column_snapshot.py` | 충돌 없음 | dev 변경 유지 확인 |

## 2. 마이그레이션

- `20261207_0041_prescriptions_checked.py` → **`20261208_0044_prescriptions_checked.py`** · `revision = "0044_prescriptions_checked"` · `down_revision = "0043_staff_languages"`(dev 체인 `0041_room_type → 0042_staff_away → 0043_staff_languages` 뒤).
- `test_column_snapshot.py` 의 `hospital` 줄 주석 `# 0044` · alembic `HEAD` 상수.
- `ScriptDirectory.get_heads()` → **`['0044_prescriptions_checked']` 하나**. upgrade head 는 격리 PostgreSQL 의 `test_alembic.py`(upgrade · downgrade base · 재upgrade · head 하나)로 확인 — 사용자 로컬 compose DB 는 켜거나 쓰지 않았다(규칙).

## 3. 정형 검증 — dev 의 새 출처 영수증(`sync_receipts`)과 겹침

- dev `d8bef693 refresh chart checks` 이후 `source-map.json` 은 storage hash 에 **`emr/sync_tasks.py` 를 추가**하고, 마지막 실행의 출처(파일 hash · 모드 · 증거 hash)를 `sync_receipts` 로 묶는다. 필수 검사 `test_current_formal_sync_receipts_match_reviewed_source` 가 현재 코드와 영수증을 대조한다.
- drift: `sync_tasks.py` storage hash 1개(우리 `lock_row_visits` · `ROW_VISIT_LOCK_LIMIT` · logger 추가만 — dev 판의 파일이 기록 hash 와 같음을 확인했고, `lock_visits` 등 묶인 함수 hash 는 그대로) + 영수증 4파일(`sync_kos_keys` · `sync_references` · `sync_schedule_sales` · `sync_tasks`).
- 처리(`maintain-day-chart-checks` 스킬 · README 「차트 검증 기록 최신화」 절차 그대로):
  1. storage hash 갱신(`sync_tasks.py`) — 이전 차수와 같은 판단(보충은 모델 actor 아님 · 같은 키 · 같은 순서 잠금)
  2. 리베이스 중(HEAD = `ec663a8b` · 우리 변경 = 미커밋 overlay) 새 폴더에서 **`verification_formal evaluate` → accepted · database_bridge_executed** · **`verification_proof evaluate`(Lean) → accepted**
  3. `verification_maintenance sync` 로 후보 생성 → diff 검토: `source_commit` 512c4a29 → `ec663a8b`(origin 에 있는 commit) · 영수증의 위 4파일 hash · `overlay_sha256` 에 그 4파일 · 증거 hash. 그 밖 변경 없음 → 반영
  4. `test.sh --pure backend/tests/devtools` → 241 passed
- 증거: `.local/verification/chart-formal-337` · `chart-proof-337` · `chart-sync-337`(커밋 안 함).

## 4. 검증 · push

- `scripts/check.sh` 전체(정적 · mypy · ruff · format · taut audit/check · frontend · 격리 인프라 전체) → **All requested checks passed · 3947 passed** · 증거 `.local/checks/20261208-141715-19465` (새 시험 test_sync_same_value_writes · test_prescription_unread · test_prescription_check_time · alembic 포함)
- 정형 평가: formal(TLC 8조합 + PostgreSQL) accepted · proof(Lean) accepted (§3)
- push: `git push --force-with-lease=kknaksss/day-db-lock-fix:1c04335f` → `1c04335f...f4342f0e (forced update)` · `gh pr view 337` → head `f4342f0e` · base `dev` · OPEN

## 5. 남은 것

- PR #337 **본문** 7행이 아직 「migration **0041**」 — 0044 로 고쳐야 한다(본문 수정은 지시 범위 밖이라 손대지 않음 · 코디 확인).
- PR 생성 · 머지 안 함(지시대로). W-3 은 2차 결정대로 그대로.
