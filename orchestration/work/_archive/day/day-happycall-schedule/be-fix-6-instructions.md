# [backend] 고침 6 — 데모 근무표 스크립트가 로컬에서 안 돈다

코디가 로컬 스택(`127.0.0.1:11440` · 데모 병원 `db347709-e2b7-4afb-9c6a-9c479dbe0082` · DB 11442 · migration 0051 적용 · 직원 85 동기화)을 띄우고 QA 준비로 돌림:
```
cd <코드 워크트리>; set -a; . deploy/local.env; set +a
uv run --frozen python scripts/seed_demo_roster.py --hospital db347709-e2b7-4afb-9c6a-9c479dbe0082 --month 2026-12 --apply
```
→ `RuntimeError: ... got Future ... attached to a different loop`(`services/demo_roster.py:244 run_demo_roster` → `:148 import_roster`). 전문: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/seed-roster-error.log`.
- 엔진 · 세션을 다른 이벤트 루프에서 만든 것으로 보인다(`scripts/seed_demo_roster.py` 의 `asyncio.run` 이 둘 이상이거나 모듈 전역 엔진). 고치고 **위 명령을 실제로 한 번 돌려 성공 수를 보고**(로컬 DB 에 쓰는 것 허용 — 이 데모 병원 12월 import 행만). 같은 꼴 위험이 `runtime.schedule_convert` 에도 있으면 같이 — 단 **변환 실행은 하지 마라**(dry-run 만 1회 · 수 보고).
- 스택 시작 · 멈춤 금지 · 다른 파일 금지(이 두 파일 + 시험). 시험 = 그 시험만 직렬.
- 리포트 `be-fix-6-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 6」).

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
