# day-happycall-schedule — backend 스케줄 S1 · S2 · S3 결과 보고

## 상태: done (DB 시험 실행만 pending)

- 워커: day backend · task_85e980524a1d · 2026-12-11
- 워크트리: `CENTURION_DAY/day-happycall-schedule` · 브랜치 `kknaksss/day-happycall-schedule` · base `e10ee459` · **커밋 없음**
  (git mv · git rm 한 이름 바꾸기 · 지우기 다섯은 index 에 올라가 있음 — 커밋은 코디)
- 계약 SoT: DAY-SPEC-013(고침 3) · DAY-SPEC-000 개정 ㉕ 고침 1 · 011 고침 7 · OQ-SC-* = 기본값대로

## 수행 — 파일 · 모듈

### S1 데이터
| 파일 | 내용 |
|---|---|
| `migrations/versions/20261211_0050_staff_schedule.py`(새 · 0049 다음) | enum 8(`staff_team` · `staff_rank` · `schedule_month_status` · `schedule_version_kind` · `schedule_draft_scope` · `schedule_merge_mark` · `schedule_conflict_pick` · `schedule_viewer`) · `staff.team/rank` + 처음 값(그때 있는 행 전부 · 직무 이름 공백 무시 · 표 밖 = 비움) · `work_shift_group` 6값(새 타입으로 옮김 · 「오전 …」 = `*_am` · 그 밖 반차 = `*_pm`) · `work_shift_type.kind` + check `(group='off') = (kind<>'work')` · 「직접 입력」 소프트 딜리트 · `staff_work_source` += `schedule` · 표 8 · 권한 키 `schedule` view 살아 있는 직무 전부. **downgrade 있음**(표 · 칸 · enum 지움 · 묶음 4값 · `schedule` 근무일 → `manual` · 「직접 입력」 한 행 살림 · 권한 행 지움) |
| `day/models/schedule.py`(새) · `models/staff.py` · `models/__init__.py` | 8 모델 · `Staff.team/rank` · `WorkShiftType.kind` + check |
| `day/enums/staff.py` | `WorkShiftGroup` 6값 · `StaffWorkSource.SCHEDULE` · `StaffTeam` · `StaffRank` · 처음 값 표 `INITIAL_PLACEMENT` + `initial_placement()` · 스케줄 enum 6(Taut `shared_modules` 가 `day.enums.staff` 만 허용 — taut.toml 은 범위 밖이라 여기 둠) |
| `day/identifiers.py` | `Schedule{Month,Version,Draft,Conflict,Share}Id` |
| `day/policies/work_shifts.py`(새) | 기본 행 상수 8행(kind 포함 · 「직접 입력」 뺌) — `policies/staff_roster.DEFAULT_SHIFT_TYPES` 에서 옮김(W13) |
| `day/policies/permissions.py` · `services/staff_settings.py` | `SCHEDULE_KEY = "schedule"` · `DEFAULT_GRANTS`(새 직무 = view) · `LEVELS` (None, view) |
| 유일 키 | `schedule_version` = 부분 유일 둘(`submit`: 달·팀·번호 / `confirm`: 달·번호 — 팀 NULL 끼리도 같게) · `schedule_draft` = 부분 유일 둘(팀 · 총괄) · 그 밖 = `live_unique`(스펙 그대로) |

