
# [backend] KOS 데모 지점 실물 확인 1 — 피드백 18건 중 KOS 답이 필요한 13건 (구현 아님)

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

이 워크트리는 이번 판에 **읽기만** 한다. 레포 파일을 고치지 마라.

## 1 ~ 8. 이번 일 전부 = 지시서 한 장

**`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/be-probe-1-instructions.md` 를 읽고 그대로 따른다.** 쓸 것 · 시험 데이터 · 확인 13건 · 금지 · 리포트 경로가 전부 거기 있다. 맥락은 같은 폴더 `research-1-report.md` §4 · `_RESUME.md` §2.

- allowed_paths: 레포 파일 **없음**(읽기만) · 스크립트 = `/private/tmp/day-probe-fix2/` · 리포트 = 지시서 §5 경로 1개
- 검증: 13건 각각 경로 · 응답 · 다시 읽은 결과 O / X. 확인 못 한 건 「확인 안 됨」 + 이유

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3449d8b5-d098-4bc3-9004-d939faef4448 --from term_bb112517-6933-4595-bfdf-874859bb31c6 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
