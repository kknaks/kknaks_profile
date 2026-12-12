# day-happycall-schedule — backend 고침 10 결과 보고 (taut-check EXC001 · API002)

## ★ frontend 가 맞출 것 — `X-Day-Error` 값 바뀜
| 경우 | HTTP | 전 (고침 9) | **지금** |
|---|---|---|---|
| 근무 유형 같은 이름(추가 · 고침) | 409 | `conflict` | **`schedule_shift_type_name_taken`** |
| 쓰지 않는 유형으로 새로 칠한 칸(팀 저장 · 제출 · 총괄 · 조회 [저장]) | 422 | `invalid_request` | **`schedule_shift_type_inactive`** |
- JSON 본문(`/api` 밖이라 화면은 토스트 조각)도 `code` 가 위 값. 409 의 `field` = `name` 그대로.
- 토스트 글자는 그대로 공용 「요청이 올바르지 않습니다」(새 코드는 `MESSAGES` 에 없어 기본 글자로 감 · `UNSET_MESSAGES` 에 안 넣음 = 토스트 비우지 않음 — 새 글자 안 지음).

## 원인 · 고침
- **EXC001**(같은 오류 코드를 여러 업무 예외가 씀): 고침 9 의 `ScheduleShiftTypeNameTaken`(CONFLICT) · `ScheduleShiftTypeInactive`(INVALID_REQUEST)가 기존 코드를 재사용. → `common/error_codes.py` 에 `SCHEDULE_SHIFT_TYPE_NAME_TAKEN` · `SCHEDULE_SHIFT_TYPE_INACTIVE` 더하고 두 예외가 각각 씀(기존 `schedule_*` 꼴). 고침 9 의 `message_key` 우회는 뺌.
- **API002**(`ShiftTypeIn` 필드 examples 없음): `name` 「야간」 · `start` 「13:00」 · `end` 「21:30」 · `short_label` 「야간 근무」 examples 더함(`category` 는 이미 있음).

## 영수증 재동기화(be-fix-3 절차 그대로 · README 「차트 검증 기록 최신화」)
- `verification_formal evaluate --run-dir .local/verification/chart-formal-fix10` → exit 0
- `verification_proof evaluate --run-dir .local/verification/chart-proof-fix10` → exit 0
- `verification_maintenance sync --formal-run …-fix10 --proof-run …-fix10 --run-dir .local/verification/chart-sync-fix10` → 후보 → 실제 source-map 과 diff: **함수 · 저장 AST hash 변화 0** · 바뀐 것 7줄뿐 → `.agents/skills/verify-day-chart/specs/source-map.json` 에 반영:
  - `backend/common/error_codes.py` 파일 hash(4곳): `330f4cf6fb465ecc1c0569d8744bcf1abf05c0b2e6e739a894a9cbfb53161593` → **`aac6890c114d5c6ff83f09e3a3f9453544ad50306a7b9fef20fcf1719e04b0f7`**
  - formal 실행: `evaluation_sha256` `190bb510…2a632` → **`d892cd64d072fa3eeccc07e550d11768a0cec16f3361caa3e69200777f722377`** · `evidence_sha256` `dd943eeb…e1e05` → **`4ab1ad9bfb2805ce2acd77869b0c266346212a33e1ec54ca99e568fa4bf56ad6`**
  - proof 실행: `evidence_sha256` `9f2ed287…4ba36` → **`668e7c81cc59d6cfab30c838d5bc60ceb9ab598c54cd62213dfe5e966fdebc0d`**
- 의미 분류: `error_codes.py` = enum 멤버 2개 덧붙임 · 차트 저장 프로토콜 · 잠금 · 기준 ID 비교 무관 → 의미 영향 없음(in sync).

## 변경 파일
- `backend/common/error_codes.py` · `backend/day/errors.py` · `backend/day/schemas/schedule.py` · `backend/tests/day/web/test_work_settings_api.py`(409 헤더 값) · `.agents/skills/verify-day-chart/specs/source-map.json`

## 검증
- taut(`checking.py` 의 taut 단계와 같은 명령: 거울 snapshot → `taut audit` · `taut check --daemon never --no-cache --format json`) → **assurance complete · diagnostics 0**
- 직렬: `test_work_settings_api.py` **11 passed** · `test_work_shift_types_db.py` **3 passed** · `test_verification_sync/formal/maintenance.py` **55 passed**(재동기화 전 sync 1 실패 확인 → 후 통과) · `tests/architecture` **400 passed**
- ruff · ruff format · mypy(바꾼 4 파일) 통과. 스택 손 안 댐.
