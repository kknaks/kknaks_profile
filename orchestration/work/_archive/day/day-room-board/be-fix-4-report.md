# day-room-board backend fix-4 결과 보고 — B1 담당자 없는 「방 배정」 완료(KOS 400)

## 상태: done

워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · 커밋 · push · PR 안 함 · backend 만 · 스택 재시작 안 함(.py 리로드).

## 무엇을 바꿨나

| 자리 | 바꾼 것 |
|---|---|
| `day/services/board_room_assign.py:147` `unassigned` | 담당자 여부 원천 = **DAY 사본 `visit_task_staff`**(role `assignee` · `deleted_at` 없음 — 일정 조회가 KOS `assignees` 로 채우는 칸 · `emr/sync_tasks.py` 작업 직원 반영). 행이 없으면 「담당자 없음」 |
| `board_room_assign.py:165` `completion_intents` | 담당자 없는 것이 있으면 ① `AssignAssigneeWriteData`(그것들만 · 병원 시스템 계정 · 선례 `board_calls.py:86`) → ② `CompleteWriteData`(전부) · 다 있으면 ② 만. 시스템 계정 KOS id 가 없으면 ① 을 못 만들어 ② 도 안 보냄 — 둘 다 `Skipped`(보내면 400 → failed → 뒤 쓰기 막힘) |
| `board_room_assign.py:222` · `:281` 자동 완료 | 시스템 계정 직원의 KOS id(`external_ref`)를 구함 — 없으면 쌓지 않음(L3 와 같은 경고 · 1시간 1번) · 같은 조작(event `room_assign.auto_complete`)에 ① ② 를 차례로 쌓음 → 쓰기 큐 op 출처 분기로 **둘 다 시스템 계정 토큰** · event payload 에 `assigned`(담당자를 먼저 넣은 sequence) 더함 |
| `day/services/board_tasks.py:252-268` [귀가 대기] | 같은 `completion_intents` → ① ② → `PROCEDURE_DONE` · 토큰 = 누른 직원(규칙 24 그대로) · 시스템 계정 KOS id 없으면 ① ② `skipped`(event payload `kos`) + `PROCEDURE_DONE` 만 |

확인 조건(첫 op): `change-tasks-assignees` = 기존 계획 그대로 `{"tasks": {"<seq>": {"assignees_contain": "<시스템 계정 KOS id>"}}}`(`emr/kos/writes.py:504-512`) — 다음 일정 조회의 `visit_task_staff` 담당자로 확인. 완료 = `{"status": "done"}` 그대로. 쓰기 큐는 방문마다 seq 순이라 ① 이 failed 면 ② 이하가 막힌다(기존 규칙).

주의: `change-tasks-assignees` 는 담당자 목록을 **덮어쓴다** — DAY 사본에 담당자 행이 없는데 KOS 에는 DAY 가 모르는(외부 연결 없는) 담당자가 있으면 시스템 계정으로 바뀐다. 「방 배정」 담당자라 영향은 기록용 정도(코디 판단).

## 시험

| 무엇 | 시험 |
|---|---|
| 담당자 없음 → 두 op 순서 · 확인 조건 · 둘 다 sender 시스템 · 같은 event · payload `assigned` | `board/test_board_room_assign_auto.py::test_시술_대기_이후_방문의_안_끝난_방배정을_완료_쓰기_1건`(PW · P · PD) |
| 담당자 있음 → 완료 하나 · 섞이면 없는 것만 담당자 | `…::test_담당자가_있는_방배정은_완료만_없는_것만_담당자_쓰기` |
| [귀가 대기] 담당자 없음 → ① ② ③ · 토큰 = 누른 직원 / 있음 → ② ③ | `…::test_귀가_대기는_남은_방배정을_완료한_뒤_PROCEDURE_DONE` · `…::test_귀가_대기도_담당자가_있으면_완료만` |
| 시스템 계정 KOS id 없음(L3 맞물림) → 자동 완료 0 · [귀가 대기]는 ① ② skipped + 단계만 | `…::test_시스템_계정_KOS_id_가_없으면_자동_완료_안_쌓고_귀가_대기는_단계만` · 기존 `test_시스템_계정_직원이_없으면_자동_완료를_쌓지_않는다` |
| **실제 보내기**(KOS 처럼 담당자 없는 완료 400 인 가짜 업체) — 자동 완료 두 op 모두 나감 · 둘 다 시스템 토큰 | 새 `board/test_board_room_assign_send.py::test_자동_완료는_담당자_뒤_완료가_나가고_둘_다_시스템_계정_토큰` |
| **[귀가 대기] 연쇄 막힘 없어짐**(e2e-1 3 ①) — 세 op 모두 sent · failed 0 · 직원 토큰 | `…::test_귀가_대기는_담당자_완료_단계_셋_다_나가_단계가_막히지_않는다` |
| 고친 기대값 | 연쇄 순서 `test_연쇄_12_…`(`… → assignees → complete`) · `test_오늘_failed_…`(완료 op 만 봄 · 그 조작 두 op 확인) · `test_복귀하기는_…` · `test_board_api_snapshot.py::test_cc_근거_쓰기는_…`(귀가 대기 1 = assignees → complete) |

## 검증

- `./scripts/test.sh -q backend/tests/architecture backend/tests/devtools backend/tests/day/board backend/tests/day/emr backend/tests/day/notifications` — **1411 passed**(185s).
- `./scripts/check.sh --static` — **exit 0**(ruff · format · mypy · taut-audit · taut-check · frontend). migration 없음 · 새 KOS 명령 없음(`change-tasks-assignees` 는 기존 쓰기).

## 다시 할 실물(코디 · 스택 재시작 뒤 e2e 1 · 3)

- 오늘 failed 가 난 시드 sequence(서서연 seq1 · 박선호 seq7)는 규칙 41 ③ 로 오늘 다시 안 쌓인다 — 새 시드로.
- 기대: 자동 완료 = `change-tasks-assignees`(시스템 토큰) → `change-tasks-complete`(시스템 토큰) 둘 다 confirmed · KOS 「방 배정」 DONE · 담당자 = 시스템 계정. [귀가 대기] = 세 op confirmed · KOS 귀가 대기. 이것으로 OQ-110 ⓔ(시스템 토큰 「성공」 쓰기)도 닫힌다.
