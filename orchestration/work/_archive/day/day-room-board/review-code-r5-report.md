# 리뷰 리포트 — day-room-board / code r5 · fix-5 · fix-6 · fix-7 · 스펙 sync-4/5 · wp-2 (2026-11-26)

대상 = r4 뒤 바뀐 것(be-fix-5 W1 ⓐ · L1 · L2 · L6 / fe-fix-5 L4 · L5 / be-fix-6 방 없는 시술에 카드 방 / be-fix-7 KOS 담당자 = 누른 직원 + fix-6 시험) · 읽기만 · 리포 수정 0. 스펙 = `git fetch` 뒤 `origin/kknaksss/day-room-board-spec` `70aa6761`(pull 안 함). [복귀하기] 오판(완료된 「방 배정」 점유)은 지시대로 보지 않음.

## 판정: WARN (FAIL 없음 · WARN 1 · LOW 6)

### 검증(직접 실행 — 고친 · 새 시험만)

- `./scripts/test.sh -q` `board/test_board_kos_assignee.py`(새) · `board/test_board_room_assign_kos_assignee.py`(새) · `board/test_board_room_assign_send.py` · `board/test_board_room_assign_auto.py` · `board/test_board_feedback_service.py` · `web/test_board_room_view_page.py` · `web/test_board_page_rendering.py` → **112 passed** (21.3s).
- `node --test scripts/frontend/tests/board-room-view.test.mjs` → **7 pass / 0 fail**.

---

## 1. 코드 ↔ 스펙

| 항목 | 스펙 | 코드 | 결과 |
|---|---|---|---|
| 규칙 25 — KOS 담당자 = 누른 직원 · 없으면 시스템 · 자동 완료만 시스템 | `spec-002:1299` | `services/board_transactions.py:231-237` `_assignee_for`(`current.staff_id` 의 `external_ref` staff → 없으면 `_system_account`) · 자동 완료는 `board_room_assign.py` 시스템 KOS id 그대로 | 같음 · 시험 `test_자동_완료_담당자는_누른_직원이_연결돼도_시스템_계정` |
| 호출 · 재호출 | 쓰기 표 호출 2 | `services/board_calls.py`(같은 계획 함수 · `_assignee_for`) | 같음 · `test_호출_재호출의_KOS_담당자는_누른_직원_없으면_시스템_계정`(연결 있음 · 없음) |
| 바로 시작 새 assignees — 순서 · 확인 · 시작하는 줄 전부 | 규칙 34 · 쓰기 표 `:1144`(「1 다음 · 2 앞 · 늘」 · `assignees_contain`) | `services/board_quick_start.py` — `if started:` · 집도의(담당의 없는 줄) → **담당자(시작하는 줄 전부 한 요청)** → 고객 단계(첫 시작) → 의사차트 글 · 일정 외부 id 없으면 `Skipped` | 같음 · `test_바로_시작의_KOS_담당자는_누른_직원_시작하는_줄_전부`(sequences `[1, 2]`) · 순서는 `test_board_feedback_service.py` 두 건(집도의 → 담당자 → 단계 · 담당의 있는 줄만이면 담당자 → 단계) |
| [귀가 대기] 「방 배정」 담당자 = 누른 직원 | 규칙 17 · 25 | `services/board_tasks.py` home — `_assignee_for` → `completion_intents`(① 담당자 → ② 완료 → `PROCEDURE_DONE`) · 토큰 = 누른 직원 | 같음 · `test_귀가_대기_방배정_KOS_담당자는_누른_직원`(확인 조건 `assignees_contain` 까지) |
| 자동 완료 「담당자 없음」 판정 = 같은 회차 KOS 원본(r4 W1 ⓐ) | 규칙 41 ④ · 17 한계 한 줄 | `board_room_assign.py:150-155` `kos_assignees` · `:301-304` · `services/emr_sync.py:297-304` · 없으면 DAY 사본 | 같음 · `test_KOS_담당자가_DAY_에_없는_직원이어도_자동_완료는_완료만`(실제 `run_schedules`) · [귀가 대기]는 DAY 사본(SPEC 한계 문장 `spec-002` 규칙 17 에 있음) |
| fix-6 방 = 카드 방 · 순서 · 제외 | 규칙 41 ④ · 쓰기 표 `:1159`(0 다음 · 1 앞) · X20 | `board_room_assign.py:199-224` `_roomless_tasks`(「방 배정」 아님 · 방 없음 · `done`/`canceled` 아님 · 지운 행 아님) · `_card_or_assign_room`(카드 방 → 없으면 「방 배정」 첫 행 방) · `:306-319`(완료 앞에 삽입 → 담당자 → 방 → 완료) · 사본 `room_id` 반영 중 값 · payload `roomed` · 방 KOS id 없으면 방 쓰기 없이 완료 + `no_room` | 같음 · 시험 아래 3 |

