# day-room-board backend fix-2 결과 보고 (코드 검수 r2 반영)

## 상태: done

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · 커밋 · push · PR 안 함 · backend 만(템플릿 · frontend 무변경).

## ID → 고친 곳 → 시험

| ID | 고친 곳(파일:줄) | 무엇 | 시험 |
|---|---|---|---|
| **F2** | `day/services/board_events.py:195` `failed_messages` · `:235` `_blocked_messages` | `room_assign.auto_complete` 출처 failed 는 `kos_failed` 메시지를 내지 않는다(규칙 41 ④ · OQ-109 — failed 상태 · 기록 · 뒤 쓰기 막힘은 그대로). 그 실패로 **막힌 같은 방문 뒤 쓰기**(직원 조작)는 그 실패 event 의 `blockedOpIds` → 조작(event)마다 한 번 메시지(`action` · `writeId` = 그 조작) — OQ-109 「[귀가 대기] 실패 토스트로 보인다」 유지(전엔 자동 완료 이름으로 한 번 나가던 것) | `emr/test_outbox_system_token.py`: `test_자동_완료가_failed_되어도_실패_토스트는_없다` · `test_자동_완료_실패로_막힌_직원_조작은_그_조작의_토스트_하나` · 회귀 `test_직원_조작_failed_는_지금처럼_토스트_하나` |
| N2 | `day/emr/base.py:104` `WritePlanner.supports(kind)`(추상 · 값 없는 지원 질의) · `day/emr/kos/writes.py:447` `KOS_WRITE_KINDS` · `:476` · `day/services/board_room_assign.py:150` | 가짜 값 `plan` 대신 `supports("complete")` · 계획기 없는 업체(`UnsupportedVendorError`)도 「미지원」(debug 한 줄 · 쌓지 않음). 값 검사(`plan` 의 `WriteNotSupportedError`)는 방문마다 건너뜀 + 요약 `not_planned` | `board/test_board_room_assign_auto.py::test_업체가_완료_쓰기를_지원하지_않으면_값_없이_묻고_쌓지_않는다`(KOS supports · VEGAS 0건) |
| N3 | `board_room_assign.py:47` `_warn_no_system` | 시스템 계정 직원 없음 warning = 같은 병원 1시간에 1번(프로세스마다) · 그 사이 debug(코디 결정) | `test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다`(3회차 → warning 1줄) |
| N4 | `tests/day/board/test_board_room_view_api.py:266` | 지운 방에 앉은 방문 1 · 10 두 경우 쿼리 `== 3` 추가 | 같은 시험 |
| N5 | (코드 무변화) | savepoint 안 **DB 문장 실패**(transaction aborted)도 되돌리고 회차 commit | `test_자동_완료_DB_오류도_savepoint_만_되돌리고_회차는_commit`(`_failed_today` 를 없는 테이블 SQL 로) |
| N6 | `day/emr/outbox_delivery.py:201`(`send_pending(renewed=)`) · `day/services/emr_sync.py:350`(회차가 집합 하나) · `:379` · `:490`(`_chain_room_assign` 연쇄 보내기에 같은 집합) | 「시스템 토큰 새로 받기 = 회차당 한 번」을 실제로 회차 단위로 — 첫 보내기 · 같은 회차 이벤트 연쇄 보내기가 같은 집합 | `test_회차가_넘긴_집합이면_연쇄_보내기까지_새로_받기는_한_번` |
| N7 | `day/schemas/board_room_view.py:65` `RoomNameView(id: str, title: str)` · `RoomColumnView.room` · `RoomHoldItemView.toRoom` → `dtos/board_views.py` 재생성(`RoomNameViewData`) | 방 칸 · ④ 의 방 이름은 계약상 null 불가(판 카드 `RoomView` 는 그대로 `str | None`) | `test_projection_contracts` · `test_api_contracts` · 기존 roomView 시험 |
| N9 | `day/emr/outbox_delivery.py:286` | 시스템 토큰 두 번째 401 → `logger.warning("outbox system token rejected twice hospital=… op=… path=…")`(토큰 값 없음) | (로그 — F1 시험 경로) |

N1 · N8 = frontend 몫.

## 검증

- `./scripts/test.sh -q backend/tests/architecture backend/tests/devtools backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications backend/tests/day/test_reservation_stream.py` — **1406 passed**(182s · 코디 전체 실행 없음 확인 뒤).
- `./scripts/check.sh --static` — **exit 0**(structure · ruff · format · mypy · taut-audit · taut-check · frontend). `scripts.devtools.contracts` 일치. migration 없음.

## 계약

- `roomView` 이름 · 모양 · 값 그대로 — `room` · `toRoom` 의 `title` 타입만 `str | None` → `str`(서버는 이미 null 을 내지 않음 · 웹 · 앱 무영향).
- `kos_failed` 메시지 모양 그대로 — 자동 완료 실패는 안 냄 · 막힌 직원 조작은 그 조작 이름 · 묶음 id 로 냄.

## 코디가 확인할 것

1. F2 의 「막힌 뒤 쓰기 토스트」 — 지금까지는 자동 완료 이름(`action = room_assign.auto_complete`)으로 한 번 나갔고, 이제 막힌 직원 조작마다(`action = visit.home` 등 · `writeId` = 그 조작) 낸다. 막힌 뒤 쓰기가 없으면 메시지 0.
2. N3 의 1시간 간격은 프로세스(worker)마다 기억 — worker 가 여럿이면 각자 1시간 1줄.