### S2 서버
| 파일 | 내용 |
|---|---|
| `policies/schedule.py`(새 · 순수) | 달 · 등록 대상 달(OQ-SC-5) · 주차 · 편집 판정(`ScheduleActor` · Rule 1 · OQ-SC-1/2/3/22/30) · 패널 구성(OQ-SC-12) · 명단 순서(OQ-SC-7) · 칸 검사(400/403) · **3방향 병합 `merge()` 4줄(빈 칸도 값)** · 빈 칸 → 「종일」 · 근무일 맞추기(첫 확정 = 전부 교체 / 그 뒤 = 다른 행만) · 탭 키 `schedule_tabs()` |
| `queries/schedule.py`(새) | 명단(Rule 9) · 유형 · 버전 · 작업본 칸 · 충돌 · 같이 볼 팀 묶음 조회 |
| `services/schedule_reads.py`(새) | 조회(최신 확정본 · 확정본에만 있는 직원 포함 OQ-SC-8) · 등록(팀장 = 작업본 → 마지막 제출 → 빈 칸 / 총괄 = 초안 또는 각 팀 최신 제출 + 원장 빈 칸 · 충돌 · 자동 반영 · 알림 줄) |
| `services/schedule_writes.py`(새) | 팀 [임시저장] · [확정 제출](+ 같은 transaction 3방향 병합) · 총괄 [임시저장] · [확정](충돌 남으면 409) · 조회 [저장](확정 v+1) — 전부 병원 × 달 advisory lock(`day:schedule:{병원}:{달}`) + 달 행 `FOR UPDATE` · revision/번호 409 |
| `services/schedule_confirm.py`(새) | 확정 vN + 칸 스냅샷 · `staff_work_day` 맞추기(kind = 유형 `kind` · source `schedule` · note NULL) · 달 `confirmed` · 새 병원 기본 유형 8행(`ensure_shift_types` · ON CONFLICT) |
| `emr/sync_staff_placement.py`(새) · `emr/sync_master.py` · `services/auth_membership.py` | 팀 · 직급 처음 값 = **그 회차 insert 된 행 + 직무가 없다가 생긴 행만**(쓰기 전 직무를 먼저 읽어 가름 · `team IS NULL` 판정 안 함 · 빈 칸만 채움 · OQ-SC-27). `sync_tables.STAFF` 소유 칸은 그대로(생성기 검사 통과) → 동기화가 team/rank 안 덮음 |
| `errors.py` · `common/error_codes.py` · `web_errors.py` · `routers/board_messages.py` | `schedule_stale` · `schedule_month_confirmed` · `schedule_conflicts_open` · `schedule_no_full_day`(409 · 공용 토스트 처리 · 글자 비움 OQ-SC-17) |
| `services/sessions.py` · `dtos/auth.py` · `session.py` · `web.py` | `MeViewData/WebViewData` += `staff_team` · `staff_rank` · `manage_tabs` → `render` 가 레일 · 헤더 탭에 넘김 |
| 원내 현황 | **안 고침**(011 고침 7) — `queries/hospital_board.extras` 그대로 · 시험이 확정본 work 행만 읽음을 확인 |

