# 리뷰 리포트 — day-room-board / code r4 · fix-4 (B1 · U1 · U2 잔재) (2026-11-26)

대상 = 같은 워크트리 미커밋 변경 중 r3 뒤 바뀐 것(be-fix-4 B1 · fe-fix-4 U1 · fe-fix-4b U2 되돌림 · app-fix-4 U1) · 읽기만 · 리포 수정 0. 스펙 원천 HEAD = `18ed759de76d9952922fb04f2f0ad488fa63e3d4`(planner sync-2 와 같음).
U2 는 사용자 정정(Orca 댓글 표시 — 버그 아님)대로 후보 판단을 보지 않고, 되돌림 뒤 잔재만 봤다.

## 판정: WARN (FAIL 없음 · WARN 2 · LOW 7)

### 검증(직접 실행 — 고친 · 새 시험만)

- `./scripts/test.sh -q` `board/test_board_room_assign_auto.py` · `board/test_board_room_assign_send.py`(새) · `board/test_board_api_snapshot.py` · `web/test_board_room_view_page.py` · `web/test_board_page_rendering.py` → **99 passed** (13.5s).
- `node --test scripts/frontend/tests/board-room-view.test.mjs` → **5 pass / 0 fail**.
- 앱은 브리프 제약대로 다시 안 돌림(mobile 보고 +432 · room_view 17 · 무관 1).

---

## B1 — 담당자 없는 「방 배정」 완료

| 볼 것 | 결과 | 근거 |
|---|---|---|
| 두 op 순서 | 맞음 | `services/board_room_assign.py:165-186` `completion_intents` — 담당자 없는 것만 ① `AssignAssigneeWriteData`(시스템 계정) → ② `CompleteWriteData`(전부) · 다 있으면 ② 만. KOS 웹 HAR · 선례 `board_calls.py:86` 와 같은 순서 · SPEC-002 규칙 41 ④ · 규칙 17 · §3 쓰기 표(sync-2) 와 같음 |
| 확인 조건 | 맞음 | ① = 기존 계획 `{"tasks": {seq: {"assignees_contain": <시스템 KOS id>}}}` · ② = `{"status": "done"}` · 쓰기 큐 방문마다 seq 순 → ① failed 면 ② 이하 blocked(기존 규칙) |
| op 출처 분기(두 op 모두 시스템 토큰) | 맞음 | 두 op 이 같은 event(`room_assign.auto_complete`)에 걸림(`:281-293`) → `outbox_delivery.system_origin` 이 둘 다 시스템 토큰. 시험 `test_board_room_assign_send.py::test_자동_완료는_담당자_뒤_완료가_나가고_둘_다_시스템_계정_토큰` |
| [귀가 대기] 연쇄 | 맞음 | `services/board_tasks.py:242-268` — ① ② → `PROCEDURE_DONE` · 토큰 = 누른 직원(규칙 24) · 이미 완료면 ③ 만. 시험 `test_귀가_대기는_담당자_완료_단계_셋_다_나가_단계가_막히지_않는다` · `test_귀가_대기도_담당자가_있으면_완료만` |
| 시스템 KOS id 없음 | 맞음(L 둘) | 자동 완료 = 안 쌓음(`:222-226`) · [귀가 대기] = ① ② `Skipped` + `PROCEDURE_DONE` 만. 시험 `test_시스템_계정_KOS_id_가_없으면_자동_완료_안_쌓고_귀가_대기는_단계만` — L2 · L3 참고 |
| 오늘 failed 건너뜀과 맞물림 | 맞음 | `_failed_today`(`:110-130`)는 그 event 의 failed op 본문 `sequences` 를 모음 — ① failed(담당자 없는 seq) · ② blocked failed(전부) 둘 다 잡힘 · ① 성공 ② failed 도 ② 의 seq 로 잡힘. 시험 `test_오늘_failed_…` 고침 |
| 덮어쓰기 영향(be 「주의」) | **W1** | 아래 |
| 반영 대기 · 잠금 · 사본 done · F2 토스트 | 그대로 | [귀가 대기]의 세 op 이 반영 대기 → 그 회차 자동 완료 건너뜀 · 자동 완료 실패 토스트 없음(F2) 경로 무변화 |

