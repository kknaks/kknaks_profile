# [reviewer] 코드 검수 — 방 배정 hold 걷어내기 (Delivery CENTURION_DAY#361 · 미커밋 변경)

너는 **day `reviewer` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서와 레포 `AGENTS.md` 를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

검수 대상: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` 의 **미커밋 변경**(`git diff` + 새 파일 `backend/tests/day/board/test_board_room_assign_no_create.py`) · base `7d00fdd5`(origin/dev). **읽기만.**

## 1. SSOT

- 계약: `gh issue view 361 -R MediSolveAIDev/CENTURION_DAY`(범위 · 걷어낼 것 · 남길 것 · R1 ~ R4)
- SPEC(draft #990 · 읽기만 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec`): `spec-002` 개정 ㊹ · 규칙 12 · 17 · 28 · 41 · X41 · X42 · `spec-000` ㉑ · `spec-001` ⑳
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ① §1-3 · §1-4(엉킨 지점) · backend 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/be-1-report.md`
- 결정표 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2(취소선 = 취소 · **점유 판정 그대로**)
- 원래 모양 `git show 03262824:<경로>` · hold 커밋 `639801ef`

기대는 개념: 해당 없음.

## 2. 볼 것

1. 규칙 41 = 갈래 하나(시술 다 끝났어도 완료) · [종료] = `change-tasks-complete` 한 행 · 시술 완료 뒤 「방 배정」 만들기 경로 0(DAY · 동기화 · 소켓 · outbox 연쇄 전부).
2. **남길 것이 살아 있나**: `_enqueue` 와 `outbox_wake.note`(소켓 #347 즉시 발송) · `follow_room_assign` 의 note · `kos_assigned` 교집합 · `room_moves` · `ROOM_ASSIGN_ORIGIN_EVENTS` 原 두 값 · 같은 import 줄의 뒤 작업 이름 · #329 뒤 dev 커밋(#336 · #337 · #345 ~ #350 등)이 같은 파일에 넣은 것이 지워지지 않았나 — `git diff 7d00fdd5 -- <파일>` 의 삭제 줄을 #329 hunk 와 대조.
3. 점유 판정 무변경(`ROOM_TAKEN_STEPS` · `hold_room` · `reservation_treatments` · 원내 현황 · 그 시험) · 상담 단계 만들기(C2) 무변경.
4. 시험: X19 되살림 · 새 no_create 시험이 「만들기 0」을 실제로 막나(만들기가 돌아오면 깨지나) · 지운 시험 중 hold 와 무관한 단언이 같이 사라지지 않았나.
5. 「조용히 통과하는 자리」: 배포 순간 큐에 남은 `auto_hold` 행(`SYSTEM_ORIGIN_EVENTS` 에서 빠짐) 판정 경로 · 남은 hold 「방 배정」(X41) · 회차 요약 로그 키 변경.
6. 끝에 **「직원이 실물에서 만날 자리」** 목록.

## 5. allowed_paths

- read-only · 리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/review-1-report.md` · 시험은 돌려도 된다(`./scripts/test.sh` · 바뀐 파일 시험만 · 사용자 포트 · 프로세스 건드리지 마라)

## 7. 범위 제약

- 수정 · 커밋 금지. 결정표 재논의 금지.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_4e1e5fe2-52aa-41c8-bd4b-3b4d2ee7b28a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
