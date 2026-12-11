"""day-room-memo-fix1 Delivery request v1 — 방 배정 임시 만들기 되돌림 (DAY-SPEC-002 개정 ㊹ · 000 ㉑ · 001 ⑳)."""
import json, sys
BASE, SPECSHA = sys.argv[1], sys.argv[2]
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/"
SRC = ("[계약 원천] mediness draft PR #990 브랜치 kknaksss/day-room-memo-fix1-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-002 개정 ㊹ · DAY-SPEC-000 개정 ㉑ · DAY-SPEC-001 개정 ⑳ · 미머지(최초 Delivery = spec-baseline:pending · 구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-002 규칙 41 은 개정 ㊱ 「둘로 나눔 · ⑦ 만들기」라 이 계약의 근거가 아니다. 사용자 결정 2026-12-10(코디 day-room-memo-fix1 `_RESUME.md` §2 — 「방배정 자동완료처리 · 시술 완료 이후 방배정 생성 안되기 · 점유이동 일때만 임시방생성」 · 귀가 대기 점유 되돌림은 같은 날 취소 = 점유 판정 그대로 · 배포 = dev 만 · 통째 revert 아님 → dev 위에서 다시 씀): Issue 하나(backend 만 · 웹 화면 변경 없음 · 앱 변경 없음) · 코드 기준 CENTURION_DAY origin/dev 7d00fdd5 · 원래 모양 = 03262824(#329 이전 prod) · 코드 자리 = research-1-report.md §1-1 · §1-3 · §1-4.")
req = {
 "idempotency_key": "day/day-room-memo-fix1-room-assign-revert",
 "title": "방 배정 임시 만들기 되돌림 — 규칙 41 갈래 하나 · 시술 완료 뒤 「방 배정」 안 만듦 · hold 걷어내기 (DAY-SPEC-002 개정 ㊹ · 000 ㉑ · 001 ⑳)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-002", "DAY-SPEC-000", "DAY-SPEC-001"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[규칙 41 갈래 하나] DAY-SPEC-002 규칙 41 「개정 ㊹ 되돌림 — 갈래 하나」 · ① 대상 · ⑦ 거둠: 시술 대기 · 시술 진행 · 귀가 대기 방문의 카드 방 열린 「방 배정」은 ① ~ ⑥ 대로 완료 + 방 없는 시술에 카드 방 넣기 · 「카드 시술이 다 끝났나」 판정 없음 · 이 규칙은 「방 배정」을 만들지 않는다 — 코드 `services/board_room_assign.py` `complete_room_assigns` 의 ⓑ 갈래(:423~461) · `_candidates` 3값 · `finished_visits` · `_failed_today` 의 `failed_holds` · `AUTO_HOLD` 거름 · 요약 `held` · `failed_hold` · `hold_unsupported` 를 `03262824` 모양(2값 · ⓐ 하나)으로 되돌림.",
  "[시술 완료 = 아무것도 안 만듦] DAY-SPEC-002 규칙 12 · KOS 쓰기 표 [종료] 행 · 케이스 매트릭스 「[종료] — 그 시술이 마지막 카드 시술(개정 ㊹)」: [종료] = `change-tasks-complete` 하나(이어 쓰기 없음) — 코드 `services/board_tasks.py` `finish`(:162 · :175~188)를 `03262824` 의 `_queue_simple(... CompleteWriteData ..., \"complete\")` 하나로.",
  "[hold 걷어내기 — 통째] `backend/day/services/board_room_hold.py` · `backend/day/emr/outbox_hold.py` · 시험 `backend/tests/day/board/test_board_room_hold.py` · `test_board_room_hold_finish.py` · `test_board_room_hold_reuse.py` 삭제(research §1-3 「걷어낼 것」).",
  "[hold 걷어내기 — 함수 · 줄] research §1-3 「되돌릴 곳」 중 만들기 쪽만: `policies/board_rule_values.py:47~50 · :76~118`(`ROOM_HOLD_STEPS` · `card_tasks_all_done` · `finish_holds` · `hold_follow_reason`) · `services/board_rooms.py:27 · :44 · :280~283 · :319 · :341~353 · :362`(hold 확인 · `HOLD_FOLLOW` 표시 · expect 섞기 — `follow_room_assign` 은 `03262824` 모양) · `emr/outbox_delivery.py:26 · :397~404`(보내기 직전 hold 다시 읽기 · 지우기) · `services/emr_sync.py:28 · :48 · :66`(`outbox_hold` import · `on_drop` 등록 — import 줄은 손으로) · `services/write_stage.py:389` `drop_changes`(hold 만 씀) · `dtos/emr_writes.py:29~34 · :43~44 · :46~49 · :67~69 · :145~150`(`ROOM_ASSIGN_AUTO_HOLD_EVENT` · `ROOM_ASSIGN_ORIGIN_EVENTS` / `SYSTEM_ORIGIN_EVENTS` 의 `room_assign.auto_hold` · `AssignRoomWriteData.hold_follow` · `AddRoomAssignWriteData.hold` · `finishing`) · `emr/kos/writes.py:556~559 · :684~685` · `emr/outbox.py:19` · `emr/outbox_persistence.py:85~87` · `emr/outbox_rules.py:20 · :418 · :445`(`HOLD_FOLLOW` 만 — 같은 튜플의 後 `ORDER_MEMO_SENT` 는 남김) — DAY-SPEC-000 개정 ㉑ · DAY-SPEC-001 개정 ⑳(자동 조작 = `room_assign.auto_complete` · `task.auto_room` · `task.auto_start`).",
  "[남길 것 — #329 뒤 dev 작업] `board_room_assign._enqueue`(:307~333 · ⓐ 도 씀) 와 그 안 `outbox_wake.note(hospital_id)`(:332 · #347 소켓 즉시 발송 깨우기) · `follow_room_assign` 의 `outbox_wake.note`(:366 · :394) · ⓐ 갈래의 `kos_assigned` 교집합(:478~483 · #347 검수 3b N2) · `room_moves` 공용화(#336) · `ROOM_ASSIGN_ORIGIN_EVENTS` 자체(原 — 두 값으로) · `TASK_FINISH_EVENT` 값은 原 문자열과 같아 남겨도 무관(research §1-4 1 · 2 · 3 · 5 · 6).",
  "[바꾸지 않음 — 점유 판정] research §1-3 「되돌릴 곳」 중 점유 행은 이번에 **고치지 않는다**: `policies/board_rule_values.py:39~43` `ROOM_TAKEN_STEPS`(귀가 대기 뺌 그대로) · `policies/board_room_rules.py:49` `hold_room` · `queries/reservation_treatments.py:108~110 · :129 · :148` · `policies/room_seating.py` · `policies/hospital_board.py` — DAY-SPEC-002 개정 ㊹ ⑤ · X33 · X37 · OQ-111 · OQ-124 · DAY-SPEC-007 고침 12 · DAY-SPEC-011 그대로(사용자 2026-12-10 결정 행 2 — 같은 날 취소).",
  "[[점유 이동] 그대로] DAY-SPEC-002 규칙 28 ① — 남길 열린 「방 배정」이 없으면 `add-flow-tasks` 로 만들어 원래 방에 두고 나머지를 새 방으로(research §1-1 C1 · 原) · 상담 단계 만들기(C2 — 예약 상세 [상담 대기] · 관리실 바꾸기 · [시술 대기] 체인) · [귀가 대기] 규칙 17(P3 — #329 안 건드림) 그대로."],
 "acceptance": [
  "R1(규칙 41 · 정책 단위): 시술 대기 · 시술 진행 방문 — 카드 시술이 남아 있든 전부 완료든 카드 방 열린 「방 배정」 완료 쓰기를 쌓음(담당자 없으면 assignees 먼저 · 방 없는 시술 방 넣기) · 귀가 대기 방문도 같음 · 만들기(`add-flow-tasks`) 쓰기 0건 · `_candidates` 2값 · 요약 로그 hold 키 없음 · `kos_assigned` 교집합 그대로 — 바꾼 시험만(`test_board_room_assign_auto.py` — #329 가 지운 X19 시험 `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건` 을 `03262824` 판에서 되살림 · 「전부 완료 뒤 0건」 기대 → 완료 쌓음 · `test_board_room_rule_2.py` · `test_board_rules_rooms.py`(hold 함수 · `ROOM_HOLD_STEPS` 부분만 — `assert PROCEDURE_DONE not in ROOM_TAKEN_STEPS` 는 남김)).",
  "R2([종료] · 정책 단위): 마지막 카드 시술 [종료] = `change-tasks-complete` 한 행만 쌓임(이어 쓰기 · 순서 키 3행 없음) · 응답 · 실패 처리 = 규칙 21 그대로 — 바꾼 시험만.",
  "R3(걷어내기 · 정적): `git grep -n \"board_room_hold\\|outbox_hold\\|auto_hold\\|hold_follow\\|HOLD_FOLLOW\\|finish_holds\\|card_tasks_all_done\\|ROOM_HOLD_STEPS\\|hold_not_needed\" backend` = 0건 · migration 0 · 점유 판정 파일(`board_rule_values.py` `ROOM_TAKEN_STEPS` · `board_room_rules.py` · `reservation_treatments.py` · `room_seating.py` · `hospital_board.py`) diff 없음 · 원내 현황 · 「배정됨」 시험 그대로 통과.",
  "R4(완료 조건 · 로컬 KOS DEMO 실물 e2e 1회 — 데모 지점 키만 · 명동점 금지 · KOS 화면 · DAY DB · 캡처 증거): ① 시술 대기 진입 → 다음 회차 그 카드 방 「방 배정」 완료(KOS 카드에 「방 배정 준비중」 안 남음) · 방 없는 시술에 카드 방 ② 마지막 시술 DAY [종료] · KOS 에서 마지막 시술 완료 각 1회 → 「방 배정」 안 생김(KOS 일정 상세 기타 작업 수 그대로 · DAY outbox 에 `add-flow-tasks` 없음) ③ [점유 이동] → 규칙 28 ① 대로 「방 배정」이 생겨 원래 방에 남고 나머지 새 방(점유 띠) ④ [귀가 대기] → 남은 「방 배정」(점유 것 포함) 완료 → `PROCEDURE_DONE` · 원내 현황 「접수/귀가」 방으로."],
 "non_goals": [
  "점유 판정(`ROOM_TAKEN_STEPS` · `hold_room` · 예약 상세 「사용 중」 · 원내 현황 혼합 방 N3) — 그대로(사용자 2026-12-10 · 같은 날 취소된 결정).",
  "남은 hold 데이터 정리(`event_log` `room_assign.auto_hold` 행 · outbox hold 표시 행 · 열린 hold 「방 배정」) — 정리 없음(열린 카드 방 「방 배정」은 다음 회차 규칙 41 ① 이 완료 · DAY-SPEC-002 §4 X41 · 코디 `_RESUME.md` §1 Q-D).",
  "`outbox_wake` 즉시 발송 · 소켓 경로(#347 ~ #350) — 그대로(규칙 아님 · 남김).",
  "웹 화면 · 문구 · 앱(Flutter) · API 모양 — 변경 없음.",
  "migration — 없음(#329 에 migration 없음 · research §1-6).",
  "#329 통째 revert · stg 배포 워크플로 되돌리기 — 안 함(dev 위에서 다시 씀).",
  "예약 모달 직원 메모(같은 slug 의 다른 일) — 이 Delivery 밖.",
  "전체 테스트 스위트 반복 — 바꾼 파일 · 그 시험만(사용자).",
  "dev 배포 · SPEC PR #990 머지 — 이 Delivery 밖(사람 gate)."],
 "review_surface": [SRC,
  "위험 L2 근거: KOS 쓰기 경로 하나를 없앰(시술 완료 뒤 `add-flow-tasks` · `change-tasks-room` 자동 쓰기) · 동기화 회차 규칙 41 판정이 넓어짐(카드 시술 전부 완료 방문도 완료 대상) · 쓰기 큐 발송 직전 hold 확인 제거 · migration · 화면 변화 없음.",
  "동작 변화: 시술이 다 끝난 방문의 카드 방을 KOS 가 빈 방으로 보임(개정 ㊱ 앞 판 결과 — DAY-SPEC-002 §4 X42 · 새 규칙 두지 않음) · DAY 판 카드 · 「배정됨」 · 원내 현황은 그대로 · [종료] 응답이 빨라짐(이어 쓰기 없음).",
  "구현 중 확인할 것: 배포 순간 쓰기 큐에 남은 `room_assign.auto_hold` 행 — 값을 `SYSTEM_ORIGIN_EVENTS` 에서 빼면 직원 토큰 경로로 판정됨(research §1-4 5) · 남은 행 수는 미확인(DB 조회 금지 범위) — 처리 방법은 Issue 에 근거와 함께 보고하고 정하지 않은 정책은 만들지 않음 · 회차 요약 로그 키(`held=` 등)를 읽는 운영 쿼리 유무 미확인(research §1-4 4).",
  "브리프 표현 「[점유 이동] = 새 방에 「방 배정」 만듦」 ↔ SPEC 규칙 28 ① · 코드 C1 = 「만들어 원래 방에 둠 · 나머지 새 방」 — SPEC · 코드 그대로(원래 규칙) 로 계약."],
 "execution": {
  "code_surface": [
   "삭제: backend/day/services/board_room_hold.py · backend/day/emr/outbox_hold.py · backend/tests/day/board/test_board_room_hold.py · test_board_room_hold_finish.py · test_board_room_hold_reuse.py",
   "backend/day/services/board_room_assign.py(:13~16 · :32 · :58 · :60 · :86~97 · :142~149 · :152~190 · :192~215 · :363~368 · :390~391 · :406~407 · :423~461 · :534~552 — `_enqueue` :307~333 · `outbox_wake.note` :332 · `kos_assigned` :478~483 남김)",
   "backend/day/services/board_tasks.py(:17 · :29 · :31 · :162 · :175~188 `finish`) · backend/day/services/board_rooms.py(:27 · :44 · :280~283 · :319 · :341~353 · :362 — `outbox_wake.note` :366 · :394 남김)",
   "backend/day/policies/board_rule_values.py(:47~50 · :76~118 만 — :39~43 `ROOM_TAKEN_STEPS` 그대로 · 같은 파일 後 `historical_chart_allowed` 등 남김)",
   "backend/day/emr/outbox_delivery.py(:26 · :397~404) · backend/day/services/emr_sync.py(:28 · :48 · :66) · backend/day/services/write_stage.py(:389) · backend/day/dtos/emr_writes.py(:29~34 · :43~44 · :46~49 · :67~69 · :145~150) · backend/day/emr/kos/writes.py(:556~559 · :684~685) · backend/day/emr/outbox.py(:19) · backend/day/emr/outbox_persistence.py(:85~87) · backend/day/emr/outbox_rules.py(:20 · :418 · :445)",
   "tests(고칠 것): backend/tests/day/board/test_board_room_assign_auto.py(X19 시험 되살림 · 전부 완료 기대) · test_board_room_rule_2.py · test_board_rules_rooms.py(hold 부분만) — 점유 시험(test_board_room_view · test_board_room_view_api · web/test_board_page_rendering · test_room_seating_rules · test_hospital_board_rules)은 그대로 통과해야 함"],
  "domain_candidates": [],
  "dependencies": [
   "같은 slug 의 예약 모달 직원 메모(별도 일)와 겹치는 파일 없음",
   "SPEC PR mediness#990 머지 뒤 baseline 재결속(사람)"],
  "phases": [
   "P1 hold 파일 · 시험 삭제 + import · 등록 줄 정리(emr_sync · outbox_delivery · write_stage · outbox* · kos/writes · dtos)",
   "P2 규칙 41 갈래 하나(board_room_assign — `_enqueue` · `outbox_wake.note` · `kos_assigned` 남김) · [종료] finish 되돌림 · follow_room_assign hold 블록 제거",
   "P3 바꾼 시험만(X19 되살림 포함) · R3 grep 0건 · 점유 시험 그대로 통과 확인",
   "P4 로컬 KOS DEMO 실물 e2e 1회(R4 ① ~ ④)"],
  "verification": [
   "uv run pytest -q 바꾼 파일의 시험만 + 점유 시험 묶음(위 목록)",
   "git grep hold 키워드 0건(R3)",
   "로컬 스택 --kos-demo 데모 지점 실물 1회(R4) — KOS 화면 · DAY DB · 캡처"],
  "predeploy": ["배포 순간 쓰기 큐 `room_assign.auto_hold` · `HOLD_FOLLOW` 행 처리 방법을 Issue 에 기록(구현 중 확인 — 정하지 않은 정책 만들지 않음)"],
  "rollback": ["Code PR revert — migration 없음 · 화면 변화 없음 · KOS 쓰기 경로만 되살아남"],
  "open_questions": [
   "배포 순간 쓰기 큐에 남은 `auto_hold` 행의 토큰 경로(research §1-4 5) — 구현 중 확인 · 보고",
   "회차 요약 로그 키(`held=` · `failed_hold=` · `hold_unsupported=`)를 읽는 운영 쿼리 유무(research §1-4 4) — 미확인"]
 }
}
json.dump(req, open(OUT + "room-assign-revert-request-v1.json", "w"), ensure_ascii=False, indent=1)
print("ok")
