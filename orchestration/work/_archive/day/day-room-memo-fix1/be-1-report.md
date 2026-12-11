# day-room-memo-fix1 be-1 결과 보고 — 방 배정 임시 만들기(hold) 걷어내기 (Delivery CENTURION_DAY#361)

## 상태: done (커밋 · push 없음 · 워크트리 변경만)

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` · base `7d00fdd5`.

## 수행 — 파일 · 모듈

**삭제(통째)**
- `backend/day/services/board_room_hold.py` · `backend/day/emr/outbox_hold.py`
- 시험 `backend/tests/day/board/test_board_room_hold.py` · `test_board_room_hold_finish.py` · `test_board_room_hold_reuse.py`

**함수 · 줄 단위**
- `services/board_room_assign.py` — ⓑ 갈래 · `_candidates` 2값 · `_failed_today`(EventLog.type 칸 · `failed_holds` · AUTO_HOLD 거름 제거) · `FailedToday.hold` · `can_hold` · `_tell_hold_unsupported` · 요약 키 `held` · `failed_hold` · `hold_unsupported` 제거 = `03262824` 모양. **남김**: `_enqueue` + 그 안 `outbox_wake.note`, `kos_assigned` 교집합(`bare = unassigned(...)` → `bare &= ...`), `chain_complete` 의 `outbox_wake.note`.
- `services/board_tasks.py` `finish` — `_queue_simple(... CompleteWriteData ..., "complete")` 하나(이 파일은 #329 뒤 변경 0회라 #329 hunk 역적용 = `03262824` 과 동일). `"task.finish"` 문자열 그대로.
- `services/board_rooms.py` `follow_room_assign` — hold 확인 · `HOLD_FOLLOW` 표시 · expect 섞기 · `tasks` 리스트화 제거(`TaskId` import 도 #329 가 넣은 것이라 제거). **남김**: `outbox_wake.note` 두 곳 · `room_moves` · assignable 검사.
- `policies/board_rule_values.py` — `ROOM_HOLD_STEPS` · `card_tasks_all_done` · `finish_holds` · `hold_follow_reason` 및 그것만 쓰던 import(`Iterable` · `TaskStatus` · `RoomId` · `TaskId`) 제거. **`ROOM_TAKEN_STEPS`(:39~43) diff 0.**
- `emr/outbox_delivery.py` — import · 보내기 직전 hold 다시 읽기/지우기 블록 제거.
- `services/emr_sync.py` — `outbox_hold` import(같은 줄 `stage_timings` · `sync_changes` 남김) · `board_room_hold` import · `on_drop` 등록 제거.
- `services/write_stage.py` — `drop_changes` 제거.
- `dtos/emr_writes.py` — `ROOM_ASSIGN_AUTO_HOLD_EVENT` · `TASK_FINISH_EVENT`(hold 만 씀) 제거, `ROOM_ASSIGN_ORIGIN_EVENTS` = 原 두 값, `SYSTEM_ORIGIN_EVENTS` 에서 `room_assign.auto_hold` 빠짐(SPEC-000 ㉑ · 주석도 原 문구), `AssignRoomWriteData.hold_follow` · `AddRoomAssignWriteData.hold` · `finishing` 제거.
- `emr/kos/writes.py` — hold_follow · hold · finishing 섞기 제거.
- `emr/outbox.py` · `outbox_persistence.py` · `outbox_rules.py` — `HOLD_FOLLOW` 만 제거(`ORDER_MEMO_SENT` 남김).

**시험**
- `test_board_room_assign_auto.py` — #329 hunk 역적용(이 파일은 #329 뒤 변경 0회): **X19 `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건` 되살림** · 「전부 완료 뒤 0건」 기대 → 原 기대(finish_all 뒤 auto_round == 1 등).
- `test_board_room_rule_2.py` — `_candidates` 2값 · `failed.hold` 단언 제거.
- `test_board_rules_rooms.py` — `card_tasks_all_done` · `ROOM_HOLD_STEPS` 단언 제거 · `assert FlowStep.PROCEDURE_DONE not in ROOM_TAKEN_STEPS` 와 판 `all_done` 단언은 남김(시험 이름 변경).
- 새 `test_board_room_assign_no_create.py`(infra · 5건): 규칙 41 — 시술 대기 · 진행 × 카드 시술 전부 완료 + 카드 방 「방 배정」 → 완료 1조작 · `add-flow-tasks` 0 / 「방 배정」 없음 → 0건 · outbox 비어 있음(설정 id · 이름 · 작업 연결 = 앞 판이라면 만들기가 열리는 조건) · [종료] 마지막 카드 시술 → outbox = `["change-tasks-complete"]` 한 행.
- 점유 시험(`test_board_room_view*` · `test_board_page_rendering` · 원내 현황) **안 건드림**.

## 검증 — 명령과 수치 (모두 `scripts/test.sh` = 소유 격리 인프라 · 공유 DB 아님)
- 바꾼/새 시험 4파일: `./scripts/test.sh -q …no_create.py …assign_auto.py …rule_2.py …rules_rooms.py` → **46 passed**
- `./scripts/test.sh -q backend/tests/day/board` → **701 passed** (257s)
- `./scripts/test.sh --pure -q backend/tests/architecture backend/tests/day/emr` → **887 passed, 189 deselected** (emr 파일을 만졌으므로 순수 시험 1회 추가)
- `uv run ruff check` + `ruff format --check`(만진 16파일) → All checks passed / 16 files already formatted
- `uv run mypy`(레포 설정 · strict) → Success: no issues found in 1029 source files
- 전체 `scripts/check.sh` · 다른 폴더 infra 시험은 돌리지 않음(브리프 범위).

## R3 정적
- `git grep -n "hold_intent\|finish_intent\|reuse_intent\|auto_hold\|HOLD_FOLLOW\|hold_not_needed\|card_tasks_all_done\|ROOM_HOLD_STEPS\|finish_holds\|board_room_hold\|outbox_hold" -- backend` → **0건** (`hold_follow` · `AUTO_HOLD` · `drop_changes` · `TASK_FINISH_EVENT` · `failed_hold` · `finishing` 도 0건). backend 밖(taut.toml 등)도 0건.
- 점유 파일 `git diff --stat -- board_room_rules.py reservation_treatments.py room_seating.py hospital_board.py reservation_inhouse.py migrations` → **빈 출력(0)** · `board_rule_values.py` 의 `ROOM_TAKEN_STEPS` 줄 변경 0.
- migration 0.

## 계약 대조
- SPEC-002 규칙 41(개정 ㊹ 갈래 하나): 같음 — 시술 대기 · 진행 · 귀가 대기 모두 ① 그대로 · 만들기 없음.
- 규칙 12 [종료]: 같음 — `change-tasks-complete` 하나.
- 규칙 28 ① [점유 이동] · 규칙 17 [귀가 대기] · 상담 단계 만들기(C2): 손대지 않음.
- SPEC-000 ㉑ `SYSTEM_ORIGIN_EVENTS`: auto_hold 뺌 — 같음.
- 화면 · API · 앱 · migration: 변경 없음.

## 이슈 · 코디가 확인할 것
1. **배포 순간 큐에 남은 hold 행의 판정 경로**(코드로 처리 안 함):
   - `room_assign.auto_hold` 조작의 pending 행 → `outbox_delivery.system_origin` = False → **직원 토큰 경로**(`staff_token(sender_staff_id = 시스템 계정 직원)`) — 그 직원의 DAY 세션 토큰이 없으면 `decide_no_token` → `failed`(`staff_login_required`) · `board_events` 실패 토스트 끄기도 더는 안 걸림.
   - hold 표시 행(`expect.room_assign_added.hold` · `expect.hold_follow`)은 보내기 직전 재확인 없이 그냥 보낸다. 특히 `hold_follow` 키가 든 `change-tasks-room` 행은 `expect_met` 의 건너뛸 키에서 빠져 `hasattr(visit, "hold_follow")` = False → **확인(confirmed)되지 않고 마무리 상한 뒤 unknown** 으로 끝난다. 배포 전 dev 큐에 열린(pending · sent · unknown) hold 행이 0인지 확인 권장.
2. 요약 로그 키 `held=` · `failed_hold=` · `hold_unsupported=` 사라짐 — 운영 로그 쿼리가 쓰는지는 확인 안 됨(research §1-4 ④).
3. R4(로컬 KOS DEMO e2e)는 qa 몫 — 미실행.
