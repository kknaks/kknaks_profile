# [qa] 로컬 실물 검수 2 — #355 C 근무표 · 원내 현황 출근 (+ A · B 회귀 짧게)

너는 **day `qa` 워커**다. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/qa/role.md`(+ 같은 폴더). 앞 맥락 없음.

대상: 로컬 스택 `http://127.0.0.1:11440`(코디가 띄움 · migration 0046 적용됨 · KOS DEMO · worker 켜짐) · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1`(미커밋 C 코드). **스택 시작 · 멈춤 · 코드 · 문서 수정 금지.** 로그인 = `/Users/kknaks/.config/day/dev-login.local.json`(값 출력 금지). 로컬 DB = `deploy/local.env` `DATABASE_URL`(11442 · `day_dev` · 출력 금지).
⚠ 동시에 code reviewer 가 같은 워크트리를 읽는다(읽기만) — 상관없음.

## 기준
`_RESUME.md` §2 C1 ~ C5 · Issue `gh issue view 355 -R MediSolveAIDev/CENTURION_DAY` · SPEC-000 ⑳ · SPEC-011 고침 6(`/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/`) · `code-2-be-report.md`(명령 쓰는 법).

## 시나리오 (PASS / FAIL · 근거 수치 · 스크린샷)
1. **migration**: 로컬 DB 에 `work_shift_type` 기본 행 9(이름 · 묶음 · aliases · is_default) · `staff_work_day` 0 행 · enum 3(SELECT).
2. **데모 근무표 만들기**: `scripts/seed_demo_roster.py` 로 로컬 병원(KOS DEMO) 12월 JSON 생성(출력은 **레포 밖** — scratchpad) · 오늘(12-09) 근무자 수를 기록.
3. **dry-run**: `python -m runtime.staff_roster --hospital <로컬 병원 id> --file <데모 JSON> --dry-run`(실행 방법은 be 리포트대로) — 행 수 · 못 찾은 0 · DB 행 0 그대로 · 출력에 이름 · id 없음.
4. **실행 → 원내 현황**: 넣은 뒤 원내 현황 직원 탭 · 직원 방 칸 명단 = **오늘 근무표 직원만**(DB 대조 수 · 스크린샷 · 넣기 전 「전원」 스크린샷과 비교). 자리 비움 · 방 배치 · 붙은 직원 그대로.
5. **다시 돌리기**: 같은 파일로 한 번 더 → 행 수 같음 · 결과 같음. manual 행 1개를 SQL 로 직접 만들어 두고(시험 직원 · 다른 날짜) 다시 돌려도 그대로 · 끝나면 그 행 지움.
6. **못 찾은 직원 · 변환 밖 note**: JSON 사본에 없는 계정 id 하나 / 「이상한값」 note 하나 넣어 → 종료 코드 2 · DB 변화 0.
7. **근무표 없는 날**: 오늘 행을 SQL 로 지운(soft delete) 사본 상태에서 원내 현황 = 전원으로 돌아옴 → 다시 넣어 원래대로.
8. **A · B 회귀 짧게**: 예약 카드 모달 [고객 정보 수정] 두 칸 줄 · 원내 현황 직무 배지 · 도면 교체 0(1분) — 깨진 것 없나.
9. 콘솔 · 4xx/5xx 0.

## 하지 말 것
레포 파일 수정 · 커밋 · KOS 쓰기 동작 · 실명 · 계정 id 출력(id 앞 8자만) · 스택 조작 · 근무표 이외 DB 쓰기.

## 산출물
스크린샷 `…/day-status-fix1/qa-2/` · 리포트 `…/day-status-fix1/qa-2/qa-2-report.md`(맨 위 표). 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "qa 완료: QA 2 근무표" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] qa 2 근무표 완료 — <한 줄>" --enter`
