---
type: concept
id: database-migration
title: 데이터베이스 이전 (Migration)
aliases:
  - DB 마이그레이션
  - database migration
  - Dual write
  - DMS
  - 무중단 이전
up:
  - 2026-11-06-agency-settlement
  - 2025-11-01-database_migration
  - 2025-11-01-migration_detail
  - 2026-08-31-task-redesign
  - 2026-11-17-fix-feedback
  - 2026-11-24-day-reservation2
  - 2026-11-26-day-app-re1
tags:
  - database
  - 인프라
  - 운영
---

# 데이터베이스 이전 (Migration)

**돌고 있는 DB 를 다른 곳으로 옮기는 일.** 어려운 것은 복사가 아니라 **복사하는 동안에도 데이터가 계속 바뀐다**는 것이다.

## 정의

방안 셋이 **중단 시간 · 구현 난이도 · 비용**을 서로 맞바꾼다.

| 방안 | 어떻게 | 얻는 것 | 내는 것 |
|---|---|---|---|
| **Dump → Load** | 덤프 떠서 새 인스턴스에 넣는다 | **구현이 쉽다** | 그동안 들어온 변경을 놓친다 |
| **DMS + CDC** | 전체 복사 후 **변경분을 실시간으로 따라붙인다** | **짧은 중단만으로 전환** | 비용이 든다 → [[change-data-capture]] |
| **Dual write** | 양쪽 DB 에 **동시에 쓴다** | 데이터 손실이 없다 | **점검을 두 번** 해야 한다 |

### CDC 방식의 두 단계

```
1단계 Full Load   [AWS RDS] ──전체 테이블 스캔·복사──▶ [Azure MySQL]
2단계 CDC         그 사이·그 뒤의 변경을 binlog 로 따라붙인다
       ↓
    따라잡으면 DB 주소만 바꾼다 ← 여기가 유일한 중단
```

**「원하는 시점에 DB 주소를 변경하면 된다」**가 이 방식의 요점이다 — 두 DB 가 거의 같은 상태로 유지되므로 **전환 시점을 내가 고른다.**

준비로 원본 쪽 binlog 를 확인·설정한다.

```sql
SHOW VARIABLES LIKE 'log_bin';                                  -- 켜져 있나
CALL mysql.rds_show_configuration;                              -- 보관 기간은
CALL mysql.rds_set_configuration('binlog retention hours', 168); -- 7일로
```

**보관 기간이 짧으면 따라잡기 전에 로그가 지워진다** — 그래서 넉넉히 잡는다.

## 왜 중요한가

**「멈추고 옮기면 되지」가 안 되는 이유가 데이터의 성질에 있다.** 코드는 배포하는 순간 갈아 끼울 수 있지만(→ [[zero-downtime-deployment]]), 데이터는 **옮기는 동안에도 계속 늘어난다.** 그래서 배포와 다른 전략이 필요하다.

**그리고 되돌릴 수 있는지가 방안을 가른다.** Dual write 는 양쪽이 다 살아 있으므로 되돌리기 쉽고, Dump→Load 는 옮긴 뒤 들어온 데이터가 새 DB 에만 있어 **되돌리면 그것을 잃는다** → [[transaction]]

## 스키마 이전 — enum 어휘를 바꾸는 일 (같은 DB 안의 이전)

DB 를 옮기지 않아도 **돌고 있는 스키마의 어휘를 바꾸는 것**은 같은 문제 구조다 — 바꾸는 동안에도 그 값을 읽고 쓰는 코드가 살아 있다.

- **PG native enum 은 값을 뺄 수 없다** — 더하는 건 되지만 제거 문법이 없다. 그래서 어휘 축소는 **rename → 새 타입 생성 → `USING` 캐스트 → 구 타입 drop** 네 걸음으로 «타입을 갈아끼우는» 수밖에 없다
- **동형 계약인 enum 은 같은 migration 에서 함께 바꾼다** — 두 테이블이 「값이 문자열까지 같다」는 계약으로 묶여 있으면, 따로 바꾸는 순간 그 계약이 잠깐이라도 깨진다. 원자성의 단위는 테이블이 아니라 **계약**이다
- **drop 전에 사전 가드(RAISE)를 세운다** — 컬럼을 지우면 값이 영영 사라지므로, 「지워도 되는 상태인가」를 migration 안에서 세어 보고 아니면 **배포를 멈춘다**. 운영 DB 를 미리 실측할 수 없을 때, 가드는 리스크가 아니라 **배포 시점의 실측 수단**이 된다 → [[fail-fast]]
- **지우기 전에 옮긴다(backfill)** — 컬럼의 값이 다른 원장(이벤트 테이블)에 있어야 할 사실이라면, drop 전에 소급 insert 로 이사시키고 가드는 재발 방지로 남긴다. 이력은 지워지는 게 아니라 **자리를 옮기는 것**
- **값 하나 더하기도 migration 이다** — 새 알림 종류 하나를 위해 `ALTER TYPE … ADD VALUE` 가 필요하고, 한 번 더하면 뺄 수 없다. 그래서 기능을 쪼갤 수 있으면 **값이 필요 없는 부분만 먼저 내고** 값이 필요한 부분(새 종류)은 그 값을 읽는 쪽(앱)이 준비된 뒤로 미루는 것도 선택지다

