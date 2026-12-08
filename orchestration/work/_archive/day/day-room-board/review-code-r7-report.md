# 리뷰 리포트 — day-room-board / code r7 · fix-10 점유 · 자동 완료 · 방 넣기 규칙 개정 (2026-11-26)

정본 = `room-rule-2-decision.md` 1 ~ 8(사용자 「응 고쳐줘」) · 근거 = `e2e-feedback.md` E2E 3차 2 · 3 · 4 · 수정 = `be-fix-10-report.md`. r6 뒤 바뀐 것만 · 읽기만 · 리포 수정 0. 스펙 = `git fetch` 뒤 `origin/kknaksss/day-room-board-spec` `9a5e2e5a`(planner sync-7 진행 중 — 다른 곳은 아래 「스펙과 다른 곳」).

## 판정: WARN (결정 1 ~ 8 위반 · FAIL 없음 · WARN 2 · LOW 6 · 스펙 다름 1)

### 검증(고친 · 새 시험만)

- `./scripts/test.sh -q` `board/test_board_room_view.py` · `board/test_board_room_assign_auto.py` · `board/test_board_room_rule_2.py`(새) · `board/test_board_kos_assignee.py` · `board/test_board_room_view_api.py` · `board/test_board_room_assign_send.py` · `emr/test_outbox_system_token.py` · `board/test_board_rules_rooms.py` → **83 passed** (10.8s).

---

## 1. 점유 판정을 쓰는 곳 — 전수(grep `room_assigns(` · `open_room_assigns` · `hold_room(` · `room_takers(` · `move_plan(` · `is_room_assign`)

| 쓰는 곳 | 기준 | 결과 |
|---|---|---|
| 판정 하나 `policies/board_room_rules.py:37-55` `open_room_assigns`(완료 · 취소 아님) · `hold_room`(열린 것 중 방 있고 ≠ 카드 방 · 귀가 대기 방문 안 셈) | 열린 | 결정 ① ⑦ 같음 |
| 점유 띠 `presentation/board.py:217` `holdRoom` · 이동 막음 `room_move_base_block:98` · [점유 이동] 켜기 `can_hold_move:107` | `hold_room` | 같음 |
| [복귀하기] 판정 `room_return_block:120` · 지울 것 `services/board_rooms.py:211-214`(열린 것 중 점유 방) | 열린 | 결정 ⑤ 같음 |
| 방 옮기기 목록 「배정됨」 `room_takers:62-72` | 카드 방 + `hold_room` | 결정 ⑥ 같음 |
| 방별 순 ④ `presentation/board_room_view.py:114` | `hold_room` | 같음 |
| 예약 상세 관리실 「사용 중」 `queries/reservation_treatments.py:121-133` | 「방 배정」 = 완료 · 취소 아님 + 단계 ∈ `ROOM_ASSIGN_TAKEN_STEPS` | 결정 ⑥ 같은 원천 — 같음(카드 방은 위 쿼리) |
| 예약 상세 「방 배정 있음」(새로 만들지) `reservation_care_writes.py:404` `LIVE_ROOM_ASSIGN` | 취소 아님(완료 포함) | 결정 ⑥ 「그대로」 같음 |
| [점유 이동] 남길 것 `move_plan:143` | 지금 방의 **열린** 것 · 없으면 None(새로 만듦) · 완료된 것은 나머지와 같이 옮김 | 결정 ⑧ 같음 · `complete=false` 다시 열기 없음 |
| 원래 방(「시술 완료」 탭) `home_room:74-81` | 전부(취소 · 지운 행 포함) | 바뀌지 않음(규칙 33 · 결정 밖) — 맞음 |
| `queries/board.py:171`(지운 「방 배정」 행) · `:294`(지운 방 이름) | 판정 아님 | 해당 없음 |

→ **점유 판정을 쓰는 곳 전부 「열린 「방 배정」」 한 판정을 따른다.** 남은 옛 문장만 L1.

## 2. 자동 완료 · 방 넣기(`services/board_room_assign.py`)

