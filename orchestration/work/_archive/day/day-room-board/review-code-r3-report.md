# 리뷰 리포트 — day-room-board / code r3 재검수 (2026-11-26)

대상 = 같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` 미커밋 변경 전체(fix-2 반영 뒤) · 읽기만 · 리포 수정 0.

## 판정: WARN (계약 위반 · FAIL 없음 — 새 LOW 6건만 남음)

- r2 지적 **F2 · N1 ~ N9 전부 닫힘**(N1 은 내 r2 오판 — 아래).
- 수정이 새로 깨뜨린 곳 없음 · backend / frontend 병렬 수정 엇갈림 없음. 새로 본 작은 것 P1 ~ P6(전부 LOW).

### 검증(직접 실행 — 고친 · 새 시험만)

- `./scripts/test.sh -q` `emr/test_outbox_system_token.py` · `board/test_board_room_assign_auto.py` · `board/test_board_room_view_api.py` · `board/test_board_room_view.py` · `web/test_board_room_view_page.py` · `architecture/test_projection_contracts.py` · `test_api_contracts.py` · `test_schema_derivation.py` → **260 passed** (8.6s · skip 0).
- static 은 코디 exit 0 확인(브리프) · frontend 보고의 mypy `board_events.py:217` 1건은 backend 병렬 수정 도중 값 — 지금 코디 static 통과로 닫힘.

---

## r2 지적 닫힘 확인

| ID | 결과 | 근거(파일:줄 · 시험) |
|---|---|---|
| F2 | **닫힘** | `backend/day/services/board_events.py:195-221` — `action == room_assign.auto_complete` 인 failed 는 메시지를 안 내고 `_blocked_messages`(`:235-252`)로 그 실패 event `payload.blockedOpIds`(`emr/outbox_persistence.py:286-314` `_block_later` 가 적는 값) → 막힌 직원 조작 event 마다 1개(`action` · `writeId` = 그 조작). 막힌 op 은 `report.failed` 에 따로 안 들어가므로 중복 토스트 없음. `fail_stale` · 확인 회차 failed 도 같은 `failed_messages` 를 지남. 시험 `test_자동_완료가_failed_되어도_실패_토스트는_없다` · `test_자동_완료_실패로_막힌_직원_조작은_그_조작의_토스트_하나` · 회귀 `test_직원_조작_failed_는_지금처럼_토스트_하나` 통과 — 규칙 41 ④ 「실패 토스트 없음」 · OQ-109 「막힌 [귀가 대기]는 그 조작 실패로 보인다」 둘 다 맞음 |
| N1 | **닫힘 — 내 r2 오판** | `templates/partials/board_main.html:42-51` 은 fix-1 부터 이미 `{% if sort == "room" %}…{% if snapshot.roomView %}…{% elif snapshot.cards %}` — 방별 순이면 `roomView` 가 없거나 `[]` 여도 시술대기 격자로 안 떨어진다. r2 에서 diff 의 바뀐 줄만 보고 바깥 조건을 놓쳤다. 코드 변경 없이 시험으로 고정한 처리 맞음: `test_board_room_view_page.py:342` parametrize(`missing` · `empty`) — 전체 페이지 · HX 조각 모두 `data-day-sort` · `hx-put="/board/order"` · `data-day-room-view` 없음. 문자 그대로 가드를 더할 필요 없음(죽은 중복) |
| N2 | 닫힘 | `emr/base.py:103-106` `WritePlanner.supports(kind)` 추상 · `emr/kos/writes.py:447-477` `KOS_WRITE_KINDS`(조작 종류 20개 — `dtos/emr_writes.py` 의 `kind` Literal 20개와 하나하나 같음 확인) · `services/board_room_assign.py:146-153`(계획기 없는 업체 `UnsupportedVendorError` 도 미지원 · debug) · 시험 `test_업체가_완료_쓰기를_지원하지_않으면_값_없이_묻고_쌓지_않는다`(P1 참고) |
| N3 | 닫힘(결정대로) | `board_room_assign.py:41-56` `_warn_no_system` — 같은 병원 1시간(`time.monotonic`) 1번 warning · 그 사이 debug · 프로세스마다 · 시험 `test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다`(3회차 · `caplog` warning 1줄) |
| N4 | 닫힘 | `tests/day/board/test_board_room_view_api.py:266` — 지운 방에 앉은 방문 1 · 10 → 쿼리 `== 3` |
| N5 | 닫힘 | `test_자동_완료_DB_오류도_savepoint_만_되돌리고_회차는_commit`(`_failed_today` 를 없는 테이블 SQL 로 → aborted 문장도 savepoint 만 되돌림) |
| N6 | 닫힘(실제로 회차 단위) | `emr/outbox_delivery.py:176-201`(`send_pending(renewed=)` · 없으면 그 호출만) · `services/emr_sync.py:350`(회차가 집합 하나) → `:358`(첫 보내기) · `:379` → `:438` · `:490`(`_chain_room_assign` 의 연쇄 `send_pending`) — 같은 집합. 시험 `test_회차가_넘긴_집합이면_연쇄_보내기까지_새로_받기는_한_번`(P3 참고) |
| N7 | 닫힘 | `schemas/board_room_view.py:65-76` `RoomNameView(id: str, title: str)` — 방 칸 `room` · ④ `toRoom` 만 좁힘 · 판 카드 `RoomView` 는 `str | None` 그대로 · `dtos/board_views.py` 재생성(`RoomNameViewData`) · `test_projection_contracts` · `test_api_contracts` 통과. 웹 · 앱은 이미 빈 이름을 처리 — 무영향 |
| N8 | 닫힘 | `templates/partials/board_parts.html` — `<section>` `{% if title %} aria-label` · ①/④ 상자 `title or none`(xmlattr 가 뺌) · ② `[title, 이름]|select|join(" ") or none` · 시험(L10 시험 고침 — `aria-label=""` 0개) |
| N9 | 닫힘 | `emr/outbox_delivery.py:286-291` `logger.warning("outbox system token rejected twice hospital=%s op=%s path=%s")` — 토큰 값 없음 · 경로는 마지막 조각만 |

## 병렬 수정 엇갈림

- backend 가 `RoomNameView` 로 좁힌 `title: str` 과 frontend 의 `title or ""` · `toRoom.title` 거짓 거름 · 앱 `title.isEmpty` 버림 — 서로 맞음(서버가 `""` 를 낼 때 셋 다 같은 결과).
- F2 메시지 모양(`type` · `eventId` · `visitId` · `action` · `writeId`)은 그대로 — 웹 토스트 조각 · 앱 `KosFailedEvent` · 예약 상세 잠금 풀기(`writeId`) 무영향.

---

## LOW (새로 본 것 — 전부 고침 대상)

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| P1 | backend | `emr/kos/writes.py:447-469` `KOS_WRITE_KINDS` | `plan` 이 가르는 조작 목록과 따로 손으로 적은 목록 — 지금은 20개가 같지만, 새 쓰기 종류를 `plan` 에만 더하면 `supports` 가 「미지원」이라 해 자동 완료 같은 질의 쪽이 조용히 꺼진다. 둘이 같다는 시험 없음 | 시험 1건: `typing.get_args(WriteIntent)` 의 `kind` 값 전부 ∈ `KOS_WRITE_KINDS`(또는 목록을 그 Literal 에서 만든다) |
| P2 | backend | `services/board_room_assign.py:133-137`(docstring) | 「시스템 계정 직원이 없으면 … 회차당 로그 한 줄」 — N3 뒤 「같은 병원 1시간에 한 번」으로 바뀜 · 설명이 옛 값 | docstring 고침 |
| P3 | backend | `tests/day/emr/test_outbox_system_token.py:335` | N6 시험이 `send_pending` 에 집합을 직접 넘기는 단위 — `emr_sync` 가 실제로 첫 보내기 · 연쇄에 **같은 집합**을 넘기는 배선(`emr_sync.py:350-379 · 490`)은 시험이 없음(지금 코드는 맞음 · 회귀 막이 없음) | 쓰기 큐 회차 시험 1건 — 첫 보내기 401 로 새로 받은 뒤 같은 회차 연쇄 보내기에서 `force=True` 가 다시 안 불림 |
| P4 | backend | `services/board_events.py:235-252` `_blocked_messages` | 막힌 조작이 여럿이면 메시지 여럿이 **같은 `eventId`**(자동 완료 실패 event)를 가진다 — 지금 웹 · 앱은 `eventId` 로 거르지 않아 문제없지만 `eventId` 를 토스트 중복 제거 키로 쓰면 하나만 뜬다 | 계약 주석에 「`eventId` = 실패 event · 같은 값 여러 메시지 가능」 한 줄 또는 막힌 op 의 실패 행 id 사용 |
| P5 | backend | `services/board_room_assign.py:43` `_no_system_warned` | 프로세스 전역 dict — 시스템 계정이 생겼다 다시 없어지면 1시간 안엔 warning 이 안 남(debug 만) · 비우지 않음(병원 수만큼이라 크기 문제는 없음) | 시스템 직원을 찾으면 그 병원 키를 지운다(한 줄) |
| P6 | backend | `services/board_room_assign.py:150-153` | 업체 미지원 판정이 debug 로만 남아 운영 로그에서 「자동 완료가 왜 안 도나」를 볼 수 없음(N2 전엔 info) | 미지원은 프로세스 시작 뒤 병원마다 1번 info(N3 와 같은 꼴) |

## 직원이 실물에서 만날 자리(바뀐 것만)

- 자동 완료가 실패해도 판에는 토스트가 안 뜬다. 그 실패로 막힌 직원 조작(예: [귀가 대기])이 있으면 그 조작 이름으로 「{방} · {고객} — KOS 반영에 실패했습니다」 토스트가 뜬다 — 직원은 자기가 누른 것이 실패했다고 보지만, 원인(앞의 자동 완료 실패)은 화면에 없다(OQ-109 기본값 그대로).
- 시스템 계정이 없는 병원은 자동 완료가 아예 돌지 않는다(로그 1시간 1줄만) — KOS 카드의 「방 배정 준비중」이 [귀가 대기] 전까지 그대로 남는다. 실물(A9)에서 그 병원 설정을 확인할 것.

## 참고(기존 부채 · 남긴 것)

- L17(밑줄 함수 외부 import) · L18(A9 · A4 · OQ-110 실물) — 결정대로 남김.
- 앱 `board_messages_contract_test` — base 부터 · 범위 밖.
