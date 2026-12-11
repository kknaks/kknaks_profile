# [backend] 방 배정 임시 만들기(hold) 걷어내기 — 규칙 41 갈래 하나 · [종료] 완료만 (Delivery CENTURION_DAY#361)

너는 **day `backend` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서와 레포 `AGENTS.md` 를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (branch `kknaksss/day-room-memo-fix1` · base `origin/dev` `7d00fdd5` → PR `dev` · PR 은 코디네이터)
⚠ 같은 시기에 다른 워커가 이 워크트리를 쓰지 않는다(예약 모달 작업은 시안 단계 — 코드 아님).

## 1. SSOT — 먼저 읽을 것

- **계약 원장 = Delivery Issue `MediSolveAIDev/CENTURION_DAY#361`**(`gh issue view 361 -R MediSolveAIDev/CENTURION_DAY`) — 범위 · 걷어낼 것 · 남길 것 · 완료 조건 R1 ~ R4.
- **SPEC**(미머지 draft PR mediness #990 · 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec` 에서 읽기만): `products/day/20-spec/spec-002-procedure-board.md` 개정 ㊹ · 규칙 12 · 17 · 28 · 41 · `spec-000-data-model.md` 개정 ㉑ · `spec-001-login-session.md` 개정 ⑳. **여기 없는 건 발명하지 마라.**
- **조사**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ① §1-1 ~ §1-6 — 위치(파일:줄 · `7d00fdd5` 기준) · 엉킨 지점 §1-4.
- **planner 보고**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/planner-1-report.md` — 특히 「WP」 절(점유 행은 고치지 않는다).
- 원래 모양 참고: `git show 03262824:<경로>`(#329 이전 prod). **파일째 checkout 금지**(뒤 변경이 지워진다 — §1-5).

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

12-05 #329(hold)가 「시술 전부 완료 → 카드 방에 「방 배정」 만들기」(ⓐ [종료] 이어 쓰기 · ⓑ 동기화 회차)를 넣었다. 사용자가 되돌린다(dev 핫픽스).

| 상황 | 목표 |
|---|---|
| 시술 대기 · 진행(· 귀가 대기) 방문 — 규칙 41 ① | 카드 방 같은 방의 열린 「방 배정」 **완료** + 방 없는 시술에 카드 방 — **「시술 다 끝났나」 갈래 없음** |
| DAY [종료](규칙 12) | `change-tasks-complete` 하나 — 이어 쓰기 없음 |
| KOS 에서 시술 완료 | 아무것도 안 만든다 |
| [점유 이동](규칙 28 ①) | 지금 그대로(原) |
| [귀가 대기](규칙 17) | 지금 그대로 |

**점유 판정은 고치지 않는다**: `policies/board_rule_values.py` 의 `ROOM_TAKEN_STEPS`(`:39~43`) · `policies/board_room_rules.py:49` `hold_room` · `queries/reservation_treatments.py` · 원내 현황(`room_seating` · `hospital_board`) 과 그 시험 — **diff 0** 이어야 한다(완료 조건 R3).

## 3. 계약

해당 없음(화면 · API 응답 변경 없음 · migration 없음 · 앱 변경 없음).

## 4. 할 것 (조사 §1-3 · §1-4)

1. 지우기: `services/board_room_hold.py` · `emr/outbox_hold.py` · 시험 `test_board_room_hold.py` · `test_board_room_hold_finish.py` · `test_board_room_hold_reuse.py`.
2. 함수 · 줄 단위로 hold 만 걷어내기(조사 §1-3 「되돌릴 곳」 표 — **점유 행 셋은 빼고**): `board_room_assign.py`(ⓑ 갈래 · `_candidates` 2값 · `_failed_today` · 요약 키 `held` · `failed_hold` · `hold_unsupported`) · `board_tasks.py` `finish` · `board_rooms.py` `follow_room_assign` hold 블록 · `board_rule_values.py:47~50 · :76~118` · `outbox_delivery.py` · `emr_sync.py` · `write_stage.drop_changes` · `dtos/emr_writes.py`(AUTO_HOLD · `hold_follow` · `hold` · `finishing`) · `emr/kos/writes.py` · `outbox*.py` `HOLD_FOLLOW`.
3. **남길 것**(지우면 FAIL): `_enqueue` 와 그 안 `outbox_wake.note` · `follow_room_assign` 의 `outbox_wake.note`(`:366` · `:394`) · `kos_assigned` 교집합(`:478~483`) · `room_moves` · `ROOM_ASSIGN_ORIGIN_EVENTS`(原 두 값) · 같은 import 줄의 뒤 작업 이름들.
4. **`SYSTEM_ORIGIN_EVENTS` 에서 `room_assign.auto_hold` 를 뺀다**(SPEC-000 ㉑). 배포 순간 큐에 남은 그 행은 코디가 배포 전에 dev 큐를 확인한다 — 코드로 처리하지 마라. 다만 남은 행이 있으면 어떤 경로로 판정되는지 한 줄 보고.
5. 시험: hold 기대로 바뀐 시험(조사 §1-3 「시험 — 고칠 것」 중 **점유 시험 빼고**)을 되돌림 기대로 · **`test_board_room_assign_auto.py` 의 X19 시험(`03262824` 판 `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건`) 되살림** · 규칙 41 「시술 전부 완료여도 완료」 시험 · [종료] = 쓰기 1행 시험.
6. `git grep -n "hold_intent\|finish_intent\|reuse_intent\|auto_hold\|HOLD_FOLLOW\|hold_not_needed\|card_tasks_all_done\|ROOM_HOLD_STEPS\|finish_holds\|board_room_hold\|outbox_hold" -- backend` 결과를 보고(0 이어야 함 · 남으면 이유). 점유 파일 `git diff --stat` 0 확인.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/`(services · policies · emr · dtos · queries — 위 범위만) · `backend/tests/` 의 해당 시험
- 템플릿 · static · styles · 앱 · migration · deploy 금지
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/be-1-report.md`

## 7. 범위 제약

- 점유 판정 · 원내 현황 · 상담 단계 만들기(예약 상세 [상담 대기] · 관리실 · [시술 대기] 체인) 손대지 마라. 새 정책 금지. 로컬 스택 · KOS 호출 금지(e2e 는 따로 qa). 커밋 금지.
- 시험은 바꾼 파일 · 그 시험만 + 마지막에 `uv run pytest -q tests/day/board` 한 번 · `uv run mypy`(레포 설정대로) 한 번 · ruff.

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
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
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_875ce00d-fb69-4b22-bfcc-dd89acc055d2 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