| 볼 것 | 결과 | 근거 |
|---|---|---|
| 완료 = 카드 방 같은 방의 열린 「방 배정」만 | 같음 | `:308-314` `here = room == card` · 다른 방 · 방 없음은 열어 둠 · 카드 방 없으면 후보 아님(`:110` · `:302`) |
| 방 없는 「방 배정」 기다림 | 같음 | 방이 들어와 카드 방과 같아지는 회차에 완료 · 시험(시연고객06) |
| 방 넣기 = 회차마다 · 카드 방(폴백 없음) | 같음(스펙 다름 S1) | `:316-332` · 완료 없는 회차는 조작 종류 `task.auto_room` |
| 반영 대기 건너뜀 | 같음 | `:304` `_reflecting` — 방문 단위(완료 · 방 넣기 둘 다) |
| 오늘 실패 건너뜀 | 같음 · r6 P1 닫힘 | `:125-158` `FailedToday` — 우리 형식 확인 조건(`status = "done"` · `room_external_id`)으로 가름 · 업체 경로 글자 없음 · 시스템 출처 두 종류(`SYSTEM_ORIGIN_EVENTS`) |
| 잠금 | 같음 | `lock_visits(candidates)` 한 번 · 잠근 뒤 단계 · 카드 방 다시 읽음 |
| 시스템 토큰 | 같음 | `dtos/emr_writes.py` `SYSTEM_ORIGIN_EVENTS` · `emr/outbox_delivery.py:90` `system_origin` · 실패 토스트 없음 `services/board_events.py:215`(F2 그대로) |
| 같은 회차 한 조작 순서 | 같음 | 담당자 → 방 → 완료(`intents.insert(len-1)`) · 방만이면 방 하나 · 시험 `test_방_없는_시술은_카드_방으로_…` |

## 3. 세 실물 사례 시험

| 사례 | 시험 | 판정 |
|---|---|---|
| 박선호 — 점유 이동 직후(E2E 3-4) | `test_board_room_assign_auto.py::test_점유_이동이_만든_방배정은_연쇄_회차에도_다음_회차에도_열어_둔다` — 실제 API [점유 이동] → 실제 `run_schedules` 두 회차 → 자동 완료 0 · 판 `holdRoom` = 원래 방 | **진짜 시나리오** |
| 시연고객06 — 방 나중 입력(E2E 3-2) | `test_board_room_rule_2.py::test_방_없는_방배정은_건너뛰고_방이_카드_방과_같아지는_회차에_완료와_시술_방` — 「방 배정」 방 없음 → 방 넣기만 → 방 들어옴 → 담당자 · 완료 | 시나리오 맞음 — 다만 「방이 들어옴」을 DB 직접 갱신(`room_assign_room`)으로 흉내 · 일정 동기화를 거치지 않음(L4) |
| 오소율 — KOS 시술만 이동(E2E 3-3) | `test_board_room_view.py::test_점유는_열린_방배정만_완료된_방배정은_점유가_아니다` — 정책 단위 · **「방 배정」이 이미 완료 · 취소인 경우만** 「점유 없음」을 봄 | **반쪽** — W1 의 경우(「방 배정」이 아직 열린 채 KOS 에서 시술만 옮김)는 시험이 없고, 그 경우 결과는 「점유 있음」 |

## 4. 새로 생길 충돌

| 볼 것 | 결과 |
|---|---|
| 점유 이동 직후 자동 완료가 새 「방 배정」을 건드리나 | 안 건드림 — 연쇄 회차는 반영 대기 · 다음 회차는 방 ≠ 카드 방(시험 박선호) |
| [귀가 대기]가 열린 점유 「방 배정」까지 완료 | 함 — `board_tasks.py` home `room_tasks` = 방 무관 안 끝난 「방 배정」 전부 → 담당자(없는 것) → 완료 → `PROCEDURE_DONE` · 점유 풀림(결정 ④) |
| 방 넣기와 점유 이동 연쇄가 같은 회차 | 안 겹침 — 연쇄 op 반영 대기 → 그 방문은 방 넣기 · 완료 둘 다 건너뜀 · 점유 이동 `move_plan` 이 방 없는 시술도 같이 옮기므로 연쇄 뒤엔 방 넣기 대상이 사라짐 |
| 방 넣기 실패 | 방 op failed → 같은 조작의 완료 blocked failed → 그 방문 오늘 둘 다 다시 안 쌓임(`FailedToday`) — OQ-109 꼴 · 시험 `test_방_넣기만_회차는_…_오늘_실패는_건너뜀` |

