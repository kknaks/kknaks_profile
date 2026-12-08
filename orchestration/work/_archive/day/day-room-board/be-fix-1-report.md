# day-room-board backend fix-1 결과 보고 (코드 검수 r1 반영)

## 상태: done

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · 커밋 · push · PR 안 함 · backend + `scripts/devtools/contracts.py`(W5 지시) 만. frontend · mobile 병렬 변경은 건드리지 않음.

## ID → 고친 곳 → 시험

| ID | 고친 곳(파일:줄) | 무엇 | 시험 |
|---|---|---|---|
| **F1** | `day/emr/outbox_delivery.py:276`(`except StaffTokenRejected`) · `:313` `_send_failed` · `:104` `_deliver` · `:197` `renewed` | 시스템 출처 op 의 두 번째 401 = 보내기 오류(`decide_after_send` → attempts+1 · 재전송 · 3번째 failed + 같은 방문 뒤 쓰기 막힘). 강제 재발급은 한 op 한 번 + **회차당 한 번**(같은 회차 다른 방문은 새로 받은 토큰을 다시 읽기만 — 공유 토큰을 흔들지 않음) | `emr/test_outbox_system_token.py`: `test_새로_받은_시스템_토큰도_401_이면_보내기_오류_상한_뒤_failed_뒤_쓰기_막힘`(옛 「기다린다」 시험 대체) · `test_한_회차에_여러_방문이_401_이어도_시스템_토큰_새로_받기는_한_번` · `test_시스템_계정_토큰이_401_이면_새로_받아_한_번_다시` |
| W1 | `day/services/board_room_assign.py:212` `complete_isolated`(savepoint · 경고 = 오류 이름만) · `day/services/emr_sync.py:297` | 자동 완료 예외가 일정 회차를 되돌리지 않음(공지 · 동행 정리와 같은 격리) | `board/test_board_room_assign_auto.py::test_자동_완료가_실패해도_그_일정_회차는_commit_된다` |
| W4 | (코드 무변화 — 동작 확인) | 완료된 「방 배정」 + 점유 카드 복귀 = `complete:false` → `cancel-flow-tasks DELETE` → `change-tasks-room` · 사본 canceled · 그 회차 자동 완료 0 | `test_board_room_assign_auto.py::test_복귀하기는_자동_완료된_방배정도_완료_풀기_삭제_순서_그대로` |
| W5 | `scripts/devtools/contracts.py:14`(`PROJECTIONS` = 값 파일 → 스키마 파일 여럿) · `:32` `visit_Subscript`(Annotated 벗김) · `:21` `QUOTED`(겹따옴표) · 새 `day/schemas/board_room_view.py`(RoomView · CustomerView 옮김 + 방 칸 다섯 · 명시 매퍼) · `day/schemas/board_responses.py`(HEAD 명시 매퍼 그대로 되돌림 · `BoardResponse` 명시 if/else) · 새 `day/policies/board_room_rules.py`(`BoardRoomPolicy` — 방 이동 · 점유 · 복귀 · 원래 방 · 방 목록 순 그대로 옮김) | 줄 수: `board_responses.py` 700 → **672** · `board_room_view.py` 166 · `board_rules.py` 693 → **556** · `board_room_rules.py` 162 · `dtos/board_views.py` 재생성(두 스키마 파일에서) | `tests/architecture/test_schema_derivation.py::test_several_sources_one_projection_annotated_unwrapped_double_quotes` + 기존 시험 새 시그니처 · `test_projection_contracts` · `test_api_contracts` 에 `board_room_view` 추가 |
| W9 | `board_room_assign.py:133`(업체 미지원 = 회차에 한 번 판정 · 로그 1줄) · `:203`(외부 id 없음 · 오늘 failed 로 뺀 sequence = 회차 요약 1줄 · 쌓았으면 info · 아니면 debug) | 10초마다 방문별 같은 로그 되풀이 없앰 | (로그 — 동작 시험은 A1 그대로) |
| L1 | `day/services/board_rooms.py:203-206` | docstring — 완료된 「방 배정」도 같은 순서 · [귀가 대기]는 완료(규칙 17) | — |
| L2 | `board_room_assign.py:143` | 후보를 `lock_visits`(일정 반영과 같은 키 · 같은 정렬) 한 번으로 잠금 | A1 · A4 동시 시험 |
| L3 | `board_room_assign.py:136-138` | 시스템 계정 직원이 없으면 쌓지 않음 · 회차당 warning 1줄(결정대로) | `test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다` |
| L4 | `board_room_assign.py:203` | 오늘 failed 로 뺀 sequence 수를 회차 요약에 | — |
| L5 | `board_room_view.py:78 …` `kind: Literal["card"|"pre"|"hold"]` · `stage.key: Literal[...]` · `items: list[Annotated[…, Field(discriminator="kind")]]` | OpenAPI 에 값 목록 · 판별자 · 값 파일도 `Literal["card"]`(겹따옴표) · presentation `PRE_KEYS` | 위 생성기 시험 · `test_projection_contracts` |
| L6 | `day/presentation/board_room_view.py:125`(`gone` = 앉은 방 ∪ 점유 방) | 지운 방을 점유로 잡았으면 그 칸을 맨 뒤에(결정대로) | `board/test_board_room_view.py::test_지운_방을_점유로_잡았으면_그_방_칸을_맨_뒤에_그린다` |
| L8 | `day/queries/board.py:285` docstring | 오늘 행만 읽는 거름 = 판 방문이 오늘 방문이라 결과 같음(`load_world` 와 같은 거름)을 적음 | — |
| L10(서버) | `board_room_view.py:77` `room_title` · `day/dtos/board_state.py:52` `gone_rooms` · `day/queries/board.py:300`(지운 방 저장 이름 · 쿼리 1개 · sort=room 만) | `room.title` · `toRoom.title` 을 null 로 내지 않음 — 병원 방 목록 → 지운 방 저장 이름 → 카드 방 이름 → 빈 글자 | `test_방_이름은_null_을_내지_않는다` · `test_board_room_view_api.py::test_지운_방에_앉은_방문은_그_방_칸을_맨_뒤에`(저장 이름) |

