# day-room-board backend 구현 r1 결과 보고 (#289 WP-1 BE)

## 상태: done (A9 로컬 KOS DEMO 실물만 pending — 사람/코디 gate)

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · base `origin/dev` `de0d0dab` · 커밋 · push · PR 안 함. `app/` 는 손대지 않음(mobile 워커 변경 그대로).

## 수행 — 파일 · 모듈

| 파일 | 바꾼 것 |
|---|---|
| `day/services/board_room_assign.py` (새) | 규칙 41 `complete_room_assigns` — 오늘 · 시술 대기 이후(PW · P · PD) · 설정 id 있음 · 안 끝난(`done`/`canceled` 아님 · 지운 행 아님) 「방 배정」 → 방문마다 `change-tasks-complete {scheduleId, sequences, complete:true}` 1건. 방문 잠금(`board:{visit_id}` · `_lock_visit`) 안에서 다시 읽고 판정 · DAY 사본 `done`(+`completed_at`) · `event_log` `room_assign.auto_complete`(actor = 시스템 계정 직원 · payload `{sequences}`) · `sender_staff_id` = 시스템 계정 직원(기록용). 건너뜀 = 반영 대기(pending · sent) 쓰기 있음 · 그 sequence 에 오늘(`event_log.occurred_at` ≥ 오늘 0시) failed 된 자동 완료 · 외부 id 없음 · 업체 미지원(로그) |
| `day/services/emr_sync.py` | `run_schedules` — `outbox.confirm` → `follow_room_assign` 뒤 · `failed_messages` · commit 앞에 규칙 41 호출(자리 고정 · 신호 없음) |
| `day/emr/outbox_delivery.py` | op 출처 분기 — `system_origin(event_id)` = `event_log.type == room_assign.auto_complete` 면 `staff_token` 을 찾지 않고 `adapter.system_write_token()`(transaction 밖) · 401 → `system_write_token(force=True)`(규칙 9 ⓑ) 뒤 한 번 다시 · 또 401 이면 pending 으로 되돌림(세션 끝내기 없음 · 실패로 안 셈) · 토큰을 못 받으면 기존 「토큰 없음」 대기(상한 뒤 failed) |
| `day/emr/base.py` · `day/emr/kos/__init__.py` | `EmrAdapter.system_write_token(*, force)` (기본 None) · KOS = `client.internal_token(force)`(공유 Redis 토큰 · C35) |
| `day/dtos/emr_writes.py` | `ROOM_ASSIGN_AUTO_COMPLETE_EVENT = "room_assign.auto_complete"` (서비스 · 쓰기 큐가 같이 씀) |
| `day/services/board_tasks.py` | [귀가 대기] `CancelRoomTasksWriteData` → `CompleteWriteData(complete=True)` (남은 것만 · 이미 done 이면 안 쌓음) |
| `day/emr/kos/writes.py` | 맨 위 표 — [귀가 대기] 1 = `change-tasks-complete complete=true` · 「방 배정」 자동 완료 행 · `cancel-flow-tasks CANCEL` 은 SPEC-007 W12(상담 중 귀가)로 행 이름 바로잡음(그 쓰기는 그대로 씀) |
| `day/policies/board_rule_values.py` | `PRE_BOARD_STEPS`(상담 진행 → 상담 대기 → 접수) · `ROOM_TAKEN_STEPS` += 상담 대기 · 상담 진행 · `ROOM_ASSIGN_TAKEN_STEPS`(= 위 − 귀가 대기) · `ROOM_ASSIGN_AUTO_COMPLETE_STEPS` · `board_sort()` |
| `day/policies/board_rules.py` · `board_rule_context.py` | `hold_room` — 귀가 대기 방문은 None(OQ-111 · `holdRoom` · 「배정됨」) · `sorted_cards`(sort=room) = 방 목록 순(`room_rank`: sort_order → title → id · 지운 방 뒤) |
| `day/presentation/board_room_view.py` (새) · `presentation/board.py` | `room_columns` → `roomView` · `customer_view` 공용(카드 · ② 같은 모양) · `snapshot()` 이 `sort == "room"` 일 때만 `roomView` 키를 싣는다 |
| `day/queries/board.py` · `services/board_listing.py` | `load_room_view` — ② 방문의 예약 상태 · `visit_flow_log` 지금 단계 행 중 가장 늦은 `changed_at`(쿼리 2개 · 방문 수 무관) · `board(sort="room")` 일 때만 부름 |
| `day/dtos/board.py` | `BoardVisitData.step_since` · `reservation_status`(기본 None) |
| `day/schemas/board_responses.py` → `dtos/board_views.py`(생성) | `RoomStageView` · `RoomCardItemView` · `RoomPreItemView` · `RoomHoldItemView` · `RoomColumnView` · `BoardResponse.roomView`(선택 키 — 없으면 응답에 없음) · `scripts.devtools.contracts --write` 로 재생성 |
| `day/routers/api/board.py` · `services/stream_sessions.py` | `GET /api/board?sort=` · `GET /api/board/stream?sort=` (스트림 `event: board` = 같은 스냅샷) |
| `day/services/reservation_care_writes.py` | W11 관리실 바꾸기 「방 배정 있음」 = 취소 아님(완료 포함 · `LIVE_ROOM_ASSIGN`) — 완료된 것을 옮기고 새로 만들지 않음. 상담 중 귀가(W12)의 `OPEN_TASK` 는 그대로(안 끝난 것만 취소) |
| `day/queries/reservation_treatments.py` | 관리실 목록 「사용 중」 — 「방 배정」 쪽 = 방문 단계 ∈ `ROOM_ASSIGN_TAKEN_STEPS`(접수 ~ 시술 진행) · 상태 ≠ canceled(완료 포함) |

