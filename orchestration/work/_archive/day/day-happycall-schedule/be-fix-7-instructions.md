# [backend] 고침 7 — 총괄원장 처음 직급 = 총괄 (사용자 결정 12-12 · OQ-SC-21 닫힘)

planner 가 SPEC-013 처음 값 표를 동시에 고친다(스펙 파일 금지).

- 「총괄원장」 → `(StaffTeam.DOCTOR, StaffRank.CHIEF)` 로. **쓰는 곳 전부 grep**(`총괄원장` · `INITIAL_PLACEMENT` · 0050 얼린 값 표 · 시험). 지금 알고 있는 곳: `backend/day/enums/staff.py:85` · `backend/migrations/versions/20261211_0050_staff_schedule.py:63` · `backend/tests/day/test_schedule_rules.py:221`. 0050 은 아직 어디에도 배포 안 됨 → 0050 을 직접 고친다(새 migration 만들지 않음).
- 뱃지는 직무 이름 「총괄원장」 그대로(`presentation/schedule.py` 안 바꿈 · 시험 `:254` 가 rank=CHIEF 에서도 「총괄원장」인지 한 줄 더).
- 「총괄」 직급이 원장팀이어도 권한 판정(`policies/schedule.py` 총괄 초안 · 병합 · 확정 · 화면 열림)이 팀과 무관하게 동작하는지 확인 · 시험 한 줄(원장팀 CHIEF = 총괄 권한).
- **로컬 DB**(`deploy/local.env` · 스택 떠 있음 · 사용자 것) : KOS 직무 이름이 총괄원장인 직원의 `rank` 를 `chief` 로 UPDATE 1회(로컬만 · dev/prod 금지). 바꾼 행 수를 보고. 스택 재시작 금지.
- 시험: 바뀐 파일 관련만 `scripts/test.sh --workers 1 <파일>` 직렬. ruff · mypy 그 파일만. 전체 check 는 코디가 한다.
- 리포트 `be-fix-7-report.md`. 완료 보고 = §9(subject 「backend 완료: 고침 7」).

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
