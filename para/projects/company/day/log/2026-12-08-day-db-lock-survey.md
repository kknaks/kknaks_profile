# 작업 요약 — day-db-lock-survey (day)

기간: `2026-12-07` ~ `2026-12-08`
결과: Code PR CENTURION_DAY#337 → **dev 스쿼시 머지 `d855df18` → dev 배포(12-08 · migration 0044)** · 이슈 #333 닫음(인프라 요청은 남김) · prod 는 다음 주 dev → stg → prod. 스펙은 뒤따라 동기 — mediness#984 main `1635bf85`(§8 · 작업 day-db-lock-spec).

## 1. 무엇을 했나

인프라 담당자가 이슈 #333 으로 prod DB 로그의 데드락 · advisory 잠금 대기 · 반복 UPDATE · 스키마 불일치 오류를 올렸다. 같은 시기 12-04 14시에 prod 요청이 30초쯤 멈춘 일(Sentry 타임아웃)이 있었고, 사용자는 「쓰기 큐 · 트랜잭션을 단 탓 아니냐」를 의심했다.

- 먼저 코디가 Sentry CLI · Log Analytics · DB(SELECT 만)로 12-04 를 보았다. 같은 초에 prod 의 평범한 SELECT 도 실패했다 → 쓰기 큐가 아니라 **DB 서버 전체 정지**다. 14시 KST 무렵 DB 메모리가 기본 70% 에서 87 ~ 96% 로 뛰는데, Postgres 안에는 그 시각에 큰 일이 보이지 않았다 → Azure 플랫폼 쪽으로 추정하고, #333 에 인프라 확인(05 UTC 전후 활동 · B2s 증설)을 요청했다.
- 조사 워커(research-1)가 #333 의 네 질문에 답했다. ① 데드락 = KOS 키 보충(병원 잠금만 · 행마다 UPDATE) × 구매 회차 처방 반영(방문 잠금 · 여러 행 한 문장)이 같은 방문 행을 **다른 순서로** 잠금 ② advisory 1초 = 일정 회차가 병원 잠금을 쥔 동안 쓰기 확인이 기다림 ③ 반복 UPDATE = `ON CONFLICT DO UPDATE` 가 같은 값도 매 10초 씀 ④ 스키마 오류 = 앱이 아니라 **우리 조사 워커의 손 SQL**.
- 사용자 결정: 핫픽스 아님 · 앱 재배포 없음 · dev 일반 경로. 고친 범위 A 데드락 · B 같은 값 안 쓰기 · C 고객 유형 · D 처방 확인 시각 병원 단위.
- backend 3차(1차 구현 · 2차 검수 W-1 · W-2 · 3차 dev 리베이스와 migration 번호 0041 → 0044) · 검수 2차 PASS → dev 머지 · 배포.

## 2. 적용한 기술·개념

- **데드락은 「같은 행을 다른 순서로」 — 잠금 순서를 한 줄로 맞춘다** · [[external-write-queue]] · [[database-lock]]
  - 왜 이걸 골랐나: 두 경로가 잡는 advisory 가 달라(보충 = 병원, 구매 = 방문들) advisory 로는 줄이 서지 않고 행 잠금에서 바로 만났다. 보충도 **행을 쓰기 전에 고칠 방문들의 잠금을 id 순서로** 잡게 했다(`lock_row_visits`). 순서 = 병원 → 순서 키 → 방문 → 행. `update_rows` 의 행 순서도 id 정렬. 병원 잠금 범위를 줄이는 안(F6)은 ext 쓰기의 동시성 보호를 다시 여는 거라 뺐다.
  - 무엇이 어려웠나: 이슈 본문은 로그에 찍힌 `consultation_info_note` UPDATE 를 「실패한 문장」으로 적었지만, 그건 **이긴 쪽** 문장이었다. 진 쪽 문장은 로그에 없었다. DB pid 두 개와 앱 로그의 실패 · 성공 시각이 같은 1초에 맞는 것으로 짝을 확정했다. 코드 docstring 의 「deadlock 없음」은 같은 회차끼리만 맞는 말이었다(sales 회차는 다른 Redis 잠금). 방문 300개 넘는 묶음(달 단위 백필)은 잠금 표 한도 때문에 잡지 않고 셈 · WARNING 만 남긴다(검수 W-2).
  - 근거: `research-1-report.md` Q1 · `backend/day/emr/sync_tasks.py` `lock_row_visits` · `sync_kos_keys.py` · `review-1-report.md` W-2