테스트: 새 `tests/day/board/test_board_room_view.py`(pure 14) · `test_board_room_assign_auto.py`(infra 16) · `test_board_room_view_api.py`(infra 5) · `tests/day/emr/test_outbox_system_token.py`(infra 6) · `test_kos_client.py` 1건 추가 · 기존 기대값 고침 `test_board_rules_rooms.py`(상담 단계 「배정됨」) · `test_board_feedback_rules.py`(방별 순 = 방 목록 순) · `test_board_api_snapshot.py`([귀가 대기] 1 = 완료).

## 웹 컨텍스트 — frontend 가 받는 이름

- `GET /board?sort=room` 렌더 컨텍스트 `snapshot.roomView` (`board_context(rules)` 의 `snapshot` 안 · 템플릿에서 `snapshot.roomView`). `sort` 없으면 키 없음(`'roomView' not in snapshot`). 컨텍스트 `sort` 는 이미 있음. 템플릿 · 라우터 화면 부분은 손대지 않음.
- 모양 = 계약 그대로: `[{room:{id,title}, items:[{kind:"card",visitId} | {kind:"pre",visitId,customer:{name,phoneticName,gender,birthDate,nationality,isNew},paymentRequired,stage:{key,label},since} | {kind:"hold",visitId,toRoom:{id,title}}]}]`.

## 검증 — 명령과 수치

- `./scripts/test.sh -q backend/tests`(격리 인프라 · pure + infra 전체) — **2962 passed**(391s). 이 실행 뒤 고친 `schemas/board_responses.py`(BoardResponse 명시 매퍼 — Taut) · 로그 한 줄 · query-count 시험은 다시 돌림: `backend/tests/architecture` · `backend/tests/devtools` · 새 시험 파일 넷 · `test_board_app_fields` · `test_board_api_snapshot` · `test_board_sse` — **607 passed**.
- `./scripts/test.sh --pure backend/tests` 중간 실행 — 2228 passed(그때 나온 4 실패 = 아래 「정형 검증」 · `room_takers` 기대값 — 둘 다 고침).
- `uv run ruff check day tests` · `ruff format --check` — 통과. `uv run mypy`(루트 strict) — 661 files no issues. `scripts.devtools.contracts`(스키마 → `dtos/board_views.py` 생성 일치) — 통과.
- `./scripts/check.sh --static` — structure · ruff · format · mypy · **taut-audit · taut-check 통과** · 마지막 `frontend` 단계만 실패: 이 워크트리에 `scripts/frontend/node_modules` 가 없음(`Cannot find module '@tailwindcss/postcss'`) — **무관**(프론트 파일 안 만짐 · 환경).
- migration 없음 · 새 KOS 명령 없음 · 새 테이블/칸 없음.

