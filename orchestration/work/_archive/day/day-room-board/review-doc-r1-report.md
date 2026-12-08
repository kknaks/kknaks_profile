# 리뷰 리포트 — day-room-board / doc r1 (2026-11-25)

대상: 워크트리 `mediness-mediness/day-room-board-spec`의 미커밋 diff(`products/day/20-spec/spec-002-procedure-board.md` · `spec-003-mobile-app.md` · `log.md`). 워크트리 base는 `b152d463`이다.
코드 대조: CENTURION_DAY `day-room-board` `origin/dev` = `de0d0dab`(읽기만 함).
lint: `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning · products/day 줄 0개**(워크트리 기준). warning 263개는 전부 다른 제품(selly 등)의 기존 경고라 이번 변경과 무관하다.

## 판정: FAIL

FAIL 근거는 F1 하나다. 내용 자체는 브리프 §3을 빠짐없이 담았고 코드 사실도 대부분 맞다. 하지만 **이 스펙이 쓰는 번호가 이미 `origin/main`에 있는 같은 날 개정과 겹친다.** 그대로 머지하거나 구현으로 넘기면 「규칙 40」 · 「OQ-99」가 두 뜻을 갖게 된다.

---

## FAIL

### F1 · 치명 · 번호 충돌 — 개정 ㉚ · 규칙 40 · OQ-99 ~ 107이 이미 main에 있다
- 위치: `spec-002-procedure-board.md:47`(머리글 ㉚) · `:1304`(규칙 40) · `:1306`(규칙 41) · `:1411`(§4 「개정 ㉚」) · `:1496-1505`(OQ-99 ~ 108). 같은 번호를 참조하는 곳: `spec-003-mobile-app.md:80` · `:522` · `:632` · `:1000`(「DAY-SPEC-002 개정 ㉚ · 규칙 41 · OQ-106」), `log.md:17-18`.
- 근거:
  - 워크트리 base는 `b152d463`인데 `origin/main`은 이미 `bf440f27`(#965) · `3b779870`(#966)까지 나가 있다. #965가 같은 SPEC-002에 넣은 것:
    - **개정 ㉚** = 「KOS 에서 건 원장 호출 → DAY 호출」
    - **규칙 40** = 같은 내용(main 1269줄)
    - **OQ-99 ~ OQ-107**(main 기준 최댓값 OQ-107). 특히 main의 OQ-99는 `calledDoctors` 전체 호출 값을 다룬다.
  - 코드 `de0d0dab`에는 main 규칙 40이 이미 구현돼 있다. `services/emr_sync.py:272` 주석이 「# 규칙 40 — KOS 에서 건 호출 · 수락」이고 `kos_calls.apply`를 호출한다.
  - 그래서 이 스펙을 받은 be 워커가 「규칙 40」이나 「§5 OQ-99(토큰)」를 찾으면 엉뚱한 규칙 · OQ에 닿는다. 머지할 때도 frontmatter(`last_updated` · `sources`), 머리글 인용 블록, 규칙 목록 끝(39 다음), OQ 표 끝, `log.md` 맨 위 행에서 텍스트 충돌이 난다.
- 고칠 방향:
  1. 워크트리를 `origin/main` 위로 rebase한다.
  2. SPEC-002 번호를 **개정 ㉛ · 규칙 41(자동 완료) · 규칙 42(방별 순 칸) · OQ-108 ~ OQ-117**로 다시 매긴다. 본문 참조(U-17 · S-14 · S-15 · 동기화 bullet · KOS 쓰기 표 · 규칙 17 · 28 · 29 · 35 · 36 · X1 ~ X16 · OQ-49 · 51 · 58 · 59 꼬리말)도 같이 바꾼다.
  3. SPEC-003 개정 ㉑ · U-23 · D-7 · OQ-A63 ~ A66 안의 「DAY-SPEC-002 개정 ㉚ · 규칙 40/41 · OQ-106」 참조와 `log.md` 두 행을 바꾼다.
  4. 충돌 표 행 ID X1 ~ X16은 main과 겹치지 않으므로 그대로 둔다. SPEC-003 번호(㉑ · OQ-A63 ~ A66 · D-7 · U-23)는 main에서 비어 있어 그대로 써도 된다.
  5. rebase 뒤 lint를 다시 돌린다. OQ 표 ID 중복은 lint가 잡지 않으므로 사람이 확인해야 한다.

---

## WARN

### W1 · 높음 · 규칙 40 판정 시점이 회차 안에서 정해지지 않았다 — 점유 이동 연쇄(X3)와 순서가 엇갈릴 수 있음
- 위치: `spec-002:1304` 규칙 40 ②(「일정 반영을 마친 같은 회차 안에서」) · ③ · X3(`:1428`).
- 근거: 코드 `services/emr_sync.py:262-293`에서 한 transaction이 아래 순서로 돈다.
  1. `apply_schedules`
  2. `kos_calls.apply`
  3. `outbox.confirm`
  4. `board.follow_room_assign`(점유 이동 2단계 `change-tasks-room` ①②를 쌓음)
  5. commit

  자동 완료 판정을 3(`confirm`)과 4(`follow_room_assign`) **사이**에 두면 문제가 생긴다. 그 순간 `add-flow-tasks` op은 이미 confirmed이고 ①② op은 아직 없다. 그래서 「반영 대기 없음」으로 통과하고, 새 「방 배정」 완료 쓰기가 ①(그 「방 배정」을 원래 방으로) **앞에** 쌓인다. 그러면 완료된 기타 작업에 `change-tasks-room`을 보내게 된다(OQ-101 ⓒ 미확인). X3의 「연쇄가 끝난 다음 회차에 완료」가 보장되지 않는다.
- 고칠 방향: 규칙 40 ②에 판정 위치를 한 줄로 못박는다. 예: 「같은 회차 transaction에서 `outbox.confirm` 과 `follow_room_assign` 이 쌓은 뒤, commit 직전」. 그리고 이 순서를 지키는 테스트 1건을 인수조건에 둔다.

### W2 · 중간 · 「토큰 없으면 영영 pending」은 코드 사실과 다르다
- 위치: `spec-002:1165`(「이 규칙대로면 영영 `pending`」) · OQ-99(`:1496`) · planner 보고 주의점 1.
- 근거:
  - `emr/outbox_delivery.py:187-198`과 `outbox_rules.decide_token_wait`(:78-86)를 보면, 토큰 없는 pending은 `outbox_token_wait_seconds`(`common/config.py:163` 기본 **1800초**)가 지나면 `failed`(NO_TOKEN)가 되고 **`blocks_later=True`** 다.
  - `_block_later`(`emr/outbox_persistence.py:286-298`)는 그 방문의 **뒤 pending op**(seq 더 큼)을 같이 `failed`로 바꾼다.
  - 그래서 대안 ⓑ · ⓒ나 토큰을 못 구한 경우의 실제 결과는 「영영 기다림」이 아니다. **30분 뒤 실패하고, 그 사이 쌓인 직원 쓰기까지 실패**한다. 사용자 결정(OQ-99)에 드는 사실이 틀렸다.
- 고칠 방향: 문장을 「30분(설정 `outbox_token_wait_seconds`) 기다린 뒤 failed · 그 방문 뒤 pending 쓰기도 failed」로 고친다. OQ-99 설명에도 같은 사실을 적는다.

### W3 · 중간 · 기본값 ⓐ(시스템 계정 토큰)를 구현할 길이 스펙에 없다
- 위치: 규칙 40 ④(`:1304`) · OQ-99.
- 근거:
  - 쓰기 큐 발송은 `staff_token(... op.sender_staff_id)` 하나뿐이다(`outbox_delivery.py:40-75`). 이 함수는 `LoginSession` · `ExternalSession`에서 **로그인 세션 토큰**만 찾는다.
  - 시스템 계정 토큰은 Redis에 따로 있다(`bootstrap/kos_tokens.py` `RedisSystemTokenStore` · SPEC-001 규칙 9).
  - op의 `sender_staff_id`를 시스템 계정 직원으로 두기만 하면 로그인 세션이 없어 W2 경로로 30분 뒤 failed가 된다.
- 고칠 방향(OQ-99를 ⓐ로 닫을 때): 「op이 시스템 계정 직원 발신이면 Redis 시스템 토큰으로 보낸다(401이면 규칙 9 ⓑ)」를 규칙 40 ④에 적는다. 무엇으로 표시하는지(`sender_staff_id` = 시스템 계정 직원)도 정한다.

### W4 · 중간 · 두 번 쓰기를 막는 보장이 암시만 돼 있다
- 위치: 규칙 40 ③ · ④.
- 근거:
  - 코드상 동기화(`apply_schedules` → `lock_visits` `emr/sync_schedules.py:329`)와 판 조작(`_world` → `_lock_visit` `services/board_transactions.py:70-109`)은 **같은 방문 advisory lock**(`board:{visit_id}`)을 쓴다. 일정 회차는 병원 잠금(`try_lock` · `skipped_locked`)으로 겹치지 않는다.
  - 따라서 「같은 잠금 안에서 ① 반영 대기 op 읽기 → ② DAY 사본 `status = done` + op 쌓기」를 지키면 다음 경우가 모두 막힌다:
    - [귀가 대기] API와 동기화가 동시에 쌓는 경우(home은 `status not in (DONE, CANCELED)`만 본다 · `board_tasks.py:242-249`)
    - 동기화 두 회차가 겹치는 경우
  - 스펙은 「같은 transaction」만 적었다. 「같은 방문 잠금 안」과 「DAY 사본 done이 [귀가 대기] 대상에서 빼는 근거」를 잇는 문장이 없다.
- 고칠 방향: 규칙 40 ④에 한 줄 더한다 — 「방문 잠금(`lock_visits`) 안에서 판정 · 쌓기 · 사본 done → [귀가 대기] · 다음 회차는 그 「방 배정」을 대상으로 보지 않는다」. X 표에도 「API · 동기화 동시」 행을 하나 더한다(충돌 없음 · 근거 위 코드 줄).

### W5 · 낮음 · 예약 상세 관리실 바꾸기는 「상담 대기」에서만 된다
- 위치: U-17 ②(`:465` 「상담 단계 방 바꾸기는 예약 상세 [관리실 ▴] 그대로」) · X8(`:1433`) · X12(`:1437`) · OQ-108.
- 근거: `services/reservation_care_writes.py:388-392`의 `PUT …/room`은 `_stage(visit) != "consultation_waiting"`이면 409다. 접수 · 상담 진행 방문은 그 경로로 방을 바꿀 수 없다.
  - X12가 말한 「KOS에서 상담 단계로 되돌린 뒤 관리실 바꾸기 → 「방 배정」 둘」은 **상담 대기로 되돌린 경우만** 일어난다.
  - 그 판정의 `OPEN_TASK`(`:78` = DONE · CANCELED 제외) 사실은 맞다.
- 고칠 방향: U-17 · X8 · X12 · OQ-108 문구를 「상담 대기 방문만」으로 좁힌다(동작 변경 없음).

### W6 · 낮음 · 앱은 `GET /api/board`를 부르지 않는다
- 위치: `spec-003:530`(「`GET /api/board?sort=room` 으로 받고, 스트림 `board` 도 같은 값」) · D-7(`:1000`).
- 근거:
  - 앱 `app/lib/data/day_api.dart`에는 `/api/board` 호출이 없다. 판은 스트림 `GET /api/board/stream`(`data/board_stream.dart:92`)의 `board` 전체 스냅샷으로만 받는다.
  - 서버 `routers/api/board.py:88` `GET /api/board`는 있지만 지금 앱이 쓰지 않는다.
  - OQ-A64 기본값(스트림이 `sort`를 받음)이 실제 구조와 맞다. 다만 U-23 문장이 「GET 으로 받고」를 먼저 적어서 두 갈래로 읽힌다.
- 고칠 방향: U-23 · D-7을 「스트림 `GET /api/board/stream?sort=room`(탭을 바꾸면 다시 연결) — `GET /api/board?sort=room` 은 같은 값(앱은 지금 안 씀)」으로 고친다.

### W7 · 낮음 · 경과 시간 원천이 판 로딩 범위 밖이다(구현 메모)
- 위치: 규칙 41(`:1306`) `since` = `visit_flow_log`.
- 근거:
  - `queries/board.py:119-122`는 `visit_flow_log`를 `PROCEDURE_WAITING` · `PROCEDURE_DONE` 행만 읽는다. ② 단계 행을 읽으려면 그 쿼리를 넓혀야 한다.
  - 동기화가 남기는 `changed_at` = `v.flow_step_at or now`(`emr/sync_schedules.py:402-409`)이므로 원천 자체는 맞다.
- 고칠 방향: 규칙 41에 「판 조회가 ② 단계 행도 읽는다」를 한 줄 적거나, be 브리프로 넘긴다.

### W8 · 낮음 · 「판 version 이 판 카드만 보면 넓힌다」는 이미 맞는 사실이다
- 위치: U-17 「갱신」 · 스냅샷 `roomView` 주석.
- 근거: 일정 회차 신호는 `board_events.changed_since_last(hospital, schedules.visits)`(`services/emr_sync.py:299-309` · `board_events.py:126-142`)다. 이 값은 **오늘 일정 전체**의 지문이다. 그래서 ② 방문의 단계 · 방 변화로도 이미 `board` 신호가 난다. 조건문이 구현자에게 할 일이 있다고 오해하게 한다.
- 고칠 방향: 「지금 신호 = 오늘 일정 전체 지문 — 그대로」로 사실을 적는다.

---

## 검수 항목별 결과

| # | 항목 | 결과 |
|---|---|---|
| 1 | 브리프 §3 A1 ~ A4 · B1 ~ B8 · OQ 2건 · C 반영 | 빠짐 없음(planner 보고 매핑표 대조). §7 제약 위반 없음: 새 화면 글자는 「방이 비었어요」 · STAGES 단계 이름뿐, 새 KOS 명령 없음(`change-tasks-complete` = `writes.py:74` · `write_open` :180 = `complete` bool이면 통과), 다른 탭 · 시술대기 순 그대로, 환경 분기 없음 |
| 2 | 충돌 표 X1 ~ X16 「지금 동작」 ↔ 코드 | X1 `move_plan` all(`board_rules.py:599-615` 완료 포함 · 취소 뺌) ✓ · X2 keep = `room_assigns` 중 지금 방(:624) ✓ · X4 복귀 순서 ✓ · X5 `hold_room`(:527-537 `canceled`만 뺌) ✓ · X6 `room_takers`(:539-553 · `ROOM_TAKEN_STEPS` = `BOARD_STEPS` ∪ {RECEPTION · PROCEDURE_DONE} `board_rule_values.py:32`) ✓ · X8 `room_move_base_block`(:574-580) ✓ · X9 `card_room_of`(`sync_tasks.py:161-184` 「방 배정」 상태 무관 제외) ✓ · X11 「시작 취소」 `PROCEDURE_WAITING`(`board_tasks.py:167`) ✓ · X12 `OPEN_TASK` ✓(범위는 W5) · X15 `home_room`(:555-563) ✓ · X16 `room_assign_creating` ✓. **빠진 것**: 회차 안 판정 위치(W1) · API와 동기화 동시 · 두 회차 보장(W4) |
| 3 | planner 주의점 1 ~ 6 | 1 OQ-99: 사용자 결정으로 열어 둔 것은 맞음. 다만 「영영 pending」은 틀림(W2) · 기본값 구현 경로 없음(W3). 2 X6 · OQ-102: 코드 사실 맞음 · 기본값이 앞 판 결과를 지킴 ✓. 3 X12 · OQ-108: 맞음(범위만 좁힐 것 · W5) · 열림 ✓. 4 X7 · OQ-105: 맞음 · 사용자 결정으로 열림 ✓. 5 OQ-101: 실물 미확인 4건을 열림으로 둠 ✓. 6 OQ-100: `_block_later`는 그 시점 pending 뒤 쓰기만 실패시키므로 「[귀가 대기]가 마지막 기회」는 실패 **뒤**에 누른 경우에만 맞다. 자동 완료가 pending · sent인 동안 누른 [귀가 대기]의 `PROCEDURE_DONE` 쓰기는 그 자동 완료가 failed가 되면 같이 failed가 된다 — 이 경우를 OQ-100에 한 줄 더할 것 |
| 4 | 한 가지로 짤 수 있나 | 상태 판정(DAY 경로 · 늦은 관측 포함) · 대상 · 반영 대기 건너뜀 · 오늘 실패 건너뜀 · 규칙 41 분기 · `roomView` 모양 · `since` 원천은 하나로 읽힘. 막히는 곳 = W1(판정 위치) · W3(토큰 경로) · F1(번호) |
| 5 | 웹 · 앱 같은 분기 | U-17 ↔ U-23: 같은 `roomView` · 같은 세 분기 · 같은 순서(서버) · 같은 글자 · 같은 색 토큰 ✓. 차이 = 앱 「방별 순」에서 칩 숨김(OQ-A63 기본값 · 웹엔 칩 없음)뿐. 전송 경로 문장만 W6 |
| 6 | OQ마다 기본값 · 착수 막지 않나 | OQ-99 ~ 108 · A63 ~ A66 모두 기본값 있음. 단 OQ-99 기본값 ⓐ는 stable DAY-SPEC-001 규칙 4의 예외라 사용자 확인 전에 구현하면 계약 위반이다 → 아래 「사용자 결정」 |
| 7 | lint `--strict` | products/day ERROR 0 · WARN 0(워크트리). rebase 뒤 다시 돌릴 것 |

## 사용자 결정

1. **OQ-99(번호를 바꾸면 OQ-108) — 자동 완료 쓰기 토큰.** 기본값 ⓐ 시스템 계정 토큰은 DAY-SPEC-001 규칙 4(「그 직원의 KOS 토큰」)의 예외다. 사용자가 ⓐ를 승인해야 A1(자동 완료)을 구현할 수 있다. ⓐ면 SPEC-001 개정과 W3 경로가 필요하고, 거절이면 W2 사실(30분 뒤 failed + 뒤 쓰기 failed)로 ⓑ · ⓒ를 다시 견줘야 한다. **be 발주 전에 받는 게 맞다.**
2. **OQ-105 — 방별 순 ②와 방 옮기기 목록의 어긋남(OQ-51과 같이).** 기본값(그대로 둠)으로 착수는 된다.
3. **OQ-108 — 상담 대기로 되돌린 방문의 「방 배정」 둘.** 드묾 · 기본값(그대로 둠)으로 착수는 된다. 제안대로 판정을 바꾸려면 DAY-SPEC-007 개정 범위다.

## 직원이 실물에서 만날 자리

- 배포 직후 첫 회차: 오늘 시술 대기 이후 방문마다 KOS 완료 쓰기가 한꺼번에 나간다. 데모 지점에서 먼저 1건으로 OQ-101 ⓐ를 본 뒤 나가는 게 안전하다.
- 점유 이동(「방 배정」 없음) 직후: KOS 카드에 「방 배정 준비중」이 연쇄 + 한 회차 동안 남는다(X3 감수).
- 귀가 대기 취소 뒤: 점유 띠 · [복귀하기]가 다시 보인다(X13 — 앞 판과 다름).
- 자동 완료가 실패하면 알림이 없다. 그 사이 누른 [귀가 대기]도 실패 토스트로 보일 수 있다(위 3번 행 · OQ-100).

## 참고(기존 부채)

- `writes.py` 맨 위 표(:22)에 [귀가 대기] 1이 `cancel-flow-tasks` `reason = CANCEL`로 적혀 있다. 구현 때 표와 `home_intents`(`board_tasks.py:252-255`)를 같이 바꿔야 한다(코드 쪽 할 일).
- `reservation_care_writes.py`의 귀가 처리(:580-620)는 상담 단계에서 「방 배정」을 `CANCEL`한다. 이번 범위 밖이고 그대로 둔다(완료된 것은 `OPEN_TASK`로 빠짐 · 충돌 없음).