---

## WARN

### W1 · 높음 · 「방 배정」 방 ≠ 시술 방인 방문은 「방 배정」이 **끝내 자동 완료되지 않고** 점유 띠가 생긴다 — 원래 불편(KOS 카드 「시술 진행중 + 방 배정 준비중」)이 그 방문들에선 그대로
- 담당: 코디 · 사용자 결정(backend 는 결정대로 구현)
- 자리: `services/board_room_assign.py:308-314`(완료 = `room == card` 만) · `policies/board_room_rules.py:41-55`(열린 것 + 방 ≠ 카드 방 = 점유)
- 근거: 카드 방 = 「방 배정」을 뺀 방 붙은 작업 중 가장 늦게 배정된 것(X9)이다. 그래서
  - ⓐ 병원이 「방 배정」은 룸(대기 · 상담)에, 시술은 시술실에 두는 방식이면 — e2e-1 데모 실물에 이미 있음: **신하윤 = 카드 방 A-시술실1 · 「방 배정」 A-룸5**(`e2e-1-report.md` 「남긴 KOS 상태」) — 시술 대기가 돼도 「방 배정」이 카드 방과 달라 열린 채 남고, DAY 는 그 방문에 **점유 띠 「A-룸5」 · [복귀하기]**를 그린다(아무도 [점유 이동]을 안 눌렀는데). [귀가 대기] 전까지 그대로 → 규칙 41 을 만든 이유(현장 불편 ①)가 그 방문에서 다시 생긴다.
  - ⓑ 오소율 꼴(E2E 3-3)이지만 순서가 반대인 경우 — 「방 배정」이 아직 열린 채(시술 대기 전 · 또는 자동 완료 회차 전)에 KOS 에서 시술만 다른 방으로 옮기면 똑같이 점유 띠가 생기고 완료되지 않는다. 결정 ⑦ 「KOS 쪽 이동을 점유로 추측하지 않는다」는 「열린 「방 배정」이 있으면 점유」(① — KOS 와 같은 기준)와 함께 읽으면 이 경우는 「점유」로 떨어진다 — 사용자가 E2E 3-3 에서 기대한 「KOS 에서 옮기면 그냥 이동」과 다를 수 있다.
  - 결정 ① 「KOS 와 같은 기준」으로 보면 일관되지만(KOS 도 열린 「방 배정」 방을 쓰는 중으로 봄), 결정 문서 · 시험이 이 두 경우를 다루지 않았다.
- 고칠 방향(결정 필요): ⓧ 그대로(의도) — 스펙에 ⓐ · ⓑ 를 「점유로 보인다 · [귀가 대기]까지 완료 안 됨」으로 적고 실물에서 명동점 운영 방식(「방 배정」 방 = 시술 방인지) 확인 ⓨ 자동 완료 대상을 「DAY [점유 이동]이 만든 것이 아닌 열린 「방 배정」 전부」로(점유 이동 event 에 sequence 를 기록 — E2E 3-3 코디 첫 제안) — 그러면 ⓐ ⓑ 는 완료 · 점유 없음, 박선호 꼴만 열어 둠. 어느 쪽이든 시험 2건(ⓐ 룸 + 시술실 · ⓑ 열린 채 KOS 시술만 이동).

### W2 · 중간 · 「KOS 에서 시술만 옮김」 시험 이름이 실제 다룬 범위보다 넓다
- 담당: backend
- 자리: `tests/day/board/test_board_room_view.py:228-243`(주석 「KOS 가 시술만 R[1] 로 옮김 — 점유 없음(실물 사례 E2E 3-3)」)
- 근거: 「방 배정」이 완료 · 취소일 때만 본다. W1 ⓑ(열린 채 옮김)는 「점유 있음」이 결과라 이 시험의 「점유로 추측 안 함」 문장과 반대 — 읽는 사람이 E2E 3-3 이 전부 닫혔다고 오해한다.
- 고칠 방향: 주석을 「완료된 「방 배정」이면」으로 좁히고 W1 결정에 맞는 시험을 더한다.

