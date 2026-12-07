# [backend] 10차 — PR #329 CI 실패: taut-check(역할 구조)

같은 워크트리(머리 `32561a95` push 됨) · 고친 뒤 커밋하지 마라(코디가 커밋 · push).

CI run 47556579093 `taut-check` 2 실패 — `backend/day/emr/room_hold.py`(역할 = adapter):
- :25 `sqlalchemy` · :26 `sqlalchemy.ext.asyncio` → 「Role adapter imports DB module」
- :30 `day.emr.outbox_persistence`(role participant) · :31 `day.emr.sync_tasks`(participant) → 「disallowed role participant」
- :35 `day.models`(role model) → 「disallowed role model」

고칠 방향: `room_hold.py` 는 KOS 상세를 읽어 판정하는 **순수 부분만** 남기고(adapter 가 허용하는 import 만), DB 를 만지는 부분(행 지우기 `update` · OutboxRow · 세션)은 participant 역할 모듈(예: `outbox_delivery.py` 쪽 · 기존 관례 따라)로 옮긴다. `card_room_of` · `is_room_assign` 이 필요하면 허용 역할로 옮기거나 같은 판정을 순수 함수로. 역할 규칙은 `taut.toml` · AGENTS.md 가 정본 — 먼저 읽어라.

검증(필수): **`scripts/devtools/checking.py` 가 부르는 taut-audit · taut-check 를 그대로 돌려 0 실패** · mypy 전체 · ruff · format · 관련 시험(board · emr · web). 앞으로 새 모듈을 만들면 taut-check 도 돌린다. 보고서 `be-10-report.md`. 완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