- **upsert 는 값이 같으면 쓰지 않는다 — `ON CONFLICT … WHERE … IS DISTINCT FROM`** · [[external-write-queue]] · [[dml]]
  - 왜 이걸 골랐나: 10초마다 오늘 방문 · 작업 · 고객 · 외부 키 수백 행을 같은 값으로 다시 써서, autoanalyze 가 거의 매분 돌았다(`UPDATE customer SET customer_type_id …` 7만 회). 「기존 id 를 먼저 읽고 바뀐 것만」 안은 동시 회차 INSERT 경쟁이 남아 버렸다.
  - 무엇이 어려웠나: ① `RETURNING` 으로 id 를 받는 `Refs.link` 는 건너뛴 행이 결과에서 빠진다 → 빠진 외부 id 만 다시 SELECT. ② `synced_at` 을 「이 응답의 스냅숏 도장」으로 비교하는 종류(구매 · 시술권 · 카드)는 건너뛰면 보충이 통째로 걸러져 **그대로 매번 쓴다**(`SNAPSHOT_STAMPED` · F4 로 넘김). ③ `updated_at` 을 읽는 곳을 전수 grep 했다 — `VisitTask.updated_at` 두 곳뿐이고, 뜻이 「마지막 변경」이 되어 오히려 맞아졌다. ④ 순서 가드는 「값이 다를 때만 쓰고, 쓸 때만 관측 시각 갱신」이라 A→B→A 로 빨리 돌아오면 옛 값이 10초쯤 보일 수 있다(검수 W-3 · 수용).
  - 근거: `research-1-report.md` Q3 · `emr/sync_persistence.py` · `emr/sync_references.py` · `emr/sync_schedule_customers.py` · `be-1-report.md` §0

- **「확인한 시각」은 행마다가 아니라 묶음 단위로 — 처방 3상태를 병원 시각으로** · [[dml]]
  - 왜 이걸 골랐나: 고객 이력의 처방 버튼(처방 있음 / 없음 / 불러오지 못했어요)은 「최근에 처방을 확인했나」가 필요해 방문 행마다 10초마다 시각을 썼다. 구매 회차는 오늘 방문 전부를 함께 보므로 그 시각은 병원 하나로 충분하다 → `hospital.prescriptions_checked_at`(0044), 방문 행은 `prescriptions_read_ok` 가 바뀔 때만. 판정 = `max(방문 시각, 병원 시각)`.
  - 무엇이 어려웠나: 회차가 일부 방문을 못 읽은 날(KOS 일정 한 행이 깨짐)은 병원 시각이 신선해서 「처방 없음」으로 잘못 보일 수 있었다(검수 W-1). 사용자 결정 「3상태 판정은 지금과 같다」를 지키려, 어댑터가 빠진 방문 id 를 `RunResult.sales_unread` 로 넘기고 그 방문은 read_ok 를 NULL 로 바꿔 「불러오지 못했어요」로 보이게 했다.
  - 근거: `review-1-report.md` W-1 · `be-2-report.md` · `review-2-report.md` · `backend/migrations/versions/20261208_0044_prescriptions_checked.py`

- **「DB 가 느렸다」를 앱 · DB · 플랫폼으로 가르기 — 같은 초에 무엇이 같이 죽었나** · [[monitoring]]
  - 왜 이걸 골랐나: 쓰기 큐 · 트랜잭션 탓이면 그 경로만 느려야 한다. 같은 초에 트랜잭션 없는 prod SELECT 도 실패했고, dev · prod 가 같은 DB 서버(2 GB)를 쓴다 → 서버 전체 문제. Postgres 로그 · Query Store 에는 그 시각에 큰 쿼리 · 임시 파일 · 1초 넘는 정리가 없었다 → 플랫폼 쪽 추정. 반복 UPDATE 가 메모리에 보탠 몫은 「가늠 안 됨」으로 적었다.
  - 무엇이 어려웠나: Azure 권한이 PG 리소스 Reader 뿐이라 리소스 그룹 목록이 막혔다 → 워크스페이스 · 리소스 지정 지표로 우회했다. KQL 에서 `first` · `last` 는 예약어라 칸 이름을 바꿨고, `2>/dev/null` 이 그 오류를 숨겨 한동안 「결과 없음」으로 읽었다. Query Store 는 급등 구간(14:01 ~ 14:08 KST)을 덮지 못한다.
  - 근거: `research-1-report.md` Q5 · CENTURION_DAY#333 댓글 · `docs/development/observability.md`(이번에 확인 방법 보강)

