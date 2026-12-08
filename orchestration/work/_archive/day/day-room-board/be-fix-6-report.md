# day-room-board backend fix-6 결과 보고 — 자동 완료 때 방 없는 시술에도 방

## 상태: done(코드만 · 사용자 정정대로 시험 추가 · 실행 안 함)

## 바꾼 곳(`backend/day/services/board_room_assign.py` 한 파일)

- `_roomless_tasks` — 그 방문 작업 중 「방 배정」 아님 · 방 없음(`room_id IS NULL`) · 끝나지 않음 · 취소 안 됨(`status ∉ {done, canceled}`) · 지운 행 아님. 「시술 작업」 = 「방 배정」을 뺀 카드 시술 줄 전부(기타 작업 포함 — 판과 같은 범위).
- `_card_or_assign_room` — 넣을 방 = 카드 방(`visit.room_id`) · 없으면 대상 「방 배정」 첫 행의 방.
- `complete_room_assigns` — 방 없는 작업이 있으면 `AssignRoomWriteData`(기존 쓰기 `change-tasks-room` · 그 sequences · 그 방 KOS id)를 완료 **앞**에 넣음 → 순서 = 담당자(필요할 때) → 방(필요할 때) → 완료 · 같은 조작(event `room_assign.auto_complete`) → 쓰기 큐 op 출처로 **세 op 모두 시스템 계정 토큰**. 방 있는 작업은 그대로(쓰기 없음). DAY 사본 `room_id` = 그 방(반영 중 값 · 방 이동과 같음 · 확인 = 기존 `room_external_id` 확인 조건). event payload 에 `roomed`(방을 넣은 sequence). 방 KOS id 를 못 구하면 방 쓰기 없이 완료만 · 회차 요약 `no_room`.
- [귀가 대기] 경로는 안 바꿈(결정대로).

## 검증

- `uv run ruff check` · `ruff format` 통과 · `uv run mypy` 666 files no issues. 시험 실행 안 함(사용자 정정).

## 나중에 할 시험(지시서 목록)

- 방 없는 시술 있음 → 세 op 순서(담당자 → 방 → 완료) · 방 = 카드 방 / 카드 방 없으면 「방 배정」 방.
- 방 있는 시술만 → room op 없음 · 끝난 · 취소된 시술 제외.
- 시스템 토큰 분기 세 op 모두(`test_board_room_assign_send.py` 꼴).
- 기존 자동 완료 시험 영향: `add_room_assign` 가 다른 작업 방을 채우므로 대부분 그대로일 것 — 방 없는 시술이 남는 시험(예: 일정 회차 `schedules_round` 의 KOS 작업)은 room op 가 끼어 기대값 고칠 수 있음.
