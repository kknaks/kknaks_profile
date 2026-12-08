# 룸 타입 데이터 구조 조사 (read-only)

- 조사일: 2026-12-07 · researcher 워커 · task_f63ab71b4b1d
- 코드 정본: CENTURION_DAY `origin/dev` = **`bd2d104e`**(앞 조사 `survey-room-db-report.md` 와 같은 sha). `git fetch origin dev` 만 했고 체크아웃은 바꾸지 않았다. 아래 `파일:줄` 은 모두 이 sha 기준이다.
- DB: dev(스키마 `day_dev`) · prod(`day_prod`). libpq 서비스 `day-dev` · `day-prod`, ssh `day-db` 터널(15432), `PGOPTIONS='-c default_transaction_read_only=on'`(접속마다 `on` 확인). SELECT 만 실행했다.
- KOS 원문: 메인 로컬 `reference/2026-12-02-kos-har/방구역생성수정순서조정.har` · `API.md`(데모 지점 · 12-07 받은 것)
- 개인정보 · 비밀값: 없음. 직무 이름 · 방 이름 · 개수 · 분포만 옮겼다.
- 앞 리포트(`survey-room-db-report.md`, 이하 **「앞 §n」**)에서 확인한 것은 다시 캐지 않고 인용한다.

---

## 요약

1. **세 화면 중 방(room)을 읽는 것은 시술 현황뿐이다.** 예약 현황 표와 오른쪽 「원내 현황」 탭은 방 · 구역을 읽지 않는다. 고객 · 상태 · 상담사 · 담당의만 읽는다(§1).
2. **KOS 방 28개(prod)는 전부 「고객이 눕는 방」이다.** 직원만 있는 공간(접수데스크 · 상담 데스크 · 의국)과 대기실은 KOS 에도 DAY 에도 행이 없다. dev 「미사용」 구역의 `상담실1 · 2` · `중간대기실` 등 13개는 고객이 배정된 적이 0번이다(§4).
3. **prod 방은 쓰임이 갈린다.** 「방 배정」(= 관리실 배정) 행 397개 중 384개가 `룸 · 트윈` 이다. `시술실 · 레이저실` 은 시술 줄이 옮겨 가는 방이다(방 둘 이상을 거친 방문 66건 중 56건이 「룸/트윈 + 시술실」). `회복실` 3개와 `B_` 방 10개는 prod 에서 고객이 0번이다(§4).
4. **고객 자리는 `visit.flow_step` + `visit.room_id` 로만 말할 수 있다.** 「관리실 배정 전」은 `flow_step = 'reception'`(DAY [상담 대기] · [시술만 진행]은 관리실을 반드시 받는다)이다. 다만 KOS 에서 단계가 바뀐 방문은 상담 대기 · 상담인데 방이 없을 수 있다. prod 기록을 보면 방이 처음 생긴 때는 「상담 대기로 갈 때」 164건, 「시술 대기로 갈 때」 161건으로 반반이다. 「귀가 대기」는 `flow_step = 'procedure_done'` 이다. 이때 `room_id` 는 남아 있지만 코드는 방을 푼 것으로 본다(§2).
5. **직원 → 방은 어느 표에도 직접 없다.** 「방 안 직원」은 고객 쪽 관계(상담 · 시술 줄 담당 · 호출 수락)를 거쳐서만 끌어낼 수 있다. 코드에 이미 있는 것은 **원장 하나뿐**이다(`doctor_status` → 「진행 중 · 방」 / 「수락 · 방」 / 「비어 있음」). **출근 데이터는 없다.** 그래서 「접수데스크엔 출근한 코디」 · 「의국엔 출근한 원장」은 지금 데이터로 채울 수 없다(§3).
6. **직무 태그로는 코디와 상담실장을 못 가른다.** prod `코디` 직무의 태그는 `{call_counselor, counselor, coordinator}`, `상담실장` 은 `{counselor}` 이다. `counselor` 태그가 둘 다에 붙는다. 시안 「배치 직원」이 직무 **이름**(코디 · 상담실장 · 원장)을 고르는 것과 데이터가 맞는 단위는 `job_role` 행이다(§3-1).
7. **시안의 「영역 접수 / 시술」은 데이터의 어느 칸과도 대응하지 않는다.** 데이터가 가르는 축은 둘이다. 「고객이 어떤 조건으로 앉나(방 배정 · 단계)」와 「직원이 어떤 조건으로 앉나(출근 · 응대)」(§5 · §6).
8. **KOS 방에 `roomCategoryIds` 칸이 있다**(방 분류 · KOS `meta/codes` 의 `ROOM_CATEGORY`). 데모 지점 HAR 의 방 226행은 전부 빈 배열이고, DAY mapper 는 이 칸을 받지 않는다. 명동점 값은 확인 안 됨(§4-3).

---

## 1. 세 화면이 실제로 읽는 것

### 1-1. 표