## 경계와 오해

- **「짧은 중단」도 중단이다** — 주소를 바꾸는 순간 진행 중이던 연결은 끊긴다. 커넥션 풀이 새 주소로 다시 맺을 때까지의 실패를 어떻게 다룰지가 남는다 → [[connection-pool-sizing-formula]] · [[data-source]]
- **Dual write 는 애플리케이션을 고쳐야 한다** — 나머지 둘은 인프라 작업인데 이것만 **코드에 두 번 쓰는 로직**이 들어간다. 한쪽이 실패했을 때 어떻게 할지도 정해야 해서, 「데이터 손실이 없다」는 장점이 공짜가 아니다 → [[transaction]]
- **스키마가 완전히 같지 않을 수 있다** — 같은 MySQL 이라도 버전·기본 문자셋·타임존이 다르면 값이 미묘하게 달라진다 → [[character-encoding]] · [[date-time]]
- **검증 없이 전환하면 안 된다** — 행 수·체크섬 비교로 **양쪽이 같은지 확인**하는 단계가 절차에 있어야 한다. 필기의 세 방안 비교에는 그 단계가 없다
- **읽기 전용 부하도 함께 옮겨야 한다** — 통계·배치·검색 색인 파이프라인이 옛 DB 를 보고 있으면 전환 후에도 그쪽을 계속 읽는다 → [[data-pipeline]]
- **되돌리는 계획이 있어야 진짜 계획이다** — 새 DB 에서 문제가 났을 때 돌아갈 수 있는지가 전환 시점의 판단을 좌우한다
- **저장소를 바꿀 땐 「옮긴 뒤 같은 숫자」를 앱으로 확인한다** — SQLite → PostgreSQL 한 번짜리 명령이 행 수 · 합을 대조해도, 앱이 읽은 화면 숫자(달별 수납 · 품목 · 실결제)를 옮기기 전에 적어 두고 옮긴 뒤 다시 대조했다. 컨테이너가 작업 폴더의 init 스크립트를 마운트하면 그 폴더를 지울 때 막히므로, 볼륨은 두고 컨테이너만 남을 체크아웃 기준으로 다시 띄운다

## 함께 보는 개념

- [[change-data-capture]] — 변경분을 따라붙이는 방법
- [[data-source]] — 주소를 바꾸는 자리
- [[zero-downtime-deployment]] — 코드 쪽의 같은 목표
- [[transaction]] — 양쪽에 쓸 때 깨지는 보장
- [[data-pipeline]] — 함께 옮겨야 하는 다른 소비자
- [[infrastructure-as-code]] — 새 인프라를 세우는 쪽


## 두 세션이 같은 번호를 잡으면 — 머지 순서가 번호를 정한다

DAY(2026-11-20): `day-cc-mig` 의 `0012_kos_keys` 와 이 작업의 `0012` 가 둘 다 0011 뒤였다. 뒤에 머지하는 쪽(enum 값 추가뿐)이 rebase 해 0013 · 0014 로 옮겼다. enum 값 추가는 되돌리기가 어려워, 앞 이미지로 되돌리면 알림 목록이 500 — 되돌릴 때 migration 도 내린다. ← [[2026-11-22-day-mobile-v2]]

## 권한 같은 기준 행도 migration 으로 — 배포 직후가 첫 화면이다

