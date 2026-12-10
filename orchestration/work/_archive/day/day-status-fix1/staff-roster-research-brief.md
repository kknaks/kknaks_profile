# [researcher] DAY 근무표(staff_work_day) · 12월 명동점 넣기 · 원내 현황 출근 연결 — 착수 전 조사

너는 **day `researcher` 워커**다. 너에게는 이전 대화 맥락이 **하나도 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 규약: `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:AGENTS.md`

작업 워크트리(리포트만 쓴다): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황`

## 1. SSOT

- 사용자 계획(실명 뺀 사본): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/staff-roster-paste.md` ← **조사 대상 계획.** 결정하지 말고 계획이 코드 · 데이터 · 스펙과 맞는지 본다.
- 코드: `/Users/kknaks/git/CENTURION_DAY` — 먼저 `git fetch origin dev` 후 **`origin/dev` 최신 sha** 기준(`git show` · `git grep` 만 · checkout · 워크트리 생성 금지). 리포트 머리에 sha 를 적어라.
- 진행 중인 다른 작업(충돌 확인용 · 읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` 미커밋 변경(`git -C … diff --stat`) — 원내 현황 배지 · 판 번호 · 바뀐 방만 교체(`policies/hospital_board.py` · `routers/hospital_board.py` · `day.js` 등)를 고치고 있다.
- 스펙: `/Users/kknaks/git/harness_works/mediness-mediness` `origin/main` `products/day/20-spec/spec-000-data-model.md` · `spec-011-hospital-board.md`(`git show` 로) · 진행 중 개정 draft = `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-011-hospital-board.md`(PR #987 · 원내 현황 고침 5)
- 원천 데이터(레포 밖 · **실명 포함**): `~/.config/day/reference/2026-12-07-staff-schedule/`(`HANDOFF.md` · `data/*.json` · `plan/manyfast-feature-spec.txt` · `scripts/`)

## 2. ⚠ 실명 · 비밀

- 리포트는 공개 레포에 남는다 — **사람 이름 · KOS 계정 id · 이메일 · 전화 0.** 사람은 「직원 A」 · 수 · id 앞 8자 대신 **개수와 꼴만**. 원천 파일 내용을 리포트에 붙이지 마라(구조 · 키 이름 · 개수 · 값 꼴만).
- DB 는 읽기 전용(dev = `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_day_vm.md` · `PGOPTIONS="-c default_transaction_read_only=on"` · SELECT 만 · 터널은 끝나면 닫아라). **prod DB 는 보지 마라**(필요하면 「확인 안 됨 — prod 필요」로).

## 3. 질문 — 각각 답 · 근거(`파일:줄` @ sha) · 확인됨/추정

1. **모델 관례**: `_columns.Timestamps` · `live_unique` · 날짜(병원 현지) · enum 칸(문자열 vs PG enum) · 시각 칸 꼴 — 기존 모델 중 가장 비슷한 것 2개와 계획 칸을 나란히. alembic head(지금 몇 번) · 새 migration 이름 관례.
2. **KOS 계정 id → DAY staff 연결 경로 전수**: staff 와 KOS 직원(계정)을 잇는 칸 · 테이블 · 함수를 `git grep` 으로 전부 세고, 매핑 JSON 의 「KOS 계정 id」가 그중 어느 칸과 같은 값인지(꼴 · 원천). 한 사람 행이 둘인 경우(관리자 · 원장 두 행 같은 데이터)에 어떻게 되는지.
3. **넣기 명령 꼴**: `runtime.backfill`(또는 비슷한 수동 명령) 구조 · 인자 · 트랜잭션 · dry-run · 종료 코드 관례 · 시험 꼴.
4. **원천 JSON 구조**: schedule · staff-map · accounts 파일의 키 구조 · 날짜 꼴 · 하루 인원 수 범위 · note 값 종류와 개수(계획의 변환 표로 **전부 덮이는지** — 덮이지 않는 값이 있으면 꼴만) · 매핑 31개가 schedule 에 나오는 이름을 전부 덮는지(수만). 11월 파일과 차이.
5. **원내 현황 「출근」 규칙 6 의 코드 자리 전수**: 출근 명단을 쓰는 곳(직원 탭 · 직원 방 · 자리 비움 · 방 칸 · 방 상세 · 앱 · 호출 · 다른 화면)을 grep 으로 다 세라. 바꾸면 함께 바뀌는 곳 · 바뀌면 안 되는 곳. 날짜 기준(원내 현황은 오늘만?).
6. **dev 에서 확인 가능?**: 계획 4단계는 「dev 에서 dry-run → 실행 → 화면」인데, dev 는 KOS **데모** 지점이다. 명동점 hospital · 그 직원 staff 행이 dev DB 에 있는지(수만). 없으면 dev 확인이 불가능한 것 — 대안(데모 지점 가짜 근무표 · prod 만 · 등)을 「정할 것」으로.
7. **스펙**: SPEC-000 에 넣을 자리 · SPEC-011 규칙 6 원문과 개정 범위 · 진행 중 PR #987(고침 5)과 겹치는 줄.
8. **다음 주 UI 기획 대조**: `manyfast-feature-spec.txt` 의 근무표 칸 · 상태 · 흐름과 계획 테이블 칸 대조표 — 담을 칸 없는 말 0 인지 · 「확정하면 이 달 근무가 보입니다」와의 관계.
9. **진행 중 작업(day-status-fix1)과 충돌**: 같은 파일 · 같은 함수를 건드리는지(파일:줄). 순서 제안(먼저 머지할 쪽).

## 4. 하지 말 것

코드 · 스펙 · DB 수정 · 커밋 · 로컬 DAY 스택 실행 · prod 접속 · KOS 호출 · 실명 출력 · 결정(갈리는 건 「정할 것」에 선택지와 추천).

## 5. allowed_paths

- 리포트 1개만: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/staff-roster-research.md`

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다 · 실명 · 계정 id 0(grep 으로 스스로 확인)
```

- 리포트 머리에 요약 표(질문 # · 답 한 줄 · 확인됨/추정)와 「정할 것」 표.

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
  --subject "researcher(근무표 조사) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] researcher(근무표 조사) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
