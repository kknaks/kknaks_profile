# [backend] 고침 8 — 해피콜 생성 = 귀가(completed) 때만 (사용자 결정 12-12)

planner 가 spec-014 를 동시에 고친다(스펙 파일 금지).

- 지금: `backend/day/emr/sync_happycall.py:44` `DISCHARGE_STEPS = {PROCEDURE_DONE, COMPLETED}` — 둘 중 처음 들어올 때 생성. → **`COMPLETED` 로 처음 들어올 때만** 생성. 되돌림(체크 안 된 줄 지움) = `COMPLETED` 에서 벗어날 때.
- `DISCHARGE_STEPS` · `PROCEDURE_DONE` · 「귀가 대기」를 쓰는 해피콜 코드 · 주석 · 독스트링 · 시험을 **전부 grep** 해서 고친다(입구 ① ② ③ 셋 다 · `happycall_settle.py` 머리글 「[귀가 대기] 줄」 문구 포함). 정형 검증 영수증에 묶인 파일은 고치지 않는다(지금 구조 유지).
- 판정 원천(그날 `done` 시술)은 그대로 — 강제 귀가(시술 취소) = 줄 0 시험 한 줄.
- 시험: 바꾼 시험 · 해피콜 관련 파일만 `scripts/test.sh --workers 1 <파일>` 직렬 · ruff · mypy 그 파일만. 전체 check 는 코디.
- 로컬 스택(사용자 것) 재시작 금지 · DB 쓰기 금지.
- 리포트 `be-fix-8-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 8」).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
