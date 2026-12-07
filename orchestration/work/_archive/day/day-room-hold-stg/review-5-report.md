# 리뷰 리포트 — day-room-hold-stg / code 5차 · 검수 4차 W5 · 방 없는 「방 배정」 재사용 재검수 (2026-12-06)

대상: 커밋 `b7a6fb1f` 위 미커밋 변경(수정 13 + 새 파일 2) · 앞 리포트 `review-4-report.md` · 지시 `be-8-instructions.md`(+ 코디 추가: 여럿이면 `sort_order` 첫 행) · 보고 `be-8-report.md` · 스펙 커밋 `6b14d915`([종료] 표 2행 · KOS 쓰기 표 · 규칙 41 · X39).

## 판정: WARN (FAIL 0 · 새 WARN 1 · 참고 4) — W5 · 재사용 모두 스펙대로

- **W5 는 닫혔다.** `finishing` 이 만들기 · 방 넣기 두 표시에 다 들어간다. 지연 시험은 실제로 만들기 직전 읽기를 겨룬다.
- **재사용은 ⓐ · ⓑ 모두 스펙 `6b14d915` 문장대로 동작한다.** `held` 판정과 보내기 직전 확인 모두와 맞다.
- **새로 생긴 틈 하나(W6)**: 재사용 대상 「방 배정」은 **DAY 사본**에서 고른다. 그런데 보내기 직전 KOS 확인은 그 sequence 를 `held` 에서 뺄 뿐이고, KOS 에서 그 「방 배정」이 **아직 열려 있고 방이 없는지**는 보지 않는다.

## 직접 돌린 것

| 무엇 | 결과 |
|---|---|
| `uv run mypy`(pyproject 설정 = 저장소 전체 범위) | **861 파일 0** |
| `ruff check backend scripts` · `ruff format --check backend scripts` | 통과 · 904 그대로 |
| `pytest -m "not infra"` board · emr · architecture · deploy · display_rules | **993 passed** · 645 deselected(infra — 로컬 DB 금지) |
| 새 시험 파일 순수 6건 | scratch 스크립트로 직접 불러 **6건 통과**(파일이 `infra` 표시라 pytest 는 건너뜀) |
| 화면 글자 `finishing` · `hold_follow` · `reusedSequence`(templates · presentation · static · app) | **0건** |
| 줄 수 | `kos/writes.py` **693**(상한 700에 7 남음 · 참고 4) · `board_room_assign.py` 687 · `board_room_hold.py` 375 · 새 시험 파일 659 |
| **안 돌린 것** | infra 시험(새 3 + 늘린 1 포함 28건) — backend 보고(1927 passed · hold_finish 28 passed)를 근거로 둠 |

## W5 — PASS

| 확인 | 근거 |
|---|---|
| 만들기 표시 | `AddRoomAssignWriteData.finishing` → `room_assign_added.finishing`(ⓐ 만 · ⓑ 는 빈 값이라 키 없음) · `board_tasks.finish` 가 `(t.sequence,)` 를 넘김 |
| 방 넣기 표시 | `follow_room_assign` 이 `finishing` 을 `hold_follow` 로 옮김(`board_rooms.py:348`) · ⓐ 재사용 `reuse_intent` 도 `finishing` 을 담음 |
| 판정 | `hold_blocked`(`room_hold.py:84-90`)는 `finishing` sequence 를 `open_task` 계산에서 뺀다. 다른 열린 시술(KOS 시술 추가)은 그대로 `open_task` 다. 완료된 것으로 「본다」가 아니라 「세지 않는다」인데, 효과는 같다. |
| 시험이 겨루나 | `HoldKos.lag_done` → 완료 `send` 때 `_lagging` 을 켜고, **다음 `fetch_ext_visit` 한 번**(= 만들기 직전 읽기 A)만 그 작업을 `ready` 로 돌려준다. 연쇄의 `fetch_visit_tasks` 는 이것을 소비하지 않으므로 지연은 정확히 읽기 A 에 걸린다. 만들기 · 방 넣기 모두 보냄 · 지운 행 0 · 두 표시의 `finishing == [3]` 단언 → **진짜 겨룸**. 방 넣기 직전 읽기의 지연은 표시 단언만 있고 겨루지 않는다(참고 1). |

## 재사용 — 스펙대로 · 어긋남 없음(W6 빼고)

