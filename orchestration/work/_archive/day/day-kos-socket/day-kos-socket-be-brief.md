# [backend] 동기화 upsert — 값이 같은 행은 UPDATE 하지 않는다 (DB 부하)

너는 **day `backend` 워커**다. **너는 앞 맥락이 하나도 없다** — 이 브리프와 아래 문서가 전부다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket`
base 브랜치: `origin/dev`(`ec663a8b`) → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

같은 워크트리를 쓰는 다른 워커는 지금 없다.

## 1. SSOT — 먼저 읽을 것

- 이 브리프 §2 의 실측 수치가 근거다. **동작 변경이 없는 성능 수정**이라 새 SPEC 은 없다 — 기존 SPEC 의 동기화 규칙(누가 이기나 · observed_at · synced_at 의미)을 **그대로 지키는 것**이 계약이다.
- 기존 규칙이 적힌 곳은 코드 주석과 docstring 이다(`backend/day/tasks/emr.py` 머리 · `backend/day/emr/sync_*.py` 각 머리). 거기 없는 규칙을 만들지 마라.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 는 10초마다 병원별로 KOS 의 오늘 일정 · 고객 · 작업을 전부 다시 읽어 DB 에 upsert 한다
(`backend/day/tasks/emr.py` `sync_schedules`). 그런데 upsert 가 **값이 같아도 매번 UPDATE** 한다 —
대표가 `backend/day/emr/sync_persistence.py` `SyncTable.write`:
`on_conflict_do_update(set_={…전부…, "updated_at": func.now()})` 에 **WHERE 가 없다.**

2026-12-08 운영 DB(같은 서버에 `day_dev` · `day_prod`, Azure B1ms 1 vCore) 실측:

| 테이블 (day_prod) | 살아 있는 행 | 누적 UPDATE |
|---|---|---|
| external_ref | 11,450 | 29,704,049 |
| visit_task_staff | 4,109 | 11,045,465 |
| visit_task | 1,852 | 6,370,665 |
| customer | 552 | 5,709,774 |
| visit | 588 | 5,352,134 |
| visit_occupied_resource | 592 | 4,350,832 |

day_dev 도 같은 꼴. DB CPU 가 이틀 사이 평균 12% → 25%(최대 51%)로 올랐고 버스트 크레딧이 줄기 시작했다.
`UPDATE day_prod.customer SET customer_type_id=…, customer_type_observed_at=…` 도 30만 회.

**바꿀 것**: 동기화가 쓰는 upsert/UPDATE 가 **실제로 값이 바뀐 행만** 쓰게 한다
(Postgres `ON CONFLICT … DO UPDATE … WHERE (칸들) IS DISTINCT FROM (excluded 칸들)` 꼴).
값이 같으면 행을 건드리지 않으므로 `updated_at` 도 그대로 남는다.

## 3. 계약 — 지켜야 할 것

- **동기화 결과(DB 에 남는 값)는 바뀌기 전과 같아야 한다.** 바뀐 행만 쓴다는 것 말고는 동작이 같다.
- 기존 가드(`observed_at <=` · `external_updated_at >=` · `synced_at >=` · `keep_updated_at` 같은 「옛 스냅샷이 새 값을 덮지 않는다」 조건)는 **그대로 두고**, 「값이 다를 때만」 조건을 **AND 로 더한다.**
- 반환값 의미: 지금 `write()` 가 `len(rows)`(시도한 행 수)를 돌려준다. 이 값을 쓰는 곳(로그 · 결과 집계 · 테스트)을 전부 찾아 **의미가 바뀌어도 되는지** 판단해라. 바뀌면 안 되면 그대로 두고, 「실제 쓴 행 수」가 필요하면 따로 둔다.

### ⚠ 「마지막으로 본 시각」 칸 — 값 비교에서 빼면 안 되는지 먼저 판단

어떤 칸은 **값이 같아도 매번 갱신되는 것 자체가 의미**일 수 있다. 바뀐 행만 쓰게 하면 그 칸이 멈춘다.

- `updated_at` — 읽는 곳 전수 grep(`git grep -n '\.updated_at' -- backend/day`, 약 31곳). 동기화 대상 테이블의 `updated_at` 을 「최근에 동기화로 확인됨」처럼 쓰는 곳이 있는지.
- `external_ref.synced_at` — 읽는 곳: `sync_holdings_keys.py:47` · `sync_purchase_keys.py:45` · `sync_references.py:289` 등. 「이번 회차에 보였다 / 사라졌다」 판단에 쓰이면 **값 비교 대상에서 빼지 말고**(= 매번 갱신 유지) 그 테이블은 이유와 함께 보고.
- `*_observed_at` (customer_type_observed_at · name_observed_at) — 순서 가드에 쓰인다. 값이 같을 때 observed_at 을 안 올리면, 그 뒤 들어온 **옛 관측**이 가드를 통과해 덮을 수 있는지 따져라. 덮을 수 있으면 그 칸은 손대지 말고 보고.

**판단이 안 서면 그 테이블은 건드리지 말고 보고한다.** 일부 테이블만 줄여도 효과가 있다 — 위 표의 상위가 우선.

## 4. 먼저 읽을 핵심 파일 — 전수

동기화 경로의 upsert/UPDATE 는 아래 grep 으로 **전부** 찾는다. 목록은 출발점일 뿐이다 — 빠진 게 있으면 그것도 대상이다.

```
git grep -n 'on_conflict_do_update\|\.values(' -- 'backend/day/emr/sync_*.py' 'backend/day/services/emr_*.py' 'backend/day/services/ext_sync.py' 'backend/day/services/visit_payment_sync.py'
```

코디가 미리 찾은 곳(2026-12-08 `ec663a8b`):

- `backend/day/emr/sync_persistence.py:22-35` — `SyncTable.write` (주범 · visit · visit_task · visit_task_staff · visit_occupied_resource 등 `sync_tables.py` 의 표가 전부 이걸 쓴다)
- `backend/day/emr/sync_tables.py` — 어느 테이블이 어떤 `conflict`/`columns` 로 묶였는지
- `backend/day/emr/sync_references.py:260-310` — external_ref upsert (가드 · synced_at · keep_updated_at)
- `backend/day/emr/sync_schedule_customers.py:75-128` — customer_type upsert · `write_customer_type` UPDATE · 아래 customer upsert
- `backend/day/emr/sync_kos_keys.py:506,536` · `sync_kos_keys_hospital.py:148` · `sync_sale_writes.py:57` · `services/ext_sync.py:219`
- 동기화가 아닌 곳(auth · board_* · notifications · write_stage 등)은 **범위 밖** — 조작 한 번에 한 번 도는 쓰기라 부하와 무관하다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/emr/sync_*.py` · `backend/day/emr/sync_persistence.py` · `backend/day/services/emr_*.py` · `backend/day/services/ext_sync.py` · `backend/day/services/visit_payment_sync.py` — 위 grep 이 잡은 동기화 쓰기
- `backend/tests/` — 위에 해당하는 테스트 추가 · 수정
- 마이그레이션(alembic) **없음** — 스키마를 바꾸지 마라.

