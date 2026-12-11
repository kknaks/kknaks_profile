# 리뷰 리포트 — day-room-memo-fix1 / code (2026-12-10)

대상: `CENTURION_DAY` 워크트리 `day-room-memo-fix1` 미커밋 변경(수정 15 · 삭제 5 · 새 시험 1) · base `7d00fdd5`.
계약: Delivery CENTURION_DAY#361 R1 ~ R4 · SPEC draft #990 DAY-SPEC-002 개정 ㊹(규칙 12 · 17 · 28 · 41 · X41 · X42) · 000 ㉑ · 001 ⑳ · `_RESUME.md` §2(점유 판정 그대로).

## 판정: WARN (FAIL 0 · WARN 3)

코드는 계약과 같다. 걷어낸 함수들은 `03262824` 모양으로 돌아갔고, 남길 것(#329 뒤 dev 작업)은 모두 살아 있다.
WARN 은 모두 **시험 공백**이거나 **배포 순간에 남은 데이터** 문제다. 코드를 고칠 것은 없다.

## 검증 — 실행한 것

| 무엇 | 결과 |
|---|---|
| `./scripts/test.sh -q` 바꾼 시험 4파일 + 점유 시험(`test_board_room_view` · `_view_api` · `web/test_board_page_rendering` · `test_room_seating_rules` · `test_hospital_board_rules`) + `test_outbox_wake` · `test_board_room_chain` · `test_board_room_assign_send` | **141 passed** (18s) |
| **뮤턴트 검사**: 새 `test_board_room_assign_no_create.py` 를 base `7d00fdd5`(hold 코드 살아 있음)의 임시 worktree 에 넣고 실행 | **5 failed / 5** — 만들기가 돌아오면 전부 깨진다(ⓑ: `auto_round` 1 ≠ 0 · 완료 대신 `continue` · [종료]: `['change-tasks-complete','add-flow-tasks']`). 임시 worktree 는 지움 |
| `ruff check` 바꾼 파일 + 새 시험 | All checks passed |
| R3 grep(`board_room_hold\|outbox_hold\|auto_hold\|hold_follow\|HOLD_FOLLOW\|finish_holds\|card_tasks_all_done\|ROOM_HOLD_STEPS\|hold_not_needed\|TASK_FINISH_EVENT\|drop_changes\|failed_hold\|finishing`) `backend taut.toml scripts docs .agents` | 0건 |
| 점유 파일 diff(`board_room_rules.py` · `reservation_treatments.py` · `room_seating.py` · `hospital_board.py` · `migrations`) | 0 · `board_rule_values.py` 의 `ROOM_TAKEN_STEPS` · `ROOM_ASSIGN_AUTO_COMPLETE_STEPS` 줄 변경 0 |

## 볼 것 1 — 규칙 41 갈래 하나 · [종료] · 만들기 경로 0: PASS

- `services/board_room_assign.py` ↔ `03262824` diff = 모듈 주석(개정 ㊹) · `_enqueue`(:281~306) · `outbox_wake.note`(:306 · :575) · `kos_assigned` 교집합(:400~404) · 독스트링 한 줄 **뿐**. ⓑ 갈래 · `_candidates` 3값 · `finished_visits` · `failed_holds` · `AUTO_HOLD` 거름 · 요약 `held` · `failed_hold` · `hold_unsupported` 는 모두 사라졌다(SPEC-002 규칙 41 개정 ㊹ ①). 요약 로그 조건과 문구는 `03262824` 와 같다.
- `services/board_tasks.py` = `03262824` 와 **바이트 동일**. `finish`(:159 · :163) = `_queue_simple(... CompleteWriteData ..., "complete")` 하나(규칙 12 · 개정 ㊹ ②).
- 「방 배정」 만들기(`AddRoomAssignWriteData(`)가 생기는 곳은 `board_rooms.py:175`([점유 이동] · 규칙 28 ①)와 `reservation_care_writes.py:285`(상담 단계 C2) 두 곳만 남았다. 두 파일 모두 이 변경으로 바뀐 곳이 없다(C2 는 diff 0 · board_rooms 는 `follow_room_assign` 만 바뀜).
- 동기화 · 소켓 · outbox 연쇄: `follow_room_assign`(`board_rooms.py:265~`)은 받은 `ROOM_ASSIGN_ADDED` 에 방 넣기를 잇기만 한다. 만들지 않는다. 보내기 직전 hold 재확인 · drop 훅(`outbox_delivery` · `emr_sync.on_drop`)도 걷어냈다.

## 볼 것 2 — 남길 것: PASS

| 남길 것 | 위치 | 상태 |
|---|---|---|
| `_enqueue` + `outbox_wake.note`(#347) | `board_room_assign.py:281~306` | 있음 |
| `chain_complete` 의 note | `board_room_assign.py:575` | 있음 |
| `follow_room_assign` note 두 곳(#347) | `board_rooms.py:344` · `:372` | 있음 |
| `kos_assigned` 교집합(#347 검수 3b N2) | `board_room_assign.py:400~404` | 있음 |
| `room_moves.apply_move` · assignable 검사(#336) | `board_rooms.py` | 있음(`03262824` 대비 diff 로 확인) |
| `ROOM_ASSIGN_ORIGIN_EVENTS` 原 두 값 | `dtos/emr_writes.py:37` | 原 그대로 |
| `CUSTOMER_PROFILE_EDIT_EVENT`(#329 뒤) | `dtos/emr_writes.py` | 있음 |
| `ORDER_MEMO_SENT`(같은 튜플 · `512c4a29`) | `outbox_rules.py:414` · `:441` | 있음 |
| `stage_timings` · `sync_changes`(`emr_sync` 같은 import 줄) | `emr_sync.py:28` | 있음 |
| `write_stage.py`(`76b60b7c`) | — | `drop_changes` 만 빠짐 |

`git diff 7d00fdd5` 의 삭제 줄을 파일마다 #329 hunk 와 맞대 봤다. hold 밖의 삭제 줄은 `board_rooms.py` 의 `TaskId` import 하나뿐이다. 이 import 도 #329 가 넣은 것이다.

## 볼 것 3 — 점유 판정 · C2 무변경: PASS

`ROOM_TAKEN_STEPS` · `hold_room` · `reservation_treatments` · 원내 현황 · C2 는 diff 0 이다(`_RESUME` §2 「점유 판정 그대로」 · 개정 ㊹ ⑤). 점유 시험 묶음도 통과했다(위 141 안).
`test_board_rules_rooms.py:152~168` 의 시험 이름은 바뀌었지만 `PROCEDURE_DONE not in ROOM_TAKEN_STEPS` 와 판 `all_done` 단언은 남아 있다.

## 볼 것 4 — 시험

- X19 되살림: PASS. `test_board_room_assign_auto.py` = `03262824` 판과 **바이트 동일**(`test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건` :536).
- 새 no_create 시험: PASS. 위 뮤턴트 검사에서 5/5 가 깨졌다. 「만들기 0」을 실제로 막는다.
- `test_board_room_rule_2.py:245` 는 `_candidates` 2값이다. 이 파일의 다른 차이는 `03262824` 대비 #336 의 `grid_x/y` 하나뿐이다.

### WARN-1 — #347 의 `follow_room_assign` 즉시 발송 단언이 hold 시험과 함께 사라짐

- 근거: `f9d5c029`(#347)가 `test_board_room_hold.py::test_만들기_확인_뒤_카드_방_넣기를_잇고_다음_회차는_닫지_않는다` 에 `assert board.hospital_id in kicked  # 회차가 넣은 방 넣기 → 발송 바로 깨움(개정 ⑬)` 을 넣었다. 그 파일이 통째로 지워졌다.
- 지금 `outbox_wake` 단언은 `tests/day/emr/test_outbox_wake.py` 에만 있다. 이 파일은 `board_room_assign._enqueue` 만 덮는다. **`board_rooms.py:344` · `:372`(`follow_room_assign`) 의 `note` 를 단언하는 시험이 0건**이다(`git grep "kicked\|outbox_wake" backend/tests`).
- 영향: 코드는 남아 있다(Issue 「남길 것」 · SPEC-000 개정 ⑬). 그러나 나중에 누가 그 줄을 지워도 시험은 초록이다. 「남길 것」의 보호가 hold 시험에 얹혀 있다가 같이 빠진 경우다.
- 권고: [점유 이동] 연쇄(규칙 28 ①)로 같은 단언을 두면 된다. 회차가 `follow_room_assign` 을 부르면 `kicked` 에 병원이 들어가야 한다. hold 와 무관한 경로다. 시험 하나만 더하면 되고, 이번 PR 에서 해도 다음 PR 에서 해도 된다.

지운 시험 3파일(시험 함수 44개)의 나머지는 모두 ⑦ 전제다. hold 와 무관한 단언 중 대체가 없는 것은 WARN-1 하나뿐이다. 함께 대조한 것:
- 귀가 대기 회차 완료(`test_귀가_대기_방문의_남은_방배정은_지금_그대로_완료`) → `test_board_room_assign_auto.py:168~` parametrize 에 `PROCEDURE_DONE` 이 있어 대체된다.
- X19 → 되살렸다.
- 시스템 토큰 출처 → `test_board_room_assign_auto` · `outbox_delivery` 시험에 남아 있다.

## 볼 것 5 — 조용히 통과하는 자리

### WARN-2 — 배포 순간 큐에 남은 hold 행: 코드로 처리하지 않음 → 「배포 전 dev 큐 확인」이 유일한 막이 됨

(`_RESUME` §2 코디 결정 「코드 처리 없이 배포 전 dev 큐 확인」 · Issue 「배포 전 확인」 체크박스 · 재논의 아님 · 경로만 기록)

| 남은 행 | 새 코드에서의 길 | 직원에게 보이는 것 |
|---|---|---|
| `room_assign.auto_hold` 조작의 `pending` 행 | `SYSTEM_ORIGIN_EVENTS`(`emr_writes.py:40`)에서 빠졌다 → `outbox_delivery.system_origin`(:74~) = False → 직원 토큰 경로(sender = 시스템 계정 직원)로 간다. 그 직원의 DAY 세션이 없으면 `failed`(staff_login_required)다 | `board_events.py:235` 의 실패 토스트 끄기에도 더는 걸리지 않는다. **판에 쓰기 실패 토스트**가 뜰 수 있다 |
| `add-flow-tasks`(`room_assign_added.hold=True`)이 `sent` · `unknown` 인 행 | `added_room_assign`(`outbox_rules.py:280~`)은 `hold` 키를 보지 않는다 → 정상 확인 → `follow_room_assign` 이 **표시 없이** 카드 방 넣기를 쌓는다 → 다음 회차 규칙 41 ① 이 완료한다 | 배포 직후에도 「만들기」가 한 번 끝까지 이어질 수 있다(X41 결과와 같아진다) |
| `change-tasks-room` 에 `expect.hold_follow` 가 든 행(`sent` · `unknown`) | `hold_follow` 이 `expect_met` 건너뛸 키(`outbox_rules.py:414`)에서 빠졌다 → `hasattr(visit,"hold_follow")` = False → **영원히 확인 안 됨**. `decide_stale` 상한 뒤 `failed(unknown_timeout)`, 그동안은 그 방문에 반영 대기 | [귀가 대기] 409 `conflict`가 상한(180초)까지 갈 수 있다. ⓐ 경로(`task.finish`)는 누른 간호사에게 실패 토스트 |

- 판정: WARN. 시험도 코드도 이 경로를 보지 않는다. 막는 것은 배포 전 dev 큐 확인뿐이다(`external_outbox` × `event_log.type='room_assign.auto_hold'` 또는 `expect ? 'hold_follow'` 또는 `expect->'room_assign_added'->>'hold'`, status ∈ pending · sent · unknown = 0 확인). 0 이 아니면 위 표를 보고 비울지 정한다. prod 배포(stg 관문 뒤)에도 같은 확인이 필요하다. **prod 에서 확인할 일**이라는 점을 Issue 에 남기는 것을 권한다.

### WARN-3 — 회차 요약 로그 키 변경

`board_room_assign.py` 요약에서 `held=` · `failed_hold=` · `hold_unsupported=` 가 빠졌다. 로그 줄은 `03262824` 판으로 돌아갔다. 그 키를 쓰는 운영 로그 쿼리 · 대시보드가 있는지는 확인하지 않았다(레포 밖 · research §1-4 ④ 와 같음). 레포 안 사용처는 0건이다. 운영 쿼리가 있으면 결과 0 으로 **조용히** 바뀐다. 담당자 확인 한 번이면 된다.

### 정보(판정 없음) — 남은 hold 「방 배정」(X41)

- 카드 방에 놓인 hold 「방 배정」: 다음 회차 규칙 41 ① 이 완료한다(단계 ∈ `ROOM_ASSIGN_AUTO_COMPLETE_STEPS`). 코드 경로를 확인했고 SPEC X41 과 같다.
- 방 없이 남은 것(재사용 대상이던 것 · 방 넣기 전에 끊긴 것): ① 대상이 아니다. [귀가 대기](규칙 17)가 완료하고, 이미 귀가 대기인 방문에는 남는다. SPEC X41 이 「남음」으로 적고 있어 계약과 같다.

## 직원이 실물에서 만날 자리

1. **마지막 시술 [종료] · KOS 에서 마지막 시술 완료 뒤 KOS 방이 빈 방으로 보인다**(X42 · 의도된 되돌림). DAY 는 「배정됨」이고 KOS 는 빈 방이다. [귀가 대기]를 누를 때까지 그렇다. KOS 를 보고 그 방에 다른 고객을 넣을 수 있다. 결정 그대로이며, 교육 · 안내 대상이다.
2. **배포 직후 몇 분**: 배포 순간 큐에 hold 행이 남아 있었다면 판에 「쓰기 실패」 토스트가 뜨거나(시스템 출처에서 빠짐), 그 방문의 [귀가 대기]가 최대 180초 동안 409(`conflict`)로 막힐 수 있다(WARN-2).
3. **배포 직후 KOS 일정 상세**에 「방 배정 준비중」이 한 번 생겼다가 다음 회차에 완료될 수 있다. 이미 보낸 hold 만들기가 확인되는 경우다(WARN-2 둘째 행).
4. **이미 귀가 대기인 방문에 방 없는 hold 「방 배정」이 남은 경우**: 정리하지 않는다(X41). KOS 기타 작업에 「방 배정」 하나가 끝까지 남는다.
5. [점유 이동] · 상담 단계 · [귀가 대기] 동작은 바뀌지 않았다. 원내 현황에서 귀가 대기 고객은 지금처럼 「접수/귀가」 방에 앉는다.

## 참고(기존 부채 · 무관)

- R4(로컬 KOS DEMO e2e ① ~ ④)는 qa 몫이고 이 검수에서는 돌리지 않았다.
- 전체 `scripts/check.sh` · mypy 는 다시 돌리지 않았다. be-1 의 mypy strict Success 와 board 701 passed 보고가 있다. 이번에는 `ruff check` 만 다시 돌렸다.
- `backend/day/policies/board_room_rules.py:60` · `queries/reservation_treatments.py:110` 주석이 「개정 ㊱ ④」를 가리킨다. 점유 판정은 ㊱ ④ 그대로이므로 맞는 인용이다. 고칠 것이 없다.