## 3. 막혔던 것 / 사고

- **조사 워커의 손 SQL 이 prod 로그에 스키마 오류로 남음** — #333 의 「스키마 불일치 오류」 두 건이 우리 워커가 칸 · enum 을 확인하지 않고 dev · prod 를 한 루프로 친 SELECT 였다. 인프라 담당자가 앱 문제로 보고 이슈를 올렸다. → researcher · fix 규칙에 「손 SQL 전 칸 · enum 확인 · dev · prod 한 루프 금지」를 넣었다.
- **migration 번호 충돌** — 12-07 origin/dev 위에서 `0041` 로 만들었는데, 그사이 dev 에 `0041_room_type` · `0042` · `0043` 이 들어왔다. 사용자가 「dev 리베이스 해야 하지 않냐」고 짚어 드러났다 → be-3 이 `0044` 로 바꾸고 한 커밋으로 리베이스(충돌 2 · 정형검증 지문 다시 맞춤). **→ PR 을 머지하기 전에 dev 가 움직였는지, alembic head 가 이어지는지 다시 본다.**
- **squash 잔상** — 마감 dry-run 이 코드 워크트리를 「미머지 의심」으로 멈췄다. 머지 커밋 `d855df18` 과 파일 blob 이 같은 것을 확인하고 origin/dev 에 맞췄다(머지 뒤 dev 가 더 움직여 origin/dev 와 직접 비교하면 다름 — 머지 커밋과 비교해야 함).

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-07 | #333 을 조사 워커로 먼저 본다 | 사용자 「응 일단 조사 해보자」 |
| 2026-12-07 | 고침 = dev 일반 경로 · 핫픽스 아님 · 앱 재배포 없음 | 사용자 「앱도 재배포 해야해? 핫픽스로 가야하나」 → 서버만 · 급하지 않음 |
| 2026-12-07 | 범위 A 데드락 · B 같은 값 안 쓰기 · C 고객 유형 · D 처방 확인 시각 병원 단위 · F4 · F6 제외 | research-1 고칠 후보 · 사용자 승인 |
| 2026-12-07 | 처방 3상태 판정은 지금과 같게 → W-1 은 안 (a)(빠진 방문 = 불러오지 못했어요) | 사용자 「처방 확인」 질의 · review-1 |
| 2026-12-07 | W-2 셈 + WARNING · W-3 수용(다음 회차가 바로잡음) | review-1 · 코디 판단 |
| 2026-12-07 | fix 워커(로그 기반 원인 탐색 · 읽기 전용)를 day 설정에 추가 | 사용자 「fix 워커로 각종 로그 보고 원인 탐색」 |
| 2026-12-07 | 14시 메모리 = 플랫폼 추정 · 인프라에 확인 · B2s 증설 요청 | 조사 · 사용자 「응」(#333 댓글) |
| 2026-12-08 | 스펙은 뒤따라 동기 · 회고는 이 문서에 합침 | 사용자 「스펙만 맡기고 회고에 바로 넣고 프로필도」 |
| 2026-12-08 | dev 리베이스 · migration 0044 · #337 dev 머지 · 배포 · #333 닫음 | 사용자 「dev 리베이스」 · 「머지 하고 배포」 · 「열린 이슈 닫고」 |

## 5. 날짜별 로그

- `2026-12-07` Sentry 이벤트 · CLI · 12-04 타임아웃 = DB 서버 정지 · 14시 메모리 실측 · #333 조사(research-1) · 범위 결정 · backend 1차 · 검수 1 WARN · backend 2차 · 검수 2 PASS · PR #337 · fix 워커 설정 · #333 인프라 요청 댓글
- `2026-12-08` dev 리베이스(be-3 · 0044) · #337 dev 머지 `d855df18` · dev 배포 · #333 닫음 · 마감 · 스펙 동기(planner 2차 · 검수 2차 PASS · mediness#984)

## 6. 산출물

- code PR: MediSolveAIDev/CENTURION_DAY#337 → dev `d855df18`(브랜치 커밋 `f4342f0e`)
- 이슈: MediSolveAIDev/CENTURION_DAY#333(닫음 · 인프라 요청 댓글 2)
- 설정: `orchestration/roles/day/fix/` · `orchestration/config/projects/day.json` `workers.fix` · `roles/day/researcher/rules.md`(손 SQL 규칙)
- spec PR: MediSolveAIDev/mediness#984 → main `1635bf85`(DAY-SPEC-000 개정 ⑬ · 002 개정 ㊵ · system.md OQ 표시)
- 리포트: `research-1-report.md`(Q1 ~ Q5 · 고친 뒤 비교 기준값 12-07 10:17 UTC) · `be-1 ~ 3-report.md` · `review-1-report.md`(WARN) · `review-2-report.md`(PASS)

## 7. 잔여

- **dev 효과 확인**: `pg_stat_user_tables` n_tup_upd · autoanalyze 를 research-1 기준값(12-07 10:17 UTC)과 비교 — 배포 1시간쯤 뒤
- prod 반영: 다음 주 dev → stg → prod(0044 포함 · migrate-prod 관문 조건 확인)
- 스펙 미결 OQ-00-5(DAY 표 동기화 상태 칸 ↔ 「동기화 칸은 external_ref 에만」) · OQ-00-8(`visit_payment_sync` 가 visit · customer 키를 넘기면 잠금 역순) · 고객 이력 화면 스펙 없음
- 14시 메모리 급증: 인프라 회신(05 UTC 전후 Azure 활동 · B2s) 대기 · fix 워커로 다음 평일 14시 재관측
- 남긴 후보: F4(`external_ref.synced_at` 엔터티별 · 구매 · 시술권 · 카드 매번 쓰기) · F6(병원 잠금 범위) · 화면 · ext 의 `lock_hospital` 12경로 외부 호출 미확인 · `visit_payment_sync` 잠금 순서 후보
- 방문 300개 넘는 백필 묶음은 데드락 보호 없음(`visit_lock_skipped` 셈으로 지켜볼 것)

## 8. 뒤따른 스펙 동기 (day-db-lock-spec · 2026-12-08)

마감 뒤 「코드 · 이슈 · 스펙 다 정리됐나」 질문에 스펙이 빠진 것이 드러났다. 코드가 먼저 dev 에 갔고(doc-first 어김), 회고 §7 잔여로만 적고 마감했다.

- **코드가 먼저 간 사실을 스펙으로 되돌려 적기** — 원천은 머지된 코드(`d855df18` · 그 전 `b45ff96a`)이고 새 정책은 만들지 않는다. 다르게 적고 싶은 것은 고치지 않고 OQ 로 연다.
  - 무엇이 어려웠나: `b45ff96a`(다른 개발자 · 12-01)가 들인 `visit.prescriptions_observed_at` · `prescriptions_read_ok` 와 처방 「사라짐」 조건(read_ok = true 만)이 원래부터 스펙에 없었다. 브리프에 「같이 적는다」고 했지만 planner 1차가 사라짐 조건을 놓쳤다. 검수가 전수 grep 으로 잡았다(W4).
  - 검수 WARN 7 은 전부 「문장이 코드보다 넓다」였다. 「값이 같으면 안 쓴다」를 모든 경로처럼 적음(비교 없는 두 곳이 있음 · W5) · 「방문 id 순」(실은 잠금 이름 해시 순 · W6) · 「잠금은 늘 이 순서」(`visit_payment_sync` 잠재 역순 · W7 → OQ-00-8). 코디 브리프의 「일정 매핑 실패」 표현이 틀려 그대로 옮겨진 것도 있었다(W2). **→ 동기 브리프의 코드 사실 문장도 코디가 코드에서 다시 확인하고 쓴다.**
  - 근거: `orchestration/work/_archive/day/day-db-lock-spec/`(`spec-1 · 2-report.md` · `review-doc-1 · 2-report.md`) · mediness#984
- 남은 것: OQ-00-5(DAY 표 동기화 상태 칸 ↔ §2 「동기화 칸은 external_ref 에만」) · OQ-00-8 · 고객 이력 화면 스펙 없음 · F4 · F6(OQ-00-6 · 7)

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-db-lock-spec/README|day-db-lock-spec]]
- [[orchestration/work/_archive/day/day-db-lock-survey/README|day-db-lock-survey]]
<!-- work-links:end -->
