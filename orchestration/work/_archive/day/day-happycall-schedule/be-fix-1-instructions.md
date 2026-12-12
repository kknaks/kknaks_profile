# [backend] 고침 1 — 총괄 초안 · 확정 몸통에 없는 팀 칸

같은 터미널(스케줄 · 해피콜 백엔드를 네가 썼다). 프론트 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/fe-schedule-1-report.md` 85행: 총괄 화면 패널 = 원장 + 「총괄」 같이 볼 팀 설정이라, 운영이 같이 볼 팀에서 팀을 끄면 화면이 그 팀 칸을 안 보낸다 → 지금 「안 보낸 칸 = 빈 칸으로 채움」이면 그 팀 제출값이 빈 칸(= 종일)으로 덮인다.

**처분(코디)**: 총괄 [임시저장] · [확정] 에서 **몸통에 직원이 하나도 없는 팀은 지금 초안(없으면 그 팀 최신 제출본) 값을 그대로 둔다.** 몸통에 그 팀 직원이 있으면 지금처럼 그 팀 칸 전부로 본다(안 보낸 칸 = 빈 칸). 팀장 쓰기 · 조회 [저장] 규칙은 그대로. 원장 팀(총괄이 직접 기안)도 같은 규칙.
- 시험: 같이 볼 팀에서 한 팀 끔 → 총괄 저장 · 확정 → 그 팀 칸 유지 · staff_work_day 도 그 값.
- 범위: `backend/day/` services · policies(스케줄 쓰기만) · `backend/tests/`. 템플릿 · js · styles 금지(같은 트리에 frontend 워커가 해피콜 화면 작업 중).
- 검증: 바꾼 시험만 1회 · ruff · mypy 1회.
- 리포트: 같은 폴더 `be-fix-1-report.md`. 완료 보고는 아래 §9(subject 「backend 완료: 고침 1」).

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
