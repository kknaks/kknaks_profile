# code 고침 5 — backend 리포트 (레드팀 2 WARN 마무리 · 차트 검증 하니스 · PR 직전)

근거 `redteam-2-report.md` · 코디 결정(W4 ~ W8 남김 · 하니스 (1) 허락). 같은 워크트리 · 커밋 · push · PR 없음.
경로 = `backend/` 기준(하니스 · 스킬은 저장소 루트 기준).

## 고친 것

| # | 고친 곳 | 내용 | 회귀(레드팀 2 재현 옮김) |
|---|---|---|---|
| W1 | `day/services/write_confirm.py`(`_read_rounds` — 예상 밖 예외 = 그 행 묶음만 격리 · 로그 · 상태 그대로) · `day/services/emr_sync.py`(`settle_unknown` 감쌈 — 깨져도 보내기 · `fail_stale` 은 돈다) | 확인 읽기의 KeyError 등 하나가 병원 쓰기 큐 전체를 멈추지 않는다. 그 행은 `sent`/`unknown` 으로 다음 회차 · 180초 뒤 `fail_stale` 이 `failed(unknown_timeout)` | `tests/day/emr/test_outbox_sent_settle.py::test_확인이_계속_깨지는_sent_행_하나가_다른_쓰기를_막지_않는다`(`test_r2_h1_poison` → 회차 살아 있음 · 다른 방문 쓰기 보냄 · 상한 뒤 닫힘) |
| W2 | `day/session.py` `reject_nul`(앱 전체 의존성 한 곳) ← `runtime/main.py` · `day/routers/api/ext.py`(ext 앱) · `day/public.py` | 경로 · 질의 · 본문(폼 · JSON)에 NUL(`\x00` · `%00` · `\u0000`)이 있으면 기존 400 `invalid_request`(새 글자 없음 · 웹은 공용 토스트 · 앱 · ext 는 JSON). 파일 올리기(multipart)는 바이트라 보지 않는다 · 웹소켓 제외 | `tests/day/board/test_nul_input.py`(웹 차트 · 공지 · 오더 메모 · 예약 메모 · 새 고객 이름 · 고객 검색 · 예약 고객 검색 · 앱 기기 이름 — forkC `test_c6`) · `tests/day/test_ext_nul.py`(ext lookup · visits · reservations — `test_c5`) |
| W3 | `migrations/versions/20261202_0040_pen_chart_request_key.py`(새 · `event_log` 부분 유일 인덱스 (병원, `payload->>'requestKey'`) · P3 저장 기록만) · `day/models/task.py`(같은 인덱스 선언) · `day/services/pen_charts.py`(`IntegrityError` = 늦게 온 같은 키 → 이 요청 파일 지우고 먼저 넣은 저장 결과 재생) | 같은 `Idempotency-Key` 동시 요청 = 한 벌 · 같은 `writeId` · 같은 서명본 id. 저장소에 쓰는 동안 DB 를 쥐지 않는 원칙 그대로 | `tests/day/board/test_pen_chart_request_key.py`(forkC `test_c2` — 동시 = 한 벌 · 차례로 = 한 벌 · 키 없음 = 두 벌 그대로) · `tests/migrations`(HEAD 0040 · 왕복 · alembic check) |
| L12 | `day/emr/kos/consultation_body.py` | `counselorIds` · `doctorIds` 는 있을 때만(HAR 9건 = 키 없음 또는 1명 · 빈 배열 안 보냄) | `test_kos_memo_writes.py` · `test_consultation_body.py` |
| L13 | `day/emr/kos/__init__.py` `_page` | `kos-client-uri` 끝 `/`(HAR `…/reservation/schedule/?…`) | 전체 |

## 차트 검증 하니스 (1) — `blocked` 해소

- `backend/tests/verification/scenario.py`: 시나리오 병원(연결 있음)의 방문 · 고객에 KOS id(`external_ref`).
  차트 저장이 KOS 쓰기를 실제로 계획해 쓰기 큐에 넣는다(M14 409 아님).
- `backend/tests/verification/fake_worker.py`(새) + `server.py`: 조작의 바로 보내기(`outbox_kick.send_now`)
  자리에서 반영 대기 행을 「KOS 2xx · 다시 읽기 맞음」으로 닫는다. 반영은 **진짜** `write_settle.apply_stages`
  (업체 경계만 double — 테스트 `kos_accepts` 와 같은 뜻).
