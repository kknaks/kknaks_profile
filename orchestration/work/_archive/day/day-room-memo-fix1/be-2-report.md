# day-room-memo-fix1 be-2 결과 보고 — review-1 WARN-1 (follow_room_assign 즉시 발송 단언)

## 상태: done (코드 변경 없음 · 시험만 · 커밋 안 함)

## 수행
- `backend/tests/day/board/test_board_room_assign_auto.py` 에 시험 하나 추가:
  `test_점유_이동_연쇄를_회차가_쌓으면_발송을_바로_깨운다` — [점유 이동](규칙 28 ① · 「방 배정」 없음 → `add-flow-tasks`)
  → SENT → 일정 회차(`emr_sync.run_schedules` = `outbox_wake.waking()` 안)가 만들기 확인 뒤
  `follow_room_assign` 으로 ①② `change-tasks-room` 을 쌓음 → `assert board.hospital_id in kicked`.
  hold 와 무관한 경로. `kos_hold` 로 KOS 를 붙잡아 ①② 를 반영 대기로 두고, 같은 회차 규칙 41 은
  쌓지 않음(`auto_ops == []`)을 같이 단언 — 깨움이 ①② 몫임을 분리. 지운 hold 시험의 `kicked.clear()` → 회차 → 단언 꼴 그대로.
- import 에 `HospitalId` 추가(괄호 import 로 펼침).

## 뮤턴트
- `board_rooms.py:344` `outbox_wake.note(hospital_id)` 를 `pass` 로 바꿈 → 새 시험 **1 failed**
  (`assert board.hospital_id in kicked`) → 파일 원복(원복 뒤 `board_rooms.py` diff 는 1차와 동일 · MUTANT 0건).
- `:372`(`then` 순서 묶음 뒤 note)는 이 경로(점유 이동 — `then` 없음)로는 지켜지지 않는다. [상담 대기] 체인
  (`then` 있음) 시험이 필요하면 따로 — 이번 지시 범위 밖.

## 검증
- `./scripts/test.sh -q backend/tests/day/board/test_board_room_assign_auto.py` → **25 passed**
- 뮤턴트 상태 `-k 발송을_바로_깨운다` → 1 failed (기대대로)
- `ruff check` · `ruff format --check`(그 파일) → 통과
