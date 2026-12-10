# [planner] SPEC 개정 2 — C 근무표 · 원내 현황 출근(같은 PR #987 에 얹기)

같은 터미널이면 앞 맥락 그대로. 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec`(PR #987 · head `fd907a67`).

## SoT (다시 열지 마라)
- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` §2 **「C. 근무표 · 원내 현황 출근」 C1 ~ C5 + C 기본값** — 사용자 12-09 「같은 PR · 버그」
- 조사: 같은 폴더 `staff-roster-research.md`(코드 자리 · 스펙 줄 · 관례 · 정할 것 D1~D11 — 범위 표 C 가 우선) · 계획 원문(실명 뺀 사본) `staff-roster-paste.md`
- 다음 주 UI 기획(대조용 · 레포 밖 · 실명 포함 — 문서에 이름 금지): `~/.config/day/reference/2026-12-07-staff-schedule/plan/manyfast-feature-spec.txt`(근무 유형 네 줄 묶음 · 스냅샷 저장)

## 할 것
1. SPEC-000 개정 ⑳: ⑩ 「근무표(출근) 표는 만들지 않는다」 취소선 + 근거 · 새 표 `work_shift_type` · `staff_work_day`(칸 · enum 값 · 유일 · FK · 기본 유형 행 · migration 0046 · 넣기 명령 · JSON 꼴 · note 변환 표 · memo 버림 · 계정 연결 = external_ref staff)
2. SPEC-011 고침 6: 규칙 6 「출근 = 전원 — 근무표 만들지 않음」(draft 6곳 · 조사 Q7) → C4 · 짝 계정 예시(D2) · 근무표 없는 직원이 붙을 때(D11) · 월 확정 OQ(D10) · 케이스
3. 데모 근무표(C5) — dev · local 만 · 생성 스크립트 자리 · 커밋 안 하는 출력
4. OQ · 20-spec · log → lint 0 error → 커밋 · push(같은 PR #987 · 머지 금지)
5. **Delivery**: 새 Issue C 하나(L 판단은 CLI) — `delivery-1-instructions` 와 같은 절차 · 승인 json → receipt 적용(사용자 위임) · json `…/day-status-fix1/delivery/` · 30-work · log 커밋 push. 완료 조건 = migration up/down · 넣기 명령 dry-run · 실행 · 다시 돌리기 같은 결과 · 못 찾은 직원 종료 2 · 데모 근무표로 로컬 원내 현황 명단이 날짜별로 바뀜.

## 금지
코드 · 이름(실명 · 계정 id) · 결정 다시 열기 · PR 머지.

## 보고
`planner-2-report.md`(같은 폴더) — 커밋 sha · Issue 번호 · receipt · 대조표. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner 완료: SPEC 개정 2 + Delivery C" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner 개정 2 + Delivery C 완료 — <한 줄>" --enter`
