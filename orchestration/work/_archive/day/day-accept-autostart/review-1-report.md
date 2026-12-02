# 리뷰 리포트 — day-accept-autostart / code (2026-12-01)

대상: 워크트리 `day-accept-autostart` 미커밋 변경(`git diff origin/dev` 15 파일 + 새 테스트 2개).
근거(SSOT): be-brief §2 · §3 · §6 · §7, be-2-instructions, 코디 결정(12-01: KOS 경로 `task.auto_start` ∈ SYSTEM_ORIGIN_EVENTS · actor = 수락한 의사 · 방 배정 실패 집계는 방 배정 종류만).
리뷰어 파일 수정 0.

## 판정: WARN

FAIL 없음. 계약(API 응답 모양 · migration · 설정 · 화면 · 앱 변경 없음)과 브리프 §6 단계 1~7, 2번 순서 규칙을 모두 지킨다.
WARN은 테스트가 덮지 않는 자리 4개(코드를 읽어 보면 동작은 맞음)와 오래된 docstring 2곳이다.

### 리뷰어 재실행(격리 인프라 `./scripts/test.sh`)
- 새 테스트 2개 + 기대를 바꾼 파일 + transitions + outbox_system_token: **83 passed**
- `backend/tests/day/board` + `notifications` + `architecture` 전체: **1001 passed, 0 failed**

---

## 검수 단계별 결과

### 1. [시작] 동작 변화 0 — PASS
- `backend/day/services/board_tasks.py:80-104` `begin_task`는 옛 `start()` 본문을 그대로 옮겼다(update `started_at` · `started_room_id=v.room_id` → first면 `_flow_as` → `_event_as`).
- `board_tasks.py:116`: `start()`는 `actor=current.staff_id`, `kind="task.start"`, `extra=None`으로 부른다. 그래서 payload는 `{"taskId","flowStepChanged"}` 그대로다. 옛 `_event(... actor=None)`도 `current.staff_id`, `_flow`도 `current.staff_id`였으므로 actor가 같다. KOS 큐(`_queue_simple` flow_step + 메모)도 그대로다.
- `board_transactions.py` `_event`/`_flow`는 `_event_as`/`_flow_as`에 넘기기만 한다. 다른 호출처의 동작은 바뀌지 않는다.
- `board_quick_start.py`는 `begin_task`를 쓰지 않으므로 바뀐 것이 없다.

### 2. KOS 경로 transaction · 두 번 시작 — PASS
- 선례와 같은 방식이다. 동기화 tx 안에서 `EventLog` → `outbox.enqueue(event_id=…, sender_staff_id=system)`(`kos_calls.py:386-415`)를 쓰며, `board_room_assign.py:401-429` 자동 완료와 같다. 커밋은 부르는 쪽(`emr_sync.py:290`, `:579`, `ext_sync.py:109`, `:331`)이 하고, 방문 잠금은 `apply_schedules`/`_apply_tasks`가 이미 잡고 있다.
- 같은 tx 뒤에 오는 `outbox.confirm`(`emr_sync.py` confirm 호출)은 방금 넣은 op를 건드리지 않는다. `outbox_rules.py:116-117`이 한 번도 안 보낸 pending은 그대로 두기 때문이다.
- 두 번 시작은 막혀 있다. `_Round.accept`는 `became_ready` 전이이면서 `task_state(t) == "called"`인 줄만 받는다(`kos_calls.py:319-323`). 시작 뒤에는 `started_at` 때문에 `"doing"`(`board_rules.py:110-111`)이 되어, 다음 10초 조회나 예약 상세 연쇄(`_apply_detail`)가 같은 READY를 다시 봐도 건너뛴다. 연쇄 tx가 rollback되면(`taken_by_poll`) 시작도 함께 사라진다(원자적).
- 한 회차 안에서는 `begun`(`kos_calls.py:329`, `:367-368`)이 방문당 첫 시작과 flow_step을 1번으로 막는다. 같은 방문의 다른 호출이나 다른 원장 묶음도 마찬가지다.
- DAY 수락 뒤 KOS가 READY가 되어 들어와도 줄은 이미 `doing`이라 KOS 경로가 다시 시작하지 않는다.

### 3. 다음 동기화가 되돌리는가 — PASS(코드) / WARN(테스트 없음 → W1)
- KOS 경로 flow_step op의 `expect`는 planner가 만든 같은 모양(`flow_step`)이다. 그래서 `sync_tasks.py:129-144` `pending_guards` → `guard.visit`에 `flow_step`이 들어가고, `sync_schedules.py:278-280`이 DAY 방문 단계를 그대로 둔다. 기존 [시작]과 같은 보호다.
- op가 `failed`로 끝나면 guard가 풀려 다음 조회가 KOS 값(PROCEDURE_WAITING)으로 단계를 되돌린다. 시술 줄은 `doing`으로 남는다. 이것은 기존 [시작] 실패나 방 배정 자동 완료 실패와 같은 동작이다(참고 R2).

