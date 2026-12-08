# day-room-board backend fix-3 결과 보고 (코드 검수 r3 LOW P1 ~ P6)

## 상태: done

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · 커밋 · push · PR 안 함 · backend 만.

## ID → 고친 곳 → 시험

| ID | 고친 곳(파일:줄) | 무엇 | 시험 |
|---|---|---|---|
| P1 | (코드 무변화 · `day/emr/kos/writes.py:447` `KOS_WRITE_KINDS` 그대로) | `WriteIntent` 의 `kind` 전부 == `KOS_WRITE_KINDS` 를 시험으로 묶음 — 새 쓰기 종류를 `plan` 에만 더하면 이 시험이 먼저 깨짐 | `emr/test_kos_board_contract.py::test_KOS_지원_조작_목록은_쓰기_의도_종류와_같다` |
| P2 | `day/services/board_room_assign.py:144-151` docstring | 로그 = 미지원 병원마다 프로세스에서 info 한 번 · 시스템 직원 없음 같은 병원 1시간에 warning 한 번(그 사이 debug) | — |
| P3 | (코드 무변화) | `run_outbox` 의 첫 `send_pending` 과 같은 회차 이벤트 연쇄 `send_pending` 이 **같은 `renewed` 집합**을 받는지(배선 회귀 막이) | `board/test_board_room_chain.py::test_쓰기_큐_회차는_첫_보내기와_연쇄_보내기에_같은_새로_받기_집합을_넘긴다` |
| P4 | `day/services/board_events.py:222` `_failed_message(record_id=)` · `:240` `_blocked_messages` · `day/schemas/events.py:89` `KosFailedEvent.eventId` 설명 | 자동 완료 실패에 막힌 조작 메시지의 `eventId` = **그 조작의 첫 막힌 쓰기 행 id**(조작마다 다름) · 계약 설명에 「실패 event · 자동 완료 실패에 막힌 조작이면 그 막힌 쓰기 행 (메시지마다 다름)」. 서버 · 웹 · 앱 어디도 `eventId` 를 event_log 로 되찾지 않음 확인(SSE 로 그대로 넘기기만) | `emr/test_outbox_system_token.py::test_막힌_직원_조작이_여럿이면_메시지마다_eventId_가_다르다` |
| P5 | `board_room_assign.py:170`(시스템 직원을 찾으면 `_no_system_warned.pop`) · `:58` docstring | 다시 없어지면 바로 warning | `board/test_board_room_assign_auto.py::test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다`(복원 → 1건 쌓음 → 다시 지움 → warning 2번째) |
| P6 | `board_room_assign.py:49` `_tell_unsupported` · `:164` | 업체 미지원 = 프로세스 시작 뒤 병원마다 info 한 번 · 그 뒤 debug | `test_업체가_완료_쓰기를_지원하지_않으면_값_없이_묻고_쌓지_않는다`(3회차 → info · debug · debug) |

## 검증(코디 전체 실행 중 — 고친 시험만)

- `./scripts/test.sh -q` `emr/test_kos_board_contract.py` · `emr/test_outbox_system_token.py` · `board/test_board_room_assign_auto.py` · `board/test_board_room_chain.py` · `architecture/test_event_contracts.py`(eventId 설명 바꿈) — **81 passed**.
- `uv run ruff check day tests` · `ruff format --check` 통과 · `uv run mypy` 664 files no issues.

## 계약

- `kos_failed` 모양 그대로 — `eventId` 값만: 자동 완료 실패로 막힌 조작 메시지는 그 막힌 쓰기 행 id(그 밖 메시지는 지금처럼 실패 event id).
