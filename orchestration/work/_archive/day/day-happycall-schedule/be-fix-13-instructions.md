# [backend] 고침 13 — 리베이스 뒤 정형 검증 영수증 재동기화

코디가 코드를 커밋하고 origin/dev(2e35b4ab) 위로 리베이스했다(브랜치 `kknaksss/day-happycall-schedule` · 커밋 23b57a7a). `.agents/skills/verify-day-chart/specs/source-map.json` 이 충돌해 **dev 쪽 값**으로 두었다 — 지금 트리(우리 error_codes.py 변경 포함 · dev 의 source_commit e59a7de6 이후 변경 포함)에 맞게 고침 10 · 12 절차 그대로 다시 만든다(formal → proof → sync → source-map 반영 · 함수/AST hash 변화 확인 · 리포트에 바뀐 hash).
- 검증: verification sync/formal/maintenance 시험 직렬. **커밋 금지**(코디가 amend). 스택 재시작 금지.
- 리포트 `be-fix-13-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 13」).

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