### W1 · 중간 · 「담당자 없음」 판정이 DAY 가 모르는 KOS 담당자를 놓쳐 그 담당자를 **덮어쓴다**
- 담당: backend(결정: 코디)
- 자리: `services/board_room_assign.py:147-162` `unassigned`(원천 = `visit_task_staff` role assignee) · 원천 채우는 곳 `emr/sync_tasks.py:417-430` — KOS `assignee_external_ids` 중 **DAY 직원과 연결 안 된 id 는 행을 안 만들고 `skipped` 로 셈**(`if p in staff`)
- 근거: KOS 에 담당자가 있는데 그 직원이 DAY 에 연결돼 있지 않으면(새 직원 · 동기화 전 · 퇴사 등) DAY 는 「담당자 없음」으로 보고 `change-tasks-assignees`(목록 **덮어쓰기**)를 보낸다 → KOS 의 실제 담당자가 시스템 계정으로 바뀐다. 이 경우 KOS 는 담당자가 있어 완료만으로 됐을 것이라 쓰기 자체가 필요 없었다. AGENTS.md 「외부 응답에 없는 값을 다른 칸으로 추정해 채우지 않는다」 취지와도 어긋남(DAY 사본의 부재를 KOS 의 부재로 추정). 「방 배정」 담당자라 영향이 기록용이라는 판단(be 주의)은 코디 몫이지만, 자동 완료는 **아무도 누르지 않은 쓰기**라 KOS 기록을 조용히 바꾼다는 점은 남는다.
- 고칠 방향(둘 중 하나): ⓐ 자동 완료는 같은 일정 회차 transaction 안이라 방금 받은 `schedules`(정규형 · `assignee_external_ids` 원본)가 손에 있다 — `run_schedules` 가 「KOS 담당자가 비어 있는 (방문, sequence)」 집합을 만들어 `complete_isolated` 에 넘기면 DAY 연결 여부와 무관하게 정확(쿼리 0 · migration 0). [귀가 대기]는 그 정보가 없으니 ⓑ 사본에 「연결 안 된 담당자 있음」을 표시하는 값이 필요(칸 추가 = migration) — 또는 [귀가 대기]만 지금대로 두고 기록. 시험 1건: KOS 담당자 = DAY 에 없는 직원 → 자동 완료 = 완료 op 하나.

### W2 · 낮음~중간 · SPEC-003 U-23 「칸 높이」의 ③ 문장과 앱 구현이 글자 그대로는 다르다
- 담당: planner(또는 mobile)
- 자리: `spec-003-mobile-app.md:530` 「③ 카드 = 「시술대기 순」 카드와 같은 고정 높이 + 안쪽 스크롤」 / 앱 `app/lib/ui/board_rooms.dart`(③ = `RoomCard` 그대로 — 앱 판 카드는 고정 높이가 아니라 내용 높이 · 안쪽 스크롤 없음 · mobile 보고 「지시서 「고정 높이면 그대로」」)
- 근거: 앱 시술대기 순 카드는 원래 내용 높이라 「시술대기 순 카드와 같은」 쪽으로 읽으면 앱이 맞고, 「고정 높이 + 안쪽 스크롤」로 읽으면 다르다. ①②④ 최소 높이도 앱은 「판 카드 뼈대(지금 상자 2줄)」 높이로 정했는데, 실제 ③ 높이는 카드마다 다르다(호출 줄 · [귀가 대기] 줄). 사람이 웹 · 앱 스크린샷을 나란히 보면 웹 ③ 은 고정 + 스크롤, 앱 ③ 은 시술 줄만큼 길다.
- 고칠 방향: SPEC-003 U-23 칸 높이 bullet 을 「③ = 앱 판 카드 그대로(앱 시술대기 순과 같음 — 고정 높이 · 안쪽 스크롤 없음) · ①②④ 최소 높이 = 판 카드 기본 모양 높이」로 고치거나, 앱을 웹처럼 고정 + 스크롤로 맞출지 코디 결정.

---

## U1 — 웹 칸 높이

| 볼 것 | 결과 | 근거 |
|---|---|---|
| SPEC-002 U-17(sync-2) 「③ 고정 높이 + 안쪽 스크롤 · ①②④ 최소 = 판 카드 · 한 줄은 가장 긴 칸 · 펼치기 포함 · 접으면 돌아옴 · 머리 띠 같음」 | 같음 | `styles/app.css:136-139` 토큰 `--day-room-h`(시술대기 순 값 그대로) · `:1187` `.day-card--room { height: var(--day-room-h) }` · `:1226-1230` 칸 안 카드 `flex: 1 0 auto; min-height: var(--day-room-h)` · `:504-514` 칸 · 칸 안 flex column(격자 기본 stretch) · `:1415-1420` ③ `.day-card__scroll { contain: size }` · 메모 펼침이면 `contain: none` · 머리 띠 = 같은 `day-card__head`(31px) |
| 펼치기 | 맞음(L4) | `:has(.day-memo.is-open)` — 펼치면 그 카드 · 그 줄이 늘고 접으면 돌아옴 |
| 여러 장 쌓임 | 맞음(실물 자리) | 칸 안 상자 각 최소 판 카드 높이 · 줄 전체가 그 칸 높이로 |
| 시술대기 순 회귀 | 없음 | 방 칸 규칙은 `.day-room-col` 아래만 · `.day-card--room` 값은 토큰으로 바뀌었을 뿐 같은 값 · `test_board_page_rendering.py` 통과 |
| 손 CSS · 토큰 | 맞음 | `app.css` 만 고치고 `day.css` 빌드(fe 재현 검사 통과 보고) · 새 값은 토큰 하나 · 템플릿 `style=` 0 |

## U1 — 앱

