# 리뷰 리포트 — day-room-hold-stg / code 4차 · 검수 3차 WARN 고침 재검수 (2026-12-06)

대상: 커밋 `b7a6fb1f` 위 미커밋 변경(수정 13 + 새 파일 2) · 앞 리포트 `review-3-report.md` · 지시 `be-7-instructions.md` · 보고 `be-7-report.md` · 스펙 커밋 `6d2cb010`(보내기 직전 확인 까닭 넷 · 방 넣기까지 · 마무리 길 · 읽기 실패 ⓐ 보냄 / ⓑ 지움).

## 판정: WARN (FAIL 0 · 새 WARN 1 · 참고 3) — 3차 지적은 전부 고쳐졌음

W1 · W2 · W3(a) · 참고 3 · 참고 4 는 모두 스펙 `6d2cb010` 문장대로 고쳐졌다. 새 시험은 실제로 틈을 겨룬다. 새로 생긴 걱정은 하나다. 새 까닭 `open_task` 가 **[종료] 완료 2xx 직후의 KOS 상세**를 근거로 판정하므로, KOS 상세가 방금 완료를 늦게 보여 주면 ⓐ 만들기를 잘못 지운다(W5). 시험의 가짜 KOS 는 늘 즉시 반영이라 이 경우를 보지 못한다.

## 직접 돌린 것

| 무엇 | 결과 |
|---|---|
| `uv run mypy`(pyproject 설정 = 저장소 전체 범위) | **861 파일 0** |
| `ruff check backend scripts` · `ruff format --check backend scripts` | 통과 · 904 그대로 |
| `pytest -m "not infra"` board · emr · architecture · deploy · display_rules | **993 passed** · 642 deselected(infra — 로컬 DB 금지라 안 돌림) |
| 새 시험 파일의 순수 6건(`HOLD_STEPS == ROOM_HOLD_STEPS` · `hold_follow_reason` 3까닭 · `open_task` · 앞 3건) | 파일이 `pytestmark = infra` 라 pytest 는 건너뜀 → scratch 스크립트로 직접 불러 **6건 통과** |
| 줄 수 | `outbox_delivery.py` 685 · `board_room_assign.py` 691 — 700 아래 |
| **안 돌린 것** | 새 infra 시험 9건 · 기존 infra 시험 — backend 보고(1924 passed + 이름 바꾼 뒤 71 passed)를 근거로 둠 |

## 3차 지적 고침 확인

| 지적 | 확인 | 판정 |
|---|---|---|
| **W3 (a)** 방 넣기 행에도 hold 표시 | `board_rooms.py:340-361` — 점유 유지 만들기에 잇는 첫 쓰기(`n == 0` · hold 는 `change-tasks-room` 하나)에 `expect.hold_follow = {room, etcTaskId, schedule, roomId, sequence, taskIds}`. 쌓는 곳이 `follow_room_assign` 하나라 바로 연쇄 · unknown 마무리(`write_confirm.py:336`) · 일정 회차(`emr_sync.py:322`) 세 길 모두 같은 표시를 단다. `_send_one` 의 `room_hold.is_hold` → `hold_of` 가 `hold_follow` 도 잡음 → 보내기 직전 읽기 A. 연쇄 안의 따로 읽기(3차 읽기 B · `hold_stopped`)는 없앰(grep 0). | PASS |
| W3 — `held` 의 ignore | `recheck` 가 `want["sequence"]`(방 넣기 표시에만 있음)를 `ignore` 로 넘김 · 만들기 행은 None. 새 「방 배정」은 방 넣기 전 방이 없어 어차피 `held` 에 안 걸리지만, 이중 안전으로 맞다 | PASS |
| W3 — 확인 조건에 섞이지 않나 | `outbox_rules.expect_met` · `touched` 가 `HOLD_FOLLOW` 를 건너뜀(`:409` · `:436`). 남은 `expect` 순회 `sync_tasks.guard_of` 는 운영 코드 호출 0(시험만 · backend 말 맞음) — 불렸다면 `guard.visit` 에 이름 하나 더해질 뿐 | PASS |
| W3 — 지운 방 넣기의 DAY 몫 | `room_hold.drop` 이 지운 경우에만 같은 transaction 에서 훅 → `board_room_hold.forget_room` → `write_stage.drop_changes`(그 event stage `visit_task.set` 에서 `taskIds` 행만 뺌). 지운 행은 pending 이라 그 전엔 stage 가 반영될 수 없다(`write_settle.apply_stages` = 열린 행 없는 조작만). 반영은 회차 끝 `finish_round` 가 함. 지우기와 stage 고치기가 한 commit 이라 엇갈림 없음 | PASS |
| **참고 3** `open_task` | `room_hold.hold_blocked` — 「방 배정」 · KOS 취소를 뺀 작업 중 `done` 아닌 것 → `open_task`. 순서 `visit_missing → step → open_task → room_moved → held` | PASS(단 W5) |
| **W2** 읽기 실패 | `recheck` → `recheck_failed` · `_send_one`(`outbox_delivery.py:393-400`)이 `system`(출처)으로 가름: ⓐ = 보냄 · ⓑ = 지움. 스펙 `6d2cb010` 「상세를 못 읽으면 ⓐ 보냄 · ⓑ 안 보내고 지움」(만들기 · 방 넣기 둘 다)과 같다 | PASS |
| **W1** 시험이 실제로 겨루나 | ① `after["add-flow-tasks"]` = KOS 가 만들기를 반영한 뒤 · 응답 전 → 방 넣기 직전 읽기보다 앞 → 진짜 틈 · 방 넣기 안 보냄 · KOS · DAY 둘 다 방 없는 「방 배정」 · 다음 회차 ⓑ 귀가 0 / 이동 1. ② 만들기 `fail_after` 503(KOS 엔 들어감) → unknown → KOS 귀가 대기 → worker 마무리. 시험이 **지운 `change-tasks-room` 행이 있음**을 단언하므로, `follow_blocked`(DAY 사본)가 아니라 **보내기 직전 읽기가 막은 것**을 증명한다 = W3(a) 고침을 직접 겨룸. ③ `detail_fail={1}` ⓐ 보냄 · ⓑ 지움 · 다음 회차 다시 1. ④ `after["change-tasks-complete"]` 시술 추가 → `open_task`. ⑤ 순수 `hold_follow_reason` 3까닭 | PASS |
| **참고 4** | `HOLD_STEPS == ROOM_HOLD_STEPS` 시험(직접 돌려 통과) · `OPEN_TASK` → `CLOSED_TASK`(room_hold 에 옛 이름 0 · `reservation_care_writes.py` 의 같은 이름은 다른 상수) | PASS |

