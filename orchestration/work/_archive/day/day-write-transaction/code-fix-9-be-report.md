# code 고침 9 — backend 리포트 (시스템 계정 새 로그인 연쇄 · qa-2 F1 · 배포 전 필수)

## 결론

원인은 둘이었다.

1. **사진 가져오기(`day.import_visit_photos`)가 작업마다 새 KOS 클라이언트**(`build_adapter` · 공유 저장소 없음)를 만들어
   시스템 계정으로 혼자 sign-in → 5기기 한도 → 「revoked 1 oldest same-tag」 → 다른 시스템 클라이언트 401 → 그쪽이 다시
   sign-in … (qa-2 F1 그대로 재현).
2. **같은 클라이언트의 동시 401 다시 받기가 새 토큰을 또 버림**(기존 C35 코드): 요청 둘이 같은 옛 토큰으로 함께 401 을 받으면
   앞 요청이 받은 새 토큰을 뒤 요청이 「거절된 토큰」으로 보고 또 sign-in. 기기 한도 근처면 이것도 같은 표시 로그인을 끊는다
   (실물: worker 시작 때 묵은 공유 토큰 → 401 둘 → 토큰 발급 **2번**).

그 밖에 예약 쓰기 · 상담 · 문진 경로(`reservation_book._adapter`)가 병원 캐시 어댑터를 **공유 저장소 없이** 만들고 있었다 —
프로세스당 1회 혼자 sign-in + 캐시에 먼저 들어가면 같은 병원 차트 저장까지 공유 토큰을 잃음. 같이 고쳤다.

## 1. 전수 — 시스템 계정을 쓰는 경로(`git diff dbd930fb HEAD` + 그 경로가 부르는 기존 길)

| 경로 | 어댑터 | 고치기 전 | 고친 뒤 |
|---|---|---|---|
| 사진 가져오기 `day.import_visit_photos`(`visit_photo_kos.adapter_of`) | `build_adapter`(저장소 없음) · 작업마다 새로 · 끝에 닫음 | **작업마다 새 sign-in** | `shared_adapter_for`(병원 캐시 + Redis 공유 토큰) · 닫지 않음 |
| 예약 등록 · 상담 대기 · 시술만 · 예약 요청 처리 · 문진(`reservation_book._adapter` → `reservation_care_writes` · `reservation_request_actions` · `questionnaire_kos` · `questionnaire_public`) | `factory.adapter_for`(캐시 · **저장소 없음**) | 프로세스당 1회 혼자 sign-in · 캐시 오염 위험 | `shared_adapter_for` |
| 동기화 · 쓰기 큐 발송 · 확인 다시 읽기 · 마무리(`emr_sync` · `write_confirm` · `outbox_delivery` 시스템 토큰) · 매출 · 문진 동기화 · 날짜 최신화 · KOS 키(`SyncDeps` 기본) | `shared_adapter_for` | 공유 | 그대로 |
| ext 읽기 · 갱신(`ext_sync`) | `shared_adapter_for` | 공유 | 그대로 |
| 차트 저장(`board_charts`) | `shared_adapter_for` | 공유(단 위 캐시 오염 시 잃음) | 그대로 · 오염 원인 제거 |
| 수납(`checkout_delivery`) | `shared_adapter_for` | 공유 | 그대로 |
| 앱 `/api/writes/{writeId}` · `write_results` · `write_status` | KOS 안 부름(DB 만) | — | — |
| 펜차트(`pen_charts`) 저장 · P3 | KOS 안 부름(저장소 · DB) | — | — |
| 펜차트 백필 · KOS 키 백필(`emr_backfill` → `build_backfill_adapter`) | 표시 **`backfill`** · 1초 1회 · 쓰기 없음 · 실행마다 1회 | 따로(설계) | 그대로 — 기기 한도 해제도 `backfill` 표시에만 닿음 |
| 데모 시드(`emr/kos/demo`) | 명시 실행 · 데모 테넌트 | 실행마다 1회 | 그대로(스크립트 · 운영 경로 아님) |

## 2. 고친 곳

| 파일 | 내용 |
|---|---|
| `backend/day/services/visit_photo_kos.py` | `adapter_of` = `await shared_adapter_for(...)`(병원 캐시 + 공유 토큰) · 팩토리 형은 async |
| `backend/day/services/visit_photo_import.py` | 공유 어댑터를 받고 **닫지 않는다**(종료 때 `close_adapters`) |
| `backend/day/services/reservation_book.py` | `_adapter` = `shared_adapter_for` |
| `backend/day/emr/kos/client.py` | `internal_token` · `open_token` 에 `rejected`(401 을 받은 **그** 토큰) — 그 사이 같은 클라이언트의 다른 호출이 이미 바꿨으면 새로 받지 않고 그 토큰을 쓴다 · `call` · `outside_tenant` 가 넘김 |
| `backend/tests/architecture/test_kos_system_token.py`(새) | `day.emr.factory` 의 `build_adapter` · `adapter_for` 는 `bootstrap/kos_tokens.py` 만 부른다(서비스 · 태스크 · 라우터는 `shared_adapter_for`) — 고치기 전 `reservation_book` 에서 실패 확인 |