### 4. 토큰 — PASS
- DAY 경로: `board_calls.py:311-319` `_queue_simple(session, current, …)`이므로 sender는 누른 사람(`current`)이다. 테스트 `test_board_accept_autostart.py:86`(`flow[3] == board.nurse`)이 확인한다.
- KOS 경로: event type `task.auto_start` ∈ `SYSTEM_ORIGIN_EVENTS`(`dtos/emr_writes.py:35`)이므로 `outbox_delivery.py:95` `system_origin`이 True가 되어 시스템 토큰을 쓴다. 테스트 `test_kos_calls_autostart.py:101-102`가 확인한다.
- SYSTEM_ORIGIN_EVENTS를 쓰는 곳 3곳 모두 의도대로다.
  - ① `outbox_delivery.py:95` 토큰 선택
  - ② `board_events.py:234` 실패 알림: 누른 사람이 없으니 자기 토스트를 내지 않고, 막힌 직원 조작만 알린다(방 배정과 같음).
  - ③ `board_room_assign.py:174`: `ROOM_ASSIGN_ORIGIN_EVENTS`로 좁혔다. 옛 SYSTEM_ORIGIN_EVENTS와 같은 집합이라 방 배정 집계 동작은 변화 0이고, 새 종류는 세지 않는다. 테스트 `test_kos_calls_autostart.py:45-48`.
- `system is None`(병원 시스템 계정 없음)이어도 KOS 경로는 `sender_staff_id=None`으로 op를 쌓는다. 토큰은 출처(`adapter.system_write_token`)로 정해지고 sender와는 무관하므로 문제없다. 방 배정이 `system is None`이면 건너뛰는 것은 담당자 KOS id가 필요해서라 이 경로와는 사정이 다르다.

### 5. actor — PASS(코드) / WARN(흐름 이력 테스트 없음 → W2)
- DAY: `board_calls.py:301` `begin_task(..., doctor_staff_id, ...)`이므로 event actor와 `_flow_as` 흐름 이력 actor가 모두 수락한 의사다.
- KOS: `kos_calls.py:373` `doctor`도 같다.
- 테스트는 event actor만 단언한다(`test_board_accept_autostart.py:79`, `test_kos_calls_autostart.py:94`). `VisitFlowLog.actor_staff_id`는 단언하지 않는다.

### 6. [시작 취소] — PASS
- `queries/board.py:59` `START_EVENTS = {task.start, task.auto_start}`, `:220`에서 `world.starting`에 넣으면 `board_rules.py:318` `task_start_reflecting`이 된다. 두 경로 모두 테스트가 있다(`test_board_accept_autostart.py:112`, `test_kos_calls_autostart.py:109`). 반영 뒤 취소하면 「수락」으로 돌아가고, 다시 [시작]하면 200이다(`test_board_accept_autostart.py:131`).
- 묶음의 둘째 줄부터는 KOS op가 없어 반영 중 막기 대상이 아니다. 기존 [시작]에서 첫 시작이 아닌 줄과 같다.

### 7. 묶음 · 건너뜀 — PASS(코드) / WARN(정책 단위 테스트 없음 → W3)
- `board_rules.py:287-298` `start_on_accept`는 귀가 대기 → [], 그 밖에는 `called`/`accepted` 줄만 돌려준다. 수락 행과 `call.accept`, `accept_doctor`는 그 앞에서 이미 쓰므로 수락 자체는 성공한다.
- DAY: `board_calls.py:296` `first = first_start(v, starts[0])`이고 `first and i == 0`이다. 묶음 첫 줄만 PROCEDURE가 되고 KOS 고객 단계도 1번이다. outbox 순서는 `_queue`(accept_doctor → 메모) 다음 `_queue_simple`(flow_step)이다. 의사차트 메모는 시작 쪽에서 다시 보내지 않는다(브리프 §6-3).
- 이미 진행중인 방문이면 flow_step을 보내지 않는다(테스트 `test_board_accept_autostart.py:92`).