### S3 메뉴 · 은퇴 · 변환 · 설정 쓰기
| 파일 | 내용 |
|---|---|
| `menu.py`(다시 씀) | 레일 「관리」(`manage` · 「매출」 다음 · 「설정」 앞 · 아이콘 이름 `stethoscope` = 시안 svg) · 보임 = `manage_tabs` 하나라도 · 링크 = 보이는 첫 탭 · 헤더 탭 `스케줄 조회`(`/manage/schedule`) · `스케줄 등록`(`/manage/schedule/register`) · 설정 탭 끝 `근무 설정`(`/settings/work`) · **`PROD_HREFS` · `board_only()` · `_hrefs()` 제거** · `routers/login.after_login()` prod 갈래 제거 |
| `runtime/staff_roster.py` 지움 · 시험 `test_staff_roster_db.py` · `test_menu_prod_temp.py` 지움 | 넣기 명령 은퇴 |
| `policies|services|dtos/staff_roster.py` → `demo_roster.py`(git mv) · `scripts/seed_demo_roster.py` | **데모 근무표는 남김**(W3) — 넣는 길 = `scripts/seed_demo_roster.py --apply [--dry-run]`(옛 넣기 로직을 데모 전용으로 · prod 거절 · 그 달이 이미 스케줄이면 거절 · 시각 꼴 note = 지운 「직접 입력」 행으로 → 12월 변환 「직접 입력→종일」 경로 재현). `--out` JSON 쓰기도 그대로 |
| `runtime/schedule_convert.py`(새) · `services/schedule_convert.py`(새) | `python -m runtime.schedule_convert --hospital <uuid> --month 2026-12 [--dry-run]` · A · D · A×D · W · 휴무로 채움 · 직접 입력→종일 · X · 못 찾은 유형 · 살아 있는 행 출력 · 종료 0/1/2 · 행 없음 = 휴무 · 대상 = 팀 있는 활성 · 확정 v1(`staff_id` NULL) · 시각 스냅샷 |
| `routers/work_settings.py`(새) · `services/schedule_settings.py`(새) | 근무 설정 화면 · 근무 유형 시각/순서 저장 · 같이 볼 팀 한 줄 저장(권한 = 설정 메뉴 · 쓰기에서 잠근 채 다시 확인) |
| `routers/staff_settings.py` · `services/staff_settings.py` · `services/staff_role_management.py` · `dtos/staff_settings.py` · `queries/staff_settings.py` · `presentation/staff_settings.py` | 직원 상세 저장에 팀 · 직급(같은 [저장] · 같은 transaction · 먼저 읽은 값 다르면 409 — 언어와 같은 `StaffLanguagesConflict` 갈래 · 시스템 계정 행 못 고침 · event_log `staff.placement.update`) |
| `routers/schedule.py`(새) · `schemas/schedule.py`(새) · `presentation/schedule.py`(새) · `main.py` | 화면 · 쓰기 라우트(아래 FE 계약) |

## 검증 — 명령과 수치

| 명령 | 결과 |
|---|---|
| `uv run pytest -q backend/tests/day`(1회 · 구현 끝) | 6 failed · 2258 passed · 1202 skipped → 실패 6 = 스냅샷 · 모델 표 수 · prod 임시 로그인 시험(이번 변경 반영 필요) → 그 3 파일만 고쳐 다시: 147 passed |
| 바꾼 · 새 시험 파일 묶음 + `tests/architecture`(1회) | **651 passed · 7 skipped**(skip = infra 7) |
| `uv run mypy`(레포 루트 · 전체) | Success — 1071 files |
| `uv run ruff check backend scripts` · `ruff format --check` | All checks passed · 1126 files formatted |
| `taut check`(전체 · json) | diagnostics **0**(assurance incomplete 표시는 레포 루트에서 직접 돌려 migrations 등 mirror 밖 파일이 잡힌 것 — `check.sh` 는 snapshot mirror 로 돈다) |
| `python -m scripts.devtools.sync_contracts`(검사) | 차이 없음(STAFF 소유 칸 그대로) |

### pending — 실행 못 함(사유: 격리 시험 DB 없음 · docker 띄우기 금지)
`DAY_TEST_DATABASE_URL` 이 없어 `infra` 시험은 건너뜀. **코디 · qa 가 `scripts/test.sh`(격리 인프라)로 돌려야 함**:
- `tests/migrations/test_staff_schedule_migration.py` — 0050 up(처음 값 · 6값 · kind · check · 「직접 입력」 · 표 8 · 확정 번호 유일 · 원장 제출 막힘 · 권한 행) → down → up
- `tests/migrations/test_alembic.py`(HEAD = 0050 · **`alembic check` 차이 없음**) · `test_staff_work_day_migration.py`(0047 얼린 값으로 바꿈) · `tests/day/test_enum_labels.py`(73)
- `tests/day/test_schedule_db.py` — 작업본 409 · 다른 팀 403 · v1/v2 · 총괄 초안 · 재제출 병합(자동 1 · 충돌 1) · OQ-SC-28 409 · 충돌 남음 409 · 확정 → staff_work_day(대상 × 31 · 빈 칸 = 종일 work · 쉼 = day_off · source schedule) · 확정된 달 409 · 조회 [저장] 409/v2/같은 행 그대로 · 팀장 [저장] 403 · 원내 현황 출근 = 확정본 work 행 · 12월 변환 dry-run 수 · 두 번째 실행 종료 2 · 동기화가 team/rank 안 덮고 처음 값 = 새 행만
- 이 DB 시험들은 이번에 **한 번도 실제 PG 에서 돌지 않았다** — SQL(부분 유일 인덱스 · enum 타입 옮김 · `ADD VALUE` · ON CONFLICT index_where)은 첫 실행에서 고칠 것이 나올 수 있음

