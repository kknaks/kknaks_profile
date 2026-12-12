# [reviewer_doc] 직원 스케줄 스펙(spec-013 + 개정) 검수

너는 **day `reviewer_doc` 워커**다. **앞 맥락이 없다.** 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

검수 대상 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec` (브랜치 `kknaksss/day-happycall-schedule-spec` · base `origin/main` `fa294cd7`). **검수 범위 = 커밋 `eb82f4e9`**: `git diff fa294cd7 eb82f4e9 -- products/day/`. 그 뒤 미커밋 변경은 **해피콜 스펙 planner 가 지금 쓰는 중** — 검수 밖이다(보지 마라 · 고치지 마라). planner 보고: 같은 폴더 `spec-schedule-1-report.md`(시안↔결정 차이 · OQ-SC-1~24 · 결정 없이 정한 것). **읽기 전용.**

## 1. 기준

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2 의 **[스케줄] · [공통] 행**(취소선 = 뒤집힌 것). 여기 없는 정책이 스펙에 「정한 것」으로 들어갔으면 FAIL(OQ 로 열어 둔 건 OK). [해피콜] 행은 이번 검수 밖.
- planner 브리프: 같은 폴더 `day-happycall-schedule-spec-schedule-brief.md` §2 1~10 · §3.
- 화면 · 동작 정본: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/STAFF-SCHEDULE.md` + 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/`(장면 해시 · `schedule.js`). 화면 문구가 시안 글자 그대로인지 · 지은 문구가 없는지.
- 조사: 같은 폴더 `schedule-research.md`(CENTURION_DAY dev `e10ee459` · 파일:줄) — 스펙이 코드 사실과 어긋나는지.
- 코드(읽기 전용): `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` · `git grep … e10ee459`(checkout 금지).

## 2. 무엇을 보나

1. **결정 대조 표**: [스케줄] · [공통] 결정마다 → 스펙 자리(있음 · 어긋남 · 빠짐). 특히: 팀 · 직급 칸(DAY 소유 · 동기화가 안 덮음 · 처음 값 규칙) · 권한(팀장 · 부팀장 = 자기 팀 · 총괄 = 전부) · 확정 때만 `staff_work_day` 쓰기 · 빈 칸 = 종일 행 · 쉼 유형 kind 칸 · source `schedule` · 넣기 명령 은퇴 · 원내 현황 = 확정본 · group 오전/오후 · 「직접 입력」 안 씀 · **12월 = 기존 근무표를 확정 v1 로 보는 배포 때 변환 스크립트 한 번(행 없음 = 휴무 · dev 먼저 · prod 나중)** · 마취의사 제외 · 관리 레일 · prod 임시 메뉴 걷어냄 · 범위 밖 목록.
2. **STAFF-SCHEDULE §4 상태 · 버전 모델이 테이블로 다 담기나**: 작성 중 · 제출 완료 · 수정 중 · 총괄 초안 · 3방향 병합 표 4줄 · 충돌 남으면 [확정] 꺼짐 · 조회 [취소]/[저장] · 누가 무엇을 보나. 「빈 칸도 하나의 값」을 칸으로 표현했는가.
3. **전수 grep**: products/day/ 전체에서 옛 뜻이 남은 문장 — 넣기 명령이 유일한 쓰기 · 「다음 근무 스케줄 화면」 예고 문장 · 출근 판정 · `work_shift_type.group` 넷 · 레일 목록 · 설정 탭 목록 · 「직접 입력」.
4. **코드로 구현 가능한가**: 새 표 · 칸이 지금 모델 · 동기화(`staff` 는 KOS 동기화 대상 — 새 칸을 덮지 않는 구조인가) · `require_permission` · `menu.py` 구조와 맞는가.
5. **planner 가 결정 없이 정한 것** · OQ 목록: 정책인지 이름인지 판정 · 닫힌 것을 OQ 로 열었거나 정책을 OQ 없이 단정했는지.
6. 화면 문구: 시안에 없는 글자 0.

## 3. allowed_paths

- 읽기 전용. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-schedule-1-report.md`

## 4. 하지 말 것

- 파일 수정 · 커밋 · push 금지. 결정 §2 를 다시 논의하지 마라 — 결정과 스펙의 일치만 본다.

## 5. 검증

```
python3 scripts/lint-pipeline.py --strict(products/day/ ERROR 0) · 지적마다 파일:줄 + 근거 + 고칠 문장 제안 · 판정 PASS / WARN / FAIL
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_39dbd3d2-28cf-434c-802c-5c1dfab67f24 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