### 8. 2번 순서 — PASS
- `presentation/board.py:114-154`: 관리 태그만 가진 viewer면 관리 → 간호 → 그 외, 그 밖은 간호 → 관리 → 그 외다. 두 태그를 가진 직원은 `team()`이 `order` 첫 일치를 고르므로 앞 그룹에 들어간다. 그룹 안은 `(group, name)`으로 이름 순이다.
- 의사 목록은 `group` 기본값이 0이라 이름 순 그대로다. 목록 범위(`pick=is_nurse`/`is_doctor`)도 그대로다.
- 부르는 곳은 `chart_options`가 `presentation/board.py:436` `chart()` 하나뿐이다. `chart(v, viewer)`를 부르는 `chart_read`의 호출처는 `board_charts.py:277`, `:376`, `board_listing.py:104`이고 모두 `current.staff_id`다.
- 웹 `partials/board_chart_parts.html:60`과 `ui.staff_picker`(`ui.html` `for p in people`)는 받은 순서대로 그린다. 정렬은 없다.
- 테스트 `test_board_rules_charts.py:67-91`: 간호, 원장, 두 태그, 비로그인, 관리 경우와 「그 외」 자리를 덮는다. 순수 단위 테스트다(DB 없음).

### 9. 조용히 통과하는 자리 — PASS(정당), 한 곳은 보완 권고(W4)

| 파일:줄 | 바꾼 기대 | 판단 |
|---|---|---|
| `board_api_support.py:148-159` `_accept_hold` | 수락 → op confirmed → 시작 취소로 「수락」 상태를 만든다 | 정당. 「수락」 상태는 이제 이 경로로만 생긴다 |
| `test_board_api_calls.py:81-83` | 수락 뒤 `[시작]` 200 → `task_not_waiting`(t1, t2) | 정당. 다만 이 테스트에 있던 `start` 응답 `{"ok":True,"flowStepChanged":True}` 단언이 빠졌다 → W4 |
| `test_board_api_calls.py:213` | `_accept_hold`(수락 줄이 섞인 호출 → task_not_pickable) | 정당. 원래 의도(「수락」 줄)를 지킨다 |
| `test_board_api_calls.py:311` | `_accept_hold` → canRecall False | 정당. 「수락된 호출은 재호출 불가」를 그대로 검사한다 |
| `test_board_api_calls.py:348`, `:445`, `:461` | `_accept_hold`(원장 바꾸기, 확인 필요, 웹 원장 교체) | 정당. 셋 다 「수락」 상태 규칙의 검사다 |
| `test_board_chart_api.py:279-280` | state `accepted` → `doing` | 정당. 원장 이름(나원장) 단언은 유지된다 |
| `test_board_feedback_service.py:223`, `:464` | `_accept_hold`(바로 시작 거절, 호출 취소 거절) | 정당. 원래 「수락 줄」 규칙의 검사다 |
| `test_board_rules_charts.py:30-33` | 겸직 위치(이름 순 → 간호 그룹) | 정당. 2번 규칙 그대로다 |

빈 단언이나 폴백은 없다. 규칙을 숨기려고 기대를 바꾼 곳도 없다.

---

## FAIL
없음.

## WARN
- **W1(테스트 없음) 다음 동기화 되돌림.** KOS 경로 flow_step op가 pending인 동안 KOS 사본(PROCEDURE_WAITING)이 와도 DAY 단계가 PROCEDURE로 남는지 단언하는 테스트가 없다. 코드는 `sync_tasks.py:129-144` + `sync_schedules.py:278` 공통 guard로 맞다. `test_kos_calls_autostart.py`에 `detail_round` 한 번을 더 돌려 `visit.flow_step is PROCEDURE`를 넣으면 된다. 같은 READY를 다시 볼 때 `task.auto_start`나 op가 늘지 않는다는 단언도 같이 넣을 것을 권한다(검수 단계 2 · 3).
- **W2(테스트 없음) 흐름 이력 actor.** 코디 결정(12-01)은 「흐름 이력 actor = 수락한 의사」인데 두 경로 모두 `VisitFlowLog.actor_staff_id`를 단언하지 않는다(`test_board_accept_autostart.py:79`, `test_kos_calls_autostart.py:94`는 event만 본다). 코드는 `board_tasks.py:100` `_flow_as(session, actor, …)`로 맞다.
- **W3(단위 테스트 없음) `start_on_accept`.** `board_rules.py:287` 순수 정책(귀가 대기 → [], doing·done 제외)에 DB 없는 단위 테스트가 없다(AGENTS.md 「테스트」: 도메인 규칙은 DB 없이). infra 테스트도 건너뜀 분기(귀가 대기, 진행중 줄이 섞인 수락)를 지나지 않는다. 지금 `accept_block`/`receivable`이 이런 줄을 앞에서 거르면 방어 코드라 실해는 없지만, 규칙 자체는 확인되지 않는다.
- **W4(커버리지 약화) 수동 [시작] 성공 응답.** `test_board_api_calls.py:81`에서 `start` 성공 응답 `{"ok": True, "flowStepChanged": True}` 단언이 빠졌다. `begin_task` 추출 뒤 수동 [시작]의 첫 시작 응답과 payload를 정확히 단언하는 곳이 `test_board_api_transitions.py:48`(event) 정도로 줄었다. `_accept_hold` → `[시작]` 응답 전체를 단언하는 한 줄을 권한다(`test_board_accept_autostart.py:131`은 status 200만 본다).
- **W5(오래된 주석).** 시스템 토큰이 이제 방 배정 자동 완료 말고도 쓰이는데 docstring이 옛 범위를 말한다.
  - `backend/day/emr/outbox_delivery.py:87`: 「op 출처가 … 「방 배정」 자동 완료인가」
  - `backend/day/emr/base.py:345`, `emr/kos/__init__.py:267`: 「자동 완료 쓰기만」

  SPEC-001 개정 ⑭ 규칙 4 예외 범위와 함께 고칠 것을 권한다(스펙 갱신 = 코디 미결 d).

