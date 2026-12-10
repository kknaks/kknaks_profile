# day-status-fix1 code 1 — backend 결과 보고

## 상태: done

코드 기준 `4a507d0c`(branch `kknaksss/day-status-fix1`) · 커밋 · push · PR 안 함. allowed_paths 밖(routers(api 제외 — 단 `reservation_customer.py` 허용 칸은 지시대로 backend) · templates · static · styles · 웹 화면 시험 · app/) 안 건드림. migration 없음.

## 수행 — 파일

### A4 서버 (#352)
- `backend/day/services/reservation_detail.py` — 보기 값 `detail.customer.name_pronunciation`(빈 값 = None) · 수정 값 `customer_form.name_pronunciation`. `reservation.end` 그대로.
- `backend/day/routers/reservation_customer.py` — `CUSTOMER_FIELDS` 에 `name_pronunciation`(없으면 400 unknown field 이던 것 막음).
- `backend/day/services/reservation_customer.py` — `profile_patch` 에 발음 갈래: 빈 값 = None · 한도 `LIMITS["name_pronunciation"]`(150) · `\x00` = 400 · 같으면 패치 없음 · 바뀌면 `visitor_personal` 한 행 `profile.name_pronunciation`(KOS `phoneticName` — `mapper_personal` 변경 없음). 이름 갈래 주석 = 모든 고객(OQ-D83 · 로직 원래 국적 무관).
- `backend/day/schemas/reservation_detail.py` — 앱 JSON `customer.phoneticName`(str | null · default null — 옛 빌드 안전).

### B1 · B2 (#353)
- `backend/day/policies/hospital_board.py` — 고정 `COUNSELOR_BADGE` 「실장」 · `DOCTOR_BADGE` 「원장」 삭제 · `role_badge(staff)` = 그 직원 `job_role.name`(직무 없음 = 빈 글) · 상담 대기 · 상담 진행(실장 · 상담 원장) · 시술 진행(원장 · 간호/관리) 모두 같은 원천. 방 상세 시술 줄 `doctor_badge` 채움.
- `backend/day/dtos/hospital_board.py` — `ProcedureLineData.doctor_badge: str = ""`(계약 이름 code-1-contract-names §2) · `AttachedStaffData.badge` 주석.
- B2 = 코드 변경 없음 · 시험으로 고정(첫 태그 `admin` 인 「관리자」 직무 = 뒤 · 이름 순).

### B3 · B4 — backend 몫 없음
- B3 ② 판 번호 · ④ `board_only` = `routers/hospital_board.py` · `routers/reservations_streams.py` → 코디 고정대로 frontend 몫(안 건드림). ③ 칸 서명 = 서버 값 안 만듦(코디 고정).
- B4 사이드 조각: `routers/room_settings.py` `_context` 가 이미 같은 서비스 값(`RoomSettingsData`)으로 사이드를 그림 → 서비스 변경 불필요.

### 시험
- 새 `backend/tests/day/test_reservation_pronunciation_rules.py`(DB 없음 · 9) — 허용 칸 · 쓰기 · 그대로 · 지우기 None · 칸 없음 · 한도/NUL 400 · 내국인 이름 · 앱 JSON null 기본.
- 새 `backend/tests/day/board/test_reservation_pronunciation_flow.py`(infra · 4) — 보기 · 수정 · 앱 `phoneticName` · `reservation.end` 칸 남음 · KOS 큐 한 행 `profile` · 지우기 `None`(profileBefore 원값) · 연결 없는 병원 바로 confirmed · 공백 = None.
- 고친 `backend/tests/day/test_hospital_board_rules.py` — 상담 실장 배지 기대값 「실장」 → 직무 이름 「상담실장」 · 새 3: B1 붙은 직원 배지(관리자 · 직무 없음 = 빈 글) · B1 방 상세 `doctor_badge` · B2 태그 밖 묶음 뒤.