DAY 예약 현황(2026-11-23 ~ 24): 새 권한 키 행을 시간 회차 · 로그인 시드로만 넣어 배포 직후 예약 현황이 403 이었다. 사용자 「마이그레이션 해주면 되는 문제」 → alembic 데이터 migration(`ON CONFLICT DO NOTHING` · downgrade 는 그 행 삭제). 같은 작업에서 dev 가 두 번 앞서 나가(0015 · 0016, 그다음 `0017_ext_catalog`) 번호를 두 번 밀었고, 로컬 DB 는 옛 번호 위에 서 있어 `alembic_version` 을 공통 조상으로 되돌린 뒤 다시 올렸다. PG enum 값 추가는 반드시 migration 이다. ← [[2026-11-24-day-reservation]]

## 병렬 브랜치의 번호 겹침

DAY(2026-11-24): dev 가 `0024_customer_memo` 를 먼저 넣어 우리 `0024_visit_photo` 를 `0025` 로 밀었다(down = 새 0024). revision 이름 쓰는 곳을 전부 grep 해 바꾸고 `alembic heads` 하나를 확인했다. 로컬 DB 는 옛 번호에 서 있어 새 테이블 · enum 을 지우고 `alembic_version` 을 공통 조상(0023)으로 되돌린 뒤 다시 올렸다. 같은 주에 세 번째 — dev 가 바쁜 레포는 마감 직전 rebase 를 일정에 넣는다.

## 다른 사람 migration 이 같은 부모에서 갈라졌을 때 — 로컬 DB 는 stamp 로

DAY(2026-11-26): 마감 직전 dev 에 다른 사람의 `0029_partner_charty` 가 들어왔고 우리 `0029_display_questionnaire_kos` 도 같은 0028 에서 갈라졌다. 우리 것은 아직 어디에도 배포 전이라 `0030`(down = `0029_partner_charty`)으로 옮겼다(두 head 를 잇는 merge revision 보다 이력이 한 줄로 남는다). 로컬 DB 는 사라진 id 를 가리켜 `Can't locate revision` — 이번엔 표를 지우지 않고 `alembic_version` 만 0028 로 UPDATE → dev 0029 만 `upgrade` → 이미 들어 있는 우리 0030 은 `stamp`. downgrade 길은 우리 downgrade 가 문진 KOS 보냄 상태를 지워 데이터를 잃는다. 겹침은 머지 직전 `git rev-list HEAD..origin/dev` 를 다시 봐서 배포 전에 잡았다. ← [[2026-11-26-day-app-re1]]

## 이전과 배포가 따로 돌면 — 옛 코드가 새 스키마를 만나는 창

DAY prod 는 스키마 이전(`migrate-prod`)과 코드 배포(`deploy-prod` · 검사 13분 포함)가 **따로** 돈다. dev 는 한 실행 안에서 이전 → 바로 새 코드라 창이 몇 초지만, prod 는 그 사이 15 ~ 20분 동안 **옛 코드가 새 스키마 위에서** 돈다. 더하기만 하는 이전(칸 · 표 · 인덱스 추가)은 상관없다. 2026-12-03 판에는 칸 이름 바꾸기(`external_outbox.expect → confirm`)와 표 지우기(`partner_outbox` — 옛 10초 동기화가 읽음)가 있었다 — 그대로 두면 그 창 동안 쓰기 큐 · 동기화가 오류를 낸다.

- 병원이 닫은 뒤, 이전 직전에 옛 worker · scheduler 를 멈추고 → 이전 → 새 코드 배포(새 worker · scheduler 가 같이 뜸). dev 의 「이전 → 바로 새 코드」를 손으로 만든 것이다.
- **롤백도 같은 문제를 거꾸로 만난다** — 이미지만 되돌리는 롤백은 이름 바꾼 칸 · 지운 표 때문에 옛 코드가 못 돈다. downgrade 를 먼저 해야 하고, 그 경로는 한 번도 돌려 보지 않았으면 믿을 수 없다.
- 원래 답은 이전을 둘로 쪼개는 것(넓히기 → 코드 전환 → 좁히기 · expand-contract)이다. 한 판에 이름 바꾸기 · 지우기를 같이 넣으면 그 판은 「멈추고 올리는」 배포가 된다.

## 덧붙이기만 한 migration 은 이미지만 되돌린다

여러 migration 을 한 번에 prod 에 올릴 때 각 파일이 새 표 · NULL 허용 · server_default 만인지(지우기 · 이름 바꾸기 0) 전수 확인하면 롤백 = 옛 이미지만(DB 는 그대로). 되돌려도 남는 데이터 변경(권한 행 같은 INSERT)은 따로 적는다. 다른 PR 이 같은 번호를 먼저 넣으면 rebase 때 번호를 다시 매기고, 로컬 DB 에 남은 옛 번호는 그 표만 지우고 다시 올린다.