- 새 sign-in 은 공유 토큰이 없거나 401 일 때 · 잠금 잡은 한 프로세스만(규칙 9 ⓑ 그대로 · `_shared`).
- 기기 한도 해제(`_revoke_oldest_own`)는 **같은 UA(= 같은 `KOS_CLIENT_TAG`)** 로그인만 · 가장 오래된 하나 · 한 번만 다시 시도
  (기존 규칙 확인 · 변경 없음). prod · dev 는 표시가 달라 서로 끊지 않는다. 이번 고침으로 한 환경 · 한 병원의 시스템 로그인은
  공유 토큰 하나라, 해제가 닿는 「같은 표시 가장 오래된 것」은 그 환경이 버린 옛 로그인이다.
- 사람 로그인 · 다른 표시는 건드리지 않음.

## 3. 회귀(격리 PostgreSQL · Redis · 가짜 KOS = 실제 `KosClient` + MockTransport · sign-in 수 셈)

| 테스트 | 고치기 전 | 고친 뒤 |
|---|---|---|
| `test_photo_import_sign_in.py::test_사진_가져오기를_연달아_N번_돌려도_sign_in_1회`(N=5) | **sign-in 5** | 1 |
| `test_photo_import_sign_in.py::test_다른_작업과_겹쳐도_sign_in_1회`(가져오기 3 동시 + 다른 프로세스 클라이언트 토큰 2 + 가져오기 5) | **sign-in 7** | 1 |
| `test_kos_shared_token.py::test_같은_클라이언트_동시_401_이어도_다시_받기는_1회[store / no-store]`(옛 토큰 401 셋) | 실패(다시 받기 2번 이상) | 처음 1 + 다시 받기 1 |
| `tests/architecture/test_kos_system_token.py` | 실패(`reservation_book` 이 `adapter_for` 직접) | 통과 |

## 4. 데모 실물(qa-2 방식 · 로컬 스택 · 시스템 자리 = 직원 테스트 계정 · `local` 표시 · 끝나면 해제)

사진 탭(`GET /board/visits/{id}/photos` · 테스트 고객 방문)을 6초 간격 5번. KOS 활성 로그인 수 = 직원 테스트 계정 목록 중
`local` 표시(다른 표시 1개는 손대지 않음).

| | 시작(로그인 뒤) | 사진 탭 5번 뒤 | worker 로그(그 사이) |
|---|---|---|---|
| 고치기 전 | local 3 | local 4(5기기 한도에서 막혀 더 못 늘어남) | 가져오기 5번 = **sign-in 5 · 「revoked 1 oldest same-tag」 5 · 401 refresh 1** |
| 사진 고침만 | local 3 | local 3 | sign-in **0** · 해제 0(시작 때 묵은 토큰 401 둘 → 발급 **2**) |
| 전부 고침 | local 1 | local 1 | sign-in **0** · 해제 0(시작 때 묵은 토큰 401 둘 → 발급 **1**) |

- 근거 로그: `/private/tmp/day-write-tx-be/worker9.log`(02:47 ~ 02:48 고치기 전 · 02:49 ~ 02:50 사진 고침 · 02:52 ~ 02:53 전부).
- 정리: 웹 로그아웃 · 스택 정지 · `local` 표시 로그인 모두 해제(남은 local 0 · 다른 표시 1 그대로).

## 검증

- **`scripts/check.sh` 전체 통과**: ruff · format · mypy · contracts · Taut · 검증 바인딩 · frontend · 테스트 **3634 통과 · 0 실패**
  (증거 `.local/checks/20261202-115407-21220`).
- 커밋 `ff479d55` — `fix(day): 시스템 계정은 공유 토큰만 — 사진 가져오기 sign-in 연쇄 (qa-2 F1)` · 파일 8 · 끝 `Co-Authored-By` 줄 →
  push · **PR #318 head = `ff479d55`**(머지 안 함 · 고침 8 과 같은 코디 결정 「본문대로」).

## 계약 준수

태스크 이름(`day.import_visit_photos`) · API · 오류 코드 · 잠금 순서 그대로. 새 KOS 경로 없음. 공유 토큰 규칙(C35 · 규칙 9 ⓑ) ·
기기 한도 해제 규칙 그대로 — 그 규칙을 모든 시스템 경로에 적용하고 동시 401 다시 받기를 1회로.

## 미결 · 주의점

1. 운영 공유 시스템 계정이 이미 5기기 한도에 차 있으면, 배포 직후 한 번은 새 sign-in(공유 토큰 없음) → 같은 표시 가장 오래된
   하나 해제가 날 수 있다(그 환경 · 그 표시 안 · 1회). 다른 표시(prod ↔ dev)는 끊지 않는다.
2. 백필은 설계대로 표시 `backfill` 로 실행마다 1회 sign-in(끝나면 자기 로그인 해제) — 운영 표시와 섞이지 않는다.
