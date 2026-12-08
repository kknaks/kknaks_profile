# [planner] 코드에 먼저 들어간 처방 확인 칸 · 동기화 쓰기 규칙을 스펙에 맞춤 (CENTURION_DAY #333 · #337)

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-db-lock-spec-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

이번 일은 **이미 dev 에 머지된 코드(사실)를 스펙에 적는 동기 작업**이다. 새 정책을 만들지 않는다. 코드가 원천이다.

- 코드: CENTURION_DAY `origin/dev` 의 머지 커밋 `d855df18`(PR #337). 읽기는 canonical 에서 **`git -C /Users/kknaks/git/CENTURION_DAY show d855df18` · `git show origin/dev:<경로>` 로만**(checkout · pull 금지).
  - 그 앞 커밋 `b45ff96a`(12-01 · 다른 개발자 「방문 메모 편집과 처방 표시 보강」)가 `visit.prescriptions_observed_at` · `visit.prescriptions_read_ok` 와 고객 이력 처방 3상태를 들였고, 스펙엔 없다. 같이 적는다.
- 조사 · 구현 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/_archive/day/day-db-lock-survey/research-1-report.md`(Q1 데드락 · Q3 반복 UPDATE) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/_archive/day/day-db-lock-survey/be-1-report.md` §0(설계) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/_archive/day/day-db-lock-survey/be-2-report.md`(W-1 · W-2) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/_archive/day/day-db-lock-survey/review-1-report.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/_archive/day/day-db-lock-survey/review-2-report.md`
- 스펙: `products/day/20-spec/spec-000-data-model.md`(§2 공통 규칙 · §3 `hospital` · `visit` · §4A.1 `hospital`) · 동기화 계약은 `spec-002-procedure-board.md` §(1107 줄 근처 「KOS → DAY 동기화」) · SPEC-000 §2.2(쓰기 원칙)

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/para/areas/concept/db/database-lock.md` 「잠금 이름이 달라도 행은 만난다」 — 잠금 순서 문장의 기준
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/para/areas/concept/db/dml.md` 「upsert 는 값이 같으면 쓰지 않는다」 — 같은 값 안 쓰기 · 예외의 기준

## 2. 배경 / 무엇을 바꾸나

prod DB 데드락 · 반복 UPDATE(#333)를 고친 #337 이 스펙보다 먼저 dev 에 들어갔다(doc-first 어김). 스펙을 코드와 맞춘다. 바뀐 사실은 넷이다.

1. **칸**: `hospital.prescriptions_checked_at`(timestamptz · nullable · migration 0044 · 오늘 구매 회차가 쓰는 「병원 단위 처방 확인 시각」) · `visit.prescriptions_observed_at` · `visit.prescriptions_read_ok`(b45ff96a · 스펙 누락). 각 칸의 뜻 · 누가 언제 쓰나 · NULL 의 뜻.
2. **고객 이력 처방 3상태**(recorded / empty / unavailable — 화면 「처방 있음 · 처방 없음 · 불러오지 못했어요」 — 화면 문구는 코드 · 기존 스펙에 있는 그대로만): 판정 = `last_checked(방문 시각, 병원 시각)` = 둘 중 늦은 것 · 방문 시각 없으면 「본 적 없음」. 회차에서 일정 매핑에 실패해 빠진 오늘 방문은 `prescriptions_read_ok` = NULL → unavailable(be-2 W-1). 방문 행은 처음 볼 때 · read_ok 가 바뀔 때만 쓴다. 날짜 최신화 · 백필은 방문마다 시각을 쓴다. 3상태가 이미 어느 화면 스펙에 적혀 있으면 거기를 고치고, 없으면 데이터 모델 쪽에 판정만 적고 화면 스펙 누락은 보고에 적어라.
3. **동기화 쓰기 규칙**: upsert 는 값이 같으면 쓰지 않는다(`IS DISTINCT FROM`) → DAY 표 `updated_at` = 「마지막 실제 변경」(§2 의 「DAY 테이블에는 생성 · 수정 · 삭제 시각만」과 맞는지 확인). 예외 = `external_ref.synced_at` 을 응답 스냅숏 도장으로 비교하는 종류(구매 · 시술권 묶음 · 세트 · 시술권 · 선불카드 — `SNAPSHOT_STAMPED`)는 매번 쓴다. 고객 유형 순서 가드는 「값이 다를 때만 쓰고 쓸 때만 관측 시각 갱신」(be-1 §0 C).
4. **잠금 순서**: 동기화 반영의 잠금 순서 = 병원 advisory → 순서 키 → 방문(id 순) → 행(id 순). KOS 키 보충도 행 쓰기 전에 방문 잠금을 잡는다. 방문 300개 넘는 묶음(백필)은 방문 잠금을 생략하고 셈 `visit_lock_skipped` + WARNING. 잠금 순서가 이미 스펙 어딘가(SPEC-000 §2.2 · spec-002 동기화 절)에 있으면 거기에 보태고, 없으면 동기화 계약 절에 둔다.

## 3. 계약

해당 없음(코드 변경 없음 · 스펙만).

## 4. 먼저 읽을 핵심 파일

- `git show origin/dev:backend/day/emr/sync_schedule_sales.py` — `last_checked` · `apply_prescriptions(hospital_checked=, unread=)`
- `git show origin/dev:backend/day/services/customers.py` 420 ~ 490 줄 — 3상태 판정
- `git show origin/dev:backend/day/emr/sync_references.py` — `SNAPSHOT_STAMPED`
- `git show origin/dev:backend/day/emr/sync_persistence.py` · `emr/sync_tasks.py`(`lock_row_visits` · `ROW_VISIT_LOCK_LIMIT`) · `emr/sync_kos_keys.py`
- `git show origin/dev:backend/migrations/versions/20261208_0044_prescriptions_checked.py`
- 스펙 쪽은 **쓰는 곳을 전부 grep** 해서 정하라: `처방` · `prescription` · `updated_at` · `synced_at` · `advisory` · `lock_visits` · `잠금` 이 나오는 products/day/ 전 문서.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. 위 grep 으로 고칠 자리 전수 표(파일:줄 · 지금 문장 · 코드 사실 · 고칠 것)를 먼저 만든다.
2. spec-000 데이터 모델: `hospital`(§3 또는 §4A.1 — 기존 칸 표가 있는 쪽) · `visit` 칸 표에 칸 3개. 개정 머리말(날짜 2026-12-08 · 근거 CENTURION_DAY#333 · #337 `d855df18` · b45ff96a)을 이 스펙의 기존 개정 표기 방식대로.
3. 3상태 판정 · 동기화 쓰기 규칙 · 잠금 순서를 위 §2 대로 해당 절에.
4. `log.md` 에 한 줄(기존 형식) · 20-spec.md 목차 요약 줄이 이 내용을 담아야 하면 맞춘다.
5. lint.

## 7. 범위 제약 — 하지 말 것

- 새 정책 · 코드에 없는 동작 · 화면 문구를 짓지 않는다. 코드와 다르게 적고 싶으면 고치지 말고 보고에 「코드 ↔ 스펙 다름」으로 적는다.
- F4(`external_ref.synced_at` 엔터티별 분리) · F6(병원 잠금 범위) 는 정해지지 않은 후보다 — 적더라도 OQ 로만.
- 14시 메모리 · 인프라 내용은 스펙 대상 아님.
- 다른 제품(products/nexus 등) 손대지 않는다.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 보고 파일: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/spec-1-report.md`(전수 표 · 바꾼 곳 · 코드 ↔ 스펙 다름 · lint 수치)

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
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
