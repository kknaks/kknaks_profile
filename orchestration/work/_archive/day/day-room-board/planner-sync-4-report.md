# planner sync-4 결과 — 자동 완료 때 방 없는 시술에도 방 (PR #967)

## 상태: done — 커밋 `edb0951f` push(PR #967 · 머지 안 함)

- 원격 head = `edb0951fe4057a7a91984c59f5907e881c4b1d63` · lint `--strict` 0 error · 263 warning(`products/day/` 줄 0)
- 코드 사실 = CENTURION_DAY `origin/dev` `de0d0dab`(읽기만)
- 진행 중 질문 1건(msg_0eb6f1354f51) → 코디 답 **ⓑ 넣을 방 = 카드 방**(`visit.room_id` · 없으면 「방 배정」 방 · 코디 2026-11-26)

## 바뀐 절

| 자리 | 내용 |
|---|---|
| SPEC-002 규칙 41 ④ | 「방 없는 시술에 방 넣기」 — 대상 = 그 방문의 「방 배정」 아닌 작업 중 방 없음 · `status ∉ {done, canceled}` · 지운 행 아님 → `change-tasks-room` 한 요청 · `roomId` = 카드 방(없으면 「방 배정」 방) · 방 있는 작업 그대로 · 없으면 쓰기 없음 · 순서 assignees → room → complete(한 조작 · 같은 출처 → 시스템 토큰) · [귀가 대기]는 안 함 · `NOT_STARTED → READY` 부수 효과 → X20 |
| SPEC-002 §3 KOS 쓰기 표 | 자동 완료 「0 다음 · 1 앞(방 없는 시술 작업이 있을 때만)」 행 = `change-tasks-room`(방 이동 1 과 같은 모양 · `방이동.har` · 새 명령 없음) |
| SPEC-002 §4 X20 | 아래 |
| log | 2026-11-26 spec-change 한 줄 |

## X20 (새 행)

| 볼 것 | 판정 | 근거(코드) |
|---|---|---|
| 카드 방 `card_room_of` | 없음(카드 방으로 넣어서) — 넣은 시술이 가장 늦게 배정된 작업이 돼도 방 = 카드 방. 「방 배정」 방으로 넣었다면 점유 중 방문의 카드 방이 「방 배정」 방으로 바뀌어 점유 띠 · [복귀하기]가 사라졌을 것(질문 거리였음) | `emr/sync_tasks.py:161-184` |
| 점유 이동 · 복귀하기 | 없음 — 둘 다 「방 배정」 말고 나머지 작업 전부를 옮김 · 반영 대기면 규칙 41 ③ · 규칙 29 「반영 대기 있음」으로 엇갈리지 않음 | 규칙 28 · 29 |
| KOS `READY` 전이 | 판 줄 상태는 READY/NOT_STARTED 를 안 가름 · 규칙 40 KOS 수락 판정은 DAY 「호출됨」 줄만 보는데 호출된 줄은 호출 1 로 이미 방 있음 → 대상 아님 · 예약 상세 줄 상태도 안 봄 · **고객 화면 시술 상태 글자만 「대기」 → 「준비 중」** → 기존 [방 옮기기] 「이동」(X1)과 같은 영향 | `policies/board_rules.py:106-114` · `services/kos_calls.py` `accept` · `policies/reservation_treatments.py:79` · `services/customer_chart_context.py:122` |

## 주의

1. OQ-110 ⓒ(완료된 「방 배정」에 `change-tasks-room` 받는지)는 e2e-1 리포트에 「받음」으로 실측돼 있지만 지시 범위 밖이라 닫지 않았다 — 닫을지 코디 판단.
2. 규칙 17 본문에는 「방 넣기 안 함」을 따로 쓰지 않았다(규칙 41 ④ 에 한 줄).
