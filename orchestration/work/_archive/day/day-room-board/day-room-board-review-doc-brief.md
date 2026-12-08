# [reviewer_doc] 스펙 개정 검수 r1 — 시술 현황 「방별 순」 방 칸 + 「방 배정」 자동 완료 · 충돌 검토

너는 **day `reviewer_doc` 워커**다. 앞 맥락이 없다 — 이 브리프와 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec` (planner 가 미커밋 변경을 남겨 둠 — **읽기만**)
base 브랜치: `origin/main` → 최종 PR 대상 `main`

## 1. SSOT — 먼저 읽을 것

- 검수 대상 = 워크트리 미커밋 diff(`git diff origin/main -- products/day/`): `20-spec/spec-002-procedure-board.md`(개정 ㉚ · U-17 · 규칙 40 · 41 · §4 충돌 표 X1~X16 · OQ-99~108) · `spec-003-mobile-app.md`(개정 ㉑ · U-23 · D-7 · OQ-A63~A66) · `log.md`.
- 발주 내역(계약 기준 · 사용자 결정): `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/day-room-board-spec-brief.md` §2 · §3 · §7.
- planner 보고: `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/spec-r1-report.md` — 특히 「미결 · 주의점」 1~10.
- 코드(읽기 전용 · `origin/dev` = `de0d0dab`): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` · 루트 `AGENTS.md`.

기대는 개념: 해당 없음.

## 2. 배경

현장 두 불편 — ① KOS 카드에 「시술 진행중 + 방 배정 준비중」이 같이 뜸 → 시술 대기 진입 때 「방 배정」 완료 · 귀가 대기 때 취소 → 완료 ② 「방별 순」 탭을 방 칸(빈 방 · 시술 대기 이전 카드 · 지금 카드)으로. 사용자가 「방 옮기기 · 점유 이동과 충돌이 없는지」 검토를 명시적으로 요구했다. 이 스펙으로 바로 구현(be · fe · 앱) → dev 배포가 나간다.

## 3. 계약

해당 없음(스펙 검수).

## 4. 먼저 읽을 핵심 파일 (코드 사실 대조용)

- `backend/day/services/board_tasks.py` — `home` · `CancelRoomTasksWriteData` · 방 옮기기 · 점유 이동 · 복귀하기 · hold
- `backend/day/emr/sync_tasks.py` — `is_room_assign` · `card_room_of` · 점유 계산(`room_assigns` 가 canceled 만 빼는지 — X6)
- `backend/day/emr/kos/writes.py` · `backend/day/emr/outbox_*.py` — `change-tasks-complete` · 토큰(`outbox_delivery.staff_token`) · pending/failed 연쇄(OQ-99 · 100)
- `backend/day/services/reservation_care_writes.py` — `OPEN_TASK`(X12 · OQ-108)
- `backend/day/policies/board_rules.py` · `services/board_listing.py` · `routers/board.py` — `is_card` · `BOARD_STEPS` · `sort=room` · 판 `version`
- `backend/day/policies/reservation_inhouse.py` `STAGES` · `styles/app.css` 토큰 · `templates/ui.html` `empty_state`
- `app/lib/` — 앱 판(정렬 탭 유무)

## 5. allowed_paths

- 리포 파일 수정 · 생성 금지. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-doc-r1-report.md`

## 6. 검수 항목

1. 브리프 §3 A1~A4 · B1~B8 · OQ 2건 · C 가 빠짐없이 들어갔나 · 사용자 결정 · §7 제약(화면 문구 발명 · 다른 탭 변경 · 추측 KOS 명령 · 환경 분기)을 어긴 곳이 없나.
2. **C 충돌 표 X1~X16** — 각 행의 「지금 동작」이 코드 사실(파일:줄)과 맞나 · 빠진 충돌이 없나(예: 자동 완료 쓰기와 직원의 방 옮기기 / 점유 이동 / 복귀하기가 같은 방문 쓰기 큐에서 순서가 엇갈릴 때 · 완료된 「방 배정」에 `change-tasks-room` · 동기화 두 회차 · API 와 동기화 동시 실행 때 완료 쓰기가 두 번 생기지 않는 보장).
3. planner 주의점 1~6 각각 — 코드 사실로 맞나 · 기본값이 추측으로 사실을 확정하지 않나 · 사용자 결정이 필요한 것(OQ-99 토큰 · OQ-105 · OQ-108 범위)을 정확히 「열림」으로 두었나.
4. 구현자가 이 스펙만 보고 **한 가지로** 짤 수 있나 — 규칙 40 트리거(동기화 단계 변화 판정 · DAY 경로) · 대상 · 반영 대기 · 늦은 관측 · 규칙 41 방 칸 분기 · `roomView` 모양 · 경과 시간 원천(`visit_flow_log`) · 웹 · 앱 같은 데이터.
5. 웹 · 앱 같은 분기 — SPEC-002 U-17 과 SPEC-003 U-23 가 같은 데이터 · 같은 분기인가.
6. OQ 마다 기본값이 있고 착수를 막지 않나.
7. `python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0.

## 7. 범위 제약

- 고치지 마라 — 지적만. 사용자 결정을 뒤집자고 하지 마라(문제라면 「위험」으로 적고 근거).
- 코드 레포 · 스펙 레포 수정 금지. 커밋 · push 금지.

## 8. 검증 · 판정

리포트 = 판정 PASS / WARN / FAIL + 지적마다 [ID · 심각도 · 파일:줄 · 근거(코드 파일:줄 또는 브리프 줄) · 고칠 방향]. FAIL = 구현이 틀리게 나갈 지적이 하나라도 있을 때. 사용자 결정이 필요한 것은 따로 「사용자 결정」 절에.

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
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_968eb194-bdff-4189-b9a1-1b5c41fdabae --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
