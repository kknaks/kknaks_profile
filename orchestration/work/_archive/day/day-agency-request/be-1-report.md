# day-agency-request BE WP-0 ~ WP-2 결과 보고

## 상태: done (커밋 · push · PR 없음 — 워크트리에 변경만)

## 수행 — 파일 · 모듈

| WP | 파일 |
|---|---|
| WP-0 ① 실물 | `be-probe-1-report.md`(OQ-Q38 = HAR 전액 환불 항목 조정 0 · OQ-Q35 = `visit.reservation_status` 로 가름) |
| WP-0 DB | `models/agency.py`(Agency · AgencySession) · `models/reservation_request.py`(`agency_id` + 인덱스) · `identifiers.py`(AgencyId · AgencySessionId) · `migrations/versions/20261128_0033_agency.py` |
| WP-0 인증 | `routers/api/ext_agency.py`(`partner_or_agency` · `agency_only` · A1 ~ A7) · `routers/api/ext.py`(키 한도 60 → `KEY_LIMIT` 10000 · E1 ~ E8 에 「키 또는 토큰」) · `services/agency_auth.py`(A1 · A2 · 토큰 SHA-256 · 12시간 · Redis 5회 → 15분 · 잠김이면 비교 안 함 · scrypt 는 `to_thread`) · `policies/agency_password.py`(scrypt 한 글 형식) · `dtos/ext_caller.py`(`ExtAgencyData`) |
| WP-0 스크립트 | `scripts/seed_agency_account.py`(비밀번호 = 표준입력만 · 나머지 env) · `services/agency_accounts.py` · `day/public.py` `create_agency_account` |
| WP-1 | `services/reservation_request_ext.py`(`_owned` 범위 404 · 채널 = 계정 · `customerId` 무시 · `client` · 글쓴이 · 재생 = 같은 호출자만 · 다른 호출자 같은 키 409 · 알림 제목 Rule 14) · `services/reservation_request_ext_reads.py`(E4 범위 · 토큰 `customerId` null) · `services/reservation_request_reads.py`(`read_list` · `read_window` 에 `sender` · 댓글 글쓴이 Rule 14) · `policies/reservation_request.py` `sender_name` · 스웨거 `ext_reservation_request_docs.py` · `ext_agency_docs.py` |
| WP-2 | `services/agency_reads.py`(A3 · A4 · A7) · `queries/reservation_hours.py`(`read_day` 집계를 떼어 공용 — 병원 2열 숫자 그대로) · `services/agency_reservations.py`(A5 Rule 10 ~ 12) · `policies/agency_amounts.py`(Rule 12) · `services/agency_export.py`(A6 · 표준 `zipfile` xlsx · 취소선) · `schemas/ext_agency.py` |
| 테스트 | 새 `tests/day/test_agency_rules.py`(DB 없음 9) · `tests/day/test_agency_flow.py`(infra 4 — HTTP 끝에서 끝) · 고침 `test_column_snapshot` · `test_models` · `test_constraints`(+ `constraint_request_rows.py` 유일 4건) · `test_ext_contract`(경로 · security) · `migrations/test_alembic`(HEAD 0033) |

## 검증

- `scripts/test.sh -q`(격리 PG · Redis) — 에이전시 2파일 **13 passed** · 넓은 회귀(예약 요청 flow · ext contract/reads/writes · 병원 버튼 flow · 스냅샷 · 모델 · 제약 · migrations 전체 · architecture 전체 · 예약 요청 화면) **740 passed** · 마지막 고침 뒤 **674 passed**(고친 파일 묶음) · 화면 · 스크립트 · 알림 **180 passed**
- `scripts/check.sh --static` — structure · ruff · format · mypy(758) · Taut audit · Taut check(진단 0) **통과** · `frontend` 단계만 실패 = 이 워크트리에 `scripts/frontend/node_modules` 없음(`@tailwindcss/postcss` 못 찾음 — **무관 · 환경**)

## 계약 대조 (SPEC-008 개정 ① · delivery-1 BE ↔ FE)

| 항목 | 같음/다름 |
|---|---|
| A1 ~ A7 경로 · 칸 이름 · 오류 코드 | 같음 |
| E1 ~ E8 본문 · 응답 · 상태 · 오류(키) | 같음 — 회귀 테스트 통과 |
| 판정 순서 키 → 토큰 · 401 → 429 → 400 · A5 ~ A7 키 = 401/429/400 뒤 403 | 같음 |
| 한도 키 10000 · 에이전시 500(따로 버킷) · 로그인 5회 → 15분 | 같음 |
| Rule 10 ~ 12 · 14 | 같음 · 아래 ①② |

## 이슈 · 코디가 확인할 것

1. **`beforeVisit` 를 SPEC 기본값보다 좁힘**(be-probe-1 · OQ-Q35) — 품목 없음 ∧ 예약 있음 ∧ `reservation_status = reserved`(접수 전)만 「방문 전」 · 접수 · 완료 · 노쇼 = 「—」. SPEC 문장 고침 필요.
2. **기타 상품 넣음** — 브리프 「`product_option` 만」과 SPEC Rule 12 · OQ-Q28(기타 상품 = 넣음)이 달라 **SPEC 대로** 넣었다(선불카드 충전만 뺌).
3. **스웨거 변화(링키에 보임)**: E1 · E2 `funnelId` 가 스키마에서 필수 → 선택(키는 서비스가 그대로 400 `invalid_request` · 같은 순서 — 테스트 있음) · E1 ~ E8 security 에 `AgencyToken` 추가 · 401 · 404 · 409 설명 글 · 429 「분당 10000」. 링키 동작은 같다.
4. **allowed_paths 밖 손댐 2곳**: `day/public.py`(스크립트는 `day.public` 만 써야 해서 `create_agency_account` · `AgencyId` · `FunnelId`) · `tests/migrations/test_alembic.py`(HEAD 상수). `common/` 는 안 건드림 — 그래서 새 코드(`invalid_credentials` · `too_many_login_attempts` · `agency_only`)는 `ErrorCode` 에 없이 문자열(ext 기존 방식).
5. **FE 파일에 ruff format 1회** — 처음에 `ruff format backend/day` 를 통째로 돌림. FE 의 `routers/public_pages.py` · `routers/agency.py` 가 그때 있었으면 공백만 바뀌었을 수 있다(동작 영향 없음 · 그 뒤로는 내 파일만).
6. `agency_session.last_used_at` 은 채우지 않음(읽기 요청마다 쓰기를 만들지 않으려고) — 칸은 있음.
7. 엑셀 = 새 의존성 없이 표준 라이브러리(`pyproject.toml` · `uv.lock` 안 바뀜).
8. Rule 14 FE 계약(계약 보충 1): `read_list` 항목 · `read_window` 에 `sender` 키 · 댓글 `author` 도 같은 규칙.