## 검증
- `uv run pytest -q tests/day/test_hospital_board_rules.py tests/day/test_reservation_pronunciation_rules.py` → **23 passed**
- `scripts/test.sh -q backend/tests/day/board/test_reservation_pronunciation_flow.py`(격리 인프라 · 사용자 포트 안 씀) → **4 passed**
- ruff check · ruff format --check · mypy(strict) 만진 9 파일 → **0**
- 실행 안 함: 전체 스위트(지시 — 바꾼 시험만). 주의: frontend 몫 `tests/day/web/test_hospital_board_screen.py` 는 `AttachedStaffData(..., "원장", ...)` 를 직접 만드므로 영향 없음(정책을 안 탐).

## 실물(KOS DEMO · 완료 조건 A6) — 2026-12-09 16:05 KST
- 스크립트 · 로그: `/private/tmp/day-status-fix1-be/probe_phonetic.py` · `log-phonetic.md`. DAY 코드 그대로(`KosAdapter.send` · `visitor_personal` · `mapper_personal.merge` · `customer_personal`) · 새 HTTP 코드 없음.
- `check_demo_tenant` · `check_open_key_is_demo` 통과 뒤에만 씀 · 시험 고객 = 「남궁두나(시험)」 visitorId 앞 `6b0d233a`(1건 · 새 고객 안 만듦) · env 는 코디 지정 경로에서 읽기만(값 안 적음 · 복사 안 함).

| # | 무엇 | 결과 |
|---|---|---|
| 0 | 원래 발음 | 없음(빈 값) |
| ① | 발음 쓰기 | **2xx** `{changed: true}` · `get-visitor` 다시 읽기 일치 O |
| ② | 지우기 — profile `None` → merge `phoneticName: ""` | **2xx** `{changed: true}` · 다시 읽기 빔 O → **OQ-D96 닫음: KOS 가 `""` 를 받아 지운다** |
| ③ | 원래 값 복구 | 원래가 빈 값이라 ② 로 이미 같음 · 끝 값 = 원래 값 O |
| — | 로그인 | 표시 `local` · 이번 창만 해제(dry 1 + 본 1건) |

- DAY DB · 로컬 스택 · worker 안 씀(로컬 스택 e2e — 화면 · DB · outbox 행 증거 — 는 QA 몫).

## 계약 대조
| 계약 | 결과 |
|---|---|
| 보기 `detail.customer.name_pronunciation` · 수정 `customer_form.name_pronunciation` · form `name_pronunciation` | 같음 |
| 앱 `customer.phoneticName`(str | null) · `reservation.end` 그대로 | 같음 |
| `visitor_personal` 한 행 `profile` · 빈 값 = null · 한도 400 · `\x00` 400 · 연결 없음 = confirmed · KOS 고객 연결 없음 = 409 그대로 | 같음 |
| B1 `badge` = 직무 이름(빈 글 = 직무 없음) · 시술 줄 `doctor_badge` | 같음 |
| B2 태그 밖 = 뒤 | 같음(시험 고정) |
| 하지 말 것 — 이름 합치기 · open 경로 새로 · 문구 짓기 · `end` 빼기 | 안 함 |

## 사용자가 실물에서 만날 자리
- 예약 상세 [고객 정보 수정] 발음 저장 → KOS 고객 「발음」 칸에 반영 · 비우고 저장하면 KOS 에서도 지워짐.
- 원내 현황 붙은 직원 배지 = 직무 이름(「관리자 이건학」 · 상담총괄실장 등) · 직무 없는 직원은 이름만 · 방 상세 시술 줄 원장 배지도 직무 이름(템플릿은 frontend 가 `doctor_badge` 로 바꿈).
- 배포: 앱은 서버 먼저(새 칸 null 기본).

## 이슈 · 코디가 확인할 것
- dev 이건학 직원 행 둘 = 데이터(코드 안 건드림) — 이제 시술 칸 배지가 「관리자」로 보여 구분됨.
- mypy 를 backend/ 에서 직접 돌리면 `opencc` stub 경고(무관 · 루트 설정으로는 0).
