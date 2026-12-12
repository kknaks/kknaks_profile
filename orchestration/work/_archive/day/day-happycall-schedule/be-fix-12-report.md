# day-happycall-schedule — backend 고침 12 결과 보고 (사용자 결정 3: D1 · D3 · D4)

## ★ 맨 위 — 오류 코드 · 최종 토스트 글자 · 데이터 칸
| 경우 | HTTP | `X-Day-Error` / `code` | 최종 토스트 글자 |
|---|---|---|---|
| 근무 유형 같은 이름(추가 · 고침) | 409 | `schedule_shift_type_name_taken` | 같은 이름의 근무 유형이 있습니다 |
| 쓰지 않는 근무 유형으로 새로 칠함 | 422 | `schedule_shift_type_inactive` | 사용하지 않는 근무 유형입니다 |
| 기본 근무 유형 이름 · 구분 바꾸기 / 끄기 (**새**) | 422 | `schedule_shift_type_default_locked` | 기본 근무 유형은 바꿀 수 없습니다 |
| 해피콜 · 리마인드 설정 같은 이름(등록 · 수정 · 구분 달라도) (**새**) | 409 | `happycall_type_name_taken` | 같은 이름의 해피콜/리마인드가 있습니다 |
- 글자 꼴: 기존 오류 토스트(`routers/board_messages.MESSAGES`)는 전부 「~입니다 / ~습니다」(「~어요」는 성공 토스트 쪽) → 코디 제안 글자를 기존 오류 말투로 맞춤. 네 줄 모두 `MESSAGES` 에 넣음(`UNSET_MESSAGES` 아님 = 토스트에 글자 나옴). 409 두 개는 JSON 이면 `field: name`.
- 토스트가 화면에 뜨는 길: 근무 설정 · 스케줄 쓰기 · 해피콜 설정 쓰기 모두 `scWrite` → 공용 토스트 조각(`board_error_handler` — 네 예외 모두 등록 · `X-Day-Error` + `HX-Reswap: none`).
- 데이터 칸: 새 칸 없음. 근무 유형 JSON `isDefault`(이미 있음)가 이제 기본 다섯 줄 = true. 칸 스냅샷 변화 없음(129 passed).

## D1 기본 근무 유형
- 기본 = 종일 · 오전 반차 · 오후 반차 · 휴무 · 휴가(`is_default = true`) / 오전 · 오후 복지 반차 · 대체 휴무 · 새로 등록한 유형 = 일반.
  - 0050: `SHIFT_LAYOUT` 에 기본 칸 더해 이름별 UPDATE(`is_default`) · downgrade = 전부 false(0047 값). 새 병원 기본 행(`ensure_shift_types`) = 같은 값(`policies/work_shifts.DEFAULT_SHIFT_TYPES` 7번째 칸) · 0047→0050 짝 시험에 기본 칸 더함.
- 잠금(`services/schedule_settings.py`): 기본 유형 PATCH 가 이름 또는 구분(묶음 · 종류)을 바꾸면 422 · PUT active false 면 422 · 시각 · 뱃지 문구 고침과 active true(그대로)는 됨. 일반 유형 = 그대로.
- 「종일」 · 「휴무」 찾는 곳 — **이름 → `is_default` + 구분**(`policies/work_shifts.is_full_day` = 기본 ∧ 구분 출근 · `is_day_off` = 기본 ∧ 구분 휴무). grep(`FULL_DAY` · `DAY_OFF` · `"종일"` · `"휴무"` · `.name ==`) 전수 결과:
  1. `services/schedule_confirm.full_day` — 빈 칸 채우기(팀/총괄 [확정] · 조회 [저장]) · 없으면 409 `schedule_no_full_day` → 기본 ∧ 출근.
  2. `services/schedule_convert`(= `runtime.schedule_convert` 12월 변환) — 「직접 입력 → 종일」 · 행 없던 칸 「휴무로 채움」 · `missing_types` 판정 → 기본 ∧ 구분.
  3. `policies/demo_roster.convert`(데모 근무표 note 빈 칸 · 「추가출근」 → 종일) → 기본 ∧ 출근(`ShiftTypeView.is_default` 더함 · `services/demo_roster._types` 가 채움).
  - 그 밖 이름 비교 = 옛 「직접 입력」(`LEGACY_CUSTOM` · 지운 옛 행 알아보기 — 그대로) · 근무 유형 이름 겹침 검사뿐. `FULL_DAY` · `DAY_OFF` 상수는 기본 행 이름으로만 남음.
  - **frontend 몫(내 파일 밖)**: `backend/day/js/schedule.js:189` 가 `t.name === "종일"` 로 FULL 을 찾음 → `t.isDefault && t.category === "work"` 로 바꿔야 같은 기준.