## 계약 대조 — SPEC-013 항목

| 항목 | 같음 / 다름 |
|---|---|
| 경로 `GET /manage/schedule?month` · `POST /{month}/confirmations` · `GET /register` · `PUT /{month}/teams/{team}/draft` · `POST /{month}/teams/{team}/submissions` · `PUT /{month}/chief-draft` · `POST /{month}/confirm` · `GET /settings/work` | 같음(제안 이름 그대로) |
| 근무 설정 쓰기 경로 | 스펙 = 「근무 유형 고침 · 같이 볼 팀 저장」(이름 없음) → **`PUT /settings/work/types` · `PUT /settings/work/shares`**(지은 이름) |
| 오류 코드 403 `forbidden` · 400 `invalid_request` · 409 `schedule_stale` · `schedule_month_confirmed` · `schedule_conflicts_open` · `schedule_no_full_day` | 같음 |
| 병합 표 4줄 · 빈 칸도 값 · 같은 transaction · 기준 = draft_base | 같음 |
| 확정 → staff_work_day(빈 칸 종일 · kind = 유형 kind · source schedule · 다른 행만) | 같음 |
| 편집 판정(팀 · 직급 · 원장 팀 제출 없음 · DAY_ADMIN = 총괄) | 같음 · 단 **OQ-SC-2 「등록 탭 = 팀장 · 부팀장 · 총괄」 중 원장 팀 팀장 · 부팀장에겐 탭을 숨김**(OQ-SC-3 편집 없음과 맞춤 — 빈 탭 방지) |
| 처음 값 = 그 회차 insert 행만 · OQ-SC-27 직무 처음 붙는 회차 | 같음 |
| 12월 변환 인자 · 출력 · 종료 코드 · 확정 v1 · 행 없음 = 휴무 · 직접 입력 = 종일 + 시각 | 같음 |
| 은퇴 — 넣기 명령 · 데모 근무표 남김 · 기본 행 상수 옮김 | 같음 · 데모 넣는 길 = `seed_demo_roster.py --apply`(WORK 결정) |
| 확정본 칸 사이 시각 스냅샷 | 확정 때 유형 시각 · 변환 「직접 입력」 칸만 원래 시각 |
| `schedule_draft_cell` · `schedule_draft_base` deleted_at 없음 | 스펙 그대로 → `test_models` 「모든 표 deleted_at」에 예외 둘 더함 |

## FE 계약 (프론트 워커가 이것만 보고 붙인다)

### 공통
- 쓰기 = JSON 몸통(`Content-Type: application/json`) + 헤더 `X-CSRF-Token`(쿠키 세션). 성공 = 200 JSON.
- 실패 = 그 HTTP + 헤더 **`X-Day-Error: <code>`** + `HX-Reswap: none`(본문 = 공용 oob 토스트 조각 · 글자 비움). 403 = 권한 없음 화면(HTML · `X-Day-Error` 없음 — status 로 가름). 몸통 꼴 오류 = FastAPI 422.
- 시각 = UTC ISO(`at`) — 화면이 병원 현지 `YYYY.MM.DD HH:MM` 으로.
- enum 값: 팀 `doctor|counselor|coordinator|nurse|skin`(원장·실장·코디·간호·관리) · 직급 `member|deputy|lead|chief|owner` · 묶음 `work|half_am|half_pm|welfare_half_am|welfare_half_pm|off` · kind `work|day_off|leave|substitute_off`.

