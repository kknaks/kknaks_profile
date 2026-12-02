
# [reviewer] 검수 — 수락 = 바로 시작 · 간호관리 담당자 순서(핫픽스)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

backend 워커는 작업을 마쳤다. 이 워크트리의 미커밋 변경(`git diff origin/dev` + 새 파일 2개)이 검수 대상이다. **파일을 고치지 마라.**

## 1. SSOT — 먼저 읽을 것

- 계약 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/day-accept-autostart-be-brief.md` §2 · §3 · §6 · §7 (1번) + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/be-2-instructions.md` (2번) + 코디 보충(아래). 스펙 SPEC-002 는 코드 뒤에 고친다 — 스펙과 다르면 브리프가 이긴다(수락 · 시작 · 담당자 순서만).
- 워커 보고: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/be-1-report.md`(1번 · SYSTEM_ORIGIN_EVENTS 영향표 · 미결 a~d). 2번 보고 요약: chart_options(viewer) · 부르는 곳 전부 세션 직원 · 웹 템플릿은 받은 순서대로.
- 코디 결정(12-01): KOS 경로 flow_step 은 새 event `task.auto_start` 를 SYSTEM_ORIGIN_EVENTS 에 넣어 **시스템 토큰** · 시작 기록 actor = **수락한 의사**(두 경로) · 방 배정 실패 집계는 방 배정 종류로만.

**기대는 개념** — 해당 없음.

## 2. 배경

1번: 원장 호출(묶음) 수락 → 받은 시술 전부 바로 시작(진행중). DAY 수락(`board_calls.accept`) · KOS 수락 동기화(`kos_calls._Round.accept`) 두 길. 효과 = 기존 [시작]과 같음.
2번: 간호관리 차트 담당자 목록 순서 — 관리 태그만 가진 로그인 = 관리→간호→그 외 · 그 밖 = 간호→관리→그 외 · 그룹 안 이름 순.

## 3. 계약

API 응답 모양 · migration · 설정 · 화면 · 앱 변경 없음.

## 4. 먼저 볼 것

- `git -C <워크트리> diff origin/dev` 전체 + `backend/tests/day/board/test_board_accept_autostart.py` · `backend/tests/day/notifications/test_kos_calls_autostart.py`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`

## 6. 검수 단계 — 특히 이 자리를 본다

1. **[시작] 동작 변화 0**: `begin_task` 추출 뒤 수동 [시작] · 바로 시작(board_quick_start) 경로의 동작 · event payload · KOS 큐가 그대로인가.
2. **KOS 경로 transaction**: 동기화 tx 안에서 event · flow · outbox 를 만드는 방식이 방 배정 자동 완료 선례와 같은가. 동기화가 같은 READY 를 다시 볼 때(다음 10초 조회 · 예약 상세 연쇄) **두 번 시작 · 두 번 flow_step** 이 생길 자리가 있는가.
3. **다음 동기화가 되돌리는가**: KOS flowStep 이 아직 PROCEDURE_WAITING 인 사본이 flow_step 쓰기 반영 전에 들어오면 DAY 방문 단계를 되돌리는가(기존 [시작]과 같은 보호를 받는가).
4. **토큰**: DAY 경로 = 누른 사람 · KOS 경로 = 시스템. `system_origin` 판정 · 실패 알림(SYSTEM_ORIGIN_EVENTS 쓰는 곳 전부)이 의도대로인가. 방 배정 실패 집계가 새 종류를 세지 않는가.
5. **actor**: 두 경로 모두 시작 event · 흐름 이력 actor = 수락한 의사.
6. **[시작 취소]**: 자동 시작 줄의 반영 중 막기(`task_start_reflecting`)가 `task.auto_start` 에도 걸리는가 · 취소 뒤 「수락」 · 다시 [시작].
7. **묶음 · 건너뜀**: 첫 시작 판정 방문당 1번 · 진행중 · 완료 · 귀가 대기 줄 건너뜀 · 수락 자체는 성공.
8. **2번 순서**: 세 경우 + 두 태그 직원 + 「그 외」 · 의사 목록 불변 · 목록 범위 불변 · `chart_options` 부르는 곳 전부 viewer 전달.
9. **조용히 통과하는 자리**: 테스트가 기존 기대를 바꾼 9개 파일 — 기대를 바꾼 게 정당한가(규칙을 숨기려고 바꾼 게 아닌가).
10. **사용자가 실물에서 만날 자리**: 웹 · 앱 화면에서 「수락 완료」 · 수락 토스트 문구 등 이제 어색해질 자리를 모아라(고치지 말고 목록).

## 7. 범위 제약

- 파일 수정 · 커밋 금지. 산출물 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/review-1-report.md` 1개.
- 판정 PASS · WARN · FAIL + 지적마다 파일:줄 + 근거.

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
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: 판정 <PASS|WARN|FAIL>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
