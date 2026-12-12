# [reviewer] 코드 검수 — Delivery #370 스케줄(S1~S4) + 해피콜(H1~H5)

너는 **day `reviewer` 워커**다. **앞 맥락이 없다.** 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`) · 코드 레포 `AGENTS.md`

검수 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` (브랜치 `kknaksss/day-happycall-schedule` · base origin/dev `e10ee459` · **미커밋 변경 전부가 검수 대상** — `git status` · `git diff e10ee459` + 새 파일). **읽기 전용.**

## 1. SSOT

- 계약: Delivery `gh issue view 370 -R MediSolveAIDev/CENTURION_DAY`(WP · 완료 조건 A1~A6) · SPEC(읽기만 `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/`) `spec-013-staff-schedule.md` · `spec-014-happycall.md` · 개정 000 ㉕ ㉖ · 002 ㊺ ㊻ · 006 ㉓ · 007 고침 26 · 010 ⑦ · 011 고침 7 · 012 고침 8
- 결정표 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2(취소선 = 취소)
- 워커 보고(같은 폴더): `be-schedule-1-report.md` · `be-happycall-1-report.md` · `be-fix-1-report.md` · `be-fix-2-report.md` · `fe-schedule-1-report.md` · `fe-happycall-1-report.md`
- 스펙 검수에서 짚은 구현 함정: `review-doc-happycall-1-report.md` F1 · W3~W6 · `review-doc-happycall-2-report.md` N1~N3 · `review-doc-schedule-1-report.md` W2~W6 · W10 · W11
- 시안(화면): `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/` · `pages/manage/manage-happycall.html` · `pages/customer/happycall.html`

## 2. 볼 것

1. **스케줄 계약**: 병합 4줄(빈 칸도 값) · 충돌 → 확정 막힘 · 확정 · 조회 [저장] → `staff_work_day`(빈 칸 종일 · 쉼 kind · source schedule) · 편집 판정(팀 · 직급 · DAY_ADMIN = 총괄) · revision 409 · 잠금 · 총괄 몸통에 없는 팀 유지 · team/rank 를 KOS 동기화가 안 덮음 · 처음 값 = 그 회차 insert 행만 · 12월 변환(dry-run 수 · 행 없음 = 휴무 · 대상) · 메뉴(prod 분기 제거 · 레일 보임/링크) · 넣기 명령 은퇴 · seed 남음.
2. **해피콜 계약**: 입구 셋(①은 작업까지 쓴 뒤 · ②③은 `_flow` 뒤 늘 · 재생 차이 · VISIT_TABLES 밖) · 멱등 · composition FK 없음 · 되돌림 · 끔(오늘 포함) · 리마인드 앞뒤 비교(생성 · 날짜 다시 계산 · 취소/노쇼/삭제 = 안 보낸 줄만 · 옮김 사이 안 지움) · 소켓 미래 한 건(`save_visit_snapshot` · 가드 켬 · 404 · 한 번 더 · 새 고객 · 리스너 DB 안 씀) · 고객관리 목록 셈 · 체크.
3. **회귀**: `apply_schedules` 에 판정이 붙어 회차 질의 수 · 시간이 늘었나(사용 중 리마인드 0 이면 질의 0 인가) · 원내 현황 · 예약 현황 · 쓰기 확인 경로 무변경 · #369 규칙(names.js · app.css 끝 줄 · 생성물 = 빌드 결과와 같음).
4. **화면**: 시안 글자 그대로 · 지은 글자 0 · 원내 현황 상세 마크업 · 클래스 재사용 · 인라인 스크립트 0.
5. **형식 검증 영수증 독립 리뷰**(`be-fix-3-report.md` §B — 작성자 = 검토자였음): `.agents/skills/verify-day-chart/SKILL.md` 절차대로 `.local/verification/chart-sync-fix3/` 후보 · `chart-formal-fix3` · `chart-proof-fix3` 실행 증거와 `source-map.json` 변경을 대조 — 함수 · 저장 AST hash 변화 0 · 바뀐 것 = `error_codes.py` hash · 기준 commit 만인지. 입구 ③ 을 `write_stage.py` 밖(`happycall_settle` · `on_confirmed` 훅 · `run_schedules` · `schedule_signal_confirm` 뒤 `after_stages`)으로 옮긴 것이 SPEC-014 고침 2 N3 의 뜻(되돌려진 조작 뒤 재생에서 다시 · 멱등)과 같은지 · 빠진 재생 경로가 없는지.
6. 「조용히 통과하는 자리」(시험이 못 보는 곳) · 끝에 **「직원이 실물에서 만날 자리」** 목록(QA e2e 가 볼 것).

## 5. allowed_paths

- 읽기 전용. 시험 실행은 `scripts/test.sh --workers 1 <파일>`(격리 compose)만 · **직렬** · 로컬 스택 · dev DB · KOS 금지. 산출물 = 리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-1-report.md`

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · 결정 행). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_937166be-1012-4433-a852-c52c98c5f097 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