## D4 해피콜 · 리마인드 같은 이름
- `services/happycall_settings.py` `create` · `update_type`: 정리된 이름(앞뒤 공백 제거 — 기존 `check_type`)이 같은 병원 살아 있는 설정(구분 무관 · 자기 자신 빼고)과 같으면 409 `happycall_type_name_taken`(`field: name`) · 병원 잠금 안에서 검사.

## 새 오류 코드 · 영수증 재동기화(고침 10 절차)
- `common/error_codes.py` += `SCHEDULE_SHIFT_TYPE_DEFAULT_LOCKED` · `HAPPYCALL_TYPE_NAME_TAKEN` · `errors.py` += `ScheduleShiftTypeDefaultLocked`(422) · `HappycallTypeNameTaken`(409) — 예외마다 코드 하나(EXC001).
- `verification_formal evaluate`(chart-formal-fix12) exit 0 · `verification_proof evaluate`(chart-proof-fix12) exit 0 · `verification_maintenance sync`(chart-sync-fix12) → 후보 diff = **함수 · 저장 AST hash 변화 0** · 반영한 것:
  - `backend/common/error_codes.py` 파일 hash(4곳): `aac6890c114d5c6ff83f09e3a3f9453544ad50306a7b9fef20fcf1719e04b0f7` → **`dc1553b172c5d2c9cb223f3224d776709c93572334a3a316ed7e1d9a00c9be94`**
  - formal `evaluation_sha256` → **`0189106c7a11de3a7d4933697b0ce7a8b1cb74873f7cb4d5bb46746bc4b09eeb`** · `evidence_sha256` → **`212e27cc1712c4db5bc8e827faaaa90b1d7fe93179fcf59e98efe2d01f368ac7`**
  - proof `evidence_sha256` → **`0387f441b0c31fad8fdef51fd0890ecaa1f0c3d6a43ecc1735772b9dfd77dade`**
  - 의미: enum 멤버 2개 덧붙임 · 차트 저장 프로토콜 무관 → in sync.

## 변경 파일
- `backend/common/error_codes.py` · `backend/day/errors.py` · `backend/day/web_errors.py` · `backend/day/routers/board_messages.py` · `backend/day/policies/work_shifts.py` · `backend/day/policies/demo_roster.py` · `backend/day/services/demo_roster.py` · `backend/day/services/schedule_confirm.py` · `backend/day/services/schedule_convert.py` · `backend/day/services/schedule_settings.py` · `backend/day/services/happycall_settings.py` · `backend/migrations/versions/20261211_0050_staff_schedule.py` · `.agents/skills/verify-day-chart/specs/source-map.json`
- 시험: `backend/tests/day/test_work_shift_types_db.py`(+ 기본 잠금 · 빈 칸 채우기 = 기본 ∧ 출근 · 해피콜 같은 이름 · 기본 다섯 줄 · 비활성 시험은 일반 유형으로) · `backend/tests/day/web/test_work_settings_api.py`(상황별 글자 · 422 잠금 헤더) · `backend/tests/day/test_demo_roster_rules.py` · `backend/tests/migrations/test_staff_schedule_migration.py`(is_default 값 · down = 0)

## 검증(직렬)
- `test_work_shift_types_db` 6 · `test_work_settings_api` 11 · `test_demo_roster_rules` 44 · `test_demo_roster_db` 1 · `test_staff_schedule_migration` 1 · `test_schedule_db` 6 · `test_schedule_rules` 27 · `web/test_happycall_screen` 17 · `web/test_schedule_screen` 16 · `test_happycall_db` 13 · `test_column_snapshot` 129 · `scripts/test_seed_demo_roster` 3 · `test_verification_sync/formal/maintenance` 55 · `tests/architecture` 400 — 전부 passed
- taut(check.sh 와 같은 명령) assurance complete · diagnostics 0 · ruff · format · mypy(바꾼 16 파일 + backend/day 527) 통과
- 스택 · DB 손 안 댐(로컬 DB 0050 재적용은 코디).