결정으로 코드 무변화: L7(planner 문서) · L17(그대로).

동작 바뀐 것 하나: `toRoom.title` · 칸 머리 이름이 이제 **병원 방 목록의 이름**을 먼저 쓴다(전엔 카드의 `room_title` — 같은 값이지만 지운 방 · 이름 없음 처리 통일). 시험 기대값 1줄 고침(`test_칸_안은_…` 의 `toRoom.title`).

## 검증

- `./scripts/test.sh -q backend/tests/architecture backend/tests/devtools backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications backend/tests/day/test_reservation_stream.py` — **1398 passed**(185s).
- 그 뒤 판별자 Field 설명만 더하고 다시: `architecture` + 방 칸 · 앱 칸 · SSE 시험 — **366 passed**.
- `./scripts/check.sh --static` — **exit 0**(structure · ruff · format · mypy · taut-audit · taut-check · frontend 전부). `uv run mypy` 664 files no issues. `scripts.devtools.contracts` 일치.
- migration · 새 KOS 명령 없음.

## 계약

- `roomView` 이름 · 모양 · 순서 그대로(값 타입만 `str` → `Literal` 로 좁힘 — 값은 같음). `sort` 없으면 키 없음 그대로. `kind` 판별자는 OpenAPI 에 `discriminator` 로 보임.
- 웹 컨텍스트 이름 그대로 `snapshot.roomView`.

## 코디가 확인할 것

1. 생성기 바뀐 모양: `PROJECTIONS` 가 「값 파일 → 스키마 파일 여럿」 — `dtos/board_views.py` 머리가 `Generated from day.schemas.board_room_view, day.schemas.board_responses.` · `RoomView` · `CustomerView` 스키마가 `schemas/board_room_view.py` 로 옮겨 감(값 TypedDict 는 같은 `dtos/board_views.py` — import 경로 무변화).
2. F1 의 회차당 1번 재발급 — 한 회차에 여러 방문이 401 이면 첫 방문만 새로 받고 나머지는 그 토큰으로 한 번 더(또 401 이면 보내기 오류). 실물 OQ-110 ⓔ 는 코디 E2E.