| 화면 | 고객 | 직원 | 장소(방 · 구역) | 상태 | 근거 |
|---|---|---|---|---|---|
| **예약 현황 표**(`GET /reservations`) | `visit` ⨝ `customer`(이름 · 발음 · 국적) · 그날 창 `reserved_start_at` | ① 상담사 = `consultation.counselor_id` 상담 시작 순 첫 줄 → 없으면 `visit.consultation_info_counselor_id` ② 담당의 = 시술 현황판과 같은 `task_doctor`(유효 호출의 수락 원장 → 없으면 KOS 집도의 중 원장 목록에 있는 직원) | **읽지 않음** | `card_state(reservation_status, flow_step)` = 취소 · 노쇼 먼저, 아니면 `flow_step` 8개 그대로 | `queries/reservations.py:99-237`(방문 select 162-190 · 상담사 211-214 · 담당의 `doctor_world` 215-221) · `queries/reservation_staff.py:20-62` · `policies/reservations.py:100-106` · `policies/reservation_staff.py:19-24 · 61-66` |
| 카드 담당자 한 줄 | — | 상담 대기 · 상담 = 상담사, 시술 대기 · 시술 = 담당의, 그 밖 = 없음 | — | 단계 | `policies/reservation_staff.py:19-20 · 61-66` |
| **예약 현황 오른쪽 「원내 현황」 탭** | 같은 방문 행을 다시 쓴다(오늘만) | 상담 실장 = 위 ①과 같은 함수(`counselor_name`) · 상담 대기 ~ 귀가 대기만 | **읽지 않음** — 칩은 단계 묶음(접수 · 상담 · 시술 · 귀가 대기)이고 방 · 구역이 아니다 | 대상 = 오늘 ∧ 단계 ∈ {접수, 상담 대기, 상담, 시술 대기, 시술, 귀가 대기} · 예약(미도착) · 귀가 · 취소 · 노쇼 제외 | `policies/reservation_inhouse.py:1-10 · 35-52 · 106-113` · `queries/reservation_inhouse.py:60-140` · `presentation/reservation_inhouse.py:11-39` |
| **시술 현황**(`GET /board`) 카드 | `load_world`: 오늘 방문 ⨝ customer · **`outerjoin Room on visit.room_id`**(카드 방 이름) · `visit_flow_log`(첫 시술 대기 · 귀가 대기 시각) | 상담사 = `consultation.counselor_id` 목록(배지) · 집도의 = `visit_task_staff(role=doctor)` · 호출 · 수락 = `doctor_call*` · 직원 = `staff ⨝ job_role.tags`(원장 = `doctor` 태그, 간호관리 = `nurse · skincare` · 활성 ∧ 시스템 아님) | 카드 방 `visit.room_id` · 「방 배정」 줄 `visit_task.room_id`(점유 유지 판정) · 병원 방 목록 `room`(구역 무관) | 판 카드 = 시술 대기 · 시술(`BOARD_STEPS`) · 귀가 대기는 「시술 완료」 탭 · 줄 상태 = `started_at` · `status` | `queries/board.py:92-288 · 337-453` · `presentation/board.py:225-281 · 456-477` · `policies/board_rule_values.py:29-59` |
| 시술 현황 「방별 순」(`sort=room`) | 방 칸에 앉는 방문 = 판 카드(귀가 대기 제외) + **방이 있는** 접수 · 상담 대기 · 상담(`PRE_BOARD_STEPS`) | **칸에 직원 없음** | `room` 전부 + 지운 방(앉은 방문 있으면) | 단계 · 그 단계가 된 시각 | `presentation/board_room_view.py:56-133` · `queries/board.py:291-334` |
| 시술 현황 원장 목록(`snapshot.doctors` · 호출 창) | — | 원장마다 `(status, room)` = 진행 중 시술의 집도의면 `doing` + 그 카드 방 · 수락만 하고 시작 안 했으면 `waiting_start` + 카드 방 · 아니면 `free` | **카드 방 이름(`visit.room_id`)** | 줄 상태 | `policies/board_rules.py:139-166` · `presentation/board.py:67-74` · `templates/partials/board_parts.html:49-50` |

### 1-2. 이번 질문에 닿는 사실

- **원내 현황 탭이라는 이름이지만 방을 모른다.** 「이 고객이 어느 방에 있나」를 보이는 화면은 시술 현황뿐이다(카드 방 · 방별 순).
- **직원을 방에 붙여 보이는 코드는 원장 한 가지뿐이다**(`doctor_status`). 상담사 · 간호 · 관리는 고객 카드에 이름만 붙고, 직원 쪽에서 「지금 어느 방」을 내는 코드는 없다. 앱도 같은 스냅샷을 쓴다(앞 §3-2 R2).

---

## 2. 고객이 있는 자리 — 내원 상태별

### 2-1. 코드 enum

`enums/visit.py:18-28` `FlowStep` 8개(KOS `flowStep` 그대로): `reserved · reception · consultation_waiting · consultation · procedure_waiting · procedure · procedure_done(귀가 대기) · completed(귀가 완료)`. 방 점유로 치는 단계 `ROOM_TAKEN_STEPS` = 접수 · 상담 대기 · 상담 · 시술 대기 · 시술이다. 귀가 대기 · 귀가는 넣지 않는다(「KOS 가 귀가 대기 때 방을 푸는 것과 맞춤」 · `policies/board_rule_values.py:38-42`).

### 2-2. DAY 가 방을 정하는 시점(쓰기)