## 직원이 실물에서 만날 자리 (고치지 말고 목록)
1. **앱 수락 토스트** `app/lib/core/copy.dart:87-88` `acceptSelf`/`acceptProxy`: 「{방} 수락」 「{방} {원장} 수락」이라고 나오지만 실제로는 진행중으로 시작됐다.
2. **iOS 알림 [수락](잠금 화면, 앱 안 엶)** `app/ios/Runner/AcceptLogic.swift:135`: 「수락했어요 · {방}」. 원장이 잠금 화면에서 누르는 순간 시술이 시작되어 진행 시간이 흐르고 고객 단계가 PROCEDURE가 된다. 원장이 방에 도착하기 전에 시작으로 찍히는 운영상 차이가 가장 크다. 제품 확인을 권한다.
3. **웹 줄 글자** `backend/day/templates/ui.html:322` 「{원장} 수락 완료 HH:MM」과 `partials/board_parts.html:105` 수락 줄 [시작] 버튼: 이제 수락 뒤 [시작 취소]한 경우에만 보인다.
4. **앱 줄 상태 · 원장 상태** `app/lib/ui/format.dart:117` 「수락」, `format.dart:110` 원장 고르기 「시작 대기」(`doctor_status` waiting_start · `app/lib/model/board.dart:17`), `room_screen.dart:266` 「{원장} 수락」 호출 상자: 같은 이유로 드물게만 보인다.
5. **인박스 「{원장} 수락 m분째」** `format.dart:101`(why=`accept`)도 같다.
6. **실패 토스트 동작 이름**: DAY 수락에서 KOS 고객 단계 쓰기가 실패하면 토스트 action이 `task.start`(시작 실패)로 나온다. 누른 사람은 [수락]을 눌렀다. KOS 경로 실패는 자기 토스트가 없다(방 배정과 같음).
7. **수락 직후 [시작 취소] 잠깐 막힘**: 첫 줄은 KOS 고객 단계 반영 전까지 `task_start_reflecting`이다. 잘못 수락해 바로 취소하려는 직원은 몇 초 기다려야 한다(기존 [시작]과 같은 규칙).
8. **간호관리 담당자 아바타 색** `partials/board_chart_parts.html:60` `tone = loop.index0 % 3`: 순서가 보는 사람마다 달라지므로 같은 직원의 아바타 색이 사람마다 다르게 보인다(웹). 앱은 이름 기준(be-2 보고)이라 영향 없다.

## 참고(기존 부채 · 설계 메모)
- R1: 워커 미결 (b) 확인. DAY 경로 `task.start` payload에 `callId`가 붙는다(`board_calls.py:306`). 수동 [시작]에는 없다. 소비처(`queries/board.py:220`)는 `taskId`만 읽으므로 영향 없다.
- R2: KOS 경로 flow_step이 `failed`가 되면 guard가 풀려 다음 조회가 방문 단계를 PROCEDURE_WAITING으로 되돌리고, 시술 줄은 `doing`으로 남는다. 기존 [시작] 실패나 방 배정 자동 완료 실패와 같은 동작이며, 이번 변경이 새로 만든 부채는 아니다.
- R3: 스펙 SPEC-002 규칙 8 · 9 · [시작] · 40 ⑤, SPEC-001 개정 ⑭(시스템 토큰 범위)를 갱신해야 한다(코디 몫).
- 무관: 워커 보고의 `backend/`에서 돌린 mypy opencc stubs 경고는 기존 문제로 이번 변경과 무관하다.
