# [backend] 고침 5 — 재검수 WARN R1 ~ R5(시험 그물 · 전화 권한 컨텍스트)

근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-2-report.md` R1 ~ R5(권장대로). 같은 트리에 frontend 워커가 R3 템플릿 · R6 을 동시에 — 템플릿 · js · styles 금지.

- R1 현황판 배선 시험이 ② 줄(`board_tasks.py:257` · `board_home.py:57`)이나 운영 ③ 훅을 지우면 **깨지게**(엿보기 대신 실제 경로를 지나게).
- R2 `confirm_sent` 로 `home()` 뒤 줄이 생기는 infra 시험(conftest kos_worker 길).
- R3 라우트가 템플릿 컨텍스트에 **`can_view_phone`**(bool · 기존 고객 화면과 같은 이름)를 넘기고 `detail_json` 에도 `canViewPhone` · 간호 직무 세션 화면 시험(전화 글자 · `data-hc-detail-data` 에 번호 없음).
- R4 query-count 시험을 `apply_schedules` 에(사용 중 리마인드 0 → 해피콜 질의 1 이하).
- R5 단계 시각 없음 → 줄 안 만듦 회귀 시험(`or now` 를 다시 넣으면 깨지게).
- 시험 = `scripts/test.sh --workers 1 <파일>` 직렬 · ruff · mypy. 리포트 `be-fix-5-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 5」).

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
