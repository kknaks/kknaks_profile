# [planner] 시술 현황 「방별 순」 탭 개편 + 방 배정 자동 완료 — 스펙 개정

너는 **day `planner` 워커**다. 너는 앞 맥락이 없다 — 이 브리프와 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

이 워크트리는 너 혼자 쓴다. 코드 레포는 **읽기만**: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board`(`origin/dev` = `de0d0dab`). 코드 레포 루트 `AGENTS.md` 를 먼저 읽어라.

## 1. SSOT — 먼저 읽을 것

- `products/day/20-spec/spec-002-procedure-board.md` — 시술 현황 판 본체. 특히 개정 ㉑ ② 정렬 탭(규칙 36 · 「빈 방 표시는 다음 스펙」) · 개정 ㉓ ③ 탭 이름 · 규칙 3(「방 배정」 = `is_room_assign`) · 카드 방 · 점유 이동 · 복귀하기 · hold · `ROOM_TAKEN_STEPS` · §5 OQ-51(상담 단계 미결) · [귀가 대기] 의 「방 배정 취소」 KOS 쓰기 · KOS 쓰기 표 · 동기화 칸 표.
- `products/day/20-spec/spec-003-mobile-app.md` — 직원 앱(Flutter `app/`) 시술 현황. 앱에 정렬 탭 · 방별 순이 있는지부터 확인.
- `products/day/20-spec/spec-006-reservation-board.md` — 원내 현황 단계(접수 · 상담 대기 · 상담 진행) · 색.
- `products/day/20-spec/spec-000-data-model.md` — `visit_task.is_room_assign` · `visit_flow_log` · 방 · 점유.
- 기획 원천 `products/day/00-baseline/planning/` 의 시술 현황 · 방 관련 절(있으면).

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

현장(명동점) 두 불편을 고친다. 사용자 2026-11-25 지시 · 결정이 정본이다.

1. **KOS 카드에 「시술 진행중 + 방 배정 준비중」이 같이 뜬다.** 지금 DAY 는 「방 배정」(KOS 기타 작업 · 방 점유용)을 **귀가 대기 때 취소**로만 정리한다(코드 `backend/day/services/board_tasks.py` `home` → `CancelRoomTasksWriteData`). 그래서 시술하는 내내 KOS 에 「방 배정 준비중」이 남는다.
2. **「방별 순」 탭이 방 기준으로 안 보인다.** 지금 방별 순 = 카드를 방 이름 순으로 줄 세울 뿐 · 빈 방은 안 보이고 · 시술 대기 이전 고객(방은 있는데 아직 상담 중)은 어떻게 보이는지 정해진 게 없다.

## 3. 정해진 것 — 스펙에 그대로 반영 (되묻지 마라)

각 줄에 근거 「사용자 2026-11-25」를 단다.

**A. 「방 배정」 자동 완료** (지금 = 귀가 대기 때 「취소」)
1. 고객(방문)이 **시술 대기(`procedure_waiting`)로 넘어올 때** 그 방문의 KOS 「방 배정」 작업(`is_room_assign` = 연결 설정의 방 배정 기타 작업 id)을 **완료**로 쓴다(KOS 쓰기 큐 · outbox). 시술 대기 진입은 주로 KOS 에서 일어난다 → **동기화가 단계 변화를 보고** DAY 가 KOS 쓰기. DAY 에서 시술 대기로 옮기는 경로가 있으면 그 경로도 같게.
2. **귀가 대기 때** 아직 남은 「방 배정」도 **취소 → 완료**로 바꾼다(`home` 의 `CancelRoomTasksWriteData` 자리).
3. 이유(현장): KOS 카드에 「시술 진행중 + 방 배정 준비중」이 같이 떠서 불편.
4. 너가 코드 사실 위에서 정하고 근거를 적을 것: 완료 쓰기 KOS 명령(기존 작업 완료 쓰기 명령이 있는지 `backend/day/emr/kos/writes.py` 확인 · 없으면 OQ) · 메아리(완료가 동기화로 돌아올 때 판 · 점유에 무슨 일이 생기는지) · 여러 번 쓰기 막기(이미 완료 · 취소된 방 배정) · 늦은 관측(배포 직후 이미 시술 대기 이후인 방문 다수 — 한꺼번에 쓰는지, 오늘 것만인지 기본값) · 실패 · 재시도.

**B. 시술 현황 「방별 순」 탭** (웹 · 앱 같게)
1. 방 순서 = 방 목록 순(A_룸1 부터) · 끌기 없음(지금도 방별 순이면 손잡이 없음).
2. ① **빈 방** = 방 칸은 보이고, 안은 기존 `ui.html` `empty_state`(아이콘 `empty-inbox`) + 글자 「방이 비었어요」.
3. ② **시술 대기 이전**(접수 · 상담 대기 · 상담 진행 · 방 있음) = 지금 카드의 **머리(방 이름) · 고객 부분(이름 · 배지 · 나이 | 국적) 그대로** + 그 아래 한 줄 **`● 단계 이름 · 경과 시간`**.
   - 단계 이름 = 예약 현황 원내 현황 `backend/day/policies/reservation_inhouse.py` `STAGES`(접수 · 상담 대기 · 상담 진행)
   - 점 색 = `backend/day/styles/app.css` `--day-st-reception` · `--day-st-consult-wait` · `--day-st-consult`
   - 경과 시간 = **지금 단계로 바뀐 때부터**(`visit_flow_log`) · 표시 모양 = DAY 판의 기존 경과 시간 그대로
   - 오더 메모 · 시술 목록 · 아래 버튼 **없음** · 마취 칩 안 보임 · 방 옮기기 막음(기본값 — §3 C 충돌 검토에서 다르게 나오면 OQ 로 올리고 코디에게 보고)
4. ③ **시술 대기 · 진행** = 지금 카드 그대로.
5. 「방 배정」 줄은 어디에도 안 보인다(지금 이미 안 보이면 「그대로」라고만 적는다).
6. 앱(`app/`)도 같은 데이터 · 같은 분기(웹 · 앱 같게 — 기존 관례). 앱에 방별 순이 아직 없으면 SPEC-003 에 무엇을 더해야 같아지는지 적어라.
7. 다른 탭(확인 필요 · 수락 대기 · 시술 완료)은 그대로.
8. 「시술대기 순」 탭은 그대로(②는 시술대기 순에 안 나타남 — 지금 판 대상 규칙 그대로인지 확인해 적어라).

**OQ + 기본값으로 둘 것**
- ② 카드가 한 방에 둘 이상 · ②와 ③이 한 방에 같이 · ③ 둘 이상 → 기본 = 같은 방 칸에 위아래 쌓기(순서 기본값은 네가 정하고 근거).
- 방 하나에 걸친 방문이 아니라 방 없는 시술 대기 이전 고객 → 방별 순에 안 보임(기본값 · 지금 규칙 확인).

**C. 방 옮기기 · 점유 이동과의 충돌 검토 — 반드시 표로** (사용자 지시 「방이동할때 점유 이동 할때랑 충돌이 없는지도 검토가 필요해」)

코드 · 스펙 사실 위에서 아래를 각각 행으로 두고 「지금 동작 / 이번 변경 뒤 / 충돌 여부 / 처리(기본값)」를 적어라.
- 방 옮기기(카드 방 변경) · 점유 이동(「방 배정」 작업의 방 옮기기) · 복귀하기 · hold · `ROOM_TAKEN_STEPS`(점유로 치는 단계) · OQ-51(상담 단계 점유 미결)
- A 「방 배정 완료」 뒤에 방 옮기기 · 점유 이동이 무엇을 바꾸는가(완료된 방 배정을 옮기는지 · 카드 방은 무엇이 정하는지 `sync_tasks.py` `card_room_of`)
- 시술 대기 → 이전 단계로 되돌리기(개정 ㉒ 「이전 단계 되돌리기」) · 귀가 대기 취소(규칙 35) 뒤 방 배정 상태
- B ② 카드에서 방 옮기기를 막는 것이 기존 점유 이동 흐름과 부딪히는지
- 방별 순 칸을 정하는 「방」이 카드 방인지 방 배정 방인지 — 두 값이 다를 때

## 4. 먼저 읽을 핵심 파일 (코드 · 읽기 전용)

- `backend/day/services/board_tasks.py` — `home`(l.222~) `CancelRoomTasksWriteData` · 방 옮기기 · 점유 이동 · 복귀하기.
- `backend/day/emr/sync_tasks.py` — `is_room_assign` · `card_room_of`(l.147~196) · 방 · 점유 동기화.
- `backend/day/emr/kos/writes.py` · `backend/day/emr/outbox_*.py` — KOS 쓰기 명령 · `room_assign_added` · 반영 대기.
- `backend/day/policies/board_rules.py` · `backend/day/services/board_listing.py` · `backend/day/routers/board.py` — 탭 · `sort=room` · 판 대상.
- `backend/day/templates/partials/board_main.html` · `board_parts.html` · `backend/day/templates/ui.html`(`empty_state`) · `backend/day/styles/app.css`.
- `backend/day/policies/reservation_inhouse.py` — `STAGES`.
- `app/lib/` — 앱 시술 현황(판 · 정렬 탭 유무).
- `backend/day/routers/kit_board.py` — 판 시연 데이터(방 배정 · 점유 이동 예시).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 할 일

1. SPEC-002 개정(A · B · C) — 개정 번호는 기존 관례 다음. 화면 구성 · User Scenario · 규칙 · KOS 쓰기 표 · 동기화 표 해당 줄. 옛 문장은 취소선(관례).
2. C 충돌 검토 표를 SPEC-002 개정 안에 둔다(별 문서 금지).
3. SPEC-003 개정(앱 B) — 필요한 만큼.
4. SPEC-000 은 칸 · 테이블이 늘 때만(가능하면 없이).
5. `products/day/log.md` 에 한 줄씩(기존 형식).
6. OQ — 각 OQ 에 기본값. 번호는 기존 다음.
7. 30-work WP · Delivery 는 **이번엔 쓰지 마라**(검수 뒤 따로 발주).

## 7. 범위 제약 — 하지 말 것

- 화면 문구 지어 넣지 않기 — 정해진 글자는 「방이 비었어요」 · STAGES 단계 이름뿐. 다른 글자가 필요하면 OQ.
- 다른 탭 · 「시술대기 순」 동작 바꾸지 않기.
- 새 KOS 명령 · 경로를 추측으로 만들지 않기(코드 · HAR 근거 없으면 OQ).
- 환경 이름 분기 금지.
- 코드 레포 수정 금지. 커밋 · push · PR 금지.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 보고 본문에 §3 A1~A4 · B1~B8 · C 각 행이 어느 문서 어느 절에 들어갔는지 표로. 리포트 전문은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/spec-r1-report.md` 에 써라(이 파일만 예외로 쓴다).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_968eb194-bdff-4189-b9a1-1b5c41fdabae --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
