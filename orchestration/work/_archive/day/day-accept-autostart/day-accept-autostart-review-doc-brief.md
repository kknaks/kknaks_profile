
# [reviewer_doc] 검수 — SPEC-002 ㉝ · 001 ⑰ · 003 ㉔ · 005 개정(코드 8f13d7ba 대조)

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-accept-autostart-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

planner 는 끝났다. 이 spec 워크트리의 미커밋 변경이 검수 대상. **파일 수정 금지.**

## 1. SSOT

- 이번엔 **코드가 정본**(코드 먼저 · 스펙 뒤 — 사용자 12-01): CENTURION_DAY `8f13d7ba`(읽기 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart`). 스펙이 코드와 다르면 스펙이 틀린 것.
- planner 브리프 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/day-accept-autostart-spec-brief.md` §2 · §3 · 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/spec-1-report.md` · 코디 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/_RESUME.md` §2 · 코드 검수 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/review-1-report.md`

## 2. 무엇을 보나

1. **코드 대조**: 스펙에 적힌 동작 · 이벤트 이름 · 토큰 · actor · 건너뜀 · 순서가 코드(`board_calls.py` · `kos_calls.py` · `board_tasks.py` · `dtos/emr_writes.py` · `queries/board.py` · `notifications.py` · `presentation/board.py`)와 정확히 같은가. 스펙이 코드에 없는 정책을 만들었나.
2. **낡은 문장 전수**: 「수락 → [시작]」 · 「수락 완료」 · 「시작 대기」 · 알림 [수락] · category CALL · 시스템 토큰 = 방 배정만 · 담당자 이름 순 — products/day 전체 grep 으로 개정 안 된 본문이 남았는지(이력 행 · 취소선 제외).
3. 개정 항목 형식(날짜 · 근거) · 번호 연속 · lint-pipeline --strict products/day ERROR 0.
4. 새 화면 문구 0 · OQ 임의로 닫음 0.

## 3 · 4. 해당 없음

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정·생성 금지. 산출물은 브리프가 지정한 리뷰 리포트 파일 1개뿐)`

## 6. 산출물

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/review-doc-1-report.md` 하나 · 판정 PASS · WARN · FAIL · 지적마다 파일:줄 + 근거(코드 파일:줄).

## 7. 금지

- 파일 수정 · 커밋 금지.

## 8. 검증

```
SPEC·WORK 를 DEC·baseline 에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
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
  --subject "reviewer_doc 완료: 판정 <PASS|WARN|FAIL>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
