# [backend] 2차 — review-1 WARN-1: follow_room_assign 즉시 발송 단언 되살리기

근거 `review-1-report.md` WARN-1. #347(`f9d5c029`)이 hold 시험에 얹어 둔 `assert board.hospital_id in kicked`(회차가 넣은 방 넣기 → 발송 바로 깨움 · SPEC-000 개정 ⑬)가 hold 시험과 같이 사라졌다. `board_rooms.follow_room_assign` 의 `outbox_wake.note`(`:344` · `:372`)를 지키는 시험이 0건.

- [점유 이동](규칙 28 ①) 연쇄로 같은 단언을 시험 하나에 둬라: 회차(`waking()` 안)가 `follow_room_assign` 을 부르면 `kicked` 에 그 병원이 들어간다. hold 와 무관한 경로. 기존 시험 파일 관례(`test_outbox_wake.py` · 지운 `test_board_room_hold.py` 의 `kicked` 꼴 — `git show 7d00fdd5:backend/tests/day/board/test_board_room_hold.py`)를 따라라.
- 그 note 줄을 지우면 시험이 깨지는지 한 번 확인(뮤턴트) 후 되돌려라.
- 코드 변경 없음 · 시험만. 바꾼 시험 파일만 돌리고 ruff.
- 보고 `be-2-report.md` 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] backend 2차 완료" --enter`