| DAY 동작 | 단계 전이 | 방 | 상담사 | 근거 |
|---|---|---|---|---|
| 예약 상세 [상담 대기] | 접수 → 상담 대기 | **필수**(없으면 400 `room required`) · `visit.room_id` 를 바로 씀 + KOS 「방 배정」 작업 | **필수** · KOS 상담 기록만(DAY 사본은 동기화가 채움) | `services/reservation_care_writes.py:199-215 · 310-342` |
| 예약 상세 [시술만 진행] | 접수 → 시술 대기 | **필수** | — | 같은 파일 `:426-467` |
| 관리실 바꾸기(`PUT …/room`) | 상담 대기일 때만 | 바꿈 | — | `:368-407` |
| 상담사 바꾸기(`PUT …/counselor`) | 상담 대기일 때만 | — | 바꿈 | `:345-365` |
| 시술 현황 방 이동 · 점유 유지 | 판 카드 | 바꿈 | — | 앞 §2-5 |

→ **DAY 로 접수를 넘기면 「상담 대기 이후 = 방 있음」이 된다.** KOS 화면에서 단계를 바꾸면 이 규칙이 없다.

### 2-3. 실제 값 — 단계별 방 · 상담사

조건: `deleted_at is null` · 취소 · 노쇼 제외 · `reserved_start_at` 최근 30일 ~ 지금.

```sql
select v.flow_step, count(*),
 count(*) filter (where v.room_id is not null) room,
 count(*) filter (where exists(select 1 from consultation c where c.visit_id=v.id and c.deleted_at is null and c.counselor_id is not null)) consult_counselor,
 count(*) filter (where v.consultation_info_counselor_id is not null) info_counselor,
 count(*) filter (where exists(select 1 from visit_task t where t.visit_id=v.id and t.deleted_at is null
                  and not t.is_room_assign and t.started_at is not null and t.status<>'done')) doing_task
from visit v where v.deleted_at is null and v.reservation_status not in ('canceled','no_show')
  and v.reserved_start_at >= now()-interval '30 days' and v.reserved_start_at < now() group by 1;
```

| 단계 | dev 건수 | dev 방 있음 | dev 상담사(상담 기록) | prod 건수 | prod 방 있음 | prod 상담사 |
|---|---|---|---|---|---|---|
| 예약 | 44 | 0 | 0 | 2 | 0 | 0 |
| 접수 | 22 | 2 | 5 | 0 | — | — |
| 상담 대기 | 40 | 9 | 6 | 1 | 1 | 0 |
| 상담 | 16 | 1 | 1 | 3 | 3 | 3 |
| 시술 대기 | 86 | 83 | 14 | 1 | 1 | 1 |
| 시술 | 27 | 27 | 4 | 1 | 1 | 1 |
| 귀가 대기 | 42 | 39 | 8 | 8 | 8 | 8 |
| 귀가 완료 | 51 | 41 | 11 | 398 | 381 | 371 |

- prod 는 지난 방문이 거의 다 귀가 완료라 단계별 표본이 작다. prod 귀가 대기 8건은 **지난 날짜인데 닫히지 않은 방문**이다. 원내 현황 칸 조건에는 「오늘」을 반드시 함께 걸어야 한다.
- prod 오늘(12-07 13:51 KST) 스냅샷: 예약 14 · 취소 4 · 접수 1(방 없음) · 상담 대기 1(방 있음) · 상담 3(방 있음) · 귀가 완료 8.

### 2-4. prod 에서 방이 처음 생긴 때(단계 기록 기준)

```sql
-- 방문별 첫 방 시각(visit_task.room_assigned_at 최소) vs visit_flow_log 각 단계 최초 시각(1분 여유)
```

| 첫 방이 생긴 구간 | dev | prod |
|---|---|---|
| 접수 → 상담 대기 사이(= 접수 때 관리실 배정) | 17 | **164** |
| 상담 대기 → 상담 사이 | 0 | 41 |
| 상담 → 시술 대기 사이 | 22 | **161** |
| 시술 대기 → 시술 사이 | 4 | 15 |
| 그 뒤 | 13 | 16 |
| 접수 기록 없음 | 145 | 2 |

→ **prod 에서 상담 대기 · 상담 단계 고객이 방 없이 있는 경우가 절반쯤**이다(첫 방이 시술 대기 때 생긴 161건). 그동안 그 고객이 대기실에 있는지, 상담실에 있는지, 상담 데스크에 있는지는 데이터에 없다.

### 2-5. 칸 조건으로 쓰면(재료 · 결정 아님)

공통: `v.hospital_id = :h AND v.deleted_at IS NULL AND v.reservation_status NOT IN ('canceled','no_show') AND v.reserved_start_at ∈ [오늘 00:00, 내일 00:00)`(병원 현지 · `queries/board.py:85-89` `today()`).

| 말 | SQL 조건 | 데이터가 보장하나 |
|---|---|---|
| 「관리실 배정 전」(좁게) | `v.flow_step = 'reception'` | DAY 로 넘기면 보장된다(§2-2). KOS 로 넘긴 방문은 빠질 수 있다 |
| 「관리실 배정 전」(넓게) | `v.flow_step IN ('reception','consultation_waiting','consultation') AND v.room_id IS NULL` | 방 없는 상담 대기 · 상담까지 담는다. 그 고객이 **대기실에 있다는 것은 추정**이다(상담 중일 수 있음) |
| 「귀가 대기」 | `v.flow_step = 'procedure_done'` | 단계는 확실하다. `room_id` 는 남아 있다(prod 8/8). **코드는 방을 푼 것으로 보지만**(§2-1) 고객이 실제로 대기실로 나오는지는 확인 안 됨 |
| 「이 방에 이 고객」 | `v.room_id = :room AND v.flow_step IN ('reception','consultation_waiting','consultation','procedure_waiting','procedure')` | `ROOM_TAKEN_STEPS` 와 같다. 방 옮기기 목록 「배정됨」 · 접수 관리실 「사용 중」과 같은 판정이다 |
| 접수 전(미도착) | `v.flow_step = 'reserved'` | 원내에 없다 |