### 라우트 · 템플릿 · 컨텍스트
| 라우트 | 템플릿(프론트가 만듦) | 컨텍스트 키 |
|---|---|---|
| `GET /manage/schedule?month=YYYY-MM` | `schedule.html`(active_menu `manage` · active_tab `schedule_view`) | `schedule`(`ScheduleViewData`) · **`schedule_json`**(dict — `<script type="application/json">{{ schedule_json|tojson }}</script>` 로 싣기) · `month_text` · `prev_month` · `next_month` · `hospital_name` · `session` |
| `GET /manage/schedule/register` | `schedule_register.html`(active_tab `schedule_register`) | `schedule`(`ScheduleRegisterData`) · `schedule_json` · `month_text` |
| `GET /settings/work` | `work_settings.html`(active_menu `settings` · active_tab `work_settings`) | `work`(`WorkSettingsData`) · `work_json` |
| `GET /settings/staff/{id}`(있던 창) | `partials/staff_settings_detail.html` | 더함: `can_edit_placement` · `team_options` · `rank_options`(`(값, 글자)` 튜플 — 원장…관리 / 팀원…대표) · `placement_team` · `placement_rank`(enum 또는 None) |

`schedule_json`(조회 · 등록 공통):
```
month "2027-01" · days ["2027-01-01", …] · isChief · canRegister
types [{id, name, group, kind, start "HH:MM"|null, end, sort, isDefault}]   ← 물감 · 팝오버 순서
panels [{team, editable, state "pending"|"submitted"|"editing"|null, version {number, team, at}|null,
         staff [{id, name, team, rank, languages ["ja"|"en"|"zh"|"yue"], badge "팀장"|"부팀장"|"대표원장"|"총괄원장"|"총괄실장"|null}],
         cells {staffId: [shiftTypeId|null × days]}}]          ← 패널 순서 = [내 팀] + 같이 볼 팀
```
- 조회 더함: `confirmed {number, at}|null`(null = 확정본 없음 · panels 빔 · OQ-SC-6) · `canEdit`(총괄 [수정]).
- 등록 더함: `role "chief"|"team"` · `confirmedMonth` · `team`(팀장 자기 팀) · `draftRevision`(작업본/초안 · null = 없음) · `baseNumber`(팀장 마지막 제출 번호 · null) · `submitted [{number, team, at}]`(최신이 앞 · 「제출」 목록) · `lastSubmittedCells {staffId: [...]}`(빨간 점 비교 · [수정] 시작값) · `bases {team: number|null}`(총괄 — 쓰기 때 그대로 돌려보냄) · `auto {staffId: [bool × days]}`(파란 점) · `conflicts [{staffId, date, team, number, baseNumber|null, base, chief, teamValue, picked}]`(baseNumber null = 팝오버 첫 줄 없음 · OQ-SC-14) · `merge {team, number, auto, conflicts}|null`(알림 줄 · conflicts = 남은 수).
- 팀 상태 → 장면: `pending` = `#R1-pending` · `submitted` = `#R1-submitted`([수정] 은 화면 안 상태 · 서버 왕복 없음) · `editing` = `#R1`(작업본 있음).

`work_json`: `types [{…types 꼴, attendance bool}]` · `shares [{viewer "chief"|"counselor"|…, teams [켠 순서], choices [고를 수 있는 팀]}]`(행 없음 = 처음 값: chief = 실장·코디·간호·관리 · 팀 줄 = 없음).