- `board_rooms.dart` `_EqualHeightRow`(아이패드 한 줄 = 가장 긴 칸) · `MinCardHeight`(①②④ 최소 = 판 카드 뼈대 높이) · 늘어난 칸은 마지막 상자가 채움 · 머리 높이 같음 — 시험 17개. 규칙 문장과의 차이는 W2.

## U2 — 잔재 확인(되돌림 뒤)

- `backend/day/static/day.js` — `isToastNode` · `day-toast-node` 블록 · 토스트 관찰자의 지움 분기 **없음**. `git diff origin/dev` 의 남은 hunk 4개 = 머리 주석 한 줄(방 칸) · `fetchingVersion` · 다시 받기 판단(fix-1 W3)뿐 — 토스트 줄은 HEAD 와 같음.
- `scripts/frontend/tests/board-room-view.test.mjs` — U2 시험 없음(5건 · 통과).
- `backend/tests/day/web/test_board_room_view_page.py` — `U2` · 숫자 조각 시험 없음.
- `base.html` 무변경. → **잔재 없음.**

---

## LOW

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| L1 | backend | `services/board_room_assign.py:195` docstring | 「대상 방문마다 자동 완료 쓰기 1건」 — 이제 방문당 op 1 ~ 2개(담당자 + 완료) | 「방문마다 조작 하나(op 1 ~ 2)」 |
| L2 | backend | `board_room_assign.py:222-226` | 시스템 계정 직원은 있는데 **KOS id 가 없는** 경우도 `_warn_no_system`(로그 `reason=no_system`) — 원인이 다름(연결 · 기준 정보 동기화 문제) | 같은 1시간 간격으로 `reason=no_system_external_id` 따로 |
| L3 | backend | `services/board_tasks.py:252-266` | [귀가 대기]에서 시스템 KOS id 가 없으면 「방 배정」을 열린 채 두고 `PROCEDURE_DONE` 만 — KOS 카드의 「방 배정 준비중」(이번 일의 원래 불편)이 남고, KOS 가 열린 기타 작업이 있는 방문의 귀가 대기를 받는지 실물 미확인 | e2e 다시 할 때 한 번 확인 · 결과를 SPEC 규칙 17 에 한 줄 |
| L4 | frontend | `styles/app.css:1418-1420` | 메모를 펼치면 `contain: none` 이라 메모만이 아니라 **시술 줄 전체**가 스크롤 없이 펼쳐져 그 줄이 크게 늘어난다(시술대기 순에선 메모가 안쪽 스크롤 안에서 펼쳐짐) — 사용자 「해당 행은 같이 늘어나는거지?」엔 맞지만 늘어나는 양이 예상보다 클 수 있음 | 실물에서 확인 · 메모 높이만큼만 늘리려면 `min-height` 계산 방식으로(코디 판단) |
| L5 | frontend | `styles/app.css:494-495` 주석 | 「칸 높이는 내용대로(같은 줄 칸끼리 늘리지 않음)」 — U1 뒤 반대가 됨 | 주석 고침 |
| L6 | backend | `test_board_room_assign_send.py` | 실제 보내기 시험이 「담당자 없는 완료 = 400」 가짜 업체로 두 op 성공만 본다 — ① 이 400 이면 ② 가 blocked failed · 그 sequence 오늘 다시 안 쌓임(`_failed_today`)을 잇는 시험은 없음 | 한 건: ① 실패 → ② blocked → 다음 회차 0건 |
| L7 | planner | `spec-002` §5 OQ-110 | sync-2 주의 1 · 2 그대로 — ⓑ(완료 때 방 · 배정 시각 그대로)는 e2e-1 로 답이 났는데 열려 있음 · ⓐ 뒷부분(KOS 카드 「방 배정 준비중」 사라짐)은 근거 없이 같이 닫힘 | ⓑ 닫기 · ⓐ 뒷부분은 e2e 다시 할 때 확인 후 닫기 |

## 직원이 실물에서 만날 자리

- W1 그대로면: KOS 에서 「방 배정」 담당자를 넣어 둔 방문인데 그 직원이 DAY 에 없으면, 시술 대기가 되는 순간 KOS 의 그 담당자가 시스템 계정으로 바뀌어 있다(아무도 누르지 않음).
- 웹 방별 순: 한 칸에 여러 명이 쌓이면 그 줄 전체가 그 높이(예: 4장 ≈ 1,600px)로 늘어나 옆 칸 ①(「방이 비었어요」)이 화면 몇 개 높이의 빈 상자가 된다(규칙대로) · 메모를 펼치면 그 줄이 크게 늘어남(L4).
- 웹 ③ 고정 + 스크롤 / 앱 ③ 내용 높이 — 나란히 보면 다름(W2).
- e2e 다시 할 때: 오늘 failed 가 난 시드 sequence(서서연 seq1 · 박선호 seq7)는 오늘 다시 안 쌓임(규칙 41 ③ — 정상) · 새 시드 필요.

## 참고

- L17(밑줄 함수 외부 import) · 앱 `board_messages_contract_test` — 그대로.