---

## 3. 직원이 있는 자리

### 3-1. 직무 · 태그 실제 값

태그 enum 7개(`enums/staff.py:4-13`): `admin · doctor · counselor · nurse · skincare · call_counselor · coordinator`. 직무 = KOS role 사본(`models/staff.py:65-77`).

```sql
select j.name, j.tags, count(s.id) filter (where s.deleted_at is null),
       count(s.id) filter (where s.deleted_at is null and s.is_active and not s.is_system_account)
from job_role j left join staff s on s.job_role_id=j.id where j.deleted_at is null group by j.id;
```

| prod 직무 | 태그 | 직원 / 활성 사람 |
|---|---|---|
| 원장 | doctor | 8 / 6 |
| 총괄원장 · OWNER | doctor, admin | 1 / 1 · 1 / 1 |
| 대표원장 | doctor, admin | 0 |
| 마취의사 | doctor | 1 / 1 |
| 상담실장 | counselor | 9 / 4 |
| 총괄실장 | counselor, admin | 1 / 1 |
| **코디** | **call_counselor, counselor, coordinator** | 23 / 8 |
| 행정 | coordinator | 1 / 0 |
| 간호 · 간호팀장 · 간호부팀장 | nurse | 6 / 4 · 1 / 1 · 1 / 1 |
| 피부관리 · 피부관리팀장 · 피부관리부팀장 | skincare | 5 / 3 · 1 / 1 · 1 / 1 |
| 공용 | counselor, nurse, skincare, coordinator | 1 / 1 |
| ADMIN | admin, nurse, skincare, call_counselor, coordinator | 9 / 7 |
| 경영지원 · 외부 마케팅 | call_counselor | 7 / 7 · 10 / 10 |
| 내부 마케팅 | admin | 7 / 7 |
| 시스템 | 7개 전부 | 1 / 0(시스템 계정 1) |
| CS팀(콜센터) | call_counselor | 0 |

dev 는 15개 직무(간호 · 원장 · 코디 · 관리자(7태그 · 시스템 계정 포함) · 마취과 · 마케팅 · 촬영팀 · 경영지원 · 대표원장 · 상담실장 · 피부관리 · 상담총괄실장 · ADMIN · CS팀 · OWNER)다. 직무 없는 직원은 dev · prod 0명이다.

- **태그로 「상담실장만」을 고를 수 없다.** `counselor` 태그를 가진 직무는 prod 에 상담실장 · 총괄실장 · 코디 · 공용 · 시스템 다섯이다. `coordinator`(코디)도 코디 · 행정 · 공용 · ADMIN · 시스템에 붙는다. 시안처럼 「코디」 · 「상담실장」을 가르려면 **직무(`job_role.id`) 단위**로 골라야 한다. 판이 원장 · 간호관리를 고르는 기준은 태그다(`queries/board.py:62 · 438-453`).
- 직무는 KOS 가 주인이다. 직무 이름 · 태그는 병원마다 다르다(dev 「관리자」 ↔ prod 「시스템」).

### 3-2. 직원 ↔ 고객(↔ 방) 관계 — 실제로 누가 걸리나

최근 30일 방문 기준 · 역할별 행 수 / 사람 수(시스템 계정은 「(시스템)」).

| 관계(표 · 칸) | 생김 → 끝남 | prod 에 걸린 직무(행 / 명) | 근거 |
|---|---|---|---|
| 상담 `consultation.counselor_id` | KOS 상담 기록 생성(동기화) · DAY [상담 대기]도 KOS 에 씀. **끝난 시각 칸 없음**(`started_at` 만) | **상담실장 382 / 5** · ADMIN 6 / 1 · 코디 2 / 2 | `models/visit.py:175-193` · 앞 §7-1 ① |
| 일정 상담 정보 `visit.consultation_info_counselor_id` | KOS 동기화 | 상담실장 231 / 4 · ADMIN 5 · 코디 2 | `models/visit.py:120` |
| 상담 원장 `consultation.doctor_id` | KOS 동기화 | (직무 분포 안 셈) 상담 421건 중 82건에 있음 | `models/visit.py:192` |
| 시술 줄 담당 `visit_task_staff(role=assignee)` | KOS 동기화(KOS 에 없어지면 `deleted_at`) · DAY 완료 때 KOS 담당자 쓰기 | 피부관리 · 팀장 · 부팀장 764 · 간호 · 팀장 · 부팀장 489 · (시스템) 14 | `models/task.py:213-220` · 앞 §7-1 ②④ |
| 집도의 `visit_task_staff(role=doctor)` | 같음 · 빠른 시작은 시스템 계정 | 원장 760 · 총괄원장 263 · OWNER 117 · 마취의사 16 · (시스템) 1 | 같음 |
| 호출 수락 `doctor_call_accept.doctor_staff_id` | 수락 = 행 생성(+ 바로 시작) · 호출 닫힘 = `doctor_call.closed_at` · 원장 변경 = 값 바꿈 | 원장 325 · OWNER 68 · 총괄원장 61 | 앞 §7-1 ③ |
| 차트 담당 `visit_task_chart_log.staff_id` | DAY 차트 저장 | 피부관리 5 · 간호 2 · 원장 13 … | 앞 §7-1 ④ |
| 직원 → 방 직접 칸 | **없음** | — | 앞 §7-1 |

