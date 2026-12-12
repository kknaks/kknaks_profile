# 직원 스케줄 — 구현 가능성 조사 (dev 최신 위)

> 워커: day researcher · task_0c709660dc1a · 2026-12-11 · read-only
> 코드 기준: CENTURION_DAY **`origin/dev` `e10ee459`**(#369 front-refactor 머지) — `git show` · `git grep` 만 사용. 체크아웃 · 워크트리는 만들지 않았다
> DB: **dev `day_dev` 만** · `PGOPTIONS='-c default_transaction_read_only=on'`(접속 때 `on` 확인) · SELECT 만 · alembic `0049_staff_roster_charty_merge` · 터널은 끝나고 닫음. **prod 는 보지 않았다** — prod 수치는 앞 작업 리포트에서 옮겼고 출처를 붙였다
> 설계 정본: `reference/2026-12-03-day-design/STAFF-SCHEDULE.md`(이하 SS) §3~§5 는 닫힌 것으로 두고, 문제는 「정할 것」에만 적는다
> 이름 · 계정 id · 키는 적지 않았다(수 · 역할명만)

---

## 0. 구현 가능성 표

| 기능 | 판정 | 한 줄 이유 | 근거 |
|---|---|---|---|
| **조회 보기**(확정 달 잔디) | **새로 만들어야 함** | 근무표를 보여 주는 화면 · API · 앱 화면이 하나도 없다. 원천 테이블 `staff_work_day` 는 있다. 다만 지금 행은 **출근만**(`kind = work`) 있어서 지금 12월 데이터를 그대로 띄우면 쉬는 날이 「빈 칸 = 종일」로 보인다 | Q1-1 · Q1-4 |
| **조회 수정**(확정 v+1) | **새로 만들어야 함** | 근무표에 쓰는 길은 수동 명령 하나(`runtime.staff_roster` · `source = import`)뿐이다. 화면 쓰기 · 확정 버전 칸이 없다 | Q1-2 · Q2 |
| **팀 등록 / 제출**(작업본 · 버전) | **새로 만들어야 함** | 팀 작업본 · 제출 버전을 담을 테이블 · 칸이 없다. `staff_work_day` 는 칸당 살아 있는 행 1개(유일 인덱스)라서 버전을 못 담는다 | Q2 |
| **총괄 조정 · 3방향 병합 · 확정** | **새로 만들어야 함** | 총괄 초안 · 병합 기준 · 충돌 상태를 담을 칸이 없다. **확정 결과를 `staff_work_day` 에 쓰는 것은 지금 테이블로 된다**(kind 넷 · 시각 · 유형 스냅샷 칸 있음). 다만 import 명령과 `source` 가 겹친다 | Q1-5 · Q2 |
| **출근 인원 / 언어 셈** | **원천은 그대로 됨 · 셈은 새로** | `staff.interpreting_languages`(ja · en · zh · yue)와 편집 화면이 있다. 셈 코드는 없다. dev 에서 언어가 채워진 직원은 85명 중 **1명** | Q1-3 |
| **오른쪽 상세** | **부품 그대로 됨 · 내용 새로 · 뱃지 일부 막힘** | 시안이 쓰는 `day-*` 클래스 64개가 `e10ee459` CSS 에 전부 있다(`day-hb-*` = `styles/hospital-board.css`). 직무 뱃지 중 실장 · 코디 「팀장 / 부팀장」은 원천이 없다(§8-1) | Q5-2 · Q3-2 |
| **근무 설정 — 근무 유형 표** | **테이블 그대로 됨 · 화면 새로** | `work_shift_type` 이 시안 표와 같은 구조이고 dev 에 9행이 있다. 다만 시각은 9행 전부 NULL, 「직접 입력」이 하나 더 있고, group 으로는 오전 · 오후 반차를 못 가른다 | Q4 |
| **근무 설정 — 같이 볼 팀** | **새로 만들어야 함** | 담을 테이블이 없다. 설정 헤더 탭(`직원` · `직무 권한` · `시술실 관리`)에 넷째 자리를 넣는 곳은 있다 | Q2 · Q5-1 |
| **권한**(총괄만 [수정] · 팀장은 자기 팀) | **막힘(부분)** | 권한 장치는 **직무 × 키 × view/edit** 이다. 「총괄만」은 키 하나로 낼 수 있다. 「팀장은 **자기 팀**만」은 사람 · 팀 범위를 담는 장치가 없어서 못 낸다. 실장 · 코디 팀장을 가릴 원천도 없다 | Q3 |
| **레일 「관리」 · 헤더 탭** | **새로 만들어야 함** | 레일은 현황 · 예약 · 고객 · 시술 · 매출 · 설정 6개이고 「관리」가 없다. `menu.py` 한 곳에 더하면 된다 | Q5-1 |
| **팝오버 CSS 앵커** | **확인 필요(정할 것)** | 앱(Flutter)에 웹뷰가 없어서 이 화면은 웹 브라우저에서만 돈다. dev 코드에는 CSS 앵커가 0건이고, 팝오버 위치는 JS(`getBoundingClientRect`)로 잡는다 | Q5-3 |

---

## Q1. 지금 있는 근무표 코드 전수

### Q1-0. grep 명령과 히트 수 (전수 증거)

```sh
cd /Users/kknaks/git/CENTURION_DAY
for p in staff_work_day StaffWorkDay work_shift_type WorkShiftType interpreting_languages; do
  git grep -l "$p" e10ee459 | wc -l; git grep -c "$p" e10ee459; done
```

| 패턴 | 파일 | 히트 | 파일 목록(테스트 제외) |
|---|---|---|---|
| `staff_work_day` | 12 | 26 | `enums/staff.py` · `models/staff.py` · `queries/hospital_board.py` · migration `0047_staff_work_day` · `0049_staff_roster_charty_merge` (+ 테스트 7) |
| `StaffWorkDay` | 8 | 44 | `identifiers.py` · `models/__init__.py` · `models/staff.py` · `queries/hospital_board.py` · `services/staff_roster.py` (+ 테스트 3) |
| `work_shift_type` | 8 | 19 | `enums/staff.py` · `models/staff.py` · migration `0047` (+ 테스트 5) |
| `WorkShiftType` | 7 | 27 | `identifiers.py` · `models/__init__.py` · `models/staff.py` · `policies/staff_roster.py` · `services/staff_roster.py` (+ 테스트 2) |
| `interpreting_languages` | 12 | 19 | `dtos/staff_settings.py` · `models/staff.py` · `queries/staff_settings.py` · `routers/staff_settings.py` · `services/staff_settings.py` · `templates/partials/staff_settings_languages.html` · migration `0043_staff_languages` (+ 테스트 5) |

표면별 추가 grep(`git grep -c -i <패턴> e10ee459 -- <경로>`):

| 패턴 | `app/`(Flutter) | `backend/day/js/` | `backend/day/templates/` | `scripts/` |
|---|---|---|---|---|
| `staff_work_day` · `work_shift` | 0 · 0 | 0 · 0 | 0 · 0 | 0 · 0 |
| `interpreting_languages` | 0 | 0 | 1(언어 뱃지 조각) | 0 |
| `roster` | 0 | 0 | 0 | 1(`scripts/seed_demo_roster.py`) |
| `근무표` | 0 | 0 | 1(`reservations_book.html:4` 주석 「뺀 것: 근무표 안내(RB-07 · R15)」) | 1 |
| `schedule`(대소문자 무시) | 6(전부 `scheduleMicrotask` · `_scheduleRetry` · iOS 타이머) | 2(예약 옮기기 `PUT …/schedule`) | 2 | 11 — **근무 스케줄과 관계없음** |

→ **근무표를 쓰는 곳은 백엔드 명령 하나, 읽는 곳은 원내 현황 하나**다. 웹 JS · 템플릿 · 앱 · API 라우터 어디에도 근무표 화면이나 엔드포인트가 없다.

### Q1-1. 테이블 · 칸 (`e10ee459:backend/day/models/staff.py`)

- `WorkShiftType`(`:139-159`) — 병원별 · `name` · `group`(`work` / `half` / `welfare_half` / `off`) · `aliases` · `is_default` · `start_time` / `end_time`(병원 현지 시계 · NULL 가능) · `sort_order` · 유일 = (hospital_id, name) 살아 있는 행.
- `StaffWorkDay`(`:162-181`) — 직원 × 날짜 한 칸 · `kind`(`work` / `day_off` / `leave` / `substitute_off` — `enums/staff.py:37-43`) · `shift_type_id`(NULL FK) · `shift_name` · `start_time` · `end_time`(스냅샷) · `original_work_date` · `note` · `source`(`import` / `manual` — `enums/staff.py:46-50`, docstring 「`manual` 화면에서 고침(다음 근무 스케줄)」) · 유일 = (hospital_id, staff_id, work_date) 살아 있는 행(dev `\d` 로 확인: `uq_staff_work_day_hospital_id_staff_id_work_date … WHERE deleted_at IS NULL`).
- `Staff.interpreting_languages`(`:82-84`) — `staff_language[]`(`ja` · `en` · `zh` · `yue`) · 기본 `{}`.

### Q1-2. 12월 근무표는 무엇으로 넣었나

- 수동 명령 **`python -m runtime.staff_roster --hospital <uuid> --file <json> [--dry-run]`**(`backend/runtime/staff_roster.py:6`) → `services/staff_roster.py:import_roster`(`:162-235`).
  - 파일 하나 = transaction 하나 · 같은 병원 advisory lock(`:73-76`) · 그 달 `source = import` 행을 소프트 딜리트하고 다시 넣는다 · `manual` 행이 있는 칸은 건너뛴다(`:139-150` · `:190-191`).
  - **쓰는 행은 전부 `kind = work`**(`:224`). note 변환은 근무 묶음(`work` · `half` · `welfare_half`) 유형만 본다(`policies/staff_roster.py:203-220` · `WORK_GROUPS :40`). **휴무 · 휴가 · 대체 휴무 행은 쓰지 않는다** — 원천 파일에 사람이 「그날 나온 사람」으로만 적혀 있기 때문이다(`_people` `:110-123`).
  - 원천 = KOS **공지 글**을 레포 밖에서 파싱한 JSON + 계정 매핑 JSON(`policies/staff_roster.py:1-9` · `orchestration/work/_archive/day/day-status-fix1/staff-roster-research.md` 요약 표 4 · 앞 리서치 `day-schedule/research-1-report.md:4` 「KOS 공지 파싱」).
- prod 명동점 12월 = **521칸**(`day-status-fix1/tonight-prod-runbook.md:22` 「넣을 521」 · `_RESUME.md:4`). prod 는 다시 세지 않았다.
- dev 데모 = `scripts/seed_demo_roster.py` 가 만든 JSON → 같은 명령(`tonight-prod-runbook.md:11`). **dev 실측(2026-12-11)**: 살아 있는 537행 · 지운 행 0 · 12-01 ~ 12-31 · 종일 행 직원 34명 · 전부 `kind = work` · `source = import` · `shift_name` = 종일 522 · 오후 복지 반차 9 · 오전 복지 반차 3 · 오전 반차 1 · 오후 반차 1 · 직접 입력 1.

```sql
select kind, source, shift_name, count(*), min(work_date), max(work_date), count(distinct staff_id)
from staff_work_day where deleted_at is null group by 1,2,3;
```

### Q1-3. 근무표 · 언어를 보여 주는 화면 · API

| 대상 | 있음 / 없음 | 근거 |
|---|---|---|
| 근무표 화면(웹) | **없음** | 위 grep: templates · js 0 |
| 근무표 API(JSON) | **없음** | `routers/` · `routers/api/` 0 |
| 근무 유형 설정 화면 | **없음** | `work_shift_type` 를 읽는 곳은 import 명령(`services/staff_roster.py:79-111`)뿐 |
| 근무표 앱 화면 | **없음** | `app/` 0 |
| 언어 편집 화면 | **있음** — 설정 › 직원 › 언어(체크박스 · 동시 수정 충돌 409 `StaffLanguagesConflict`) | `routers/staff_settings.py:177-188 · :288-331` · `services/staff_settings.py:35 · :310-359` · `templates/partials/staff_settings_languages.html:2-4` |
| 언어를 KOS 동기화가 덮나 | **안 덮음**(DAY 전용 칸) | `tests/day/emr/test_sync.py:160-171` |

- dev 언어 실측: 살아 있는 직원 85 · 활성 사람 60 · **언어가 있는 직원 1명**(ja · en · zh · yue 각 1).

### Q1-4. 근무표를 읽는 기능 (= 확정 스케줄이 닿는 곳)

- **원내 현황 단 하나.** `queries/hospital_board.py:100-112` 가 오늘(병원 현지) `kind = work` 행의 직원 id 를 모은다 → `policies/hospital_board.py:262-274 listed_staff()`:
  > 「오늘 근무표(`kind = work`)가 **하나라도 있으면 그 직원만** · 하나도 없으면 전원」
  - 이 명단을 쓰는 곳 = 직원 탭 묶음(`:280`) · 직원 방 칸(`:389`). 자리 비움 쓰기 · 붙은 직원 · 방 상세 · **호출 · 앱은 근무표를 읽지 않는다**(`staff-roster-research.md` 요약 5 · `git grep listed_staff` 히트 = 이 두 곳 + 이름만 같은 `reservation_request_ext._listed_staff` · `agency_reads` 주석 — 별개 함수).
- 예약 등록 「근무표 안내」(RB-07 · R15)는 **뺀 채로** 남아 있다(`templates/partials/reservations_book.html:4`) — 나중에 근무표를 읽을 후보.

### Q1-5. KOS 근무 경로

- **KOS 에서 근무를 받는 경로 · KOS 에 쓰는 경로 모두 없다.** `services/staff_roster.py:10` 「KOS 를 읽지도 쓰지도 않는다(DAY 전용 쓰기 · 큐 없음)」. `emr/` 에서 `근무` grep 은 `mapper_kos_keys.py:423` 「근무 구역」(zone) 한 줄뿐이다.
- KOS HAR 모음 `INDEX.md` 에서도 「근무」 경로는 0건이다. 근무표의 실제 원천은 **KOS 공지(notice)** 글이다. DAY 는 공지를 동기화한다(`emr/base.py:294-307 fetch_notices` · `services/emr_date_sync.py:185-233`). 하지만 공지 글을 근무표로 바꾸는 코드는 **없다**(파싱은 레포 밖에서 했다).

### Q1 결론

- **확정 스케줄은 `staff_work_day` 에 써져야 원내 현황 출근 명단이 따라간다**(읽는 곳이 거기 하나).
- 그때 맞출 의미 차이가 둘 있다.
  1. **「빈 칸」의 뜻이 반대다.** 지금 테이블에서는 그날 행이 하나라도 있으면 **행 없는 직원 = 안 보임**(출근 아님)이다(`listed_staff`). 시안은 **빈 칸 = 종일(출근)** 이다(SS §3 표 · §5). SS §3 의 「빈 칸(없음 = 확정 때 종일)」처럼 **확정 때 빈 칸을 종일 행으로 채워 써야** 원내 현황과 맞는다.
  2. **쉬는 칸 행이 지금은 없다.** `kind` 에 `day_off` · `leave` · `substitute_off` 가 있지만 쓰는 코드가 0이다. 시안의 휴무 · 대체 휴무 · 휴가를 그 셋에 어떻게 대응시킬지(이름? group?)는 코드에 없다. 원내 현황은 `kind = work` 만 보므로 쉬는 행을 넣어도 명단은 맞게 돈다.

---

## Q2. 상태 · 버전 모델(SS §4)과 DB 차이

`git grep __tablename__ e10ee459 -- backend/day/models` 에서 `version|draft|month|schedule|share|team|roster|history|revision` 을 걸러 보면 `reservation_request_version` · `questionnaire_history` 두 개뿐이다 — 둘 다 근무와 관계없다.

| SS §4 개념 | 담을 칸 | 비고 |
|---|---|---|
| 확정본(조회 · 최신 확정) | **일부 있음** — `staff_work_day` = 칸당 살아 있는 값 1개 | 「지금 확정값」만 담는다. **`확정 vN` 번호 · 확정 시각 · 확정한 사람 · 이전 확정본**(마지막 확정본과 다른 칸 빨간 점 · [취소])은 없다. `updated_at` 은 칸 단위라 「버전」이 아니다 |
| 달 상태(작성 중 → 확정 → 조회) | **없음** | 앞 조사가 이미 「월 상태 = 계획이 일부러 뺌」으로 적었다(`staff-roster-research.md` 요약 8 · D10) |
| 팀 작업본([임시저장] · 본인만) | **없음** | — |
| 팀 제출본(버전 · `vN` · 제출 시각) | **없음** | 비슷한 선례 = `reservation_request_version`(`models/reservation_request.py:94-104` · `number` + `live_unique(…, number)`) — 「버전 번호 = 서버」 꼴 |
| 총괄 초안([임시저장] 본) | **없음** | — |
| 3방향 병합 기준(팀 앞 제출본) | **없음** | 기준 = 팀 직전 제출본이므로 제출 버전이 남아 있으면 계산할 수 있다(따로 칸이 필요한지는 스펙) |
| 충돌 상태 · 총괄 선택 | **없음** | SS §4 「충돌이 남으면 [확정] 꺼짐 · [임시저장] 됨」 → 임시저장에 충돌(미해결)을 남길 자리가 필요 |
| 같이 볼 팀 설정(보는 사람 → 팀 목록 · 순서) | **없음** | — |
| `source` | `import` / `manual` 두 값 | 확정 스케줄이 쓰는 행이 `manual` 이면 import 명령이 그 칸을 건너뛰고(`services/staff_roster.py:191`), `import` 이면 다음 import 가 지운다(`:214-218`). 둘 다 SS 가 말하지 않는 동작이다 |
| `original_work_date` · `note` | 있음 · 시안에서 쓰는 곳 없음 | 대체 휴무의 원래 날짜 칸으로 보이지만 docstring 에 설명이 없다(확인 안 됨) |

**「빈 칸 = 행 없음」 규칙이 부딪히는 곳**
- SS §4 「빈 칸도 하나의 값」(병합 표 B/C/T 에 빈 칸이 들어간다). 버전 · 작업본 · 초안을 「직원 × 날짜 행」 꼴로 담으면, 행이 없다는 것이 **「빈 칸으로 정했다」인지 「아직 안 칠했다」인지** 구분되지 않는다. 지금 확정값(`staff_work_day`)은 확정 때 빈 칸을 종일로 채우면 문제가 없다. 하지만 버전 쪽에서는 빈 칸을 명시적인 값으로 가질지 「행 없음 = 빈 칸」으로 둘지 스펙에서 정해야 한다.
- 「팀장이 [수정] 중 → 남에게는 마지막 제출본」(SS §4 누가 무엇을 보나)도 행 하나로는 담을 수 없다. 작업본과 제출본이 따로 있어야 한다.
- 기대 개념 `para/areas/concept/db/as-of-visibility.md` — 같은 칸이 보는 사람에 따라 「작업본 / 제출본 / 확정본」 중 하나로 보인다. 그래서 공개 조건이 사건(제출 · 확정)인 구조다. 행 하나 + `updated_at` 으로는 「제출 시점의 값」을 다시 만들 수 없다.

---

## Q3. 팀 · 직무 · 보는 사람 권한

### Q3-1. 시안 팀 ↔ DAY 직무 / KOS 역할

- 시안: `ROLES` = `schedule-data.js roles` = doctor(원장) · counselor(실장) · coordinator(코디) · nurse(간호) · skin(관리) / **팀 제출(버전)이 있는 팀 = `TEAMS` 넷**(counselor · coordinator · nurse · skin · `schedule.js:9`). 원장은 총괄이 직접 기안한다.
- DAY 직무 = `job_role`(KOS role 그대로 · `models/staff.py:90-101`) + `tags`(고정 7: admin · doctor · counselor · nurse · skincare · call_counselor · coordinator — `enums/staff.py:4-13`).
- **태그로는 팀을 못 가른다.** dev 에서 `코디` 직무 태그는 `{call_counselor, counselor, coordinator}`, `상담실장` 은 `{counselor}` 이다. `counselor` 가 둘 다에 붙는다. prod 도 같다(앞 조사 `day-room-settings/survey-room-type-report.md:145-151` · 「태그로 상담실장만을 고를 수 없다」). → 팀 = **직무(`job_role.id`) 묶음**으로 정해야 한다.

| 시안 팀 | SS §3 직무 묶음(명동점 KOS 역할) | dev 직무(이름 · 태그 · 활성 사람) | prod 직무(앞 조사 · 12-07 기준 · 활성) |
|---|---|---|---|
| 원장 | OWNER · 총괄원장 · 원장 | 원장 `{doctor}` 3 · 대표원장 `{doctor,admin}` 2 · OWNER 0 | 원장 6 · 총괄원장 1 · OWNER 1 · 대표원장 0 · 마취의사 1 |
| 실장 | 총괄실장 · 상담실장 | 상담실장 `{counselor}` 2 · **상담총괄실장** `{counselor,admin}` 3 | 상담실장 4 · 총괄실장 1 |
| 코디 | 코디 | 코디 `{call_counselor,counselor,coordinator}` 5 | 코디 8 |
| 간호 | 간호팀장 · 간호부팀장 · 간호 | 간호 `{nurse}` 6 · **팀장 / 부팀장 직무 없음** | 간호 4 · 간호팀장 1 · 간호부팀장 1 |
| 관리 | 피부관리팀장 · 피부관리부팀장 · 피부관리 | 피부관리 `{skincare}` 4 · **팀장 / 부팀장 직무 없음** | 피부관리 3 · 팀장 1 · 부팀장 1 |
| (근무표 밖) | 마취의사(§8-2) | 마취과 `{}` 2 | 마취의사 1 |
| (어느 팀도 아님) | — | 경영지원 14 · 관리자 8 · 마케팅 7 · CS팀 2 · 촬영팀 1 · ADMIN 1 | 행정 · 공용 · ADMIN · 경영지원 · 마케팅 등 |

dev SQL(직무 15개 · 직무 없는 직원 0):

```sql
select jr.name, jr.tags,
       count(s.id) filter (where s.is_active and not s.is_system_account) active
from job_role jr left join staff s on s.job_role_id = jr.id and s.deleted_at is null
where jr.deleted_at is null group by jr.id;
```

- **직무 이름은 병원마다 다르다**(dev 「상담총괄실장」 ↔ prod 「총괄실장」 · dev 「마취과」 ↔ prod 「마취의사」). 이름 글자로 팀을 고르면 병원마다 깨진다.

### Q3-2. 팀장 · 총괄실장 · 부팀장의 실제 출처 (SS §8-1)

| 사람 | 원천 | dev 수 | prod 수(앞 조사) |
|---|---|---|---|
| 총괄실장 | KOS 직무 이름 「총괄실장」(prod) / 「상담총괄실장」(dev) · 태그 `{counselor, admin}` | 상담총괄실장 활성 **3** | 총괄실장 **1** |
| 간호 팀장 · 부팀장 | KOS 직무 이름 「간호팀장」 · 「간호부팀장」(별도 직무 · 태그는 간호와 같은 `{nurse}`) | **0**(직무 없음) | 1 · 1 |
| 관리 팀장 · 부팀장 | KOS 직무 이름 「피부관리팀장」 · 「피부관리부팀장」 | **0** | 1 · 1 |
| 실장 팀장 · 코디 팀장 · 코디 부팀장 | **원천 없음** — KOS 직무 · DAY 태그 · DAY 칸 어디에도 없다 | 0 | 0 |
| 대표원장 · 총괄원장 뱃지 | KOS 직무 이름 OWNER · 대표원장 · 총괄원장 | 대표원장 2 · OWNER 0 | OWNER 1 · 총괄원장 1 |

- 팀장 표시는 **직무 이름에만** 있다(태그 · 칸 없음). DAY 에서 「한 사람 = 직무 하나」(`staff.job_role_id` 단일)이므로 간호팀장은 「간호」와 **다른 직무**다 → 간호 팀 = {간호 · 간호팀장 · 간호부팀장} 세 직무 묶음이어야 한다.
- dev 는 데모 테넌트라서 팀장 직무가 하나도 없다 → **dev 에서는 팀장 시나리오를 실데이터로 재현할 수 없다**(정할 것 S6).

### Q3-3. 「직무 권한」 장치가 막는 방식

- 저장: `job_role_permission`(job_role_id, permission_key, level `view`/`edit` — `models/staff.py:104-111`).
- 검사: `services/sessions.py:215-234 require_permission(session, current, key, level)` — 그 직원 직무의 행에 키 · 수준이 없으면 `Forbidden`. 예외는 `DAY_ADMIN_EMAILS` 계정뿐이다. 라우터마다 첫 줄에서 부른다(예 `routers/hospital_board.py:50` · `routers/api/reservations.py:54`).
- 키 목록 · 기본값: `policies/permissions.py:10-19 · :47-54 DEFAULT_GRANTS`. 직무 권한 화면 라벨 = `presentation/staff_settings.py:33-63 GROUPS`(예약 · 시술 현황 · 고객 차트). 스케줄 키는 아직 없다.
- 키와 별도로 **직무 이름 목록**으로 막는 곳이 있다: `STAFF_SETTINGS_ROLE_NAMES = {관리자, ADMIN, 운영담당, 총괄실장, 상담총괄실장}` + 태그 `admin`(`policies/permissions.py:25-29 may_manage_staff_settings`) → 설정 레일 링크(`menu.py:60-63` · `services/sessions.py:173-188`).
- **「총괄만 [수정]」** → 스케줄 키 하나(edit)를 총괄 직무에만 주면 지금 장치로 낼 수 있다. 또는 위 설정 권한처럼 직무 이름 목록으로 낸다.
- **「팀장은 자기 팀 편집 · 남의 팀은 읽기만」** → 지금 장치로는 **못 낸다.** 권한 행은 「직무 → 키 → 수준」이고 **대상(어느 팀의 칸인가) 범위가 없다.** 「팀장인가」도 간호 · 관리는 직무로 알 수 있지만 실장 · 코디는 원천이 없다. SS §3 「편집 권한 = 사람 기준」이므로 사람(또는 직무) → 편집 가능한 팀을 잇는 새 자리가 필요하다.

---

## Q4. 근무 유형 (SS §8-5)

dev `work_shift_type`(병원 1곳 · 9행 · 2026-12-11):

```sql
select sort_order, name, "group", aliases, is_default, start_time, end_time
from work_shift_type where deleted_at is null order by sort_order;
```

| sort | DB 이름 | `group` | aliases | 시각(dev) | 시안 `KINDS`(`schedule.js:13-22`) | 시안 grp · 색 | 시안 시각 |
|---|---|---|---|---|---|---|---|
| 1 | 종일 | work | — | NULL ~ NULL | 종일 | on · 출근 | 10:00~20:00 |
| 2 | **직접 입력** | work | — | NULL | **없음** | — | — |
| 3 | 오전 반차 | half | 오전반차 · 오전반 | NULL | 오전 반차 | **am** · 오후 근무(보라) | 15:00~20:00 |
| 4 | 오후 반차 | half | 오후반차 · 오후반 | NULL | 오후 반차 | **pm** · 오전 근무(노랑) | 10:00~15:00 |
| 5 | 오전 복지 반차 | welfare_half | 오전복반 | NULL | 오전 복지 반차 | am · 보라 | 15:00~20:00 |
| 6 | 오후 복지 반차 | welfare_half | 오후복반 | NULL | 오후 복지 반차 | pm · 노랑 | 10:00~15:00 |
| 7 | 휴무 | off | — | NULL | 휴무 | off | — |
| 8 | 휴가 | off | — | NULL | 휴가(시안 8번째) | off | — |
| 9 | 대체 휴무 | off | 대휴 | NULL | 대체 휴무(시안 7번째) | off | — |

- 이름 8개는 1:1로 맞는다. 다른 점은 **「직접 입력」이 DB 에만 있다는 것**(dev 행 1칸이 실제로 이 유형 · 시각 스냅샷 있음), **순서**(휴가 ↔ 대체 휴무), **시각**(DB 9행 전부 NULL · 시안은 값이 있음), **`is_default` 전부 false**.
- **오전 / 오후 구분**: `group` 은 반차 · 복지 반차만 가르고 오전 / 오후는 가르지 않는다(`enums/staff.py:28-34`). 시안 색 둘(am 보라 · pm 노랑)을 내는 길은 셋이다 — 이름 글자 · 시각(지금 NULL) · 새 구분. 앞 조사도 「유형 이름을 고치면 셈이 흔들림」을 지적했다(`staff-roster-research.md` 요약 8).
- 쉼 셋 ↔ `staff_work_day.kind`: `off` 묶음 유형이 `day_off` · `leave` · `substitute_off` 중 무엇인지 잇는 칸 · 코드가 없다(Q1 결론 2).
- 기본 9행은 migration `0047` 과 `policies/staff_roster.py:29-39 DEFAULT_SHIFT_TYPES` 두 곳에 얼려 있고, 시험이 둘이 같은지 지킨다(`:27-28` 주석).

---

## Q5. 화면 자리 · 부품 (리팩터 뒤)

### Q5-1. 레일 · 탭

- 레일 = `menu.py:23-30 RAIL`: 현황 · 예약 · 고객 · 시술 · 매출 · 설정 — **「관리」 없음.** 경로는 `HREFS`(`:39-45`) · 링크 없는 메뉴는 글자만 그린다(`:3-4`).
- 헤더 탭 = `menu.py:31-35 TABS`(예약 현황 · 원내 현황 · 시술 현황) · 고객 `CUSTOMER_TABS`(`:36`) · `header_tabs()`(`:69-83`)가 active 키로 탭 줄을 고른다 → 「관리」 아래 `스케줄 조회` · `스케줄 등록` 탭 줄을 같은 방식으로 더할 자리가 있다.
- 설정 탭 줄 = `menu.py:72-80`: `직원`(/settings/staff) · `직무 권한`(/settings/roles) · `시술실 관리`(/settings/rooms) → 시안의 `근무 설정`은 넷째 자리.
- ⚠ `menu.py:46-57 PROD_HREFS · board_only()` — 「임시 · prod 메뉴 2026-11-30 · 내일 되돌림」이 아직 남아 있다. prod 에서는 레일 · 설정 링크가 시술 현황만 남는다(`:62`) → prod 에 새 메뉴를 낼 때 이 분기가 걸린다(확인 필요).

### Q5-2. `day-hb-*` 부품 · 새 화면 JS 규칙

- 시안이 쓰는 `day-*` 클래스 69개 중 64개는 `e10ee459` CSS 원본에 있다. 나머지 5개(`day-asset-v` · `day-header-staff` · `day-mounted` · `day-rail-menu` · `day-write`)는 클래스가 아니라 `data-*` 속성 · 템플릿 · JS 훅이고 dev 에 있다(`base.html` · `js/mount-swap.js` · `js/board/write-pending.js`).
  - 방법: 시안 3파일에서 `day-…` 를 뽑고, `git grep -oE "\.day-[a-z0-9_-]+" e10ee459 -- backend/day/styles` 와 `comm` 으로 대조.
- `day-hb-*`(시안: `day-hb-detail` · `-det-title` · `-det-sub` · `-grp` · `-kv0` · `-left` · `-right` · `-srow`) → **`backend/day/styles/hospital-board.css`**(63히트) · JS `backend/day/js/hospital-board.js` · 템플릿 `partials/hospital_board_*.html`.
  - ⚠ 일부 규칙은 원내 현황 안에서만 걸리게 묶여 있다 — 예 `hospital-board.css:13` `.day-res-side:has(.day-hb-grp) .day-res-in` · `:14` `.day-res-side .day-hb-detail .day-res-req__list`. 스케줄 상세가 `day-res-side` 안에 같은 구조로 들어가면 같이 걸리고, 다르게 들어가면 안 걸린다. 그대로 재사용할지 새 파일로 뺄지는 스펙 · WP 몫이다.
- 새 화면 JS · CSS 규칙(AGENTS.md `e10ee459` 「웹 화면」 절):
  - JS 원본 = `backend/day/js/` 의 **새 모듈 파일**. `names.js` **맨 끝**에 한 줄을 더한다(줄 순서 = 실행 순서 · 지금 마지막 줄 = `import "./hospital-board.js";` `names.js:37`). 모듈끼리 직접 import 하지 않고 `names.js` 에서만 가져온다. `static/day.js` 는 Rollup 생성물이므로 `scripts/build-js.sh` 로 다시 빌드해 함께 커밋한다. 인라인 스크립트 · `eval` 은 금지(CSP).
  - CSS = `backend/day/styles/` 의 **새 파일**을 만들고 `app.css` `@import` 목록 맨 끝에 더한다. 하위 폴더는 쓰지 않는다. 스타일은 medikit 토큰 · `ui.html` 매크로 클래스만 쓴다.
  - 시안 `schedule.js` 는 IIFE 한 파일 · `window.SC_DATA` · `"use strict"` 를 쓴다. AGENTS 규칙(지시문 · 가드는 빌드가 붙임 · 모듈 최상위 · 이벤트 위임 + `data-*`)과 꼴이 다르므로 옮길 때 다시 써야 한다.

### Q5-3. 앱(Flutter) · 웹뷰 · CSS 앵커

- 앱에 근무표 화면이 **없고**(Q1-0 grep 0), **웹뷰도 없다** — `app/pubspec.yaml:24` 에는 `url_launcher` 만 있고, 쓰는 곳은 채팅 링크를 **외부 앱으로** 여는 `app/lib/chat/chat_link.dart:10`(`LaunchMode.externalApplication`) 하나다. `WebView` · `InAppWebView` grep 0.
  → 스케줄 화면은 **웹 브라우저에서만** 돈다(어떤 브라우저 · 버전을 쓰는지는 코드로 알 수 없다 — 확인 안 됨).
- CSS 앵커(`anchor-name` · `position-anchor` · `anchor(`) 사용 = dev styles · js **0건**. 시안만 쓴다(`schedule.css:96-97`).
- dev 팝오버는 JS 로 위치를 잡는다 — `js/ui/pop.js:16-56 placePop`(`getBoundingClientRect` → `style.left/top` · `data-day-pop-anchor` 로 잴 상자 지정). CSS 앵커를 안 쓰는 대안으로 이미 있는 부품이다.

---

## 정할 것 (SS §8 + 코드 사실)

| # | SS | 무엇 | 코드 사실 | 선택지(결정 안 함) |
|---|---|---|---|---|
| S1 | §8-1 | 실장 · 코디 팀장 · 부팀장의 출처 | KOS · DAY 어디에도 없다. 간호 · 관리 팀장 · 부팀장은 **KOS 직무 이름**으로만 있다(prod 1 · 1씩 · dev 0) · 태그로 못 가름 | ① DAY 쪽 새 자리(사람 → 팀장 표시) ② KOS 에 직무를 새로 만들게 요청 ③ 총괄이 근무 설정에서 지정 |
| S2 | §8-1 · §3 | 팀 = 무엇의 묶음인가 | 태그 겹침(`counselor` 가 코디 · 상담실장 둘 다) · 직무 이름은 병원마다 다름(dev 상담총괄실장 ↔ prod 총괄실장) · 한 사람 = 직무 하나 | 직무 id → 팀 대응을 근무 설정에 둘지 · 이름 규칙으로 할지 |
| S3 | §3 · §4 | 「팀장은 자기 팀만 편집」 권한 장치 | `require_permission` = 직무 × 키 × view/edit · 대상 범위 없음(Q3-3) | 새 권한 자리(사람/직무 → 편집 팀) · 키 + 팀 판정 함수 · 「총괄만」은 키 하나로 됨 |
| S4 | §3 · §5 | 확정 → `staff_work_day` 쓰기 꼴 | 원내 현황 = 「그날 work 행 있으면 그 직원만」(`policies/hospital_board.py:262-274`) · 시안 빈 칸 = 종일 | 확정 때 빈 칸을 종일 행으로 채우기(SS §3 문구와 맞음) · 쉼 칸을 kind 셋으로 쓰기 · 대응 규칙 |
| S5 | — | 쉼 유형 ↔ `kind` 대응 | `off` 묶음 3유형 ↔ `day_off` · `leave` · `substitute_off` 를 잇는 칸 · 코드 없음 · 지금 쉼 행 0 | 이름으로 대응 · 유형에 kind 칸 추가 · 그 밖 |
| S6 | — | 확정 행의 `source` · import 명령과 공존 | import = 그 달 `import` 행 교체 · `manual` 칸 건너뜀(`services/staff_roster.py:191 · :214-218`) | 스케줄 확정 = `manual`? 새 값? import 명령을 남길지 · 은퇴시킬지 |
| S7 | — | 지금 있는 12월 데이터(prod 521 · dev 537 · 출근 행만) | 조회 보기에 그대로 띄우면 쉬는 날이 빈 칸 = 종일로 보인다 | 12월을 「행 없음 = 휴무」로 옮겨 적기 · 새 달부터만 · 그 밖 |
| S8 | §4 | 버전 · 작업본 · 초안 · 충돌을 담을 자리 · 빈 칸 표현 | 해당 테이블 0 · 선례 `reservation_request_version`(번호 = 서버) · 「행 없음」으로는 「빈 칸으로 정함」과 「안 칠함」을 못 가름 | 스펙에서(DDL 은 이번 범위 밖) |
| S9 | §4 | 달 상태(작성 중 · 확정) · 확정 vN · 확정 시각 · 누가 | 없음 · 앞 조사 D10 이 「월 확정이 원내 현황 조건에 들어갈 때」를 열어 둠 | 원내 현황이 **확정된 달만** 읽을지 · 확정 전에도 읽을지 |
| S10 | §8-5 | 반차 색 둘(오전 / 오후) ↔ `group` | group 에 오전/오후 없음 · 시각 9행 전부 NULL(dev) · 이름 글자만 다름 | 이름 · 시각(값 채우기) · 새 구분 |
| S11 | §8-5 | 「직접 입력」 유형 | DB 기본 9행에 있음 · dev 실제 1칸 사용 · 시안 KINDS 에 없음(물감 · 설정 표 · 셈에 자리 없음) | 근무 설정 표 · 물감에 넣기 · 숨기기 · 셈(출근으로) |
| S12 | §8-5 | 유형 시각 · 순서 · `is_default` | dev 시각 NULL · 순서 휴가/대체 휴무가 시안과 반대 · `is_default` 전부 false | 근무 설정 화면에서 채우기 · 기본값 |
| S13 | §8-2 | 마취의사 | dev 「마취과」 태그 없음 `{}` 2명 · prod 「마취의사」 `{doctor}` 1명(태그가 원장과 같음) | 원장 팀 · 근무표 밖 |
| S14 | §5 | 언어 셈 원천 | `interpreting_languages` 있음 · 편집 화면 있음 · dev 1명만 채워짐 · KOS 동기화가 안 덮음 | 실사용 전 언어 입력은 누가(운영) |
| S15 | §8-6 | 팝오버 CSS 앵커 | 앱 웹뷰 없음 → 웹 브라우저만 · dev 에 앵커 0 · JS 위치 부품 `ui/pop.js placePop` 있음 | 앵커 유지(지원 브라우저 확인) · `placePop` 재사용 |
| S16 | §8-7 | dev 에셋 `dev-62ae72a5` 의존 | 시안 `day-*` 클래스 64개 전부 `e10ee459` CSS 에 있음 · `day-hb-*` 일부는 `.day-res-side:has(...)` 로 원내 현황 문맥에 묶여 있음 | 구현은 `hospital-board.css` 재사용 · 새 CSS 파일로 복사 |
| S17 | — | 레일 「관리」 · prod 임시 메뉴 | `menu.py` RAIL 에 「관리」 없음 · `PROD_HREFS · board_only()`(11-30 「내일 되돌림」) 남아 있음 | prod 메뉴 분기를 먼저 정리할지 |
| S18 | §8-3 · §8-8~13 | 뱃지 위치 · 조회 팀장 보기만 · 지은 문구 · 줄인 표기 · 색 기본값 · 가짜 값 · 나중 범위 | 코드 쪽 추가 사실 없음(화면 결정) | SS 그대로 스펙으로 |
| S19 | — | 원내 현황 외 소비자 | 예약 등록 「근무표 안내」(RB-07 · R15)를 뺀 흔적(`reservations_book.html:4`) · 호출 · 앱은 근무표 안 읽음 | 이번 범위에 넣을지 |

## 확인 안 됨

- prod 직무 · 근무표 수치는 다시 세지 않았다(브리프 = dev 만). 표의 prod 수는 `day-room-settings/survey-room-type-report.md`(12-07) · `day-status-fix1` 런북(12-09) 값이다.
- 직원이 실제로 쓰는 브라우저 · 버전(CSS 앵커 지원 범위) — 코드에 근거 없음.
- `staff_work_day.original_work_date` 의 뜻 — 칸 docstring 에 설명이 없다(대체 휴무 원래 날짜로 추정되지만 적지 않음).
- 스펙 문서(mediness DAY-SPEC-000 개정 ⑳ · SPEC-011 규칙 6)는 이번에 읽지 않았다 — 코드 docstring 이 가리키는 번호만 옮겼다.