## 계약 대조

| 항목 | 결과 |
|---|---|
| 규칙 41 ① 대상(오늘 · 설정 id · PW/P/PD · done/canceled 아님 · 지운 행 아님) | 같음 |
| 규칙 41 ② 자리 = confirm · follow_room_assign 뒤 commit 직전 · 지금 상태로 판정(DAY 경로 · 늦은 관측 같게 · 오늘만) | 같음 |
| 규칙 41 ③ 건너뜀(반영 대기 · 그 sequence 오늘 failed) | 같음 — failed 는 sequence 단위로 빼고 남은 것만 씀 |
| 규칙 41 ④ 한 요청 sequences · 확인 done · 사본 done · 방문 잠금 안 · event_log 1행 · 시스템 토큰(op 출처) · sender = 시스템 직원(기록용) · 401 → ⓑ 뒤 다시 | 같음 |
| 규칙 41 ⑤ 신호 없음 · ⑥ [귀가 대기] = 같은 쓰기(누른 직원 토큰) | 같음 |
| 규칙 17 · writes.py 표 | 같음 |
| ROOM_TAKEN_STEPS(+상담 대기 · 상담 진행) · 귀가 대기 점유 안 셈(OQ-111) | 같음 |
| SPEC-007 고침 5 ①(W11 완료 포함) ②(사용 중 = 접수 ~ 시술 진행 · 취소 아님) | 같음 |
| 규칙 42 · §3 roomView 모양 · 순서 · sort=room 일 때만 · 세 경로 같은 값 · cards[] 방별 순 = 방 목록 순 | 같음 |
| 「판 조회가 ② 단계 행도 읽는다(queries/board.py:119-122 넓힘)」 | **자리만 다름** — `load_world` 는 정형 검증(`.agents/skills/verify-day-chart/specs/source-map.json` AST 해시 · 내 범위 밖)이 묶고 있어 고치면 `test_verification_formal` 이 깨짐 → 같은 파일에 `load_room_view`(쿼리 2개)를 두고 `sort=room` 일 때만 부름. 결과 값은 같음 |

## Acceptance → 테스트