- **코디는 고객 관계에 거의 안 걸린다**(prod 상담 2행). 「접수데스크의 코디」를 고객 데이터로 앉힐 길은 없다. 출근 데이터가 있어야 한다.
- **「진행 중」은 DAY 시작 기록에만 있다.** KOS 는 시술 줄 시작 시각을 주지 않는다(동기화는 `completed_at` 만 받음 · `emr/sync_tables.py:170` · `emr/kos/mapper.py:489`). KOS 작업 상태 값은 `ready · not_started · done · canceled` 뿐이다(prod `select distinct status`). prod 시술 줄 1,357개 중 `started_at` 이 있는 것은 214개(16%)이고, 완료 1,332개 중 수락 기록이 없는 것이 883개다. **간호 · 관리 · 원장이 「지금 이 방에서 진행 중」인 것은 DAY 에서 [시작]을 누른 줄만 안다.**
- 관계가 끝나는 시점: 시술 줄 = `status='done'`(`completed_at`). 상담 = 칸 없음(단계가 상담 → 시술 대기로 넘어간 것으로만 안다). 호출 = `closed_at` · 줄 완료. 「직원이 방을 나감」 칸은 없다(앞 §7-4 7-b).

### 3-3. 출근 · 근무

- **출근 · 근무 스케줄 표는 없다**(앞 §7-3). 직원 스케줄은 별도 작업 `day-staff-schedule` 이 시안 단계다. 원천은 KOS 공지 · 휴무자 엑셀이다(`orchestration/work/day-staff-schedule/_RESUME.md` §2). DB 표는 없다.
- 로그인(`login_session`)은 출근 대용이 못 된다. 오늘(12-07) DAY 에 로그인한 직원은 prod **1명(원장)**, dev 2명(관리자)뿐이다. 직원들은 KOS 를 쓴다.

```sql
select case when s.is_system_account then '(시스템)' else j.name end, count(distinct l.staff_id)
from login_session l join staff s on s.id=l.staff_id left join job_role j on j.id=s.job_role_id
where l.deleted_at is null and (l.created_at >= :오늘00시 or l.last_used_at >= :오늘00시) group by 1;
```

---

## 4. 실제 방(KOS 방) 분류

### 4-1. 방마다 고객이 배정된 횟수(전 기간)

```sql
select z.title, r.title, r.sort_order,
 (select count(*) from visit v where v.room_id=r.id and v.deleted_at is null)                                v_room,
 (select count(*) from visit_task t where t.room_id=r.id and t.deleted_at is null and not t.is_room_assign) t_room,
 (select count(*) from visit_task t where t.room_id=r.id and t.deleted_at is null and t.is_room_assign)     t_assign,
 (select count(*) from visit_task t where t.started_room_id=r.id and t.deleted_at is null)                 t_started
from room r join zone z on z.id=r.zone_id where r.deleted_at is null;
```

**prod 「세라미크 명동점」 4층 28개**

| 방 | 카드 방 | 시술 줄 | 방 배정 | 진행한 방 |
|---|---|---|---|---|
| A_룸1 ~ 9 | 8 ~ 56 | 28 ~ 205 | 11 ~ 65 | 1 ~ 46 |
| A_트윈1-1 · 1-2 | 32 · 30 | 139 · 114 | 39 · 40 | 12 · 16 |
| A_시술실1 · 2 · 3 | 56 · 10 · 2 | 141 · 27 · 3 | 9 · 1 · 0 | 19 · 0 · 0 |
| A_레이저실 | 12 | 19 | 3 | 2 |
| A_회복실1 · 2 · 3 | 0 | 0 | 0 | 0 |
| B_룸11 ~ 16 · B_트윈2-1 ~ 3-2(10개) | 0 | 0 | 0 | 0 |

**dev 「KOS 데모 지점」** — 4층 29개(12-07 HAR 시험으로 생긴 `테스트12` 포함. 그 뒤 4층 `sort_order` 가 1 ~ 29 로 바뀌었다. 앞 §4-1 의 「전부 0」은 이제 맞지 않는다) + 미사용 13개.
- 4층: A-룸 · A-트윈 · A-시술실 · A-레이저실 · A-회복실1 · 2 · B-룸 · B-트윈에 배정 기록이 있다. 0건인 방은 A-회복실3 · A-트윈 1-2 · 테스트12 다.
- 미사용 13개(VIP실 · 상담실1 · 2 · 중간대기실 ×2 · 리클라이너 · 시술실1 · 2 · 레이저실1 · 2 · 피부관리1 · 2 · 수면실): **전부 0건**.

### 4-2. 방 종류별 쓰임(최근 30일 · 이름 앞머리로 묶음)

