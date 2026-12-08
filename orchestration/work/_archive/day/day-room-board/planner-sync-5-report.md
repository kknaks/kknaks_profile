# planner sync-5 결과 — KOS 담당자 = 누른 직원 (규칙 25 개정 · PR #967)

## 상태: done — 커밋 `d5dfab8f` push(PR #967 · 머지 안 함)

- 원격 head = `d5dfab8ff85853ebd11eafda97f62e63d778ccf6` · lint `--strict` 0 error · 263 warning(`products/day/` 줄 0)
- 코드 사실 = CENTURION_DAY 워크트리 `kknaksss/day-room-board`(HEAD `de0d0dab` + 작업 중 변경 · 읽기만)

## 바로 시작 코드 확인

`services/board_quick_start.py:146-166` 쓰기 = (담당의 없는 줄) `ChangeDoctorWriteData` → (첫 시작) `FlowStepWriteData(PROCEDURE)` → 의사차트 글. **`change-tasks-assignees` 는 지금 안 보냄 → 새로 더하는 쓰기.** 확인 조건은 호출 2 와 같은 `assignees_contain`(`emr/kos/writes.py:511`).

## 바뀐 곳 (SPEC-002)

| 자리 | 내용 |
|---|---|
| 규칙 25 | 새 본문: `assigneeIds` = 누른 직원(로그인 세션)의 KOS id · 없으면 병원 시스템 계정 · 대상 = 호출 · 재호출 · 바로 시작 · [귀가 대기] 「방 배정」 · 예외 = 자동 완료(규칙 41) · 집도의 그대로(수락 = 수락 원장 · 바로 시작 담당의 없는 줄 = 시스템 계정) · KOS 담당자 = `event_log.actor_staff_id` 와 같은 사람 · 간호관리차트 담당자와 다른 값 · 화면 변화 없음. 옛 cc D-24 「시스템 계정」 문장 취소선 · 시스템 계정 정의 문장은 남김 |
| 규칙 34 | 「`change-tasks-assignees` 없음」 취소선 → 시작하는 줄 전부 한 요청 assignees = 누른 직원 · 지금 코드에 새로 더함 |
| 규칙 17 | [귀가 대기] 「방 배정」 assignees 값 = 누른 직원(없으면 시스템 계정) · 한계 줄의 「시스템 계정으로 덮어쓸 수」 → 「누른 직원(없으면 시스템 계정)으로」 |
| 규칙 41 ④ | 선례 문장 → 「자동 완료는 누른 사람이 없어 시스템 계정 그대로(규칙 25 예외)」 |
| KOS 쓰기 표 | 호출 2 값 · 확인 조건 · [귀가 대기] 0 값 고침 · **바로 시작 새 행**(1 다음 · 2 앞 · 시작하는 줄 전부 · `assignees_contain` · 토큰 = 누른 사람) · 바로 시작 2 의 순서 문장 = doctors → assignees → flow-step → 의사차트 글 |
| U-14 l.405 | 간호관리차트 담당자 — 옛 「호출 때 쓰는 시스템 계정 그대로」 취소선 · KOS 담당자는 누른 직원이 따로 정함 · 섞지 않음 |
| X21 | 덮어쓰기(재호출하면 마지막 누른 직원으로 바뀜 — 앞 판도 매번 덮음) · 집도의 · 수락 · 원장 목록 영향 없음 · 차트 담당자와 다른 값 |
| log | 2026-11-26 spec-change 한 줄 |

## 주의 (코디 확인 거리)

1. **바로 시작의 assignees 대상 = 시작하는 줄 전부(담당의 유무 무관)**로 적었다 — 결정이 「바로 시작」 전체를 말해 그렇게 읽음. 담당의 없는 줄만이면 한 단어 고치면 됨.
2. 순서 doctors → assignees → flow-step 은 호출(room → assignees → call)과 비슷한 꼴로 정한 기본값(KOS 가 순서를 따지는지 실물 없음).
3. 단건 [시작] · 수락 · 담당 원장 바꾸기는 assignees 를 보내지 않음(결정 범위 밖 · 그대로).