---

## 스펙과 다른 곳(정본 = 결정 · planner sync-7 진행 중)

| ID | 스펙(`9a5e2e5a`) | 코드 · 결정 | 고칠 쪽 |
|---|---|---|---|
| S1 | 방 넣기 `roomId` = 카드 방 · **「없으면 「방 배정」 방」** — `spec-002:1159`(KOS 쓰기 표) · 규칙 41(`:1330` 안) · X20(`:1474`) 세 곳 | 카드 방만 — 카드 방이 없으면 방 넣기 · 완료 둘 다 없음(후보 조건 `Visit.room_id IS NOT NULL` · fix-10 「앞 판 폴백 없앰」 · 시험 `test_카드_방이_없으면_방_넣기도_완료도_없다`) · 결정 ③ 은 「→ 카드 방」 | planner(sync-7 에서 폴백 문장 취소선) |

---

## LOW

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| L1 | backend | `policies/board_room_rules.py:62-66` `room_takers` docstring | 「점유 방(**살아 있는** 「방 배정」의 방 · `hold_room`)」 — 이제 열린 것 | 「열린」으로 |
| L2 | backend | `services/board_room_assign.py` 업체 지원 질의 | 회차 앞 지원 질의가 `supports("complete")` 하나 — 방 넣기만 회차(`assign_room`)는 따로 안 물음(지금 KOS 는 둘 다 지원이라 결과 같음) | `supports("assign_room")` 도 보고, 완료 미지원이면 방 넣기만 할지 결정 |
| L3 | backend | `board_room_assign.py:326-332` | 카드 방 외부 id 를 못 구하면 `no_room` 으로 세고 방 쓰기를 빼는데, 그 회차 완료는 그대로 나간다 — 다음 회차에도 방 없는 시술이 남아 매 회차 같은 `no_room` · 같은 방문 잠금 · 쿼리가 되풀이됨(로그는 요약 1줄) | 외부 id 없음은 1시간 1번 경고(N3 꼴) |
| L4 | backend | `tests/day/board/test_board_room_rule_2.py:53-69` | 시연고객06 시험이 「방이 들어옴」을 DB 직접 갱신으로 흉내 — 일정 동기화가 그 방을 넣을 때(쓰기 큐 guard · 카드 방 계산)를 거치지 않음 | 박선호 시험처럼 `schedules_round` 로 KOS 응답 「방 배정」 방을 바꿔 한 건 |
| L5 | backend | `board_room_assign.py` `_candidates:99-118` | 방 없는 시술이 오늘 실패(`FailedToday.room`)여도 그 방문은 날마다가 아니라 **회차마다** 후보로 잡혀 잠금 · 조회를 되풀이(결과는 건너뜀) | 후보 쿼리에서 오늘 실패 sequence 를 미리 거르거나 그대로 두고 주석 |
| L6 | backend | `board_room_assign.py` 요약 로그 | 이름이 여전히 「room assign auto complete … failed_today=」 — 방 넣기 실패 · 완료 실패가 한 수로 섞임 | `failed_complete` · `failed_room` 으로 나눔 |

## 직원이 실물에서 만날 자리

- **W1**: 「방 배정」을 룸에, 시술을 시술실에 두는 방문은 판 카드에 아무도 안 누른 **점유 띠(그 룸)**와 [복귀하기]가 뜨고, KOS 카드엔 「방 배정 준비중」이 [귀가 대기]까지 남는다. 방 옮기기 목록 · 예약 상세 「사용 중」에도 그 룸이 「배정됨/사용 중」. [복귀하기]를 누르면 「방 배정」을 지우고 시술을 그 룸으로 옮긴다.
- 점유 이동 직후 원래 방 「방 배정」은 KOS 에서도 열린 채 — DAY 점유 띠와 KOS 표시가 같아짐(E2E 3-4 해결).
- 「방 배정」 방을 나중에 넣으면 다음 회차(10 ~ 20초)에 완료 · 방 없는 시술은 회차마다 카드 방으로(E2E 3-2 해결).

## 참고

- [복귀하기] 「완료된 「방 배정」이 점유」 오판은 결정 ① 로 사라짐(이번에 보라는 범위 — 완료는 점유 아님).
