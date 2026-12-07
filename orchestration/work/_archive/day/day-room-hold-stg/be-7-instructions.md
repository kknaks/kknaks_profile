# [backend] 7차 — 검수 3차 WARN 고침(틈은 문서로 남기지 말고 코드로 닫는다)

같은 워크트리 · 미커밋 이어서(커밋 금지). 리포트: 같은 폴더 `review-3-report.md`.

- **W3 = (a)**: `follow_room_assign` 이 hold 행에서 쌓는 방 넣기 행에도 `hold` 표시 → `_send_one` 보내기 직전 확인(읽기 A · `held` 판정 ignore = 그 sequence)을 타게. unknown 마무리 길의 틈을 닫는다.
- **참고 3**: `hold_blocked` 까닭에 「카드 시술이 전부 완료가 아님(열린 카드 시술 있음 — KOS 시술 추가)」을 더한다(까닭 이름 예: `open_task`).
- **W2**: 상세 읽기 실패(EmrError) — ⓐ(`task.finish` 이어 쓰기) = 보냄(지금 그대로) · ⓑ(`room_assign.auto_hold`) = `drop(…, "recheck_failed")`(다음 회차가 다시 판정).
- **W1 시험**: ① `HoldKos` 에 add-flow-tasks 뒤 훅 → 귀가 대기 / 방 이동 → `change-tasks-room` 안 보냄 · [종료] 200 · 다음 회차 ⓑ(방 이동 1 · 귀가 0) ② 만들기 503 → unknown → 귀가 대기 → 마무리 → 방 넣기 안 보냄(W3 (a) 확인) ③ detail EmrError → ⓐ 보냄 · ⓑ 지움 ④ KOS 시술 추가 → 안 보냄(open_task) ⑤ 순수 `follow_blocked` 3까닭.
- **참고 4**: `HOLD_STEPS == ROOM_HOLD_STEPS` 시험 한 줄 · `OPEN_TASK` → `CLOSED_TASK` 이름.

검증: 전수 grep(코드 이름 + 화면 글자) 표 · **mypy 저장소 전체** · ruff · format · 관련 시험(board · web · emr). 보고서 = 같은 폴더 `be-7-report.md`. 완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
