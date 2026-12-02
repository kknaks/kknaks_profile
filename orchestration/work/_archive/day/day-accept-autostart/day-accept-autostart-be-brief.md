
# [backend] 시술 현황 — 원장 호출 수락 = 바로 시작(핫픽스)

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

이 워크트리는 너 혼자 쓴다. 리뷰어는 네 작업이 끝난 뒤 read-only 로 들어온다.

## 1. SSOT — 먼저 읽을 것

- **이 브리프 §2 · §6 이 이번 작업의 계약이다.** 핫픽스라 스펙(SPEC-002)은 코드 뒤에 코디가 고친다 — 스펙과 이 브리프가 다르면 **이 브리프가 이긴다**(수락 · 시작 부분만).
- 참고(read-only · 지금 규칙의 근거): `/Users/kknaks/git/harness_works/mediness-mediness` 의 `origin/main:products/day/20-spec/spec-002-procedure-board.md` — 규칙 8 · 9(수락) · [시작] · 규칙 31(시술 전 의사차트) · 규칙 40(KOS 호출 → DAY 호출). `git show origin/main:<경로>` 로 읽어라(체크아웃 금지).

**기대는 개념** — 해당 없음(기존 [시작] 경로를 그대로 재사용하는 작업).

## 2. 배경 / 무엇을 바꾸나

지금: 원장 호출(시술 여러 개를 한 호출로 묶어 부름)을 의사가 **수락**하면 그 시술 줄이 「수락」에서 멈추고, 직원이 줄마다 **[시작]** 을 다시 눌러야 「진행중」이 된다.

바꿀 것(사용자 결정 2026-12-01): **수락하는 순간 그 호출에서 받은 시술 전부가 바로 시작(진행중)된다.** 수락이 들어오는 두 길 모두:

1. **DAY 에서 수락** — 웹 · 앱 공용 `backend/day/services/board_calls.py` `accept()`
2. **KOS 에서 의사가 수락** — 동기화가 KOS 작업 READY 를 보고 DAY 수락을 만드는 `backend/day/services/kos_calls.py` `_Round.accept()`(규칙 40 ⑤)

「시작」의 효과는 지금 [시작](`backend/day/services/board_tasks.py` `start()`)이 하는 것과 **같아야 한다**: `visit_task.started_at = now` · `started_room_id = 그 순간 카드 방` · 그 방문의 첫 시작이면 방문 흐름 단계 PROCEDURE + KOS `FlowStepWriteData` · `event_log` `task.start`. 새 동작을 지어내지 말고 그 경로를 함수로 빼서 두 수락 경로가 부르게 하는 쪽을 먼저 검토해라.

## 3. 계약

- API 응답 모양은 바꾸지 않는다(`AcceptResponseData.acceptedTaskIds` 그대로). 화면 · 앱은 상태를 서버에서 다시 읽으므로 수정 없음 — 단, 웹 템플릿 · JS 가 「수락 직후 = 수락 상태」를 전제한 곳이 있으면 고치지 말고 보고만.
- DB migration 없음. 새 설정값 없음.

## 4. 먼저 읽을 핵심 파일

- `backend/day/services/board_calls.py` `accept()` — DAY 수락 · 수락 행 · `call.accept` 이벤트 · KOS `AcceptDoctorWriteData` + 시술 전 의사차트 메모 큐
- `backend/day/services/board_tasks.py` `start()` · `undo_start()` — 시작 효과 · 첫 시작 판정 · 메모(호출 없는 시술만) · KOS 큐
- `backend/day/services/kos_calls.py` `_Round.accept()` · `apply()` — 동기화 transaction 안의 KOS 수락 반영(커밋은 부르는 쪽)
- `backend/day/policies/board_rules.py` — `start_block` · `first_start` · `task_state` · `task_doctor`(진행중 줄에 보일 원장) · `undo_start_block`(시작 KOS 쓰기 반영 중)
- `backend/day/emr/kos/writes.py` — `accept_doctor` · `flow_step` 쓰기 순서(같은 방문의 outbox 순서)
- 테스트: `backend/tests/day/board/test_board_api_calls.py` 와 kos 호출 동기화 테스트(`git grep -l kos_calls backend/tests`)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/services/` · `backend/day/policies/` · `backend/tests/day/` (필요하면 `backend/day/dtos/`) — 그 밖은 [질문]
- `backend/ (frontend 몫 — backend/day/routers/(api 제외) · templates/ · static/ · styles/ — 제외) 중 브리프가 지정한 곳`
- `pyproject.toml · uv.lock (의존성 추가가 브리프에 있을 때만)`
- `deploy/ · scripts/ (브리프가 지정할 때만)`

## 6. 구현 단계

1. **쓰는 곳 전수조사 먼저**: `git grep -n "DoctorCallAccept(" backend/day` · `"call.accept"` · `started_at=` 로 수락 · 시작이 만들어지는 자리를 전부 센다. 위 두 경로 말고 또 있으면 보고서에 적고 같은 규칙을 적용할지 코디에게 [질문].
2. [시작]의 효과를 재사용 가능한 함수로(예: board_tasks 쪽 내부 함수) 빼고 기존 `start()` 는 그걸 부르게 — 동작 변화 0.
3. **DAY 수락**: 수락 행을 만든 뒤 받은 시술(`rules.receivable(c)`) 각각에 시작 효과. 첫 시작 판정은 **방문 단위로 한 번**(묶음 안 첫 줄만 PROCEDURE 전환 · KOS flow_step 한 번). KOS outbox 순서 = `accept_doctor` → (메모) → `flow_step`. 시술 전 의사차트 메모는 수락이 이미 보내므로 시작 쪽에서 **다시 보내지 않는다**.
4. **KOS 수락(동기화)**: 같은 transaction 안에서 시작 효과. KOS 는 이미 READY 이므로 `accept_doctor` 를 다시 쓰지 않는다. 첫 시작이면 flow_step PROCEDURE 를 KOS 로 보내는 것이 DAY [시작]과 같은 효과 — 동기화 transaction 에서 outbox 큐가 가능한지 확인하고, 구조상 무리면 **멈추고 [질문]**(지어내지 마라).
5. 이미 진행중 · 완료 · 귀가 대기 줄은 건드리지 않는다(`start_block` 이 막는 줄은 건너뜀 — 수락 자체는 그대로 성공).
6. 진행중 줄에 보일 원장 = 수락한 의사여야 한다(`task_doctor`). KOS 집도의 반영 전에도 그렇게 보이는지 테스트로 확인.
7. [시작 취소]는 자동 시작된 줄에서도 지금처럼 동작해야 한다 — 되돌리면 「수락」 상태로 돌아가는지 확인(테스트).

## 7. 범위 제약 — 하지 말 것

- 스펙 · 문서 · 화면(템플릿 · JS · CSS) · 앱(`app/`) · migration · 설정 수정 금지.
- 호출 · 재호출 · 호출 취소 · 원장 바꾸기 · 완료 규칙은 바꾸지 않는다.
- 알림(수락 알림 닫기 등) 동작은 그대로.
- 커밋 · push · PR 금지.

## 8. 검증

```
cd backend && uv run pytest -q tests/day/board <+ kos 호출 동기화 테스트 파일> · uv run mypy <네가 만진 파일> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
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
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: 수락 = 바로 시작" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