| 종류(이름) | prod 「방 배정」 행 | prod 시술 줄 | dev 「방 배정」 | dev 시술 줄 |
|---|---|---|---|---|
| 룸 | **305** | 907 | 124 | 350 |
| 트윈 | **79** | 253 | 28 | 42 |
| 시술실 | 10 | 171 | 10 | 38 |
| 레이저실 | 3 | 19 | 4 | 32 |
| 회복실 | 0 | 0 | 8 | 24 |

방을 둘 이상 거친 방문(prod 66건)의 조합: 룸 + 시술실 41 · 트윈 + 시술실 15 · 룸 + 레이저실 7 · 트윈 + 레이저실 2 · 룸 + 룸 1.

→ 데이터로 말할 수 있는 것:
- **룸 · 트윈 = 관리실**(접수 때 고르는 「방 배정」 방 · 고객의 홈 방). 트윈은 이름상 2인실이지만 KOS 에는 정원 칸이 없다(앞 §2-1).
- **시술실 · 레이저실 = 시술할 때 옮겨 가는 방**(방 이동 · 점유 유지로 관리실을 잡아 둔 채). 이것도 고객 방이다.
- **회복실**: prod 0건. 쓰임은 확인 안 됨.
- **직원만 있는 공간(접수데스크 · 상담 데스크 · 의국) · 대기실 · 상담실은 KOS 방 목록(prod)에 없다.** dev `상담실1 · 2` · `중간대기실` 은 있지만 배정 0건이다.

### 4-3. KOS 방 분류 칸(`roomCategoryIds`)

- KOS `get-rooms` 응답 칸 = `id · zoneId · title · order · roomCategoryIds`. `create-room` · `update-room` 요청에도 `roomCategoryIds` 가 있다(`방구역생성수정순서조정.har`).
- 분류 목록은 KOS `meta/codes/v1/queries/get-codes` 의 `category = ROOM_CATEGORY` 로 보인다(`API.md:483-491` 요청 enum). 다만 받아 둔 HAR 응답에는 `ROOM_CATEGORY` 값이 없다(`API.md:497` 응답 enum).
- **데모 지점 HAR 의 방 226행은 전부 `roomCategoryIds = []`.** 명동점 값은 확인 안 됨.
- DAY mapper 는 이 칸을 받지 않는다(앞 §2-1 · `emr/kos/mapper.py:142-158`).

---

## 5. 룸 타입 분류안 — 공간 후보별

「고객 조건」 · 「직원 조건」은 모두 §2-5 공통 조건(병원 · 오늘 · 취소/노쇼 제외) 위에 얹는다. 「직원 조건」의 `doing` 은 `visit_task.started_at IS NOT NULL AND status <> 'done' AND NOT is_room_assign` 이다.

| 공간 | 데이터상 종류 | 고객을 앉히는 조건 | 직원을 앉히는 조건 | 근거 · 한계 |
|---|---|---|---|---|
| **관리실**(룸 · 트윈) | **혼합** | `v.room_id = 방 ∧ v.flow_step ∈ ROOM_TAKEN_STEPS` | ① 상담사: 같은 방문 ∧ `flow_step ∈ (consultation_waiting, consultation)` → `consultation.counselor_id`(첫 줄) / 없으면 `consultation_info_counselor_id` ② 원장: `doctor_status` 와 같다(`doing` 줄의 집도의 · 수락 원장 → 카드 방) ③ 간호 · 관리: 같은 방문의 `doing` 줄 → `visit_task_staff(assignee)` 또는 `event_log task.start/quick_start` actor | 고객 = 확실. 상담사 「방에 들어옴」은 **상담 단계로 본 추정**이다. 상담 대기 때 상담사가 이미 방에 있는지는 모른다. ③은 DAY [시작] 줄만(§3-2) |
| **시술실 · 레이저실** | **혼합** | 위와 같음(카드 방이 이 방) + 점유 유지는 원래 관리실에 「hold」 | ② · ③과 같음 | prod 시술 줄 190 · 방 배정 13 |
| **회복실** | 고객(추정) | 위와 같음 | ③ | prod 0건 · **확인 안 됨** |
| **대기실** | **고객만** | 「관리실 배정 전」 = `flow_step = 'reception'`(좁게) 또는 `… ∧ room_id IS NULL`(넓게) · 「귀가 대기」 = `flow_step = 'procedure_done'` | 없음 | **room 행이 없다**(KOS 에도 없음). 「대기실에 있다」는 단계에서 끌어낸 추정이다. 대기실이 여럿이면(접수대기실 · 중간대기실) 고객을 어느 칸에 앉힐지 **규칙 필요** |
| **상담실** | 혼합(추정) | **데이터 없음.** 상담 단계 ∧ 방 없음 고객이 여기 있을 수 있다(prod 첫 방이 시술 대기 때 생긴 161건) | 상담사 = 위 ① | prod KOS 방 없음 · dev 상담실1 · 2 배정 0건 → **규칙 필요** |
| **접수데스크** | **직원만** | 없음(접수 고객을 여기 둘지는 규칙) | 「출근한 코디」 → **출근 데이터 없음 · 확인 안 됨.** 대용 후보: 직무 = 코디 ∧ `is_active` 전원 | 코디는 고객 관계에 거의 안 걸린다(prod 상담 2행) |
| **상담 데스크** | **직원만** | 없음 | 「출근한 상담실장」 → 출근 데이터 없음. 「지금 고객 응대 중이 아닌 상담실장」은 ①의 여집합으로 셀 수 있다 | 상담 끝 칸이 없어 「응대 중」은 단계로 추정 |
| **의국** | **직원만** | 없음 | 「출근한 원장」 → 출근 데이터 없음. 「지금 비어 있는 원장」 = `doctor_status = free`(코드 있음) | 시안의 「영역 = 시술」은 데이터와 무관. 의국에 고객이 들어온 기록은 있을 수 없다(room 행 없음) |