## 새 WARN

### W5. `open_task` 가 방금 보낸 완료를 KOS 상세가 늦게 보여 주면 ⓐ 만들기를 잘못 지운다
- 자리: `emr/room_hold.py` `hold_blocked` 의 `open_task` 줄. ⓐ 의 만들기 직전 읽기 A 는 `change-tasks-complete` 2xx **바로 뒤**다(`send_pending` 이 같은 조작의 행을 확인을 기다리지 않고 이어 보냄).
- 시나리오: KOS 가 완료 쓰기에 2xx 를 돌려줬는데 `get-schedule-detail` 이 아직 그 작업을 진행 중으로 보여 줌 → `open_task` → 만들기 행 지움 → [종료] 200(완료만) → KOS 방 빈 방 → 다음 회차 ⓑ(시스템 계정 · 10초 뒤)가 만든다. 이것은 고침 1 이 없애려던 틈 그대로다. 실패로 보이지도 않는다(로그 `hold_not_needed:open_task` 한 줄뿐).
- 근거: 저장소는 KOS 상세가 2xx 직후 늦을 수 있다고 이미 가정한다 — 연쇄는 새 sequence 를 1초 × 7번 다시 읽고(`emr_sync.py` `CHAIN_DETAIL_TRIES`), 일반 확인도 `checks` 로 여러 번 본다. 시험의 `HoldKos.send` 는 완료를 즉시 반영해서 이 경우를 겨루지 않는다. 3차 때는 `open_task` 가 없어서 이 위험도 없었다.
- 고칠 방향(싼 것부터):
  - (a) ⓐ 만들기 표시에 같은 조작의 완료 sequence 를 담는다(`room_assign_added.finishing = [seq]`). `hold_blocked` 는 그 sequence 를 완료로 본다. 방 넣기 표시에도 같이 담는다.
  - (b) 또는 e2e 에서 실물 KOS 의 완료 → 상세 반영 지연을 먼저 잰다. 지연이 0 이면 스펙에 「완료 2xx 뒤 상세는 바로 완료를 보인다(실측)」를 근거로 남기고 코드는 그대로 둔다.
- 어느 쪽이든 시험 하나: 가짜 KOS 가 완료를 2xx 뒤 첫 상세 읽기 한 번만 늦게 보이게 → ⓐ 만들기가 보내져야 한다.

## 고치면서 새로 생긴 것 · 귀가 대기 방에 「방 배정」이 남는 길