## 6. 구현 단계

1. §3 「마지막으로 본 시각」 판단을 먼저 한다 — 테이블별로 「값 비교 적용 / 제외(이유)」 표를 만든다.
2. `SyncTable.write` 에 「바뀐 칸이 하나라도 있을 때만」 WHERE 를 붙인다. `columns` 가 비교 대상(owned columns)이다 — `updated_at` 은 비교에서 뺀다. NULL 비교는 `IS DISTINCT FROM`.
3. §4 의 나머지 upsert/UPDATE 에 같은 처리를 하되, 기존 가드와 AND.
4. 테스트: 테이블(또는 `SyncTable`) 단위로
   - 같은 행을 두 번 쓰면 두 번째는 **UPDATE 0건**(예: `xmin` 또는 `updated_at` 이 그대로)
   - 칸 하나만 바뀌면 그 행만 갱신
   - 기존 가드(옛 스냅샷)가 여전히 막는지 — 기존 테스트가 있으면 그대로 통과
5. 기존 동기화 테스트 전부 통과.

## 7. 범위 제약 — 하지 말 것

- 동기화 주기 · 잠금 · 태스크 구조 · KOS 호출 수는 건드리지 마라(다음 단계 소켓 작업 몫).
- 스키마 · 마이그레이션 · 인덱스 추가 금지.
- 공유 dev/prod DB 에 붙지 마라. 측정은 코디가 배포 뒤에 한다.
- 사용자 포트 · 프로세스 · 로컬 스택을 내리거나 재시작하지 마라.

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

추가로 동기화 테스트 묶음(`backend/tests/` 중 sync · emr 관련) 한 번.

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 리포트를 `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/be-report-1.md` 에 남긴다: 테이블별 적용/제외 표 · 반환값 판단 · 변경 파일 · 테스트 수치.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_85c1d153-b9d3-4898-ac91-10e5e974f8c8 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
