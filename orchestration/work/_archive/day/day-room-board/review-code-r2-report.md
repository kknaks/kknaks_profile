# 리뷰 리포트 — day-room-board / code r2 재검수 (2026-11-26)

대상 = 같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` 미커밋 변경 전체(fix-1 세 워커 반영 뒤) · 읽기만 · 리포 수정 0. 스펙 원천 워크트리 HEAD = `d80a958e3dca5bbb1b22f4008b5c5222ee518879` 확인(planner sync-1 과 같음 · 미커밋 없음).

## 판정: FAIL (새 F2 하나 — r1 F1 은 닫힘)

- r1 지적 F1 · W1 ~ W9 · L1 ~ L18 = **전부 닫힘**(L17 · L18 은 결정대로 남김 — 아래 표).
- **F2(새 · 내 r1 누락)**: 자동 완료 쓰기가 failed 되면 병원 전체 판에 「KOS 반영 실패」 토스트가 간다 — 규칙 41 ④ 「실패 토스트 없음」 위반. F1 수정으로 이 길(두 번째 401 → 재전송 → failed)이 실제로 열렸다.
- 새 LOW 9건(N1 ~ N9). 세 워커 병렬 수정이 서로 엇갈린 곳 없음.

### 검증(직접 실행 — 고친 · 새 시험만 · 전체는 코디가 돌리는 중)

- `./scripts/test.sh -q` `emr/test_outbox_system_token.py` · `board/test_board_room_assign_auto.py` · `board/test_board_room_view.py` · `board/test_board_room_view_api.py` · `web/test_board_room_view_page.py` · `architecture/test_schema_derivation.py` · `test_projection_contracts.py` · `test_api_contracts.py` · `test_screen_copy.py` · `board/test_board_rules_rooms.py` · `board/test_board_feedback_rules.py` → **268 passed** (8.8s · skip 0).
- `node --test scripts/frontend/tests/board-room-view.test.mjs` → **5 pass / 0 fail**.
- 앱 `flutter test` 는 브리프 제약(시험 = `test.sh`)대로 다시 돌리지 않음 — mobile 보고(+430 · room_view 15 · 무관 1 실패) 기준.
- 파일 크기: `schemas/board_responses.py` 672 · `policies/board_rules.py` 556 · `board_room_rules.py` 162 · `schemas/board_room_view.py` · `outbox_delivery.py` 422 — 상한 여유.

---

## FAIL

### F2 · 높음 · 자동 완료 실패가 병원 전체에 「KOS 반영 실패」 토스트로 나간다
- 담당: **backend**
- 자리: `backend/day/services/board_events.py:193-215`(`failed_messages` — 거르는 것 없음) · 부르는 곳 `services/emr_sync.py`(일정 회차 `confirmed.failed` · 쓰기 큐 회차 `report.failed`) · SSE `routers/board_streams.py:118-125`(웹 토스트 조각 · 앱 `kos_failed` JSON — 병원 채널 구독자 전부)
- 근거: SPEC-002 규칙 41 ④ 「실패 = 기존 쓰기 큐 규칙 … · **실패 토스트 없음**(누른 사람 없음 — 기본값 · OQ-109)」. 지금 `failed_messages` 는 op 의 `event_log.type` 을 `action` 칸에 실을 뿐 `room_assign.auto_complete` 를 빼지 않는다 → `「{방} · {고객} — KOS 반영에 실패했습니다」`가 그 병원 웹 · 앱 판을 보는 모든 직원에게 뜬다(아무도 누르지 않았는데). F1 수정 뒤 두 번째 401 → `decide_after_send` 재전송 → 상한 뒤 failed 가 이 토스트를 실제로 낸다(`fail_stale` · 일반 오류 failed 도 같음). 시험 없음(`test_outbox_system_token.py` · `test_board_room_assign_auto.py` 에 `failed_messages` / `kos_failed` 확인 0). r1 에서 내가 이 자리를 보지 않았다 — r1 누락.
- 고칠 방향: `failed_messages` 에서 `types[action_event_id] == ROOM_ASSIGN_AUTO_COMPLETE_EVENT` 인 항목을 뺀다(실패 기록 · `failed` 상태 · 뒤 쓰기 막힘은 그대로). 같은 방문 뒤 쓰기([귀가 대기] 등)가 이 실패로 막혀 failed 되면 그 토스트는 그 조작의 것이라 그대로 낸다(S3). 시험 2건: ① 자동 완료 op 상한 뒤 failed → 메시지 0 ② 같은 회차 직원 조작 failed → 메시지 1(회귀).

---

## r1 지적 닫힘 확인

| ID | 결과 | 근거(파일:줄 · 시험) |
|---|---|---|
| F1 | **닫힘** | `emr/outbox_delivery.py:104-125` `_deliver(renewed=)`(새로 받기 = op 한 번 · `send_pending` 한 번에 한 번 · 같은 회차 뒤 방문은 `force=False` 로 다시 읽기만) · `:276-282` 시스템 출처 두 번째 401 → `_send_failed`(attempts+1 · 재전송 · 상한 뒤 failed + 뒤 쓰기 규칙) · `:313` `_send_failed` 공용. 시험 `test_새로_받은_시스템_토큰도_401_이면_보내기_오류_상한_뒤_failed_뒤_쓰기_막힘` · `test_한_회차에_여러_방문이_401_이어도_시스템_토큰_새로_받기는_한_번` · `test_시스템_계정_토큰이_401_이면_새로_받아_한_번_다시` 통과. 직원 토큰 길(세션 끝냄 · 대기)은 무변화 |
| W1 | 닫힘 | `services/board_room_assign.py` `complete_isolated`(`begin_nested` · 경고 = 오류 이름만) · `emr_sync.py` 호출 교체 · 시험 `test_자동_완료가_실패해도_그_일정_회차는_commit_된다`(N5 참고) |
| W2 | 닫힘 | 글자 단언 제거 · `scripts/frontend/tests/board-room-view.test.mjs` 5건(2xx 1번 · 신호 먼저 1번 · 409 0번 · 창 열림 미룸 · 시술대기 순 0번) — 실제 htmx · day.js · jsdom. pytest 쪽은 시험이 쓰는 DOM 이 렌더와 같은지만(동어반복 아님) |
| W3 | 닫힘 | `static/day.js:1184`(`fetchingVersion`) · `:1225-1229`(실제로 보낸 다시 받기만 올림) · `:1242-1257`(`rememberOwnVersion` 늘 · `max(haveVersion, fetchingVersion) >= own` 이면 안 받음). 경우 셋(신호 먼저 · 응답 먼저 · 창 열림) 손으로 따라가 1번 확인 |
| W4 | 닫힘 | `test_복귀하기는_자동_완료된_방배정도_완료_풀기_삭제_순서_그대로`(`complete:false` → `DELETE` → `change-tasks-room` · 사본 canceled · 자동 완료 0) |
| W5 | 닫힘 | `scripts/devtools/contracts.py:14-40`(`PROJECTIONS` 값 파일 → 스키마 여럿 · `Annotated` 벗김 · 겹따옴표) · 새 `schemas/board_room_view.py`(명시 매퍼) · `board_responses.py` HEAD 명시 매퍼로 되돌림(672줄) · `policies/board_room_rules.py` 로 방 규칙 이동 — 옮긴 줄 대조 결과 함수 본문 변화 없음(문서 문장만) · `BoardPolicy(BoardRoomPolicy, BoardChartPolicy, BoardRuleContext)`. 시험 `test_several_sources_one_projection_annotated_unwrapped_double_quotes` · `test_projection_contracts` · `test_api_contracts` |
| W6 | 닫힘(결정 — 사후 승인) | `tests/architecture/test_screen_copy.py` 그대로 |
| W7 | 닫힘(SPEC) | `spec-003:1001` D-7 = 「배포 순서(서버 먼저)로 지킨다 · 옛 서버면 빈 화면」 |
| W8 | 닫힘(SPEC) | `spec-003:1204` OQ-A65 「한 칸 안 ①~④ 머리 = 그 플랫폼 판 카드 머리」 |
| W9 | 닫힘 | `board_room_assign.py` — 업체 지원은 회차에 1번 · 외부 id 없음 · 오늘 failed 뺀 수는 회차 요약 1줄(쌓았으면 info · 아니면 debug) |
| L1 | 닫힘 | `services/board_rooms.py:203-206` docstring |
| L2 | 닫힘 | `board_room_assign.py` — `lock_visits(session, candidates)` 한 번(일정 반영과 같은 키 · 정렬) · 잠금 뒤 단계 · 반영 대기 다시 읽기 그대로 · X19 gather 시험 통과 |
| L3 | 닫힘 | 시스템 계정 직원 없음 → 0 · warning(회차당 1줄 — N3) · 시험 `test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다` · SPEC `spec-002:1326` 규칙 41 ④ 문장 |
| L4 | 닫힘 | 회차 요약 `failed_today=%d` |
| L5 | 닫힘 | `schemas/board_room_view.py` `kind: Literal[…]` · `stage.key: Literal[…]` · `items: list[Annotated[…, Field(discriminator="kind")]]` · 값 파일도 `Literal` |
| L6 | 닫힘 | `presentation/board_room_view.py:125`(`gone` = 앉은 방 ∪ 점유 방) · 시험 `test_지운_방을_점유로_잡았으면_그_방_칸을_맨_뒤에_그린다` · SPEC OQ-113 |
| L7 | 닫힘(SPEC) | `spec-002:1528` OQ-112 「`since = null` ② = 같은 단계 맨 뒤」 |
| L8 | 닫힘 | `queries/board.py` `load_room_view` docstring |
| L9 | 닫힘 | `routers/kit_board.py` · `routers/board.py` 둘 다 `board_sort()`(복제 `_sort` 제거) |
| L10 | 닫힘 | 서버 `board_room_view.py:77-83` `room_title`(병원 방 → 지운 방 저장 이름(`dtos/board_state.py` `gone_rooms` · `queries/board.py` 쿼리 1개) → 카드 방 이름 → `""`) · `Room.title` 은 DB `nullable=False` · 웹 `board_parts.html:183 · 194-198`(머리 `or ""` · 이름 없는 ④ 줄 안 그림) · 시험 `test_방_이름은_null_을_내지_않는다` |
| L11 | 닫힘 | `board_main.html` 옛 「카드 줄 방별 순」 분기 제거(N1 참고) |
| L12 | 닫힘(SPEC) | `spec-002:477` · OQ-112 「격자 간격 12」 |
| L13 | 닫힘 | `app.css:1217` `.day-room-col .day-card--room { height: auto }`(특이도 0,2,0 > 0,1,0 · 시술대기 순 그대로) · SPEC `spec-002:477` |
| L14 | 닫힘 | 웹 `app.css:168` `--day-empty-line-gap: 4px` · `:2010` 형제 제목 간격 · `day.css` 빌드 반영(토큰 2곳) · 앱 `board_rooms.dart:209` 4px 시험 고정 → 웹 · 앱 같음 |
| L15 | 닫힘 | 앱 `state/board_controller.dart` `sortSettled` · `ui/board_screen.dart:173-176` `wait-loading` · 스트림 `gen` 가드로 옛 연결 값이 새 정렬로 태깅되지 않음(`data/board_stream.dart:127-170`) |
| L16 | 닫힘 | 앱 `model/board.dart:374-377`(이름 없는 hold 버림) · 웹과 같은 처리 |
| L17 | 남김(결정) | 그대로 |
| L18 | 남김(결정) | A9 · A4 · OQ-110 ⓐ~ⓔ = 코디 E2E |

## 세 워커 병렬 수정 — 엇갈림 확인

- 이름 · 모양: 서버 `roomView` 키 · `room.title` · `toRoom.title` · `stage.key` 값이 웹 템플릿 · 앱 파서가 읽는 이름과 같음(값 타입만 `str` → `Literal`, 값은 같음).
- 「이름 없는 ④」 처리: 서버는 `""` 를 낼 수 있음(끝내 모름) → 웹 `h.toRoom.title` 거짓 · 앱 `title.isEmpty` 둘 다 버림 → 같음. 줄이 다 빠진 칸 = 웹 · 앱 둘 다 방 이름 머리만.
- frontend 보고의 「static · `test_schema_derivation` 실패」는 backend 작업 도중 값 — 지금 워크트리에서 그 시험 통과(위 268) · 코디 static exit 0.
- `dtos/board_views.py` 재생성이 두 스키마 파일에서 오고, 웹 · presentation · 템플릿이 쓰는 TypedDict 이름 무변화 — import 깨짐 없음.

---

## LOW (새로 본 것 — 전부 고침 대상)

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| N1 | frontend | `templates/partials/board_main.html`(방 칸 분기) | `sort` 를 보지 않고 `snapshot.roomView` 유무만 본다 — 방별 순인데 `roomView` 가 비거나 없고 `cards` 가 있으면(지금 서버로는 안 생김) 끌기 · `PUT /board/order` 가 켜진 시술대기 격자를 그림(규칙 36 「방별 순은 순서를 쓰지 않음」) | `{% elif snapshot.cards and sort != "room" %}` 로 지킴 |
| N2 | backend | `services/board_room_assign.py`(업체 지원 판정) | 지원 여부를 가짜 값 `ExternalVisitId("-")` · `(0,)` 으로 `planner.plan` 해 봄 — 계획기가 값 검사를 더하면 「미지원」으로 잘못 갈림 | `adapter.supports_write` 같은 지원 질의(인터페이스의 지원 여부 · AGENTS.md 「emr」)로 |
| N3 | backend | 같은 파일(시스템 직원 없음) | 결정대로 「회차당 warning 1줄」이지만 회차 = 10초 → 하루 8,640줄(그 병원이 시스템 계정을 안 쓰는 동안 계속) | 결정 범위 안 — 줄이려면 같은 병원은 일정 시간에 1번(코디 판단) |
| N4 | backend | `tests/day/board/test_board_room_view_api.py:266` | 쿼리 수 시험이 지운 방 없는 경우(2개)만 — `load_room_view` docstring 「최대 3개」의 지운 방 길(쿼리 1개 더)은 방문 수 무관 확인 없음 | 지운 방 1 · 10 방문 두 경우 `== 3` 한 줄 |
| N5 | backend | `test_board_room_assign_auto.py:409` | W1 시험이 함수 자체를 바꿔 SQL 전에 예외 — savepoint 안에서 **DB 오류**(문장 실패로 transaction 이 aborted)가 났을 때 되돌림은 확인 안 함 | 예: `_failed_today` 를 잘못된 SQL 로 바꿔 회차 commit 확인 |
| N6 | backend | `emr/outbox_delivery.py:197`(`renewed` 를 `send_pending` 마다 새로) | 연쇄(`_chain_room_assign`)가 같은 회차에 `send_pending(visit_id=)` 을 또 부르면 그 호출은 새 집합 — 「회차당 한 번」이 엄밀히는 「호출당 한 번」(연쇄 방문은 반영 대기라 자동 완료가 없어 실제 영향 거의 없음) | docstring 을 「호출당」으로 고치거나 회차 단위로 넘김 |
| N7 | backend | `schemas/board_room_view.py:26` | `RoomView.title: str | None` 공용이라 `roomView` `toRoom.title` 도 OpenAPI 상 null 허용 — SPEC(`spec-002:477` 「null 을 내지 않는다」)보다 계약이 느슨 | 방 칸 전용 `RoomTitleView(title: str)` 로 좁히거나 설명에 「방 칸에서는 null 안 냄」 |
| N8 | frontend | `templates/partials/board_parts.html:185` · `room_slot` | 이름이 `""` 이면 `<section aria-label="">` · 상자 `aria-label=""` — 빈 접근 이름 | 이름이 없으면 aria-label 생략 |
| N9 | backend | `emr/outbox_delivery.py:276-282` | 시스템 두 번째 401 의 `last_error` 글자 = `system token rejected`(영문 고정) — 실패 행을 보는 사람이 「권한 문제」인지 모름 · 로그 줄 없음 | `logger.warning("system token rejected twice hospital=%s op=%s", …)` 1줄(토큰 값 없이) |

## 직원이 실물에서 만날 자리(바뀐 것만)

- **F2 그대로면**: 시스템 계정 권한 문제 등으로 자동 완료가 실패할 때, 판을 보는 모든 직원 화면에 아무도 누르지 않은 「{방} · {고객} — KOS 반영에 실패했습니다」 토스트가 뜬다.
- F1 수정 뒤: 시스템 토큰이 계속 401 이면 그 방문의 자동 완료는 몇 회차 뒤 failed → 그 방문의 뒤 쓰기([귀가 대기] 등) 막힘 규칙이 적용돼 직원이 그 뒤 누른 조작이 실패 토스트로 떨어질 수 있다(r1 S3 · OQ-109 기본값 그대로).
- 웹 방별 순 ③ 카드가 시술 줄 수만큼 길어짐(L13 결정 — 안쪽 스크롤 없음).
- 앱 탭 전환 때마다 짧은 돌기(L15 — 두 탭 다).

## 참고(기존 부채)

- 앱 `board_messages_contract_test` 실패 — base 부터 · 결정대로 범위 밖.
- `board_transactions` 밑줄 함수 외부 import(L17 그대로).
