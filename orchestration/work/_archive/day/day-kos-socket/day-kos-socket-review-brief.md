# [reviewer] 1단계 검수 — 동기화 upsert 「값이 같으면 UPDATE 안 함」

너는 **day `reviewer` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket`
base 브랜치: `origin/dev`(`ec663a8b`) → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

backend 워커는 작업을 끝내고 대기 중이다 — 워크트리를 고치지 마라(read-only).

## 1. SSOT — 먼저 읽을 것

- 발주서(계약): `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/day-kos-socket-be-brief.md` — 특히 §2 실측 · §3 계약 · §7 하지 말 것
- backend 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/be-report-1.md` — 테이블별 적용/제외 판단과 근거

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 는 10초마다 오늘 일정 전체를 KOS 에서 다시 읽어 upsert 한다. upsert 가 값이 같아도 매번 UPDATE 해서 운영 DB(B1ms, dev·prod 공용) CPU 가 오르고 있다. 이번 변경은 **동작을 바꾸지 않고** 값이 바뀐 행만 쓰게 하는 성능 수정이다. 변경은 `git -C <워크트리> diff` + 미추적 새 테스트 1개.

## 3. 판정할 것

1. **동작 동일성**: DB 에 남는 값이 바뀌기 전과 같은가. `IS DISTINCT FROM` 비교 대상(`SyncTable.columns` · ext_sync `owned`)이 `set_` 로 쓰는 칸과 **정확히 같은가** — 쓰는 칸인데 비교에서 빠지면 그 칸만 바뀐 행이 안 써진다(데이터 누락). `sync_tables.py` 의 표 정의를 전부 대조해라.
2. **`updated_at` 의미 변화**: 리포트가 짚은 두 곳(`services/visit_payment_sync.py:131` · `services/crm_connections.py:340`)이 맞는 판단인지, 그 밖에 동기화 대상 테이블의 `updated_at` 을 읽는 곳이 빠졌는지 **전수 grep** 으로 확인.
3. **제외 판단 타당성**: external_ref · customer_type · write_customer_type · prescriptions_observed_at 을 뺀 근거가 맞는가. 반대로 「이미 적용돼 있음」이라 한 곳들이 정말 그런가.
4. **sync_kos_keys 되살림** `where=deleted_at IS NOT NULL` — 살아 있는 행이 충돌할 때 동작이 같은가(전에는 deleted_at=None 으로 덮어 결과 같음).
5. **반환값** `len(rows)` 유지 — 호출자 의미가 안 바뀌는가.
6. **SyncTable 을 쓰는 비동기화 경로**(room_settings_writes · staff_role_management) — 화면 저장에서 같은 값이면 안 써지는 것이 문제 되는 곳이 없는가.
7. 새 테스트가 회귀를 실제로 잡는가(되돌리면 실패하는가 — 리포트 주장 재확인 권장).
8. 이 브리프 범위를 넘은 변경(스키마 · 주기 · 잠금 · 다른 파일)이 없는가.

## 4. 먼저 읽을 핵심 파일

- `backend/day/emr/sync_persistence.py` — `SyncTable.write`
- `backend/day/emr/sync_tables.py` — 표마다 `conflict` · `columns`
- `backend/day/services/ext_sync.py:200-235` — 고객 upsert
- `backend/day/emr/sync_kos_keys.py:500-512`
- `backend/day/emr/sync_references.py:250-320` — 제외된 external_ref
- `backend/tests/day/emr/test_sync_table_unchanged.py` — 새 테스트

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-report-1.md`

## 6. 진행

1. §1 을 읽는다. 2. diff 와 §4 를 읽는다. 3. §3 항목마다 PASS/WARN/FAIL + 근거(파일:줄). 4. 종합 판정 PASS / WARN / FAIL 과 FAIL 이면 고칠 것 목록.

## 7. 하지 말 것

- 코드 수정 · 커밋 · push 금지. 공유 dev/prod DB 접속 금지. 사용자 포트 · 프로세스 · 로컬 스택 건드리지 않기.
- 범위 밖 개선 제안(external_ref 재설계 등)은 「다음 작업 후보」로만 적고 판정에 넣지 않는다.

## 8. 검증

```
cd <워크트리> && ./scripts/test.sh backend/tests/day/emr/test_sync_table_unchanged.py backend/tests/day/emr — 1회. 테스트 DB 는 test.sh 의 일회용 격리 인프라. 공유 STG·PROD 금지. 실행 못 한 검증은 사유와 함께 pending
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_e7a44750-f529-4eaf-a338-c0ed89e0058e \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