| 확인 | 근거 | 판정 |
|---|---|---|
| ⓐ | `finish_intent` — `finish_holds`(카드 방에 열린 것 없음) 뒤 `roomless_assign` 이 있으면 `reuse_intent`(`change-tasks-room` 하나 · 누른 직원 토큰 · 같은 event). DAY 쪽은 같은 세션의 `update` 다. 이것은 `write_stage` savepoint 의 앞뒤 비교로 [종료] stage 에 들어가고, 확인 때 반영된다(모듈 설명 1~4 · 시험 `:640` 「확인 때 DAY 도」). | PASS |
| ⓑ | `hold_plan` — 재사용이면 `AssignRoomWriteData` + event payload stage(`rows_diff`) · `reusedSequence`. 거름(카드 방 열린 것 · 반영 대기 · 오늘 실패 · 업체 지원 · 시스템 계정)은 그 앞(`board_room_assign.py:425-440`)에서 그대로 한다. | PASS |
| 여럿이면 | `roomless_assign` — `ORDER BY sort_order, sequence LIMIT 1` · 시험 `:643`(sort 9 · 1 → seq 5) | PASS |
| `held` 판정 | `reuse_intent` 의 `hold_follow.sequence` = 재사용 sequence → `recheck` 의 `ignore`. 재사용 대상 자신을 「이미 있음」으로 세지 않는다. 다른 「방 배정」이 카드 방에 열려 있으면 `held` 로 지운다. | PASS |
| 보내기 직전 확인 | `hold_follow` 표시 → `is_hold` 참 → `_send_one` 읽기 A(`step` · `open_task` · `room_moved` · `held` · 읽기 실패 ⓐ 보냄 / ⓑ 지움). 지우면 `forget_room` 이 `taskIds`(재사용 「방 배정」 id)를 stage 에서 뺀다 → ⓐ · ⓑ 모두 DAY 쪽 방이 남지 않는다. | PASS |
| 실패 거름 | 재사용 방 넣기 실패 = ⓑ 는 event 종류(`auto_hold`)로 · ⓐ 는 `is_hold`(`hold_follow`) · `roomed` 로 `failed_holds` 에 잡힌다 → 다시 보내지 않음(X35) | PASS |
| 다른 호출 | `AssignRoomWriteData.hold_follow` 기본 None — planner(`kos/writes.py:561`)는 값이 있을 때만 키를 단다. 다른 9곳의 확인 조건 모양은 그대로다. | PASS |
| X39 둘째 갈래 | 만들기 뒤 방 넣기 지움 → 다음 회차 ⓑ = 방 넣기 1 · 만들기 0(시험 늘림 · KOS · DAY 새 방) | PASS |

## 새 WARN

### W6. 재사용 대상이 KOS 에서 아직 「열린 · 방 없는」 상태인지 보내기 직전에 보지 않는다
- 자리: `emr/room_hold.py` `hold_blocked` · `services/board_room_hold.py` `roomless_assign`(DAY 사본에서 고름).
- 재사용 대상은 DAY 사본(마지막 동기화 · 최대 10초 전)에서 고른다. 보내기 직전 KOS 확인은 그 sequence 를 `held` 에서 **빼기만** 한다(`t.sequence != ignore`). KOS 의 그 작업 상태 · 방은 보지 않는다. 그래서:
  1. **KOS 에서 그 「방 배정」을 완료 · 취소 · 지움**(직원이 남은 「방 배정」을 정리) → 닫힌 작업에 `change-tasks-room`. KOS 가 4xx 를 주면 **ⓐ 는 [종료] 전체 실패**(실패 토스트 — 직원은 마지막 시술만 끝냈는데 실패를 봄). 동시에 `failed_holds` 에 잡혀 ⓑ 도 오늘 안 만듦 → 그 방문 KOS 방은 하루 빈 방이다. ⓑ 라면 오늘 그 방문은 끝(같은 결과). KOS 가 2xx 를 주면 닫힌 작업에 방이 붙고, 확인 조건이 열린 것을 기대하는지에 따라 unknown 이 될 수 있다.
  2. **KOS 에서 그 「방 배정」을 다른 방에 둠**(직원이 KOS 에서 점유를 만듦) → 재사용 방 넣기가 그 점유를 카드 방으로 끌어온다. `room_moved` 는 「방 배정」을 뺀 카드 방만 본다. `held` 는 그 sequence 를 뺀다. 그래서 둘 다 통과하고, **KOS 값을 오래된 DAY 사본으로 덮어쓴다**(외부가 이김 원칙과 반대).
- 근거: 앞 길(만들기 → 방 넣기)에서 방 넣기 대상은 **방금 만든 것**이라 이 확인이 필요 없었다. 재사용은 대상이 오래된 사본에서 오므로, 같은 「보내기 직전 KOS 다시 읽기」가 대상 자체도 봐야 원칙 ③(2xx 뒤 · 보내기 전 KOS 가 정본)과 맞는다. 스펙 `6b14d915` 은 「방 없는 열린 「방 배정」이 이미 있으면 그것에 방 넣기」만 적고 이 경우는 적지 않았다.
- 고칠 방향(작음): `hold_blocked` 에서 `want.sequence` 가 있으면 KOS 에서 그 sequence 의 작업이 **있고 · 열려 있고 · 방이 없거나 이미 카드 방**인지 본다. 아니면 새 까닭 `target_changed` 로 지운다(실패 아님). 그러면 다음 회차 ⓑ 가 지금 상태로 판정한다 — 닫혔으면 새로 만들고, 다른 방이면 점유로 둔 채 카드 방에 새로 만든다. 방금 만든 「방 배정」(만들기에 잇는 방 넣기)도 같은 조건을 늘 만족하므로 앞 길은 바뀌지 않는다. 시험: ⓐ 재사용 + `before["change-tasks-complete"]` 에서 KOS 그 「방 배정」 `done` → 방 넣기 안 나감 · [종료] 200. ⓑ 재사용 + KOS 그 「방 배정」 다른 방 → 안 나감. 스펙 [종료] 표 「보내기 직전 다시 읽기」 행의 까닭 목록에 한 줄을 더한다.