- `scripts/devtools/verification_formal.py`: 조합마다 `ChartSave` TLC(그대로 · 상태도 원천) + **`ChartSaveStaged`
  TLC**(정상 = 모든 불변식 · 잠금 제거 대조군 = `NoStaleCommit` 정확히) → 실제 DB 대조의 기준 = ChartSaveStaged
  (`database_model` · `staged_model_sha256` 를 evaluation 에 · 증거 봉인 목록에 staged 파일).
- `scripts/devtools/verification_concurrency.py`: 잠금 있음의 진 쪽 코드 = `conflict`(앞 저장 반영 대기 =
  OpenBusy) 또는 `chart_conflict`(확인 뒤 기준 다름 = Reject) 둘 중 하나만. 그 밖 판정(200 하나 · 이력 수 ·
  저장 이벤트 수 · 본문 · 오래된 기준 재시도 409 chart_conflict · 같은 값 재저장 같은 id)은 그대로 — 약화 없음.
- 결과(`.local/verification/chart-formal/evaluation.json` · accepted · DB bridge 실행):

| 조합 | ChartSave TLC | Staged TLC | 실제 HTTP | 진 쪽 코드 | 새 이력 |
|---|---|---|---|---|---|
| 정상 2명 · 초기 0 / 1 | 통과 | 통과 | 200 · 409 | conflict | 1 |
| 잠금 제거 2명 · 0 / 1 | NoStaleCommit | NoStaleCommit | 200 · 200 | — | 2 |
| 정상 3명 · 0 / 1 | 통과 | 통과 | 200 · 409 · 409 | conflict ×2 | 1 |
| 잠금 제거 3명 · 0 / 1 | NoStaleCommit | NoStaleCommit | 200 ×3 | — | 3 |

  모든 조합에서 오래된 기준 재시도는 409 · `pg_blocking_pids` 실제 대기 관측.
- SKILL.md(평가기 · worker double · 409 두 코드 · staged 절의 DB 대조) · `source-map.json`(`staged_model.scope` ·
  `evidence`) 갱신.

### verify-day-chart 결과 분류

| 검사 | 분류 | 증거 |
|---|---|---|
| ChartSave.tla + **ChartSaveStaged 실제 DB 대조** | **updated**(하니스 · 기준 모델) — 고침 4 의 `blocked` 해소 | `formal-fix5.log` · `chart-formal/evaluation.json` |
| ChartSaveStaged(staged 실행기) | in sync — accepted(정상 4 · 대조군 10) | `chart-staged-tlc/evidence.json` |
| ChartGuard.lean | in sync — 커널 · 정상 propext 만 · 뒤집은 3정리 실패 | `proof-fix5.log` |
| 상태도 | 재생성 | `chart-statechart/index.html` |
| 묶인 저장 hash | `models/task.py`(W3 인덱스 — 차트 순서와 무관 · 검토) 갱신 · 함수 hash 변화 없음 | `source-map.before-fix5.json` |

## 남김 (코디 결정)

- **W4** 연결 없는 병원 예약 쓰기 503 — 범위 밖(A6 · 다음 작업 「DAY 원장 쓰기」) · SPEC 모순은 코디 spec-sync.
- **W5 · W6 · W7** 개인정보 고치기 · 새 고객 · 여권 사진 등록 본문 — 이번 변경 전(dev)부터 운영에서 쓰던 꼴
  (L2 데모: 다른 칸 안 지워짐). 「KOS 명세와 다름 · dev 확인 필요」.
- **W8** `get-consultation` — 「명세엔 없음 · 데모 확인됨」(고침 1 데모 2xx · 확인 맞음 · 직원 계정).

## 낮음 17 — 고친 것 · 남긴 것

