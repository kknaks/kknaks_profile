# [backend] 고침 10 — check.sh taut-check 실패 2 규칙(고침 9 코드)

근거: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule/.local/checks/20261212-125444-4160/taut-check.log` `diagnostics`.
- **EXC001** — 같은 오류 코드를 여러 업무 예외가 씀: `backend/day/errors.py:16`(INVALID_REQUEST) · `:236`(CONFLICT) · `:440`(CONFLICT) · `:450`(INVALID_REQUEST). 고침 9 에서 더한 예외가 기존 코드를 재사용한 것 — 기존 저장소 규칙대로 고친다(새 오류 코드가 필요하면 `common/error_codes.py` · 정형 검증 영수증 source-map 재동기화까지 — be-fix-3 때 절차 그대로 · 영수증은 코드 리뷰어 확인 대상이라 리포트에 바꾼 해시 적기). 화면이 쓰는 `X-Day-Error` 값이 바뀌면 리포트 맨 위에 적어라(frontend 가 맞춤).
- **API002** — `day.schemas.schedule.ShiftTypeIn` 필드 examples 없음(`backend/day/schemas/schedule.py:154~164`) → 기존 스키마 꼴대로 examples.
- 검증: `uv run` 로 taut-check 만(`scripts/check.sh` 의 taut 단계 명령 — 그 스크립트에서 찾아 그 단계만) + 관련 시험 직렬. 전체 check 는 코디.
- QA 끝남. 파일 수정이 로컬 uvicorn --reload 를 일으켜 멈출 수 있으나 상관없다(코디가 끝나고 재시작). 스택 재시작 금지.
- 리포트 `be-fix-10-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 10」).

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
