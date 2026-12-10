# [reviewer] code 2 검수 — Delivery #355 C 근무표 · 원내 현황 출근

너는 **day `reviewer`(code) 워커**다. 먼저 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더). 앞 맥락이 없다.

작업 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` — branch `kknaksss/day-status-fix1` · 커밋 `bb877843`(A · B · 이미 검수 끝) **위의 미커밋 변경 = 검수 대상**(`git diff` + `git status` 새 파일). `AGENTS.md` 먼저.

## 1. 기준
- Issue `gh issue view 355 -R MediSolveAIDev/CENTURION_DAY`(contract v2)
- SPEC(mediness#987 `742fcc31`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-000-data-model.md` 개정 ⑳ · `spec-011-hospital-board.md` 고침 6
- 범위 표 `…/day-status-fix1/_RESUME.md` §2 C1 ~ C5 · C 기본값 · 검수 2 처분 행 · 지시 `code-2-be-instructions.md` · 보고 `code-2-be-report.md` · 조사 `staff-roster-research.md`

## 2 ~ 4. 볼 것
1. migration 0046 — enum 3 · `group` 예약어 따옴표 · 기본 행 9(병원마다 · 이름 · 묶음 · aliases · is_default) · 유일 · FK · down 이 깔끔한가 · 이미 데이터 있는 prod 에 up 했을 때 안전한가(병원 여럿 · 지운 병원).
2. 넣기 명령 — 1 파일 = 1 tx · 그 달 import 만 교체 · manual 건너뜀 · 못 찾음 · 변환 밖 = 안 씀 종료 2 · dry-run 은 DB 안 씀 · 출력에 이름 · id 없음 · `Refs.lookup` staff 경로 · 병원 현지 날짜 · 다시 돌리기 같은 결과 · prod 서버에서 실행하는 방법(컨테이너 · 파일 경로)이 실제로 되나.
3. 규칙 6 — `listed_staff` 그날 work 행 · 0개 = 전원 · 기존 거르기 · 쿼리 수 · 짝 계정 · 날짜 경계(KST 자정).
4. 데모 근무표 스크립트 — 씨앗 · 레포 밖 출력 강제 · 커밋되는 계정 id 0.
5. **실명 · 계정 id grep 0**(레포 전체 diff · 시험 픽스처).
6. A · B 코드(`bb877843`)와 겹친 `policies/hospital_board.py` 가 서로 깨지지 않나.
7. 검증 재실행(건드린 시험만 · 1회) · ruff · mypy. 로컬 스택 · 사용자 포트 금지.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`

## 6. 산출물

리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-code-2-report.md` — 판정 FAIL / WARN / PASS · 지적마다 `파일:줄` + 근거(SPEC 절 · 범위 표 #) · 고칠 방향 · 「사용자가 실물에서 만날 자리」 · 검증 수치.

## 7. 하지 말 것

파일 수정 · 커밋 · 결정 다시 열기 · 로컬 스택 · KOS 호출.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
