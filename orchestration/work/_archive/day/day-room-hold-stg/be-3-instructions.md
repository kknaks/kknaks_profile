# [backend] 3차 — 재검수 FAIL F2 (파일 길이)

같은 워크트리 · 같은 규칙. 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-2-report.md` F2.

- `backend/tests/day/board/test_board_room_assign_auto.py` 701줄(상한 700) → X19 시험(⑦ vs [귀가 대기])을 `test_board_room_hold.py` 로 옮겨라. 내용 바꾸지 말고 옮기기만(필요한 fixture import 정리).
- 검증: architecture 시험(`test_role_structure` 포함 — 리포트가 돌린 pure 묶음) + 옮긴 두 시험 파일 + ruff. 전체 check.sh 금지 · 커밋 금지.

완료 보고는 dispatch preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
