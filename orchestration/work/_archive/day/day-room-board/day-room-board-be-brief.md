# [backend] #289 — 「방 배정」 자동 완료 · 방 옮기기 목록 · 예약 상세 판정 · roomView

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

이 워크트리를 **app(mobile) 워커가 병렬로** 쓴다(`app/` 만). frontend 는 너 다음. base `origin/dev` `de0d0dab` — HEAD 확인 후 시작.

## 1. SSOT — 먼저 읽을 것

너는 앞 맥락이 없다 — 아래 파일이 전부다.

- Delivery Issue: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/289 (`gh issue view 289 -R MediSolveAIDev/CENTURION_DAY` — Acceptance · 범위)
- `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec/products/day/20-spec/spec-002-procedure-board.md` — **개정 ㉛ · 규칙 41 · 42 · U-15 · U-17 · §4 충돌 표 X1 ~ X19 · OQ-108 ~ 118** ← 계약 SoT. **여기 없는 건 발명하지 마라.**
- `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec/products/day/20-spec/spec-003-mobile-app.md` 개정 ㉑ · U-23 · D-7 · OQ-A63 ~ A66 · `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec/products/day/20-spec/spec-001-login-session.md` 개정 ⑭(규칙 4 예외) · `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec/products/day/20-spec/spec-007-reservation-detail.md` 고침 5
- Delivery 보고(WP 표 · BE ↔ 웹 · 앱 계약): `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/delivery-1-report.md`
- 스펙 검수(구현이 빠지기 쉬운 자리): `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-doc-r1-report.md` · `review-doc-r2-report.md` · `review-doc-r3-report.md`
- 코드 레포 루트 `AGENTS.md`


기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

현장(명동점) 두 불편: ① KOS 카드에 「시술 진행중 + 방 배정 준비중」이 같이 뜸 → 시술 대기 진입 때 KOS 「방 배정」 자동 완료 · [귀가 대기] 때 취소 → 완료 ② 「방별 순」 탭을 방 칸(① 빈 방 · ② 시술 대기 이전 · ③ 지금 카드 · ④ 점유로 잡아 둔 방)으로. 사용자 결정(2026-11-25): 자동 완료 토큰 = 병원 시스템 계정(op 출처 기준) · 상담 대기 · 상담 진행 방도 방 옮기기 목록 「배정됨」(OQ-51 닫음) · ④ 글자 「{옮겨 간 방 이름} 시술 중에서 이동 진행중입니다」 · 예약 상세 「방 배정 있음」 · 관리실 「사용 중」 = 취소 아님 + 방 옮기기 목록과 같은 단계만.
**작은 지적도 전부 고친다**(사용자) — 검수에서 나올 것을 미리 막아라.

## 3. 계약 (BE ↔ 웹 · 앱 — 세 Issue 에 같은 글 · 이름 고정)

- 서버는 `sort=room` 일 때만 스냅샷에 `roomView` 를 싣는다 — 웹 `GET /board?sort=room` 렌더 · `GET /api/board?sort=room` · 스트림 `GET /api/board/stream?sort=room` 의 `event: board` 가 **같은 객체**. `sort` 없으면 칸 없음(지금 앱 · 웹 그대로).
- `roomView: [{ room: {id, title}, items: [ {kind:"card", visitId} | {kind:"pre", visitId, customer:{name, phoneticName, gender, birthDate, nationality, isNew}, paymentRequired, stage:{key:"reception"|"consultation_waiting"|"consultation", label}, since} | {kind:"hold", visitId, toRoom:{id, title}} ] }]`
- 순서: 방 = `room.sort_order` → title → id(지운 방에 앉은 방문 있으면 그 칸 맨 뒤) · items = card(시술대기 순) → pre(consultation → consultation_waiting → reception · since · visitId) → hold(잡은 카드 시술대기 순) · `items: []` = 빈 방 · hold 만이면 「방이 비었어요」 안 그림.
- `card` 내용 = 같은 스냅샷 `cards[]` · `stage.label` = STAGES 글자 · `since` = ISO8601 또는 null · 화면 글자(「방이 비었어요」 · 「● {label} · {경과}」 · 「{toRoom.title} 시술 중에서 이동 진행중입니다」)는 웹 · 앱이 짓는다. 다른 글자 금지.