## 2. 충돌

| 볼 것 | 결과 |
|---|---|
| 덮어쓰기(X21 ⓐ) | 코드 = 스펙대로(마지막 누른 직원 · 앞 판도 매번 시스템으로 덮음). 바로 시작도 이제 시작하는 줄의 KOS 담당자를 덮음(be 주의 — X21 ⓐ 와 같은 꼴) |
| 점유 이동 · 복귀하기 | 담당자 쓰기 없음 · 무변화. fix-6 방 쓰기는 같은 방문 반영 대기 → 규칙 41 ③ · 29 「반영 대기 있음」으로 엇갈리지 않음(X20 ⓑ) · 카드 방 = 카드 방이라 점유 띠 · 카드 방 그대로(X20 ⓐ) |
| 원장 수락 | `change-tasks-doctors` 만 · 담당자 안 봄 · 무변화(X21 ⓑ) |
| 동기화 메아리 — 판 · 차트 | 확인 뒤 일정 조회가 KOS `assignees` → `visit_task_staff`(role assignee · 연결된 직원만 · `emr/sync_tasks.py:417-430`)로 넣음. 판(`policies` · `presentation/board*`) · 차트 모달(`board_chart_reads`) · 간호관리차트 담당자(`visit_task_chart_log` · DAY 전용)는 이 행을 **안 읽음** → 섞이지 않음 |
| 동기화 메아리 — **고객 이력 화면** | **W1** — 섞인다(아래) |

### W1 · 중간 · KOS 담당자(이제 누른 직원)가 고객 이력 「간호 관리」 칸의 사람으로 보인다
- 담당: backend · frontend(결정: 코디 · planner 문장)
- 자리: `backend/day/queries/customers.py:399-420`(시술 작업의 `visit_task_staff` role **ASSIGNEE** 이름 → `TaskRow.nurse`) · `backend/day/templates/partials/customer_history.html:13-17 · 112`(`chart_cell(t.nurse_log, t.task.assignee_note, t.nurse)` — 간호관리차트 기록이 없으면 **KOS 담당자 이름을 그 칸의 사람으로** 그림)
- 근거: SPEC-002 X21 ⓑ 「판 · 앱 화면 변화 없음」 · ⓒ · 규칙 25 「이 KOS 담당자는 간호관리차트 담당자와 다른 값이다」. 고객 이력(웹 고객 화면 · 시술 표 「간호 관리」 열)은 차트 기록이 없을 때 KOS 담당자를 그 열의 사람으로 쓴다. fix-7 전엔 호출한 줄이 시스템 계정 이름(같은 섞임이지만 사람이 아님)이었고 바로 시작 줄은 비어 있었는데, 이제 **호출 · 재호출 · 바로 시작을 누른 직원 이름**이 「간호 관리」에 뜬다 — 바로 시작은 원장이 누를 수도 있어 원장 이름이 간호 관리 열에 나온다. 간호관리차트를 쓰지 않았는데 쓴 사람처럼 보임. 「방 배정」은 `TaskKind.PROCEDURE` 만 읽어 안 나옴. 근원 코드는 #274(고객 목록) 그대로지만 값이 바뀌면서 드러났다 — X21 의 「화면 변화 없음」 문장과 다름.
- 고칠 방향(코디 결정): ⓐ 「간호 관리」 열 사람 = 간호관리차트 기록(`nurse_log`)의 작성자만 · KOS 담당자는 폴백으로 쓰지 않음(DAY 전용 값과 안 섞임 — 스펙 ⓒ 와 같은 뜻) — 시험 1건(차트 없음 + KOS 담당자 있음 → 「-」) ⓑ 지금대로 두면 SPEC-002 X21 ⓑ 에 「고객 이력 간호 관리 열은 차트 기록이 없으면 KOS 담당자를 보인다(누른 직원)」 한 줄.

## 3. 시험 — 동어반복 아닌지 · fix-6 시험이 붙었는지

- fix-6 시험 **붙음**(`tests/day/board/test_board_kos_assignee.py`): `test_방_없는_시술은_카드_방으로_담당자_방_완료_순서_세_op_시스템_토큰` — 실제 `auto_round`(쌓기) + 가짜 업체로 실제 `send_pending`(세 op 모두 `system-token` · `sent == 3`) · 본문 `roomId` · 사본 방 · payload `roomed` 확인 / `test_방_있는_시술만이면_방_쓰기_없음_끝난_취소된_시술은_뺀다` / `test_카드_방이_없으면_방배정_방으로`. 값을 구현에서 베끼지 않고 시나리오 입력(작업 방 · 상태) → 쓰기 큐 행을 본다 — 동어반복 아님.
- fix-7 시험: 연결 있음 · 없음 parametrize 로 두 갈래를 모두 본다 · 확인 조건(`expect`)까지 — 좋음.
- fe-fix-5 node 시험 2건 — 진짜 htmx · day.js · jsdom · 변이 확인(부르는 곳을 빼면 실패) — 좋음.
- 빠진 것: L2 · L5(아래).

