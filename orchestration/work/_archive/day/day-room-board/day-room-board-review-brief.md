# [reviewer] 코드 검수 r1 — #289 BE · #290 웹 · #291 앱 (방별 순 · 「방 배정」 자동 완료)
# [reviewer] <한 줄 제목>

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

워크트리 미커밋 변경 전체(`git diff origin/dev` + untracked)가 대상 — **읽기만**. 세 워커는 끝났다(지금 아무도 안 쓴다).

## 1. SSOT — 먼저 읽을 것

너는 앞 맥락이 없다 — 아래가 전부다.

- 계약: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec/products/day/20-spec/spec-002-procedure-board.md`(개정 ㉛ · 규칙 41 · 42 · U-15 · U-17 · X1 ~ X19 · OQ-108 ~ 118) · `spec-003-mobile-app.md`(㉑ · U-23 · D-7 · OQ-A63 ~ A66) · `spec-001-login-session.md`(⑭) · `spec-007-reservation-detail.md`(고침 5)
- Delivery Issue: CENTURION_DAY #289 · #290 · #291(`gh issue view <n> -R MediSolveAIDev/CENTURION_DAY` — Acceptance) · BE ↔ 웹 · 앱 계약 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/delivery-1-report.md` §「BE ↔ 웹 · 앱 계약」
- 워커 보고: `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/backend-impl-r1-report.md` · `frontend-impl-r1-report.md` · `mobile-impl-r1-report.md`(각 「이슈 · 코디가 확인할 것」을 하나씩 판정)
- 스펙 검수(빠지기 쉬운 자리): `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-doc-r1-report.md` · `r2` · `r3`
- 코드 레포 루트 `AGENTS.md`

기대는 개념: 해당 없음.

## 2. 배경

현장 불편 둘 — KOS 카드 「시술 진행중 + 방 배정 준비중」 → 시술 대기 진입 때 「방 배정」 자동 완료(시스템 계정 토큰 · op 출처) · [귀가 대기] 취소 → 완료 / 「방별 순」 = 방 칸 ①~④(웹 · 앱 같게). 사용자가 **방 옮기기 · 점유 이동 · 복귀하기 · hold 와 충돌**을 특히 걱정했다. **사용자 지시: 작은 지적도 전부 고친다** — 크기 상관없이 다 적어라(심각도는 매기되 「사소해서 생략」 금지).

## 3. 계약

`delivery-1-report.md` 의 roomView 계약 — 서버 · 웹 · 앱이 같은 이름 · 모양 · 순서인지 세 곳 대조.

## 4. 볼 곳

- BE: `services/board_room_assign.py`(새) · `services/emr_sync.py` 자리 · `emr/outbox_delivery.py` 시스템 토큰 분기 · `services/board_tasks.py` home · `policies/board_rule_values.py` · `board_rules.py` · `presentation/board_room_view.py` · `queries/board.py` · `queries/reservation_treatments.py` · `services/reservation_care_writes.py` · `schemas/board_responses.py`(700줄 · from_internal 축소 — 이슈 1) · `routers/api/board.py` · `services/stream_sessions.py`
- 웹: `templates/partials/board_main.html` · `board_parts.html` · `ui.html` · `static/day.js`(조작 뒤 방 칸 다시 받기 — frontend 이슈 1) · `styles/app.css` · `static/day.css` · `routers/kit_board.py` · `tests/architecture/test_screen_copy.py`(allowed 밖 — 이슈 2)
- 앱: `app/lib/model/board.dart` · `data/board_stream.dart` · `state/board_controller.dart` · `ui/board_rooms.dart` · `ui/board_screen.dart` · `ui/theme.dart` · `core/copy.dart` · 시험

## 5. allowed_paths

- 리포 파일 수정 · 생성 금지. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-code-r1-report.md`

## 6. 검수 항목

1. 계약 대조 — 규칙 41(대상 · 자리 · 건너뜀 · 잠금 · 사본 done · event_log · 늦은 관측 · DAY 경로) · 규칙 42 · U-17 ①~④ · U-23 · SPEC-001 ⑭ 예외 범위(자동 완료 op 만 · 다른 쓰기로 번지지 않나) · SPEC-007 고침 5(방문 단계 거름).
2. **충돌 표 X1 ~ X19 를 코드로 하나씩** — 특히 자동 완료와 방 옮기기 · 점유 이동 연쇄 · 복귀하기(완료된 「방 배정」 삭제) · hold · 시작 취소 · 귀가 대기 취소가 같은 방문 쓰기 큐에서 엇갈릴 때 · 동시 실행 두 번 쓰기.
3. 시스템 토큰 경로 — 401 재시도 · 토큰 못 받음 · 세션 끝내기 안 함 · 로그 · 비밀값 출력 없음.
4. 웹 · 앱 같은 모양(글자 · 점 · 간격 · 빈 상태 · 쌓기 순서 · 탭 · 칩 숨김) · 새 글자 발명 없음 · `day.js` 재요청이 SSE · 창 열림 미루기와 부딪히지 않나 · 시술대기 순 회귀.
5. 시험 — Acceptance 각각이 실제로 시험으로 지켜지나 · 시험이 구현을 따라 쓴 것(동어반복)인지.
6. 「사용자가 실물에서 만날 자리」 — 막히진 않지만 사람 눈에 이상해 보일 곳을 따로 모아라.
7. 아키텍처 규약(`AGENTS.md`) · 파일 크기 · Taut · 인라인 스크립트 · 손 CSS.

## 7. 범위 제약

- 고치지 마라 — 지적만. 커밋 · push 금지. 사용자 포트 · 프로세스(11140 스택) 건드리지 마라. 시험 실행은 `./scripts/test.sh`(격리 인프라)만.

## 8. 검증 · 판정

리포트 = 판정 PASS / WARN / FAIL + 지적마다 [ID · 심각도 · 파일:줄 · 근거(SPEC 절 · 코드) · 고칠 방향 · 담당(backend/frontend/mobile)]. FAIL = 계약 위반 · 데이터 · KOS 쓰기가 틀리게 나갈 것.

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
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