| A | 테스트 |
|---|---|
| A1 | `board/test_board_room_assign_auto.py`: `test_시술_대기_이후_방문의_안_끝난_방배정을_완료_쓰기_1건`(PW·P·PD 3건) · `test_안_끝난_방배정이_여럿이면_한_요청에_sequences_전부` · `test_접수_상담_단계_귀가는_대상이_아니다`(5단계) · `test_오늘_아님_설정_없음_이미_끝남은_안_쌓는다` · `test_반영_대기_쓰기가_있으면_건너뛰고_끝나면_쌓는다` · `test_오늘_failed_된_자동_완료가_있는_sequence_는_다시_쓰지_않는다` |
| A2 | `test_연쇄_12_를_쌓은_회차엔_자동_완료를_쌓지_않고_확인_다음_회차에_쌓는다`(실제 `run_schedules` 두 회차) |
| A3 | `emr/test_outbox_system_token.py` 6건(세션 없이 시스템 토큰 · 401 → 새로 받아 다시 · 또 401 → 대기 · 시스템 계정 로그인 조작 = 세션 토큰 · 보통 op 무변화 · 시스템 토큰 없음 → 대기 → 상한 뒤 failed) · `emr/test_kos_client.py::test_시스템_쓰기_토큰은_시스템_계정_내부_토큰_401_뒤엔_새로_받는다` · 기존 `test_outbox.py` 그대로 통과 |
| A4 | `test_귀가_대기는_남은_방배정을_완료한_뒤_PROCEDURE_DONE` · `test_이미_자동_완료됐으면_귀가_대기는_완료_op_없이_단계만` · `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건`(gather × 3) · `test_board_api_snapshot.py`(데모 · 실제 연결 같은 op) |
| A5 | `board/test_board_room_view.py`: `test_완료된_방배정도_점유_띠_복귀_이동막음_그대로` · `test_점유_이동은_완료된_방배정을_남기고_이동은_같이_옮긴다` · `test_배정됨은_상담_대기_상담_진행_방도_세고_귀가_대기_점유는_안_센다` · `test_상담_단계_방문은_방_옮기기_대상이_아니다` · `test_귀가_대기_취소로_돌아온_카드는_완료된_방배정의_점유가_다시_보인다` · `test_board_rules_rooms.py` 고침 |
| A6 | `board/test_board_room_view_api.py`: `test_상담_대기_관리실_바꾸기는_완료된_방배정을_옮기고_새로_만들지_않는다` · `test_관리실_사용_중은_접수_시술_진행_방문의_방배정만_완료_포함` |
| A7 | `test_board_room_view.py` 9건(모양 · 순서 ①②③④ · 지운 방 맨 뒤 · sort 없으면 칸 없음 · 숨김 대상 · cards[] 방 목록 순) + `test_board_room_view_api.py`: `test_sort_room_이면_api_웹_스트림이_같은_roomView`(API · 웹 렌더 컨텍스트 · 스트림 첫 `event: board` 같은 값 · 기존 칸 무변화 · since = 가장 늦은 행) · `test_지운_방에_앉은_방문은_그_방_칸을_맨_뒤에` · `test_방_칸_재료_조회는_방문_수와_상관없이_쿼리_2개` |
| A8 | 전체 2962 passed + 재실행 607 passed · ruff · mypy · taut · 아키텍처 통과 · migration 없음 |
| A9 | **pending** — 로컬 KOS DEMO 실물(실제 KOS · 자격 증명 · 사용자 11140 스택)은 별도 승인 없이 하지 않음. 코디/사용자 gate |

## 이슈 · 코디가 확인할 것

1. **`schemas/board_responses.py` 가 700줄 정확히** — 새 스키마 5개(생성기가 같은 파일 안 이름만 지원 · 파일 분리 불가)를 넣으려고 `TaskView` · `CustomerView` · `CardView` · `OpenCallView` · `DoneVisitView` 의 `from_internal` 을 `cls.model_validate(value)` 로 줄였다(키 있음/없음 · 모양 같음 — `test_projection_contracts` · `test_api_contracts` 통과). 최상위 `BoardResponse` 는 Taut 규칙대로 명시 매퍼 + `roomView` 만 `model_copy(update=)`. 다음에 이 파일에 칸을 더하려면 분리(생성기 `scripts/devtools/contracts.py` 수정)가 필요하다.
2. 새 스키마의 `kind` · `stage.key` 는 `str`(생성기가 `Literal['…']` 을 홑따옴표로 내 ruff format 과 충돌) — 값은 계약 셋 그대로.
3. 자동 완료 실패(OQ-109 기본값) = 기존 쓰기 큐 규칙 — 그 방문 뒤 쓰기([귀가 대기] 포함)도 failed 될 수 있음. 실패 토스트 없음.
4. 시스템 토큰 받기 실패(`EmrError`)는 「토큰 없음」 대기로 처리(30분 상한 뒤 failed). 401 두 번째도 pending 유지.
5. frontend 몫: 웹 템플릿은 `snapshot.roomView` 를 그리면 됨(웹 라우터 · 템플릿 무변경). 앱: `GET /api/board?sort=room` · `/api/board/stream?sort=room`.
6. `check.sh --static` 의 frontend 단계는 이 워크트리 `node_modules` 부재로 못 돌림(무관 · 설치 뒤 코디 재확인).
