
# [planner] SPEC-002 · 001 · 003 · 005 — 수락 = 바로 시작 · 푸시 [수락] 버튼 제거 · 간호관리 담당자 순서(코드 뒤 개정)

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-accept-autostart-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

이 spec 워크트리는 너 혼자 쓴다.

## 1. SSOT — 먼저 읽을 것

- **코드가 정본(이번엔 코드 먼저 · 스펙 뒤 — 사용자 12-01).** CENTURION_DAY `origin/dev` `8f13d7ba`(#313 스쿼시) — 읽기 전용 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart`(HEAD 4a9db72a · 트리 = 8f13d7ba). 스펙은 이 코드가 하는 일을 그대로 적는다. 코드에 없는 것을 정책으로 만들지 마라.
- 코디 기록: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/_RESUME.md` §2 결정 · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/be-1-report.md`(구현 · SYSTEM_ORIGIN_EVENTS 영향표) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/be-2-instructions.md`(담당자 순서) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/review-1-report.md`(검수 · 「직원이 실물에서 만날 자리」)
- 지금 스펙: `products/day/20-spec/spec-002-procedure-board.md`(규칙 8 · 9 · [시작] · 13 · 19 · 31 · 40 ⑤ · U-14) · `spec-001-*.md`(개정 ⑭ 규칙 4 시스템 토큰 예외) · `spec-003-mobile-app.md`(원장 호출 푸시 [수락] · AcceptAction) · `spec-005-*.md`(알림 · 푸시 category)

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

12-01 핫픽스 셋이 코드로 먼저 dev 에 들어갔다(#313). 스펙을 코드에 맞춘다:
1. **원장 호출 수락 = 바로 시작** — DAY 수락(`board_calls.accept`) · KOS 수락 동기화(`kos_calls._Round.accept`) 모두 그 호출에서 받은 시술 전부 시작(`begin_task` = [시작]과 같은 효과 · 방문당 첫 시작 1번 = PROCEDURE + KOS flow_step). 시작 기록 actor = **수락한 의사**. KOS 경로 = event `task.auto_start` ∈ SYSTEM_ORIGIN_EVENTS → **시스템 토큰** · DAY 경로 = `task.start` · 누른 사람 토큰. [시작 취소] 반영 중 막기 = `task.start` · `task.auto_start` 둘 다. 방 배정 실패 집계 = 방 배정 종류만(ROOM_ASSIGN_ORIGIN_EVENTS). 귀가 대기 · 진행중 · 완료 줄은 건너뜀(수락은 성공). 「수락」 상태는 이제 수락 뒤 [시작 취소]로만 생긴다.
2. **원장 호출 푸시 [수락] 버튼 제거** — 서버가 `aps.category = "CALL"` 을 안 보냄 → iOS · Android 설치된 앱도 버튼 없음 · push_log.category = None. 알림 본문 · 탭 이동 · 호출 취소 푸시 · `/api/calls/{id}/accept` 권한은 그대로. 앱 코드(AcceptAction · AcceptReceiver)는 남아 있지만 쓰이지 않음.
3. **간호관리 차트 담당자 목록 순서**(`presentation/board.py chart_options(viewer)`) — 관리 태그만 가진 로그인 = 관리 → 간호 → 그 외 · 그 밖(간호 · 원장 · 두 태그 · 태그 없음 · 비로그인) = 간호 → 관리 → 그 외 · 그룹 안 이름 순 · 두 태그 직원 = 앞 그룹 · 의사 목록 이름 순 그대로 · 목록 범위 그대로.

## 3. 계약

- 각 스펙에 **개정 항목 한 줄**(날짜 2026-12-01 · 근거 = 사용자 결정 + CENTURION_DAY #313 `8f13d7ba`) + 본문 규칙 갱신. 옛 문장은 그 스펙의 개정 관례(취소선 등)를 따른다.
- 화면 문구는 새로 짓지 않는다(사용자: 수락 토스트 「{방} 수락」 그대로).

## 4. 먼저 읽을 곳

- 위 스펙 4개의 해당 절 + 코드 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart` 의 `backend/day/services/board_calls.py` · `kos_calls.py` · `board_tasks.py` · `dtos/emr_writes.py` · `queries/board.py` · `services/notifications.py` · `presentation/board.py`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. 각 바뀐 사실이 스펙 어디에 적혀 있는지 **전부 grep** 해서 표로(규칙 번호 · 줄) — 수락 · 시작 · 「수락 완료」 · 시작 대기 · [수락] 버튼 · category · 시스템 토큰 · 담당자 순서. 목록 밖에서 낡은 문장이 남지 않게.
2. 스펙 갱신 + 개정 항목.
3. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 7. 범위 제약

- products/day/ 밖 · 코드 레포 수정 금지. 커밋 · push · PR 금지.
- 이번 셋 밖의 정책을 고치거나 OQ 를 닫지 마라(열린 것은 열린 것으로).

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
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
  --subject "planner 완료: 스펙 개정(수락 = 바로 시작 외 2)" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
