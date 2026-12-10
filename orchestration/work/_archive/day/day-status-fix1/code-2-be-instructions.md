# [backend] code 2 — Delivery #355 C 근무표 · 원내 현황 출근

같은 터미널이면 앞 맥락 그대로(아니면 `code-1-instructions.md` §0 · 네 브리프 §5 · §8 먼저). 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` — branch `kknaksss/day-status-fix1` **커밋 `bb877843` 위**(A · B 들어 있음 · PR #354). 이어서 쌓는다. **커밋 · push 금지**(코디 몫).

## SoT
- Issue `gh issue view 355 -R MediSolveAIDev/CENTURION_DAY`(target_delta · acceptance · non_goals)
- SPEC(mediness#987 `32b51755` 이후): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-000-data-model.md` 개정 ⑳ · `spec-011-hospital-board.md` 고침 6
- 범위 표 `_RESUME.md` §2 C1 ~ C5 · C 기본값 · 조사 `staff-roster-research.md`(관례 · 코드 자리 · 시험 선례 목록 §1) · 검수 `review-doc-2-report.md`(있으면 그 처분 우선)
- 원천 데이터(레포 밖 · **실명** — 레포 · 시험 · 로그 · 리포트에 이름 · 계정 id 금지): `~/.config/day/reference/2026-12-07-staff-schedule/data/`

## 검수 2 처분(코디 · SPEC 고침이 같이 진행 중 — 이 처분이 우선)
- `work_shift_type` 에 **`aliases` text[] NOT NULL 기본 `{}`** · **`is_default` bool NOT NULL 기본 false** 추가. 기본 행 aliases = 오전 반차 {오전반차, 오전반} · 오후 반차 {오후반차, 오후반} · 오전 복지 반차 {오전복반} · 오후 복지 반차 {오후복반} · 대체 휴무 {대휴} · 나머지 {}.
- note 변환 = 유형 이름 · aliases 와 글자가 같으면 그 유형 · 시각 꼴 「H시[M분]~H시[M분]」 → 직접 입력 · 없음 → 종일 · 추가출근 → 종일 + note · 그 밖 = 종료 2 · 같은 직원 · 날짜 manual 행 있으면 건너뜀.

## 할 것
1. migration `0046_staff_work_day`(head 0045 다음) — PG enum 3(group · kind · source) · `work_shift_type`(+ 기본 행 — SPEC 이 정한 방식대로 · 새 병원 때 기본 행 생기는 자리도 SPEC 대로) · `staff_work_day` · down 포함. 모델 · `models/__init__` · 새 표 선례 시험(조사 §1 목록) 함께.
2. 넣기 명령 `runtime/staff_roster.py`(`runtime/backfill.py` 꼴) + `day.public` 함수 — SPEC 그대로(파일 하나 = transaction · 그 달 import 행만 교체 · manual 그대로 · 못 찾은 직원 ≥1 = 안 씀 · 종료 2 · dry-run 수만 · note 변환 · memo 버림 · `Refs.lookup` staff).
3. 원내 현황 규칙 6 — `policies/hospital_board.py` `listed_staff()` 한 곳(그날 work 행 있으면 그 직원만 · 0개면 전원 · 기존 거르기 유지). 쿼리 수 시험(조사: 4 고정) 갱신.
4. 데모 근무표 `scripts/seed_demo_roster.py`(SPEC 대로 · 씨앗 고정 · 출력 JSON 은 레포 밖 경로 · 커밋 금지).
5. 시험: 가짜 데이터만 — 넣기(dry-run · 실행 · 다시 돌리기 같은 결과 · manual 보존 · 못 찾은 직원 종료 2 · note 변환 전부) · 규칙 6(행 있음 · 없음 · 짝 계정) · migration up/down.
6. **실 데이터 확인(쓰기 없음)**: 명동점 12월 실 JSON 으로 변환 단계만(DB 없이) 돌려 521 칸 · note 5종 전부 변환되는지 수만 보고(이름 출력 금지).

## 검증
바꾼 · 새 시험만 1회 · ruff · mypy. 로컬 스택 · 사용자 포트 금지(QA 는 코디가 따로).

## 보고
`code-2-be-report.md`(같은 폴더) — 바꾼 파일 · 계약 · 시험 수치 · 실 JSON 변환 수 · 「사용자가 실물에서 만날 자리」. 끝나면 두 명령 모두:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: code 2 근무표" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend code 2 근무표 완료 — <한 줄>" --enter`