---

## 6. room_type 테이블에 필요한 칸 — 선택지 · 영향

### 6-1. 칸 후보

| 칸(이름 예시) | 담는 것 | 필요한 이유(§) | 선택지 · 영향 |
|---|---|---|---|
| `occupant_kind` ∈ 직원 / 고객 / 혼합 | 칸에 누구를 앉히나 | §5 의 세 갈래가 데이터와 맞는다 | ⓐ 세 값 enum: 「고객 · 혼합이면 방 배정 대상」 같은 파생 규칙을 하나로 묶는다 ⓑ 따로 두 불리언(`shows_customers` · `shows_staff`): 「아무도 안 보임」(복도 · 화장실)도 담긴다 |
| `assignable` (불리언) | 접수 관리실 목록 · 방 이동 목록 · ext `/rooms` 에 낼지 | 지금 R4 · R8 · R9(앞 §3-2)는 모든 room 을 낸다. DAY 전용 칸(데스크 · 대기실)을 room 에 만들면 이 목록에 섞인다(앞 §2-5 · ③ A) | `occupant_kind` 에서 끌어낼 수 있다(혼합 · 고객 = 배정 가능). 다만 대기실은 「고객인데 배정 불가」라 **따로 두는 편이 맞는 경우가 있다** |
| `staff_job_role_ids` (직무 목록) | 배치 직원 = 어느 직무를 앉히나 | 시안 「배치 직원」 | **태그가 아니라 `job_role.id`** 여야 코디 ↔ 상담실장이 갈린다(§3-1). 직무는 KOS 가 주인이라 병원마다 다르다. 직무가 지워지거나 이름이 바뀌면 끊긴다. 별도 연결 표(`room_type_job_role`) ⓐ 또는 배열 칸 ⓑ |
| `staff_rule` ∈ 출근 / 응대 중 / 비어 있음 | 직원을 「출근해서」 앉히나, 「고객 응대 중일 때」 앉히나 | 의국 · 데스크 = 출근(또는 비어 있음) · 관리실 · 시술실 = 응대 관계로 앉힌다(§5) | 출근 표가 없어서 「출근」은 지금 채울 수 없다(§3-3). 응대 관계는 코드가 정한다(타입 칸이 아님) |
| `customer_states` (단계 목록) | 보일 고객 = 어느 내원 상태를 이 칸에 앉히나 | 시안 「보일 고객 = 관리실 배정 전 · 귀가 대기」 | 방이 없는 고객(대기실)에만 필요하다. 방이 있는 고객은 `visit.room_id` 가 칸을 정한다. **값은 `flow_step` 8개 + 「방 있음 / 없음」 조합**이어야 「관리실 배정 전」을 쓸 수 있다(§2-5). 이름표(「관리실 배정 전」) 대신 조건으로 담을지 정해야 한다 |
| `area` (접수 / 시술) | 시안 「영역」 | — | **데이터상 대응 칸이 없다.** §1 세 화면 어디에도 「접수 영역 / 시술 영역」 구분이 없다. 쓰임 후보는 둘이다. ① 화면 묶음(평면도 색 · 범례) ② 「관리실 배정」 목록 거름. ②는 `assignable` 이 같은 일을 한다. 의국을 「시술」에 둔 것처럼 **직원 공간 · 고객 공간 축과 섞이면 오해를 부른다**(사용자 지적) |
| `kos_room_category_id` | KOS `roomCategoryIds` 대응 | §4-3 | KOS 에 분류 칸이 있다. 분류를 KOS 에 쓰기(DAY → KOS)로 맞출지, DAY 만 둘지. 데모 지점은 전부 비어 있고 명동점은 확인 안 됨 |

### 6-2. 「영역 접수 / 시술」 판정

- **필요하다는 근거를 데이터에서 찾지 못했다.** 화면 · 쿼리 · DB 어디에도 이 구분을 읽는 곳이 없다(§1).
- 시안에서 영역이 하던 일은 다른 칸으로 나뉜다. 「누가 앉나」는 `occupant_kind`, 「관리실 배정 목록에 나오나」는 `assignable`, 「어느 고객 상태를 보이나」는 `customer_states` 가 맡는다.
- 평면도에서 색으로 묶는 용도로만 쓴다면 칸은 둘 수 있다. 그 경우에도 「의국 = 시술」 같은 값은 `occupant_kind`(직원)와 따로 논다.

---

## 확인 안 됨