## 출처

- [[2025-11-01-database_migration]] — 「마이그레이션 방안」 절이 **세 가지를 장단점 한 줄씩으로 나란히** 놓은 것이 이 개념의 뼈대다 — Dump→Load(쉽지만 손실), DMS+CDC(짧은 중단, 비용), Dual write(손실 없지만 점검 두 번). **「CDC 를 활용하여 실시간 데이터베이스를 업데이트 후 원하는 시점에 DB 주소를 변경하면 된다」**는 한 줄이 왜 두 번째를 골랐는지를 설명한다. 「마이그레이션 단계」가 **Full Load → CDC** 두 단계를 그림으로 갈랐고, 그 전에 원본 쪽 binlog 를 확인·설정하는 SQL(`log_bin` 확인, `binlog retention hours` 를 168시간으로)이 실려 있다. 다만 전환 후 검증 절차와 롤백 계획은 다루지 않았다
- [[2026-08-31-task-redesign]] — mediness 태스크 상태 어휘를 6값→5값으로 접은 실전. 동형 enum 2개(`runtime_task_status`·`version_wbs_task_status`)를 한 migration 에서 4단 캐스트로 동시 교체했고, `accepted_at` drop 앞에 「이벤트 없는 스탬프」를 세는 RAISE 가드를 뒀다가 — 로컬 기동에서 가드가 실제로 발화(고아 60건, 전부 레거시 이관분)해 **backfill 후 drop** 으로 확정했다. 가드 덕에 «지웠는데 이력이 없더라» 가 원리적으로 불가능했다
- [[2025-11-01-migration_detail]] — Azure DB 배포와 DMS 서비스 등록의 **화면 절차**를 스크린샷으로 남긴 짧은 노트다. 이미지가 함께 복구되지 않아 링크가 비어 있고, 남은 것은 **단계의 순서**(Azure DB 배포 → DMS 서비스 등록 → 새 프로젝트 생성)뿐이다
- [[2026-11-06-agency-settlement]] §2 — 운영 매출 SQLite → 로컬 PG(SPEC-001 §4.4 · `migrate_sqlite` · 코드 `8089f72`)
- [[2026-11-17-fix-feedback]] §2 — DAY 호출 취소: 동작은 기존 칸(`doctor_call_task.deleted_at` · `closed_at`)으로 migration 0 · 취소 알림(새 `notification_kind` 값)만 앱 업데이트 뒤로
- [[2026-11-22-day-mobile-v2]] §2 — 직원 앱 0.2.0(CENTURION_DAY #266 · mediness #955)
- [[2026-11-24-day-reservation]] §2 — 권한 데이터 migration · 번호 두 번 밀기 · 로컬 revision 되돌림
- [[2026-11-24-day-chart-photo]] §2 — 0024 → 0025(`be-rebase-1-report.md`)
- [[2026-11-24-day-reservation2]] §2 — 세 번째 번호 밀기(dev #274 · #279 → 0026 ~ 0028) · 충돌은 공용 파일(`day.js` 한 파일)에서
- [[2026-11-26-day-app-re1]] §2 — 0029 → 0030 · 로컬 버전 표 UPDATE + upgrade + stamp(`merge-dev-3-report.md` §6)
- [[2026-12-03-day-app-build-re1]] §2 — prod 이전 · 배포 사이 창(0037 이름 바꾸기 · 0038 표 지우기) → 옛 worker · scheduler 멈춤 · 이미지 롤백 불가
- [[2026-12-10-day-status-fix1]] §2 · §3 — prod 0040 → 0047 · 롤백 계획 · 0046 번호 충돌 → 0047

### merge 리비전 — 갈라진 head 를 합치면 도구 출력 꼴이 바뀐다 (DAY 2026-12-11)

- 다른 PR 이 같은 번호대의 migration 을 먼저 넣으면 head 가 둘이 된다 → 빈 merge 리비전(`down_revision` 튜플)으로 합친다. 이때 `alembic current` · `heads` 가 `(mergepoint)` · `(branchpoint)` 꼬리를 붙인다. 출력을 읽는 배포 스크립트는 이 꼬리까지 받아야 한다. 출처: [[para/projects/company/day/log/2026-12-11-day-room-memo-fix1|day-room-memo-fix1 회고]] §2