### 쓰기 몸통 · 결과
| 동작 | 몸통 | 결과 JSON | 오류 |
|---|---|---|---|
| `PUT /manage/schedule/{month}/teams/{team}/draft` 팀 [임시저장] | `{revision: int|null, cells: [{staffId, date, shiftTypeId|null}]}` 그 팀 칸 전부 | `{revision, number: null, at}` | 403 · 400 · 409 `schedule_stale`(revision 다름) · `schedule_month_confirmed` |
| `POST …/teams/{team}/submissions` 팀 [확정 제출] | `{baseNumber: int|null, cells: […]}` | `{number, at, revision: null, merged?: {auto, conflicts}}`(merged = 총괄 초안 있을 때) | 위 + 409 stale(기준 번호 다름) |
| `PUT /manage/schedule/{month}/chief-draft` 총괄 [임시저장] | `{revision: int|null, bases: {team: number|null}, cells: [근무표 대상 전부], picks: [{staffId, date, picked "chief"|"team"}]}` | `{revision, at}` | 403 · 400 · 409 stale(revision · 초안 없을 때 bases 다름 — OQ-SC-28) · month_confirmed |
| `POST /manage/schedule/{month}/confirm` 총괄 [확정] | 위와 같음 | `{number, at}` | 위 + 409 `schedule_conflicts_open` · `schedule_no_full_day` |
| `POST /manage/schedule/{month}/confirmations` 조회 [저장] | `{number: 화면이 받은 확정 번호, cells: [바뀐 칸만 · null = 종일]}` | `{number, at}` | 403(총괄 아님) · 409 stale · no_full_day |
| `PUT /settings/work/types` | `{types: [{id, start "HH:MM"|null, end, sortOrder}]}`(고친 줄만) | `work_json` 꼴 | 400(시작≥끝 · 하나만 · off 에 시각 · 모르는 id) · 403 |
| `PUT /settings/work/shares` | `{viewer, teams: [켠 순서]}` | `{viewer, teams}` | 400(고를 수 없는 팀 · 겹침) · 403 |
| `POST /settings/staff/{id}`(있던 form) | 더함: `team_before` · `team` · `rank_before` · `rank`(enum 값 · 빈 값 = 비움 · `team_before` 칸이 없으면 안 고침) | 있던 동작(성공 = 목록으로 이동) | 409 + `X-Day-Staff-Language-Conflict: 1`(언어와 같은 갈래) |

- 칸 범위: 안 보낸 칸 = 빈 칸으로 채움(팀 · 총괄) · 명단 밖 직원 = 400 · 다른 팀 = 403.

## 이슈 · 코디가 확인할 것
1. **infra 시험 미실행**(위 pending) — `scripts/test.sh` 로 한 번 돌려 주세요. 특히 0050 up/down · `alembic check`.
2. **범위 밖 문서**: `docs/development/deployment.md:207-219` 「근무표 넣기 (prod)」가 은퇴한 `runtime.staff_roster` 를 가리킴 → `runtime.schedule_convert`(dry-run → 사용자 보고 → 실행) 로 고쳐야 함(브리프 범위 밖이라 안 건드림).
3. **아이콘**: 레일 「관리」 아이콘 이름 `stethoscope` — `templates/icons.html` 에 그 이름으로 시안 svg 를 더해야 함(프론트 몫).
4. `taut.toml` `[tool.taut.enum] shared_modules` 가 범위 밖이라 스케줄 enum 을 `day/enums/staff.py` 에 둠(따로 `enums/schedule.py` 로 빼려면 그 목록에 더해야 함).
5. OQ-SC-2 해석: 원장 팀 팀장 · 부팀장 = 「스케줄 등록」 탭 숨김(OQ-SC-3 편집 없음).
6. 조회 [저장] 때 지난 확정본의 칸 유형이 지금 지워진 유형이면 빈 칸(→ 「종일」)으로 — 유형 지우기가 이번 범위에 없어 지금은 안 생김.
7. 같이 볼 팀 · 근무 유형 쓰기 경로 이름(`/settings/work/types` · `/shares`)은 지은 이름 — 스펙에 이름 없음.
8. index 에 올라간 이름 바꾸기 · 지우기(`git mv` · `git rm`) 다섯 — 커밋하지 않음.
