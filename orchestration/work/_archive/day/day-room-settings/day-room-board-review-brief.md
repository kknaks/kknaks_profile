# [reviewer] 시술실 관리 코드 검수 (Delivery #335 · 미커밋)

너는 **day `reviewer` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더).

워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(base origin/dev `6536b08f` · 미커밋 변경 = backend + frontend). **읽기만.** 로컬 스택은 코디가 QA 용으로 띄움 — 켜고 끄지 마라. ⚠ 맥락 없음 — 아래가 전부.

## 기준
- Delivery #335(`gh issue view 335 -R MediSolveAIDev/CENTURION_DAY`) · 스펙 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-010-room-settings.md` + 000 ⑨ · 002 ㊲ · 007 고침 13 · 008 ④
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/_RESUME.md` §2
- 워커 리포트 `be-1-report.md`(§5 스펙과 다르게 한 곳) · `fe-1-report.md`(같은 폴더)
- 레포 `AGENTS.md` 규약 · #334 선례(`services/staff_role_management.py`)

## 볼 것
1. 스펙 ↔ 코드: 쓰기 Z1 ~ R3(create → reorder 한 행 · `reorderFailed` · roomCategoryIds 직전 읽기 · reorder 목록 직전 KOS 읽기) · 확인 함수(Refs.link · 섞인 저장 한 번에) · 동기화 가드(구역 · 방 행만 · 예약 정원 연결 유지) · D1 ~ D4 · 409 · 서버 검사 · 막는 동작 입구 없음 · 배정 목록 4곳 거름(혼합 + NULL + 지운 타입) · 연결 없는 병원.
2. migration 0041 up/down · 동기화 INSERT 가 새 칸 때문에 깨지지 않음.
3. 데이터 깨질 위험 · 트랜잭션 · 경합 · 보안(권한) · 화면 문구(시안 · 스펙 밖 글자 0).
4. be/fe 리포트의 「스펙과 다르게 한 곳」이 정당한지.
5. fe 미결: 도면 끌어 놓기가 다른 방의 저장 안 한 값을 확인 없이 버림 — 코디 기본값 = 순서 끌기처럼 버리기 확인을 거친다. 지금 코드 차이만 적어라.

## 산출
리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/review-1-report.md` · 판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 근거 + 고칠 방향. 관련 시험만 돌려도 됨(전체 check.sh 금지).

## 완료 보고 — 문구 변경 금지
> 핸들은 preamble 값이 맞다.
```bash
orca orchestration send --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_a9853d97-e407-4794-82ba-175d75f87e15 --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "reviewer 완료: 시술실 관리 코드 검수 <판정>" --body "판정 / FAIL·WARN 수 / 핵심 / 리포트 경로"
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[worker_done] reviewer 완료 — 코드 검수 <판정>. 상세는 인박스." --enter
```