| 무엇 | 사유 |
|---|---|
| 방이 없는 상담 대기 · 상담 고객이 물리적으로 어디 있나(대기실 · 상담실 · 데스크) | 담는 칸이 없다. KOS 도 주지 않는다 |
| 귀가 대기 고객이 관리실에 남나, 대기실로 나오나 | `room_id` 는 남고 코드는 「방 푼 것」으로 본다. 현장 동선은 데이터에 없다 |
| 상담사가 방에 들어오고 나가는 시각 | `consultation` 에 끝 칸이 없다. 들어옴도 `started_at`(KOS 상담 시작) 뿐이다 |
| 회복실 쓰임 | prod 0건 |
| 명동점 KOS `roomCategoryIds` 값 · `ROOM_CATEGORY` 목록 | 명동점 HAR 이 없다. 데모 지점 HAR 은 전부 빈 값 |
| 출근 | 표 없음 · `day-staff-schedule` 시안 단계 |
| stg DB | 범위 밖 |

---

## 사용자가 정할 것

결정하지 않는다. 선택지와 영향만 적는다.

### ① 룸 타입의 첫 축

| 안 | 내용 | 영향 |
|---|---|---|
| A. 직원 / 고객 / 혼합(사용자 제안) | §5 와 맞는다. 의국 · 데스크 = 직원, 대기실 = 고객, 관리실 · 시술실 = 혼합 | 「영역 접수 / 시술」은 빼거나 표시용으로 내린다 |
| B. A + 배정 가능 여부 따로 | 대기실(고객 · 배정 불가)과 관리실(혼합 · 배정 가능)을 가른다 | room 에 DAY 전용 칸(데스크 · 대기실)을 만들 때 R4 · R8 · R9 목록 거름에 바로 쓴다 |
| C. 지금 시안(영역 + 배치 직원 + 보일 고객) 유지 | — | 의국 「시술」 같은 모순이 남는다. 「관리실은 누가 앉나」를 정하는 칸이 없다(지금은 암묵적으로 `visit.room_id`) |

### ② 「배치 직원」 단위

| 안 | 영향 |
|---|---|
| A. 직무(`job_role.id`) | 코디 ↔ 상담실장이 갈린다. 직무는 KOS 가 주인이라 이름 · 행이 바뀌면 다시 골라야 한다 |
| B. 태그 7개 | KOS 직무 변화에 강하다. 그러나 `counselor` = 코디 · 상담실장 · 총괄실장 · 공용이 섞인다(§3-1) |

### ③ 직원 공간(접수데스크 · 상담 데스크 · 의국)을 출근 데이터 전까지 어떻게 채우나

| 안 | 영향 |
|---|---|
| A. 비워 둠(스케줄 기능 뒤) | 거짓 정보가 없다. 도면의 직원 칸이 한동안 빈다 |
| B. 그 직무의 활성 직원 전원 | 안 나온 사람까지 보인다 |
| C. 「응대 중이 아닌」 직원(원장 = `doctor_status free` · 상담실장 = 상담 단계 고객 없음) | 원장은 코드가 이미 있다. 상담실장은 상담 끝 칸이 없어 단계로 추정한다. 코디는 응대 관계가 없어 B 와 같아진다 |

### ④ 「보일 고객」을 무엇으로 담나

| 안 | 영향 |
|---|---|
| A. 고정 이름표 두 개(관리실 배정 전 · 귀가 대기)를 코드가 조건으로 풀기 | 단순하다. 이름표 ↔ 조건 대응은 코드에 둔다(§2-5) |
| B. `flow_step` 목록 + 방 유무 | 설정에서 조합을 고를 수 있다. 화면 문구는 따로 지어야 한다 |
| 공통 | 「관리실 배정 전」을 **좁게(접수만)** 볼지 **넓게(방 없는 상담 대기 · 상담까지)** 볼지. prod 는 넓게 보면 상담 단계 고객 절반이 대기실에 앉는다(§2-4) |

### ⑤ 상담실 · 회복실 · 「미사용」 구역 방

- prod 에는 상담실이 KOS 방으로 없다. 상담 중 · 방 없는 고객을 「상담실」 칸에 앉힐지(규칙), 대기실에 둘지, 칸 밖에 둘지.
- 회복실 3개 · B_ 방 10개는 prod 에서 0건이다. 타입을 매길지, 그냥 관리실로 둘지.

### ⑥ KOS `roomCategoryIds` 와의 관계

| 안 | 영향 |
|---|---|
| A. DAY room_type 만(KOS 분류 무시) | 지금 결정(룸 타입 = 우리 DB)과 같다. KOS 분리 뒤에도 그대로 |
| B. KOS 분류를 읽어 와 기본값으로 | mapper · 동기화 칸 추가가 필요하다(`sync_contracts.py`). 명동점 값 확인이 먼저다 |
| C. DAY 타입을 KOS 분류로 쓰기 | 설정 → KOS 쓰기 결정과 이어진다. `ROOM_CATEGORY` 쓰기 HAR 이 없다 |

---

## 검증

| 항목 | 결과 |
|---|---|
| 질문 1 ~ 6 | §1 ~ §6 · 근거 `파일:줄`(`bd2d104e`) · SQL · 개수 |
| 확인 못 한 것 | 「확인 안 됨」 표 |
| 비밀값 | 0(libpq 서비스 이름만) |
| 개인정보 | 0(직무 · 방 이름과 개수만 · 고객 · 직원 이름 없음) |
| DB 쓰기 | 0(`default_transaction_read_only=on` · SELECT 만) |
| CENTURION_DAY | `git fetch origin dev` 만 · 체크아웃 · 작업트리 변경 없음 |
| 이 워크트리 변경 | 이 리포트 1개 |
