# day-room-board backend fix-8 결과 보고 (코드 검수 r5 — W1 · L1 · L2 · L3)

## 상태: done

| ID | 고친 곳 | 무엇 | 시험 |
|---|---|---|---|
| W1 | `day/queries/customers.py` `TaskRow.nurse`(필드 → 속성 · 늘 None) · 작업 직원 조회에 `role == DOCTOR` | 고객 이력 「간호 관리」 칸 사람 = 간호관리차트 기록(`nurse_log`) 작성자만 — KOS 담당자(누른 직원 · 규칙 25) 폴백 안 씀(X21 ⓒ). 템플릿이 읽는 이름(`t.nurse` · `t.nurse_log`) 그대로라 **템플릿 무변경**. 담당 원장(집도의)은 그대로 | 새 `board/test_customer_history_staff.py::test_간호관리차트_기록이_없으면_KOS_담당자가_있어도_간호_관리_칸은_비어_있다`(KOS 담당자 이름 안 보임 · 「-」 · 집도의 보임 — 고치기 전엔 실패하는 시험) |
| L1 | `day/services/board_room_assign.py` `completion_intents(assignee=)` docstring · `day/services/board_tasks.py` home 변수 `assignee` | 매개변수 `system` → `assignee` · 문장 「자동 완료 = 시스템 계정 · [귀가 대기] = 누른 직원(없으면 시스템 계정) — 규칙 25」 | — |
| L2 | (코드 무변경) | 방 쓰기(X20) 400 → 재전송 상한 뒤 failed → 완료 blocked failed → 다음 회차 0 | `board/test_board_room_assign_send.py::test_방_쓰기가_실패하면_완료는_막히고_그_방문은_오늘_다시_안_쌓인다` |
| L3 | `board_room_assign.py` `_failed_today` | 오늘 failed 판정 = 자동 완료 조작의 **완료 op 본문만**(`path` 가 `change-tasks-complete`) — 담당자 · 방 쓰기(시술 sequence) 본문 안 섞음 · 앞 쓰기 실패 땐 완료가 blocked failed 라 같이 잡힘(주석) | 기존 `test_오늘_failed_…` · L6(담당자 실패) · L2(방 실패) 시험 |

## 검증

- `./scripts/test.sh -q backend/tests/architecture backend/tests/devtools backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications` — **1426 passed**.
- `./scripts/check.sh --static` — **exit 0** · mypy 668 files · migration 없음.