- **귀가 대기 방문의 방에 「방 배정」이 열리는 길**은 이제 둘뿐이다. 둘 다 스펙이 받아들였고, 규칙 41 ① 이 다음 회차(10초)에 완료한다.
  - 보내기 직전 읽기와 실제 보내기 사이(1초 안) — 만들기 · 방 넣기 각각 · 바로 길 · 마무리 길 모두(스펙 X38).
  - ⓐ 읽기 실패 → 그대로 보냄(W2 결정).
- 3차 W3 의 마무리 길 틈은 닫혔다(위 ② 시험).
- **방 없는 열린 「방 배정」**이 생기는 길이 늘었다. 방 넣기를 지우는 모든 까닭이 그렇다. ⓑ 에서 방 넣기 직전 읽기에 실패해 지우는 경우도 포함된다. 이 「방 배정」은 KOS 방을 차지하지 않는다. 다만 ⓑ 판정은 카드 방에 열린 것만 보므로, 다음 회차 ⓑ 가 카드 방에 하나를 더 만든다 → KOS 에 「방 배정」 둘(하나는 방 없음). [귀가 대기](규칙 17)가 둘 다 완료하므로 결과는 맞다. 스펙 X39 둘째 갈래와 같은 모양이고, 스펙이 「만들기 · 방 넣기 둘 다 지움」이라 지적하지 않는다(참고 1).
- **soft delete 행**: 3차에서 확인한 조회(결과 기다리기 · 반영 · 반영 대기 · 「만드는 중」 · 보내기 · 오래된 행 · 마무리)가 그대로 `deleted_at` 을 거른다. 방 넣기 행도 같은 길이다.
- **같은 조작 순서**: 지운 뒤 `return True` → 같은 키의 다른 조작 행은 다음 패스에서 나간다(3차와 같음).

## 참고(판정 무관)

1. **방 없는 「방 배정」 쌓임**(위). 하루에 한 방문당 지움이 여러 번 날 일은 드물다. e2e 에서 KOS 카드 모양만 확인.
2. **`drop_changes` 범위**: 지운 행의 `taskIds`(새 「방 배정」 id)만 stage 에서 뺀다. 같은 조작의 완료 몫(그 시술 `done`)은 남는다 → [종료]가 완료만으로 반영됨. 맞다. hold 행은 `procedures` 가 없어 `taskIds` = 새 「방 배정」 하나다.
3. **`hold_follow` 이름**: backend 가 정책 함수 `hold_room` 과 헷갈리지 않게 바꿨다. 화면 · 템플릿 · presentation · static · app 에 `hold_not_needed` · `open_task` · `recheck_failed` · `hold_follow` 글자 0건이다(`presentation/board.py` 의 `open_tasks` 는 지역 변수 · 이번 diff 밖).

## 기존 시험 · 화면 글자 grep

| 이름 | 결과 |
|---|---|
| `hold_stopped` | 0(코드 · 시험 모두 없앰) |
| `OPEN_TASK` | `reservation_care_writes.py` 의 다른 상수만 |
| `HOLD_FOLLOW` / `hold_follow` | outbox_persistence(정의) · outbox(재노출) · outbox_rules(건너뜀 2곳) · board_rooms(표시) · board_room_hold(읽기) · room_hold |
| `expect` 를 키로 도는 곳 | `outbox_rules.expect_met` · `touched`(건너뜀) · `sync_tasks.guard_of`(운영 호출 0 · 시험만) |
| `room_hold.recheck` 시그니처 `(adapter, op, now)` | 부르는 곳 `outbox_delivery` 하나 |
| 화면 글자 | 새 글자 없음 · 기존 문구 · API 모양 그대로 |

## e2e 에서 볼 틈 시나리오(3차 목록에 더함)

1. **(W5) 완료 → 상세 반영 지연 실측**: [종료] 직후 `get-schedule-detail` 이 그 작업을 바로 `done` 으로 보이는지. 로그에 `hold_not_needed:open_task` 가 [종료] 직후 찍히면 W5 가 실물에서 난 것이다.
2. 종료 직후(만들기 뒤 · 방 넣기 전) KOS [귀가 대기] / 방 이동 → 방 넣기 안 나감 · KOS 에 방 없는 「방 배정」 · 이동이면 10초 뒤 새 방에 하나 더.
3. 만들기 응답 지연(6초 넘김 → unknown) 중 KOS [귀가 대기] → 마무리 뒤에도 방 넣기 안 나감(`hold_not_needed:step`).
4. 종료 직후 KOS 시술 추가 → 만들기 안 나감(`open_task`) · 다음 회차 규칙 41 ⓐ 가 새 시술에 방을 둠.
5. 3차 목록 1 · 4 · 6 · 8 그대로(실측 시간 · 다른 기기 409 · 만들기 거절 · KOS 에서 끝낸 경우).