## 고치면서 새로 생긴 것 · 남은 길

- **KOS 에 「방 배정」이 둘 생기는 길**:
  - (가) 스펙이 받아들인 X39 셋째 갈래(방 넣기까지 보낸 뒤 KOS 방 이동 → 옛 방 점유 + 새 방에 ⓑ).
  - (나) **KOS 에만 있는 방 없는 「방 배정」**(DAY 가 아직 동기화 못 함 · 10초 안). 재사용 후보가 DAY 사본에서 나오므로 ⓐ · ⓑ 가 새로 만든다. 보내기 직전 확인의 `held` 는 방이 카드 방인 것만 센다 → 막지 못한다. 드묾(그 방문에 KOS 에서 방 없는 「방 배정」을 막 만든 경우만).
  - W6 의 고침을 넣을 때 `hold_blocked` 가 「KOS 에 방 없는 열린 「방 배정」이 있으면 만들기는 지움(`roomless_exists`)」까지 보면 (나)도 닫힌다(다음 회차 ⓑ 가 재사용). 선택.
- **귀가 대기 방에 「방 배정」이 남는 길**: 4차와 같다. 읽기 A 와 실제 보내기 사이(1초 안 · 만들기 · 방 넣기 · 재사용 방 넣기 각각) · ⓐ 읽기 실패 → 보냄. 둘 다 스펙이 받아들였고, 다음 회차 규칙 41 ① 이 완료한다. 재사용 방 넣기도 같은 읽기 A 를 타므로 새 길은 없다.
- **재사용 방 넣기가 다시 지워짐**: 그 「방 배정」은 방 없는 채 남고, 다음 회차 ⓑ 가 또 재사용을 시도한다(만들지 않음). 매 회차 KOS 상세 읽기 1 + 지운 행 1이 생긴다. 까닭이 `step` 이면 다음 회차 후보에서 빠지고(시술 대기 · 진행 아님), `room_moved` 면 DAY 사본이 맞춰져 다음 회차에 성공한다. 그래서 되풀이는 짧다. 문제 없음.
- **soft delete 행 · 반영 대기 · 「만드는 중」**: 4차 확인 그대로다. 재사용 방 넣기 행은 `room_assign_added` 키가 없어 「만드는 중」(`room_held`)을 만들지 않는다. 반영 대기(409 `conflict`)로만 막는다. 스펙 [종료] 재사용 행과 모순 없음.

## 참고(판정 무관)

1. W5 시험은 만들기 직전 읽기만 지연시킨다. 방 넣기 직전 읽기(`hold_follow.finishing`)는 표시 단언뿐이다. `_lagging` 을 두 번 쓰게(만들기 직전 · 방 넣기 직전) 하는 변형 하나면 겨룬다.
2. `finish_intent` 의 `reuse` 변수는 `etc and card_ext` 가 거짓이면 정의되지 않는다. `elif` 는 `intent is not None`(= 그 분기를 탐)일 때만 닿으므로 지금은 안전하다. 그래도 위에 `reuse = None` 을 두는 편이 읽기 쉽다.
3. ⓑ 재사용은 `can_hold`(만들기 지원 포함)로 거른다. 재사용 자체는 방 넣기만 쓰므로 조금 넓게 거르는 셈이지만, KOS 는 둘 다 지원하므로 영향 없음.
4. `emr/kos/writes.py` 693줄 — 700 상한에 7 남았다. 다음 쓰기 종류 추가 때 나눠야 한다.

## e2e 에서 볼 것(4차 목록에 더함)

1. **W5 실측**: [종료] 직후 로그에 `hold_not_needed:open_task` 가 없어야 한다(지연이 있어도 `finishing` 이 막음).
2. **재사용 ⓐ**: 방 넣기가 멈춰 방 없는 「방 배정」이 남은 방문(4차 e2e 2 의 결과)에서 다른 시술을 하나 더 하고 [종료] → KOS 에 「방 배정」 하나 · 카드 방.
3. **재사용 ⓑ**: X39 둘째 갈래 뒤 10초 → `change-tasks-room` 하나 · KOS 「방 배정」 하나 · 새 방.
4. **(W6)** 방 없는 「방 배정」을 KOS 에서 직접 완료한 직후(10초 안) DAY [종료] → 지금 코드는 KOS 응답에 따라 [종료] 실패 토스트가 날 수 있다.
