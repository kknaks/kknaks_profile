# schema-min-1 — 직원 스케줄 테이블 최소화 설계안 (read-only 조사 + 설계 문서 1장)

## 배경 (사용자 12-12 결정 — 다시 논의하지 않는다)
- 스케줄 조회 화면이 새 확정본 칸(`schedule_version_cell`)을 읽어서, dev 에 12월 변환을 안 돌리자 빈 화면이 됐다.
- 근무표(`staff_work_day`)가 이미 확정된 근무다. **조회는 근무표를 바로 읽는다.** 「지금 확정본」을 칸으로 또 들고 있지 않는다.
- **12월 변환(`runtime.schedule_convert`)은 없앤다.** 근무표에 행이 있는 달은 그대로 조회에 보여야 한다.
- **테이블은 최소한으로.** 남기는 표마다 「이 표 없이는 안 되는 화면 동작」이 있어야 한다.
- 화면 · 동작(팀 작업본 임시저장 · 확정 제출 · 총괄 3방향 병합 · 충돌 · 확정 · 조회 [수정]→저장 · 같이 볼 팀 · 근무 유형 CRUD)은 그대로 둔다. 바뀌는 건 저장 구조뿐.
- 지금 dev 에 0050 · 0051 이 적용돼 있다(prod 는 0049). 고치는 건 새 migration(0052)으로.

## 할 일 (코드 · 스펙 수정 금지 — 설계 문서만)
코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` (브랜치 `kknaksss/day-happycall-schedule-re1` = origin/dev `50d6f0f1`) 와 스펙 SPEC-013(mediness 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec`)을 읽고:

1. **전수조사**: `schedule_month · schedule_version · schedule_version_cell · schedule_draft · schedule_draft_cell · schedule_draft_base · schedule_conflict · schedule_share · staff_work_day` 를 읽고 쓰는 곳을 **전부 grep** 해서 표로(파일:줄 · 읽기/쓰기 · 어느 화면 동작). 목록을 주는 게 아니라 grep 결과 전부.
2. **설계안**: 지금 표 → 바꾼 표. 표마다 남김/없앰/합침 + 이유(그 표가 없으면 안 되는 화면 동작). 칸 단위로.
   - 확정 이력(v1, v2 …)을 화면 어디서 보여 주는지 확인하고, 안 보여 주면 이력 표는 없앤다. 3방향 병합 기준에 꼭 필요한 최소만 남긴다.
   - 달 상태(open/confirmed)가 근무표로 판정 가능하면 표를 없앤다.
   - 12월처럼 근무표만 있고 스케줄 기록이 없는 달이 조회 · 등록 · [수정]에서 어떻게 동작하는지 적는다.
3. **migration 0052 안**: 없애는 표 · 칸 · 옮길 데이터(dev 에 있는 행 수는 셈 안 해도 됨 — 데이터 손실 여부만).
4. **바뀌는 API · 화면 코드 · 시험 목록**(파일 단위).

## 산출
- `orchestration/work/day-happycall-schedule/schema-min-1-report.md` (프로필 코디 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/`) — 맨 위에 「지금 표 N개 → 바꾼 표 M개」 요약표.
- 끝나면 worker_done.

## 규칙
- read-only. 코드 · 스펙 · DB 쓰기 금지. commit/push/PR 금지. 시험 돌리지 않는다.
- 비밀값 출력 금지. dev/prod DB 접속 금지.
- 답 · 보고는 한국어.
