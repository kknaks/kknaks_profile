# [reviewer] 코드 검수 — DB 부담 줄이기 A~D (CENTURION_DAY #333)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

검수 대상: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-db-lock-survey` 브랜치 `kknaksss/day-db-lock-fix` **미커밋 변경**(base origin/dev `6536b08f` · `git diff` + `??` 3개). **읽기만 · 수정 금지.**

## 1. SSOT

- 지시서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/day-db-lock-survey-be-brief.md` §2 표 A ~ D(사용자 결정 · 범위)
- 조사: 같은 폴더 `research-1-report.md`(Q1 · Q3 · F1 · F2 · F3 · F5 위험 칸)
- 구현 보고: 같은 폴더 `be-1-report.md`(설계 판단 · §6 남은 위험)
- 잠금 순서 원칙: `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:products/day/20-spec/spec-000-data-model.md` §2.2

## 2. 볼 것 (판정 기준)

1. **결과 불변**: 동기화가 반영하는 값 · 화면 · API · 처방전 버튼 3상태 판정이 바뀌지 않았나. 「값 같으면 안 씀」이 **값이 바뀐 경우를 놓치는** 칸이 없나(`IS DISTINCT FROM` 대상 칸 목록 vs `DO UPDATE SET` 칸 목록 — 하나라도 빠지면 그 칸만 바뀐 갱신이 사라진다).
2. **`updated_at` · `synced_at` 독자 전수**: 이제 같은 값이면 안 바뀌는 칸을 「마지막 동기화 시각」으로 읽는 곳이 없나 — `git grep` 으로 직접 세라(구현 보고의 「2곳 검토」를 믿지 말고). 순서 가드(`*_observed_at` · `synced_at <=`)의 뜻이 유지되나.
3. **`Refs.link` id 매핑**: 건너뛴 행 id 를 다시 SELECT 하는 꼴이 동시성(같은 키 동시 삽입 · 삭제 표시 `deleted_at`)에서 빠지거나 다른 id 를 돌려주지 않나.
4. **A 잠금**: `lock_row_visits` 가 병원 → (순서 키) → 방문 순서를 지키나 · 다른 경로와 새 교착이 생기지 않나(잠금 잡는 곳 전수 대조) · 「300방문 초과 묶음은 잠금 생략」이 안전한가(그 경우 데드락이 그대로 남나 — 위험 정도 판정) · `SCHEDULES_APPLY_TIMEOUT_SECONDS` 안에 드는가.
5. **D 마이그레이션 0041**: `hospital.prescriptions_checked_at` — down_revision 0040 · downgrade · 기본값 · dev/prod 둘 다 안전한가(서버 공유 DB · 스키마별). 판정 `max(방문, 병원)` 이 옛 판(방문 칸만)과 같은 결과인가 · 회차가 일부 방문만 읽은 경우.
6. 정형검증 파일(`.agents/skills/verify-day-chart/` source-map hash · SKILL 문장) 수정이 코드 사실과 맞나.
7. 시험이 실제로 그 성질을 잡나(새 시험 10 · 대조군) · 빠진 시험.

## 3. 검증 (직접 돌려라)

```
cd backend && uv run pytest -q tests/day/emr/test_sync_same_value_writes.py tests/day/emr/test_prescription_check_time.py tests/day/board/test_chart_kos_keys_isolation.py tests/migrations/test_alembic.py · uv run mypy(전체) · 필요하면 관련 sync 시험 더. 사용자 포트 · 스택 켜고 끄기 금지(테스트 DB 는 레포 규칙대로)
```

## 4. 산출물

`/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/review-1-report.md` — 판정 PASS / FAIL · F(고쳐야 함) · W(위험 · 판단 필요) · 참고. 각 항목 파일:줄 · 재현/근거.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <판정>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
