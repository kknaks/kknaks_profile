# [backend] 고침 2 — infra 시험 실패 2

코디가 격리 DB 로 돌림: `scripts/test.sh --workers 1 backend/tests/migrations backend/tests/day/test_schedule_db.py backend/tests/day/test_happycall_db.py -q` → **2 failed · 87 passed**. 로그 전문: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/infra-1.log`.

1. `tests/migrations/test_staff_schedule_migration.py::test_0050_up_처음_값_묶음_종류_표_down_up` — :105 `assert live == {...}` 에서 live = {} (근무 유형 기본 행이 없음 · migration 이 기존 병원에 행을 안 넣었거나 시험 준비가 틀림 — 어느 쪽인지 밝혀라).
2. `tests/day/test_schedule_db.py::test_팀_제출_총괄_병합_충돌_확정_근무일` — `sqlalchemy.exc.MissingGreenlet`(async 세션 밖에서 lazy load · 만료된 속성 접근 의심).

- **코드 버그면 코드를 고치고, 시험 준비 문제면 시험을 고친다** — 어느 쪽인지 리포트에 근거.
- 이제 너도 `scripts/test.sh --workers 1 <두 시험 파일>` 로 돌릴 수 있다(격리 compose · dev DB 아님) — 1회씩, 직렬. 같은 트리에 frontend 워커가 화면 작업 중 — 템플릿 · js · styles 금지.
- 리포트: 같은 폴더 `be-fix-2-report.md`. 완료 보고 = 아래 §9(subject 「backend 완료: 고침 2」).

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