---

## LOW

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| L1 | backend | `services/board_room_assign.py:183-187` `completion_intents` docstring · 매개변수 이름 `system` | 「① `change-tasks-assignees`(… 병원 시스템 계정 — 호출 · 바로 시작과 같은 담당자 · 규칙 25)」 — fix-7 뒤 호출 · 바로 시작 · [귀가 대기]는 누른 직원. [귀가 대기]가 `_assignee_for` 값을 `system` 이라는 이름으로 넘김 | 매개변수 `assignee` 로 · 문장 「자동 완료 = 시스템 계정 · [귀가 대기] = 누른 직원(규칙 25)」 |
| L2 | backend | `board_room_assign.py:306-319` | fix-6 의 방 쓰기가 KOS 에서 실패하면(재전송 상한) 완료가 blocked → 그 방문 「방 배정」은 오늘 다시 안 쌓이고, 같은 방문 뒤 쓰기([귀가 대기] 등)도 막힌다 — 새 실패 자리인데 시험 없음(L6 의 담당자 실패 시험은 있음) | `test_board_room_assign_send.py` 꼴로 1건: 방 쓰기 400 → 완료 blocked → 다음 회차 0 |
| L3 | backend | `board_room_assign.py:110-130` `_failed_today` | 그 event 의 failed op 본문 `sequences` 를 모두 모음 — 이제 방 쓰기 본문(시술 작업 sequence)도 섞여 들어간다. 「방 배정」 sequence 와 겹치지 않아 결과는 같지만 「방 배정 sequence 집합」이라는 뜻과 다름 | 완료 op(경로 `change-tasks-complete`)의 본문만 보거나 주석 한 줄 |
| L4 | planner | `spec-003-mobile-app.md:530` | ③ 을 「앱 판 카드 그대로(내용 높이)」로 고친 뒤 같은 bullet 끝 「코드 검수 r1 L13 「방 칸 안 ③ = 내용 높이」는 쓰지 않는다」가 앱엔 반대 뜻 · 「오더 메모 펼치기 포함」 — 앱 카드엔 펼치기가 없음 | 끝 문장을 「웹만」으로 · 펼치기는 「웹」 표시 |
| L5 | frontend | `static/day.js` `fitRoomMemo` · `styles/app.css`(방 칸 `min-height: calc(var(--day-room-h) + var(--day-memo-extra, 0px))`) | 메모 상자는 260ms 로 펼쳐지는데 카드 최소 높이는 바로 늘어 잠깐 카드 아래쪽이 먼저 비어 보인다(fe 이슈 1) · 창 크기 바뀜 · 글자 크기 바뀜 때 다시 잰다는 시험은 없음 | 실물 확인 · 필요하면 `transitionend` 뒤 다시 재기 |
| L6 | backend | `board_quick_start.py` | 바로 시작 담당자 쓰기가 시작하는 줄 전부의 KOS 담당자를 덮음 — KOS 웹에서 다른 직원이 넣어 둔 담당자도 바뀜(X21 ⓐ 결정 범위 · be 주의) | 결정 범위 — 스펙 X21 ⓐ 에 「바로 시작도」 한 마디(지금은 재호출 예만) |

## 직원이 실물에서 만날 자리

- W1: 고객 화면 시술 이력의 「간호 관리」 열에, 간호관리차트를 안 쓴 줄인데 호출 · 바로 시작을 누른 직원(원장일 수도) 이름이 뜬다.
- KOS 화면에서 시술 담당자가 마지막으로 호출 · 재호출 · 바로 시작한 직원으로 바뀐다(X21 ⓐ — 의도).
- 자동 완료 뒤 KOS 의 방 없던 시술이 카드 방에 들어가고 `READY` 로 바뀐다 → 고객 화면 시술 상태 글자 「대기」 → 「준비 중」(X20 ⓒ — 의도).
- 웹 방별 순에서 메모를 펼치면 줄이 메모 늘어난 만큼만 늘어남(fix-5) · 펼치는 순간 잠깐 아래가 먼저 늘어 보일 수 있음(L5).

## 참고

- [복귀하기] 오판 — 범위 밖(사용자 e2e 확인).
- 30-work Spec Coverage(wp-2): DAY-SPEC-002 · 003 행에 WP-1 ~ 3 범위 추가 확인 · DAY-SPEC-001 행 그대로 — 맞음.
