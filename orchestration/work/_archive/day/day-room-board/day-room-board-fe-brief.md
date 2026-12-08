# [frontend] #290 — 웹 방별 순 방 칸 ①~④

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

backend 가 #289 를 끝낸 뒤 발주된다 — backend 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/backend-impl-r1-report.md` 의 웹 컨텍스트 `roomView` 변수 이름을 받아 쓴다. app 워커가 `app/` 에서 병렬일 수 있다 — 건드리지 마라.

## 1. SSOT — 먼저 읽을 것

너는 앞 맥락이 없다 — 아래 파일이 전부다.

- Delivery Issue: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/290 (`gh issue view 290 -R MediSolveAIDev/CENTURION_DAY` — Acceptance · 범위)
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

### 코디 추가 (backend 완료 뒤 · 2026-11-25)
- 웹 렌더 컨텍스트 = **`snapshot.roomView`**(`board_context(rules)` 의 `snapshot` 안 · `sort` 없으면 키 없음 · 컨텍스트 `sort` 는 이미 있음). backend 리포트 `backend-impl-r1-report.md` §「웹 컨텍스트」.
- backend 가 `sorted_cards`(sort=room) = 방 목록 순으로 이미 바꿨다 — 템플릿에서 다시 정렬하지 마라.
- 이 워크트리에 `scripts/frontend/node_modules` 가 없다 — CSS 를 다시 빌드해야 하면 거기서 `npm ci` 1회(레포 관례 확인) 후 빌드. 빌드 산출 CSS 는 커밋 대상(레포 관례).
- mobile(`app/`) 은 끝났다 — 앱 모양(`app/lib/ui/board_rooms.dart`)과 웹이 같아야 한다(간격 · 점 8px · 빈 상태 compact 최소 160). 다르게 갈 이유가 있으면 보고.

## 4. 먼저 읽을 핵심 파일

- `backend/day/templates/partials/board_main.html` · `board_parts.html` · `backend/day/templates/ui.html`(`empty_state` · `elapsed`) · `backend/day/styles/app.css`(`--day-st-reception` · `--day-st-consult-wait` · `--day-st-consult`)
- 웹 판 라우터(`backend/day/routers/board.py`) · 정렬 탭 · 방별 순 손잡이 없음 처리
- 예약 현황 원내 현황 단계 점 표시(같은 모양 본)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/routers/ (api/ 제외) · backend/day/templates/ · backend/day/static/ · backend/day/styles/ 중 브리프가 지정한 곳`
- `backend/tests/day/ 의 화면 테스트`

## 6. 구현 단계

1. 방별 순일 때 방 칸 목록 — ① `empty_state`(empty-inbox · compact) + 「방이 비었어요」 ② 지금 카드 머리 · 고객 부분 그대로 + `● {label} · {경과}`(점 색 토큰 · 경과 = 판 기존 모양) · 버튼 · 메모 · 시술 목록 · 마취 칩 없음 · 방 옮기기 막음 ③ 지금 카드 그대로 ④ 「{toRoom.title} 시술 중에서 이동 진행중입니다」 글자만.
2. 쌓기 순서 = 서버 순서 · ④ 만이면 ① 안 그림.
3. HX 갱신 · SSE 로 방별 순 유지.
4. 화면 테스트(TestClient) — ①~④ · 쌓임 · 시술대기 순 회귀 없음.

## 7. 범위 제약 — 하지 말 것

- 서버 로직(`roomView` 만드는 곳 · 서비스 · 정책) 금지 — 필요하면 질문. `app/` 금지.
- 커밋 · push · PR 금지. 사용자 포트 · 프로세스(로컬 11140 스택 포함)를 건드리지 않는다.
- 화면 문구 지어 넣지 않기(§3 글자만).

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

- 리포트 전문을 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/frontend-impl-r1-report.md` 에 써라(이 파일만 예외로 쓴다).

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
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
