# [backend] 5차 — PR #329 CI 시험 1 실패(기대값)

같은 워크트리(브랜치 머리 `04205563` push 됨). 고친 뒤 **커밋하지 마라**(코디가 커밋 · push).

CI(run 47540712174): `backend/tests/day/web/test_board_page_rendering.py:440` `test_방_이름은_방_옮기기_팝오버_점유면_파란_띠와_복귀하기` — index 1 에서 `('회복실', ' is-free', '비어 있음') != ('시술실 B', '', '배정됨')`. 귀가 대기 방문의 방(회복실)이 개정 ㊱ 대로 「비어 있음」이 된 것 = **의도된 동작**. 기대값을 새 동작에 맞추고 주석에 「귀가 대기 방문의 방 = 비어 있음(DAY-SPEC-002 개정 ㊱)」.

1. **같은 원인으로 기대값이 바뀔 시험 전수 grep**: 「배정됨」 · 「사용 중」 · `is-free` · `room_takers` · `PROCEDURE_DONE`/귀가 대기 방문을 픽스처로 쓰는 web · api · queries 시험 전부(`backend/tests/day/web/` · `board/` · reservation 관련). 표로.
2. 검증: `backend/tests/day/web/` 전체 + 1 에서 찾은 파일 실행 · ruff · mypy 전체. 전체 check.sh 금지.

완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