| # | 처리 | 이유 |
|---|---|---|
| L12 | 고침(빈 상담사 · 의사 키 안 보냄) | HAR 꼴 · 동작 같음 |
| L13 | 고침(`kos-client-uri` 끝 `/`) | HAR 꼴 · 동작 같음. `call-tasks-doctors` 의 `…/procedure` · 시스템 로그인 uri 는 남김(명세 · HAR 근거가 엇갈림) |
| L1 | 남김 | 결과 모름 호출 응답의 `callId`(아직 없는 행) — 앱 응답 계약 변경(mobile 과 함께) |
| L2 | 남김 | 여권 반영 대기 `kos.customer = ok` — 칸 뜻이 「바뀐 칸이 있었나」라 값 자체는 맞음 · 바꾸면 앱 계약 변경 |
| L3 | 남김 | 웹 토스트 글자(화면 글자 · frontend · OQ-W-5) |
| L4 | 남김 | 보내기 전 KOS 밖 예외 = `unknown` → `failed` 로 바꾸면 결과 판정 규칙 변경(SPEC §2.2.3 표) |
| L5 | 남김 | KOS 401 → 세션 끝 — 의도된 동작(SPEC-001) |
| L6 | 남김 | 새 예약 묶기의 후보 거름(KOS 웹 예약 · 취소 일정) — 판정 규칙 변경 · 데모 근거 필요 |
| L7 | 남김 | 일정 회차의 두 번째 방문 묶음 잠금(고침 3 주의 1 과 같음) — 지는 쪽 회차만 죽고 다음 회차가 잇는다 |
| L8 | 남김 | `announce` · `failed_messages` 의 `FOR UPDATE` 순서 — 잠금 순서 변경(교착 시험 필요) · 낮음 |
| L9 | 남김 | pending 600초 `unknown_timeout` · 429 `unknown` — SPEC §2.2.3 표에 넣는 것은 코디 spec-sync |
| L10 | 남김 | KOS 읽기 줄줄이 시간 초과면 마무리가 회차 상한을 씀(W1 격리 뒤에도 남는 시간 문제) — 마무리 예산은 동작 변경 |
| L11 | 남김 | `reserve` · `update-reservation` 명세 밖 키 — dev 부터 쓰던 꼴(W5 ~ W7 과 같은 결정) |
| L14 | 남김 | `get-ticket-bundles` 빈 `{}`(수납 · 이번 변경 밖 · 고침 4 L3 와 같음) |
| L15 | 남김 | `fetch_ext_customer` 전화 · 분류 칸(지금 저장 경로가 안 씀) · 1,000건 · `PAID` — 읽기 계약 변경 |
| L16 | 남김 | 웹 차트 글 길이 제한(새 400 = 동작 변경 · 진료 글 상한은 제품 결정) · `%00` 경로는 W2 로 400 |
| L17 | 남김 | 실패한 P3 같은 키 재전송 = 처음 `failed` 재생 — 멱등 키 계약대로(새 키로 다시) · `Skipped` 다른 사유는 시스템 조작의 정한 건너뜀 |

## 검증

- **`scripts/check.sh` 전체(--pure 아님) 통과**: ruff · format · mypy(847 파일 · 0) · contracts · Taut audit ·
  check(enforced 0) · frontend · 테스트 **3620 통과 · 0 실패**(11분 8초 · 증거 `.local/checks/20261202-033905-8814`).
- 앞 전체 실행에서 고친 것:
  - W2 의존성이 본문을 읽은 뒤 사진 폼(`photo_forms` — ASGI `receive` 를 직접 읽음)이 멈춤 → 읽은 본문을
    `receive` 로 다시 돌려줌(`_replay_body`).
  - 폼 칸(`Form`)을 먼저 읽는 에이전시 경로에서 「Stream consumed」 500 → 읽힌 폼 값을 본다.
  - 구조 검사 — `"DELETE"` 글자 · 700줄(`test_constraints` 새 사례를 `constraint_request_rows.py` 로).
  - 유일 인덱스 사례 테스트에 0040 사례 등록(살아 있는 행 조건 그대로).
- 레드팀 2 재현 옮긴 회귀 전부 통과(W1 · W2 · W3).
- 하니스 실행: `verification_formal evaluate`(TLC 2 모델 × 8 · 실제 DB) · 상태도 · Lean · staged 실행기 — 모두 accepted.
- 작업 중 실수 1: 저장소 루트에서 `ruff format .` 가 mobile 파일 `app/android/play_upload.py` 를 고쳤다 →
  HEAD 와 비교해 내 포맷 변경만 있음을 확인하고 HEAD 로 되돌림(그 파일의 다른 변경 없음).

## 계약 준수

응답 코드 · 오류 코드 · 글자 그대로(NUL = 기존 `invalid_request`). 새 것 = migration 0040(유일 인덱스) ·
검증 하니스(테스트 · devtools · 허락). 공개 KOS 쓰기 없음 · 웹 라우터 · 템플릿 변경 없음.

## 미결 · 주의점

1. W4 · W5 · W6 · W7 · W8 · 낮음 15건 — 위 「남김」(코디 결정 · 이유).
2. 하니스 worker double 은 「KOS 2xx · 다시 읽기 맞음」만 — 업체 실패 · `unknown` 은 모델 제외(SKILL.md 그대로) ·
   실제 worker 의 보내기 · 다시 읽기는 `tests/day/emr` 회귀가 맡는다.
3. verify-day-web(브라우저) 시나리오도 이제 방문 KOS id + 가짜 worker 로 돈다(M14 409 해소) — 브라우저 검증
   실행은 이번 범위 밖(정형 검증의 DB 대조만 돌림).