## 4. 먼저 읽을 핵심 파일

- `backend/day/services/emr_sync.py:262-309` — 회차 transaction 순서(apply_schedules → kos_calls.apply → outbox.confirm → follow_room_assign → commit) · 규칙 41 판정 자리 = follow_room_assign 뒤 commit 직전
- `backend/day/services/board_tasks.py:222-260` `home` · `home_intents` `CancelRoomTasksWriteData` → 완료
- `backend/day/emr/kos/writes.py`(맨 위 표 :22 · `change-tasks-complete` :74 · :180) · `emr/outbox_delivery.py:40-75 · 187-198`(`staff_token` · 토큰 대기) · `emr/outbox_rules.py` · `emr/outbox_persistence.py:286-298` · `bootstrap/kos_tokens.py` `RedisSystemTokenStore`
- `backend/day/emr/sync_tasks.py` · `sync_schedules.py:329 · 402-409` · `services/board_transactions.py:70-109 · 349-359`(방문 잠금 · `_system_staff`)
- `backend/day/policies/board_rule_values.py:32` `ROOM_TAKEN_STEPS` · `policies/board_rules.py:520-620`(hold_room · room_takers · move_plan) · `presentation/board.py:76`
- `backend/day/services/reservation_care_writes.py:78 · 388-392`(`OPEN_TASK`) · `queries/reservation_treatments.py:102-130`(관리실 「사용 중」)
- `backend/day/queries/board.py:101-122`(flow_log 범위) · `services/board_listing.py` · `routers/api/board.py:88` · 스트림 라우터 · `policies/reservation_inhouse.py` `STAGES`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/ (frontend 몫 — backend/day/routers/(api 제외) · templates/ · static/ · styles/ — 제외) 중 브리프가 지정한 곳`
- `pyproject.toml · uv.lock (의존성 추가가 브리프에 있을 때만)`
- `deploy/ · scripts/ (브리프가 지정할 때만)`

## 6. 구현 단계

1. 규칙 41 — 자동 완료 판정 · 쌓기(방문 잠금 안 · 사본 done · event_log) · 건너뜀(반영 대기 · done/canceled · 오늘 실패) · 늦은 관측(OQ-116 기본값) · DAY 경로(시술 대기로 옮기는 DAY 조작이 있으면 같게).
2. 쓰기 큐 시스템 토큰 분기 = **op 출처**(자동 완료 op 만) · 401 → SPEC-001 규칙 9 ⓑ.
3. [귀가 대기] 취소 → 완료 · `writes.py` 맨 위 표.
4. `ROOM_TAKEN_STEPS` 에 상담 대기 · 상담 진행 · 귀가 대기 점유 안 셈(OQ-111).
5. SPEC-007 고침 5 — `OPEN_TASK` 두 곳 · 관리실 「사용 중」 방문 단계 거름.
6. 규칙 42 서버 — `roomView`(§3 모양 그대로) 만드는 곳(presentation) · flow_log 범위 넓힘 · `sort=room` 을 `GET /board`(웹 렌더 컨텍스트에 실을 값만 — 템플릿은 frontend) · `GET /api/board` · 스트림에.
7. 시험 — Issue Acceptance A1 ~ A8 각각 + 스펙 W1 인수 조건(연쇄 ①② 쌓은 회차엔 자동 완료 안 쌓음) + X 표 충돌 행 중 코드로 지킬 것.

## 7. 범위 제약 — 하지 말 것

- 템플릿 · CSS · JS · 웹 라우터 화면 부분은 frontend 몫 — 손대지 마라(`roomView` 를 웹 컨텍스트에 넣는 데까지만).
- `app/` 금지.
- 새 KOS 명령 · migration 금지(필요하면 멈추고 질문).
- 커밋 · push · PR 금지. 사용자 포트 · 프로세스(로컬 11140 스택 포함)를 건드리지 않는다.
- 화면 문구 지어 넣지 않기(§3 글자만).

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 보고에 Acceptance A1 ~ A8 → 테스트 이름 표 · 웹 컨텍스트에 실은 `roomView` 변수 이름(frontend 가 받음).
- 리포트 전문을 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/backend-impl-r1-report.md` 에 써라(이 파일만 예외로 쓴다).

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
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
