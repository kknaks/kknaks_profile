# [backend] DB 부담 줄이기 — 데드락 잠금 순서 · 값 같으면 안 쓰기 · 처방 확인 시각 병원 단위 (CENTURION_DAY #333)

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-db-lock-survey` · 브랜치 `kknaksss/day-db-lock-fix`
base 브랜치: `origin/dev` `6536b08f` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다). 이 워크트리는 너 혼자 쓴다.

## 1. SSOT — 먼저 읽을 것

- **조사 리포트(정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/research-1-report.md` — Q1 · Q3 · 「고칠 후보」 F1 · F2 · F3 · F5 · F7. 파일:줄 · 근거가 다 있다.
- 이슈 `gh issue view 333 -R MediSolveAIDev/CENTURION_DAY` · 워크트리 `docs/development/observability.md`
- 쓰기 원칙 · 잠금 순서: `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:products/day/20-spec/spec-000-data-model.md` §2.2

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/para/areas/concept/back/external-write-queue.md` — 잠금 순서(병원 → 순서 키 → 방문 → 행) · 원천 사본은 「바뀐 것만」

## 2. 배경 / 무엇을 바꾸나 (사용자 결정 2026-12-07 — 다시 열지 않음)

DB(B1ms 2GB · dev · prod 함께)에 동기화가 10초마다 같은 값을 다시 써서 prod `customer` 522행에 UPDATE 513만 · `visit` 475만 · `external_ref` 2,751만, 자동 분석이 거의 매분 돈다. 12-07 prod 데드락 1건 = 일정 「KOS 키 보충」(방문 잠금 없이 행 하나씩) × 구매 회차 처방 반영(방문 잠금 + 여러 행 한 문장)이 같은 방문 행을 다른 순서로 잡음. **동기화 결과(화면 값 · 판정)는 바뀌면 안 된다** — 같은 값 반복 쓰기와 잠금 엇갈림만 없앤다.

| # | 할 것 | 리포트 |
|---|---|---|
| A | **데드락**: KOS 키 보충이 방문 행을 고치기 전에 `lock_visits`(정한 순서)를 잡는다. 잠금 순서 원칙(병원 → 순서 키 → 방문)과 어긋나는 다른 경로가 생기지 않는지 확인 · `apply_isolated` docstring 「deadlock 없음」 바로잡기 | F1 · F7 |
| B | **값 같으면 안 쓰기**: `SyncTable.write` · `Refs.link` · 고객 upsert 의 `ON CONFLICT DO UPDATE` 에 `WHERE (칸) IS DISTINCT FROM excluded.(칸)`. `Refs.link` 는 `RETURNING` 으로 id 를 받으니 건너뛴 행 id 가 빠지지 않게 꼴을 바꾼다(예: 기존 id 먼저 읽기 · 또는 `DO UPDATE ... WHERE` + 빠진 것 SELECT). `updated_at` 을 「마지막 동기화 시각」으로 읽는 곳(`VisitTask.updated_at` — `crm_connections.py:340` · `visit_payment_sync.py:131` 등)을 **전수 grep** 해 뜻이 깨지면 그 칸만 따로 처리 | F3 |
| C | **고객 유형**: `write_customer_type` 을 「값이 다를 때만」 + 묶음 한 문장. `customer_type_observed_at` 순서 가드가 늦게 온 옛 응답을 막는 뜻은 지킨다(리포트 F5 위험 — 방법은 네가 정하고 리포트에 근거) | F5 |
| D | **처방 확인 시각을 병원 단위로**: 구매 회차가 오늘 방문 전체에 `prescriptions_observed_at` 을 10초마다 쓰는 것(`sync_schedule_sales.py:107~115`)을 없앤다. 「마지막으로 처방을 확인한 시각」은 **병원 단위 한 곳**(DB 칸 또는 기존 병원 연결 행 — 네가 정하되 alembic 필요하면 0041 · head 이어지게)에 두고, 방문 행엔 `prescriptions_read_ok` 같은 방문별 값이 **바뀔 때만** 쓴다. 고객 상세 처방전 버튼 3상태(`services/customers.py:~438` — 처방 있음 / 처방 없음 / 불러오지 못했어요)의 판정 결과는 지금과 같아야 한다 | F2 |

넣지 않는 것: F4(`external_ref.synced_at`) · F6(병원 잠금 범위) — 사용자 결정으로 이번 아님.

## 3. 계약

화면 · API 응답 모양 변경 없음. 처방전 버튼 3상태 판정 · 동기화 반영 값은 그대로.

## 4. 먼저 읽을 핵심 파일

- `backend/day/emr/sync_kos_keys.py:285~311 · :689` · `backend/day/services/emr_kos_keys.py:115~127` · `backend/day/emr/sync_tasks.py`(`lock_visits`)
- `backend/day/emr/sync_persistence.py:27` · `backend/day/emr/sync_references.py:293~307` · `backend/day/emr/sync_schedule_customers.py:90 · :108~126 · :169`
- `backend/day/emr/sync_schedule_sales.py:55~115` · `backend/day/services/emr_sale_sync.py:431~442` · `backend/day/services/customers.py:420~450`

## 5. allowed_paths

- `backend/day/**` · `backend/tests/**` · `backend/migrations/versions/**`(필요할 때만) · `docs/development/observability.md`(데드락 설명 한 곳)

## 6. 구현 단계

1. 리포트 · 코드 읽기 → A ~ D 설계를 리포트 첫 절에 짧게(특히 B 의 `Refs.link` 꼴 · C 의 순서 가드 · D 의 저장 위치).
2. A → B → C → D 순서로 구현 + 시험: (a) 같은 값 두 번 동기화 → 두 번째 UPDATE 0행(행 `xmin` 또는 `updated_at` 불변) (b) 값이 바뀌면 반영 (c) `Refs.link` 가 기존 · 새 행 id 를 모두 돌려줌 (d) 처방 3상태 판정 회귀 (e) 키 보충이 방문 잠금을 잡는지.
3. 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-survey/be-1-report.md`: 바꾼 것 · 설계 판단 · 시험 · 남은 위험.

## 7. 범위 제약 — 하지 말 것

- 커밋 · push · PR 금지. dev · prod 서버 · 공유 DB 쓰기 금지(시험은 로컬 compose DB). 사용자 포트 · 프로세스 · docker 스택 켜고 끄기 금지(시험용 테스트 DB 는 레포 규칙대로).
- 화면 · 문구 변경 금지. 위 A ~ D 밖 리팩터링 금지.

## 8. 검증

```
cd backend && uv run pytest -q <만들거나 고친 테스트 + 동기화 관련 시험(emr · sync · customers)> · uv run mypy(전체) · uv run ruff check · ruff format --check · 모듈/import 바뀌면 taut-check(scripts/devtools/checking.py 와 같은 명령). 실행 못 한 검증은 사유와 함께 pending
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
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: DB 부담 줄이기 A~D" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
