# [backend] 고침 9 — 사용자 피드백 2 : F6 데이터 · API · F2 데이터

계약 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/contract-fb2.md` (frontend 가 같은 계약으로 동시에 화면을 짓는다 — 템플릿 · js · styles 파일 금지, 파이썬 · migration · 시험만).
planner 가 SPEC-013 · 011 을 동시에 고친다(스펙 파일 금지).

- F6: 0050 에 칸 둘 · 처음 값 · sort_order · API 셋 · 검사 · 비활성 = 등록 물감 목록에서만 뺌(물감 목록 만드는 곳 **grep 전수** — 등록 읽기 · 서버 검사(비활성 유형으로 새로 칠하면 거절할지: 기존 칠한 칸 유지 · 새 칸만 422) · 조회 [수정] 물감). 템플릿이 쓸 데이터(`short_label` · `is_active` · category 값)를 work settings 페이지 데이터에 더함.
- F2: 원내 현황 직원 사이드 데이터를 팀 다섯 묶음 + 직원 `team` · `badge` 로(만드는 곳 grep — `hospital_board_side.html` 이 읽는 서비스). 묶음 이름 · 순서는 계약대로.
- 시험: 새 API · 검사 · 비활성 물감 · 0050 왕복 · F2 묶음 — 관련 파일만 `scripts/test.sh --workers 1 <파일>` 직렬 · ruff · mypy 그 파일만. 전체 check 는 코디.
- 로컬 스택 재시작 · DB 쓰기 금지(코디가 마지막에 재시작 · migrate).
- 리포트 `be-fix-9-report.md` — API 실제 경로 · 오류 코드 · 데이터 칸 이름(frontend 가 맞출 것)을 맨 위에. 완료 보고 = §9(subject 「backend 완료: 고침 9」).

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
