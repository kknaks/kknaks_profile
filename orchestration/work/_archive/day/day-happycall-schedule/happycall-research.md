# 해피콜 / 리마인드 — 구현 가능성 조사 (dev 최신 위)

- 코드 기준: CENTURION_DAY `origin/dev` **`e10ee459`**(#369 프론트 리팩터 머지 · 2026-12-11 16:32). `파일:줄` 은 전부 이 ref(`git show e10ee459:<경로>`). 앞 조사 = `orchestration/work/_archive/day/day-happycall/research.md`(`1a3741e8`).
- DB: dev(`day_dev`) · **SELECT 만**(`PGOPTIONS=-c default_transaction_read_only=on` · 세션 확인 `on`) · 2026-12-11 조회. prod 안 봄.
- KOS 경로 근거: `kknaks_profile/reference/2026-12-02-kos-har/INDEX.md` · `API.md`(HAR 에서 뽑은 명세 · 값 없음).
- 설계(HAPPYCALL.md §2)는 바꾸지 않는다. 걸리는 것은 맨 끝 「정할 것」에 HAPPYCALL §4 항목별로 모았다.

## 0. 구현 가능성 표

| 기능 | 판정 | 한 줄 이유 | 근거 |
|---|---|---|---|
| 설정 화면(관리 › 해피콜/리마인드) | **새로 만들어야 함** | dev 에 **「관리」 레일도 「직원 스케줄」 탭도 없다**(레일 = 현황 · 예약 · 고객 · 시술 · 매출 · 설정). 진료항목 목록 · 검색 쿼리도 없다. 화면 부품(검색 · 콤보 · 전체 체크 · 탭 · 모달 본)은 있다 | `backend/day/menu.py:23-30 · 69-83` · `templates/ui.html:81 · 144 · 182 · 187 · 195 · 207` · Q4 |
| 해피콜 생성(귀가 대기 때) | **새로 만들어야 함**(막힘 없음) | 입구 · 판정 원천은 앞 조사 그대로(백엔드 업무 코드 `1a3741e8 → e10ee459` 변경 0). 모든 입구가 지나는 한 함수는 여전히 없다 | Q1 · research.md Q2 · Q3 |
| 리마인드 생성(방문 n일 전) | **막힘 — 선결 필요** | 방문 행을 쓰는 곳은 `apply_schedules` 하나인데, **정기 회차 · 소켓은 「오늘」 창만** 읽고 백필은 미래 날짜를 거부한다. KOS(데스크)에서 잡은 미래 예약은 누가 그 날짜를 열기 전까지 DAY 에 없다. 미리 만들든 매일 계산하든 **미래 날짜 사본을 채우는 주기 읽기**가 먼저 있어야 한다. 또 예약 시점에 진료항목이 거의 안 붙는다(dev 예약 505 중 3) | Q2 |
| 고객관리 목록 | **새로 만들어야 함** | 고객 레일 헤더 탭은 「고객」 하나이고 `web.py` 가 고객 레일이면 탭을 늘 `"customer"` 로 고정한다 → 탭 추가 = `CUSTOMER_TABS` + 그 분기. 「오늘」 · 「기한 지남」 은 조회 때 계산으로 된다 | `menu.py:36 · 81` · `web.py:428` · Q4 · Q5 |
| 오른쪽 사이드(기간 요약 · 방문 상세) | **새로 만들어야 함**(틀 · CSS 는 그대로) | 사이드 틀 `aside.day-res-side` · 원내 현황 「상세」 마크업 · CSS 는 dev 그대로 있고 시안 사본(code-ref)과 글자 하나 다르지 않다. 단 원내 현황 상세의 데이터는 **방(room) 기준**(`RoomDetailData`)이라 고객 · 방문 기준 데이터 조회는 새로 | `partials/hospital_board_side.html:9-13` · `partials/hospital_board_detail.html:1-12` · `services/hospital_board.py:76 · 86` · Q4 |
| 발송 | 직원 체크만 = **새로 만들어야 함** · 실제 문자 · 알림톡 · LINE = **막힘** | DAY 에 고객에게 보내는 코드 0(문자 · 메일 라이브러리도 없음). KOS 에는 알림톡 자동 발송 규칙 · 템플릿 · 발송 내역 **조회** 경로가 있고(예약됨 · 취소 · 노쇼 · 귀가 완료 이벤트 + 「예약 알림」 예약 발송), **발송 명령은 HAR 에 없다**. DAY 는 KOS `notification/` 경로를 하나도 안 부른다 | Q3 |

---

## Q1. 앞 조사 재확인 — `1a3741e8 → e10ee459`

### 1-1. 무엇이 바뀌었나

```
git log --oneline 1a3741e8..e10ee459          → 7 커밋(머지 #368 · #369 프론트 리팩터)
git diff --name-status 1a3741e8 e10ee459 -- backend/   → 72 파일
```

| 묶음 | 파일 | 바뀐 것 |
|---|---|---|
| `backend/day/js/**` | 41(새 모듈) | 통짜 `static/day.js` 를 ES 모듈로 나눔 |
| `backend/day/styles/*.css` | 18 | 통짜 `app.css` 를 화면 · 구획별 파일로 나눔(`app.css` = `@import` 진입) |
| `backend/day/static/day.js` · `day.css` | 2 | 생성물 다시 빌드 |
| `backend/day/main.py` · `web.py` | 2 | 정적 파일 서빙(`StaticAssets` — gzip · ETag · 캐시 머리) |
| `backend/day/templates/ui.html` | 1 | 주석 한 줄(`app.css` → `tokens.css`) |
| `backend/tests/**` | 8 | 위에 따른 시험 |
| `app/lib/ui/*.dart` | 2 | 주석 4줄(CSS 파일 이름) |

```
git diff --stat 1a3741e8 e10ee459 -- backend/day/services backend/day/emr backend/day/queries backend/day/models \
  backend/day/menu.py backend/day/tasks backend/day/routers backend/day/enums backend/day/dtos backend/day/schemas \
  backend/day/policies backend/day/presentation backend/day/adapters backend/runtime backend/migrations backend/common
→ (변경 없음)
```

### 1-2. 결론

- **research.md 결론 표 Q1 ~ Q7 의 `파일:줄` 근거는 `e10ee459` 에서 전부 그대로다** — 근거 파일(services · emr · queries · models · menu.py · tasks · runtime · migrations)이 한 줄도 안 바뀌었다. 새 줄 번호 · 새 결론 없음.
- 템플릿: research Q6 의 설정 템플릿과 원내 현황 사이드 템플릿도 그대로(`git diff 1a3741e8 e10ee459 -- backend/day/templates/partials/hospital_board_*.html` 비어 있음 · `code-ref/` 사본 3개와 `diff` 같음).
- **alembic head = `0049_staff_roster_charty_merge`**(`backend/migrations/versions/20261210_0049_staff_roster_charty_merge.py:9` · `down_revision` 이 0048 과 0047 갈래를 합침). dev DB `day_dev.alembic_version` = `0049_staff_roster_charty_merge`(같음).

---

## Q2. 리마인드 생성 — 예약이 생기고 · 바뀌고 · 취소 · 노쇼 되는 입구 전수

### 2-1. grep 명령 · 히트 수(ref `e10ee459` · `backend/day backend/runtime scripts` · `tests/` 뺌)

> 주의: macOS `git grep -E` 는 `\b` 를 못 쓴다(첫 시도 0건). 아래는 `\b` 없이 다시 센 값이다.

| # | 명령(패턴) | 히트 | 남은 것 |
|---|---|---|---|
| A | `VISIT\.write\|[^A-Za-z_]Visit\(` | 2 | **방문 행을 쓰는 곳 1**: `emr/sync_schedules.py:379`(`tables.VISIT.write`). 나머지 1 = 클래스 정의 |
| B | `reserved_start_at\s*=[^=]\|"reserved_start_at"\s*:\|reserved_start_at=` | 5 | DB 에 **예약 시각을 쓰는 곳 1**: `sync_schedules.py:337`. 나머지 = 매퍼(`emr/kos/mapper.py:582`) · 화면 DTO 3 |
| C | `reservation_status\s*=[^=]\|"reservation_status"\s*:\|reservation_status=` | 7 | DB 에 **예약 상태를 쓰는 곳 1**: `sync_schedules.py:339`. 나머지 = 매퍼 · 화면 DTO |
| D | `update\(Visit\)\|insert\(Visit\)` | 10 | 예약 시각 · 상태를 건드리는 것 **0** — 방(`room_id`) 5 · 단계(`board_transactions.py:479`) · 처방 확인(`sync_schedule_sales.py:106 · 173`) · 상담 메모(`memo_writes.py:224`) · DAY 전용 두 칸(`reservation_write_base.py:351` — `desired_procedure_note` · `interpreter_language_code`, `reservation_writes.py:312-321`) |
| E | `apply_schedules\(` | 7 | 정의 1 + 호출 5 + 주석 1(`emr_schedule_hospital.py:127`) — 호출: `emr_sync.py:364` · `emr_date_sync.py:207` · `emr_backfill.py:353` · `ext_sync.py:108` · `ext_sync.py:435` |
| F | `save_visit_snapshot\(\|stage_visit_snapshot\(` | 5 | 정의 2(`ext_sync.py:608 · 620`) + 호출 3: `write_confirm.py:127` · `memo_writes.py:221` · `schedule_signal_confirm.py:281` |
| G | `reconcile_absent_visits\(` | 2 | 정의 `sync_schedules.py:643` + 호출 `emr_schedule_hospital.py:66` |
| H | `ReserveWriteData\|UpdateReservationWriteData\|CancelReservationWriteData` | 32 | KOS 쓰기 만드는 곳: 예약 등록 `reservation_book.py:324` · 예약 변경 `reservation_writes.py:233` · 예약 취소 `reservation_writes.py:335` · 예약 요청 [생성] `reservation_request_actions.py:330` · [수정] `:406` · [취소] `:398`. 나머지 = import · 타입 · 계획(`emr/kos/writes.py:353 · 387`) |
| I | `NO_SHOW\|no_show`(services · routers · emr) | 12 | **노쇼를 쓰는 곳 0** — 매퍼 값 대응(`emr/kos/mapper.py:112`) · 읽기 · 표시. 취소 쓰기는 사유 `CANCELED` 만(`emr/kos/writes.py:139` 주석 「부도 `NO_SHOW` 안 씀」) |
| J | `request_refresh\(\|refresh_date\(` | 7 | 다른 날짜 사본 채우기 입구: 웹 예약 현황 `routers/reservations.py:70` · 앱 `routers/api/reservations.py:58` · ext `routers/api/ext.py:473` → `ext_refresh.py:122` → `tasks/ext_refresh.py:48` |
| K | `VISITREQUESTEDPROCEDURE\w*\.write` | 1 | 희망 시술 쓰는 곳 1: `sync_schedules.py:491`(KOS `reservation.requestedProcedures` 사본) |
| L | 앱 `app/lib` 쓰기 호출 중 `reserv\|schedule\|cancel` | 0 | 앱은 예약을 만들거나 · 바꾸거나 · 취소하지 않는다(앱 API 경로 목록: `/api/reservations` · `/api/reservations/visits/{id}` · `/passport` · `/stream` — 읽기 · 여권만) |
| M | ext 쓰기 라우트 전부(`routers/api/ext*.py` `.post/.put`) | 18 | 예약을 만드는 ext 경로 **0** — 상담 시작 · 결제 요청 · 언어 · 오더 메모 · 상담 메모 · 에이전시 토큰 · 고객 맞추기 · 예약 **요청** 스레드(요청 · 버전 · 철회 · 댓글). `ext_writes.py:1-14` 「`POST /reservations` 없앰」 |

### 2-2. 예약 = 방문 행인가

- **예.** 예약은 따로 표가 없고 `visit` 한 행이다 — `reservation_status`(reserved · canceled · no_show · received · completed) · `reserved_start_at` · `flow_step`(reserved …) 이 같은 행에 있다(`models/visit.py:64-129` · `enums/visit.py:4-29`). 「KOS 스케줄 1건 = 1행」.
- 그래서 **리마인드 줄이 가리킬 대상 후보 = `visit.id`**(설계상 해피콜 줄도 `visit` 을 가리킨다 — HAPPYCALL §5 테이블 초안 「해피콜 줄(방문 · 날짜 …)」).
- dev: 살아 있는 방문 1,754 중 `reserved/reserved` 505 · `canceled` 119 · `no_show` 7 · 미래(지금 뒤) `reserved` 30(2026-12-12 ~ 2027-01-26 · 28개 날짜에 흩어짐). 지운 표시 방문 0.

### 2-3. 경로별 — 예약이 DAY DB 에 들어오는 길

**DB 에 예약 날짜 · 상태를 쓰는 함수는 `apply_schedules`(`emr/sync_schedules.py:84-424`) 하나**이고, 사라짐은 그 끝(`:397-424`)과 `reconcile_absent_visits`(`:643`)가 `deleted_at` 으로 표시한다. DAY 의 예약 등록 · 변경 · 취소는 **KOS 쓰기 큐에 넣기만** 하고 DAY 값은 KOS 확인 뒤 사본 반영으로 들어온다. 연결 없는 병원은 예약 쓰기가 **안 된다**(`reservation_write_base.py:87-91 vendor_of` → `KosUnavailable`).

| # | 무엇이 | 들어오는 길 | 파일:줄 | transaction 경계 | 같은 예약이 두 번 들어오나 |
|---|---|---|---|---|---|
| R1 | KOS 화면(데스크)에서 예약 생성 · 날짜 변경 · 취소 · 노쇼 · 삭제 | **오늘 날짜면** 정기 일정 회차(10초 · 소켓 붙은 병원은 신호 + 60초 안전망) → `apply_schedules` | `emr_sync.py:338`(`today_window`) · `:364` · `emr_sync.py:194-198 today_window` · 소켓 = 신호로 같은 회차 발행만(`schedule_listener.py:1-6`) | 방문 단계 transaction 하나(research ①-a) | 예 — 10초마다 같은 외부 id → `external_ref` → 같은 `visit.id` 로 upsert |
| R1' | 위와 같은데 **미래 날짜** | **자동으로는 안 들어온다.** 누가 그 날짜를 열 때만: 웹 예약 현황(`routers/reservations.py:70`) · 앱(`routers/api/reservations.py:58`) → `reservations.request_refresh`(`services/reservations.py:251` · 10초 캐시) → 태스크 `sync_reservation_date_hospital`(`tasks/emr.py:246`) → `emr_date_sync` → `apply_schedules`(`emr_date_sync.py:207`) / ext 날짜 다시 읽기(`ext_sync.py:67-108`) | `emr_date_sync.py:1-40`(「주기적 재최신화는 없다」) · `emr_date_sync.py:111-114 date_window` | (병원, 날짜) 한 transaction · commit 한 번(C1) | 예 — 열 때마다(10초 캐시 뒤) |
| R1'' | 백필 | **오늘까지만**(미래 거부) | `emr_backfill.py:150-157`(`:156` 「`--to`: 미래 날짜는 받지 않는다」) | 창마다 | — |
| R2 | DAY 예약 등록 | `reservation_book.book`(`reservation_book.py:246` · `ReserveWriteData` `:324`) → 쓰기 큐 → KOS 확인 → `write_confirm.py:127 save_visit_snapshot` → `apply_schedules(hospital_lock=False)` | 위 · `ext_sync.py:608` | ① 큐 · `event_log` commit(`reservation_write_base.py:328-352`) ② 확인 transaction(방문 잠금만) | 예 — 확인 반영 + (오늘이면) 정기 회차 |
| R3 | DAY 예약 변경(날짜 · 시간 · 그룹 · 원장 · 옮기기) | `reservation_writes.change_schedule`(`:149-265` · `UpdateReservationWriteData` `:233`) → 큐 → 확인 → R2 와 같은 반영 | `reservation_writes.py:149-265` | R2 와 같음. DAY 전용 두 칸(희망 시술 글 · 통역)만 요청 안에서 바로 반영(`reservation_write_base.py:348-351`) | 예 |
| R4 | DAY 예약 취소 | `reservation_writes.cancel`(`:324-354` · `CancelReservationWriteData` `:335`) → 큐 → 확인 → 반영 | 같음 | R2 와 같음 | 예 |
| R5 | 에이전시 예약 요청 → 직원 [생성] · [수정] · [취소] | `reservation_request_actions.press`(`:357`) → `_create_intents`(`:279` · `ReserveWriteData` `:330`) · `UpdateReservationWriteData` `:406` · `CancelReservationWriteData` `:398` → 큐 → 확인 → 반영(`reservation_request_settle`) | `reservation_request_actions.py:1-7 · 279-443` | 스레드 행 잠금 → 큐 → commit(`:443`) | 예 |
| R6 | 노쇼 | **KOS 에서만**(DAY 쓰기 없음 — 2-1 I). 그날이 오늘이면 R1, 아니면 R1' | `emr/kos/mapper.py:112` | R1 | 예 |
| R7 | 차티(ext) | 상담 단계만 — 예약 생성 · 변경 없음 | research ⑥ · `ext_writes.py:1-14` | | |
| R8 | 앱 | 예약 쓰기 없음(2-1 L) · 다른 날짜를 열면 R1' 을 일으킴 | `routers/api/reservations.py:58` | | |

### 2-4. 날짜 바뀜 · 사라짐이 사본에 어떻게 보이나

- **같은 행 UPDATE**: 바뀐 날짜가 읽은 창 안이면 같은 `visit.id` 의 `reserved_start_at` 이 바뀐다(`sync_schedules.py:337`).
- **다른 날로 옮긴 예약 = 일단 사라짐**: 옛 날짜 창만 읽으면 그 방문은 창 안에서 안 보여 `deleted_at` 이 찍히고, 새 날짜 창을 읽으면 같은 id 로 되살아난다(`sync_schedules.py:397-424` 주석 「다른 날로 옮긴 예약도 여기서 빠지고, 그날 다시 보이면 되살아난다」).
- **KOS 삭제**: `v.deleted` 면 `deleted_at`(`sync_schedules.py:328-329`).
- **취소 · 노쇼**: 행은 살아 있고 `reservation_status` 만 바뀐다(`:339`).
- **예약 상태 변화는 이력 행이 없다**: `visit_flow_log` 는 `flow_step` 이 바뀔 때만 쓴다(`sync_schedules.py:367-378`). 예약 상태가 바뀐 시각 `reservation_status_at` 칸은 있으나 **채우지 않는다**(`emr/kos/mapper_kos_keys.py:293-294` 「늘 null」). → 「예약이 바뀜/취소됨」 을 잡으려면 `apply_schedules` 안의 앞 행(`before` — 이미 읽음 `:320-339`)과 비교해야 한다.

### 2-5. 예약 시점에 진료항목을 알 수 있나

| 원천 | 무엇 | 예약 때 채워지나 | 근거 · dev 실측(`reserved/reserved` 505) |
|---|---|---|---|
| 희망 시술 `visit_requested_procedure.treatment_item_id`(+ 구성 `visit_requested_procedure_composition.treatment_item_id`) | KOS 예약의 `requestedProcedures` 사본 | KOS 에서 희망 시술을 넣었을 때만 | `models/visit.py:132-178` · `sync_schedules.py:426`(외부 id 없음 — (방문, 순서)로 맞춤) · **4 방문에 있음 · 진료항목 있는 것 3** |
| DAY 예약 등록이 보내는 희망 시술 | — | **안 보낸다.** KOS `reserve` 본문에 `requestedProcedures` 없음. DAY 「희망시술」 은 자유 글 `visit.desired_procedure_note`(DAY 전용 · KOS 안 보냄) | `emr/kos/writes.py:353-385` · `models/visit.py:100-101` |
| 미리 만든 작업 `visit_task`(kind=procedure · not_started) | 시술권 붙이기 · 예약 상세 시술 추가(`ProcedureTasksWriteData`) | 드묾 | `reservation_care_writes.py:456 · 522` · `today_procedures.py:197` · **2 방문에 있음 · 진료항목 있는 것 1** |

→ 「선택 진료항목」 리마인드는 **예약 시점에는 dev 기준 505 중 많아야 4 방문에서만 걸린다**(DEMO 데이터 — 명동점 비율은 확인 안 됨 · prod 안 봄).

### 2-6. 결론 — 두 방식에 각각 필요한 것(코드 사실만)

| | 「예약 잡힐 때 미리」 줄을 만듦 | 「매일 조회로 계산」(줄은 체크할 때만) |
|---|---|---|
| 꽂을 자리 | 예약 날짜 · 상태 · 사라짐을 쓰는 곳이 `apply_schedules`(`:322-424`) · `reconcile_absent_visits`(`:643`) 둘뿐 → 그 안(앞 행 `before` 와 비교)에 생성 · 갱신 · 지움 | 꽂을 자리 없음 — 목록 쿼리가 `visit.reserved_start_at − n일 = 오늘` 로 계산(방문 날짜는 `queries/customers.py:157-158` 처럼 `func.timezone(병원 zone, …)`) |
| 날짜 변경 | 같은 `visit.id` 줄의 날짜를 다시 계산해야 함 · 옮김은 「사라짐 → 되살림」(2-4)을 거치므로 사이에 지웠다 다시 만들 수 있음 | 자동으로 맞음(늘 지금 `reserved_start_at`) |
| 취소 · 노쇼 · 삭제 | 상태 변화 이력이 없어 `apply_schedules` 앞뒤 비교로만 잡힘 | 목록 조건(`reservation_status = reserved ∧ deleted_at IS NULL`)으로 자동 제외 |
| 멱등 | 같은 방문이 10초마다 · 날짜 열 때마다 들어옴 → (방문, 리마인드-주기) 유일 필요 | 체크 행만 (방문, 리마인드-주기) 유일 |
| 진료항목 조건 | 예약 시점 원천 = 희망 시술 · 미리 만든 작업(2-5) — 거의 비어 있음 | 같음(계산 시점의 희망 시술 · 작업) |
| **둘 다 필요** | **미래 날짜(오늘 ~ 오늘 + 가장 큰 n일) 사본을 채우는 주기 읽기** — 지금은 없다(R1' · R1''). 없으면 KOS 에서 잡은 미래 예약 · 미래 날짜의 변경 · 취소가 DAY 에 안 보인다. `fetch_schedules(start, end)` 는 여러 날 창을 받는다(백필이 월 창으로 씀 `emr_backfill.py:169-185`) | 같음 |

---

## Q3. 「발송」 의 실제 경로

### 3-1. DAY 코드 grep(ref `e10ee459` · `backend app/lib scripts deploy` · `tests/` 뺌)

| 패턴 | 히트 | 내용 |
|---|---|---|
| `sms\|SMS` | 0 | — |
| `alimtalk\|알림톡\|kakao\|카카오\|bizm\|biztalk` | 13 | 전부 **고객 SNS 종류 값 `kakaotalk`**(enum · 선택지 · 아이콘 라이선스) — 발송 아님 |
| `-w LINE\|Line\|line_id\|api.line.me\|linebot\|messaging_api` | 6 | 고객 SNS 값 `line` · `customer_line_account` 표(KOS Connect 가 붙인 LINE 연동 정보 사본 — `channel_id` · `line_user_id` · `display_name` · `liff_id` · `models/customer.py:134-143`) — 보내는 코드 없음 |
| `smtp\|sendgrid\|mailgun\|aws_ses\|send_mail\|send_email\|EmailMessage\|aiosmtplib`(+ pyproject) | 0 | 이메일 발송 없음 · 의존성에도 없음(`pyproject.toml` dependencies 24개 — 메시지 업체 SDK 0) |
| `-w twilio\|aligo\|solapi\|coolsms\|nhncloud\|ncloud\|sens` | 0 | 문자 업체 없음 |
| `문자\|발송` | 185 | 「쓰기 큐 발송」(KOS 쓰기) · 「APNs 발송」(직원 푸시) · 「문자열」 — 고객 발송 0 |
| KOS `notification/` 경로를 부르는 DAY 코드(`backend/day/emr`) | 0 | — |

- **직원용 푸시**(구분): `adapters/apns.py` · `adapters/fcm.py` · `services/push.py` · `tasks/notifications.py` — 대상 = 직원 기기(`models/device.py:21`). 고객 대상 아님.
- **결론: DAY 에 고객에게 문자 · 알림톡 · LINE · 이메일을 보내는 코드는 없다.**

### 3-2. KOS 내부 API(HAR INDEX `KOS 경로 → HAR` · `API.md`)

| KOS 경로 | 종류 | 무엇(키 · 타입만) | HAR |
|---|---|---|---|
| `notification/rules/v1/queries/get-auto-message-sending-rules` | 조회 | 자동 발송 규칙 — `activate` · `name` · `event.case` ∈ {`SCHEDULE_RESERVED` · `SCHEDULE_RESERVATION_CANCELED` · `SCHEDULE_NO_SHOW` · `SCHEDULE_FLOW_STEP_CHANGED_TO_COMPLETED`} + `sendingMinutesOffset` · `scheduled.case` ∈ {`RESERVATION_NOTIFICATION` · `BIRTHDAY_GREETING`} + `sendingDaysOffset` · `sendingTime` | `병원설정2.har` · `API.md:636-650` |
| `notification/message/v1/queries/get-message-template-summaries` | 조회 | 템플릿 — 요청 `sendingMethods` ∈ {`ALIMTALK`} · 응답 `alimtalk`(발신 프로필 id · 대체 문자 여부 · 상태) · `autoSendingCases` | `병원설정2.har` · `API.md:602-617` |
| `notification/message/sender/v1/queries/get-sender-profiles` | 조회 | 발신 프로필 — `alimtalk`(카카오 채널 · 발신 키 · 대체 번호 …) · `infoEmail` | `고객상세.har` · `병원설정2.har` · `API.md:585-600` |
| `notification/message/v1/queries/get-sent-messages` | 조회 | 고객(`visitorId`)별 보낸 메시지 — 응답 `data` 배열(HAR 에서 빈 배열 · 항목 모양 확인 안 됨) | `예약내역.har` · `API.md:619-634` |
| `security/v2/queries/check-message-permission` | 조회 | 메시지 권한 확인 | 8개 HAR |

- **발송 명령(`…/commands/…`)은 HAR 154 경로 안에 없다**(INDEX 의 `notification/` 5줄 전부 `queries`). → KOS 를 통한 발송 경로는 **확인 안 됨**.
- 사실로 남길 것: KOS 는 이미 **알림톡 자동 발송(예약됨 · 취소 · 노쇼 · 귀가 완료 이벤트 + 「예약 알림」 n일 전 시각 발송)** 기능을 갖고 있다. 명동점에서 켜져 있는지 · 무슨 내용인지는 **확인 안 됨**(응답 값 안 봄).

---

## Q4. 화면 자리 · 부품(리팩터 뒤)

### 4-1. 메뉴 자리

| 시안 자리 | dev `e10ee459` | 근거 |
|---|---|---|
| 관리 레일 | **없음.** 레일 = 현황 · 예약 · 고객 · 시술 · 매출 · 설정 | `menu.py:23-30` |
| 헤더 탭 「직원 스케줄」(해피콜 탭의 이웃) | **없음.** 설정 화면 탭 = 직원 · 직무 권한 · 시술실 관리 | `menu.py:69-80` · `git grep "관리\|manage\|직원 스케줄\|roster\|work_day"`(menu · routers · base.html) → 설정 「시술실 관리」 · 로그인 문구만 |
| 고객 레일 › 「고객관리」 탭 | **없음.** `CUSTOMER_TABS = (("customer", "고객"),)` · 경로 `/customers` | `menu.py:36 · 40` |
| 탭 그리기 | `web.py` 가 `active_menu == "customer"` 이면 `header_tabs("customer")` 로 **고정** → 고객 레일 아래 두 번째 탭을 켜려면 이 분기도 바뀐다 | `web.py:428-432` · `menu.py:81` |
| 레일 권한 | 「설정」 링크는 `can_manage_settings` 일 때만 · prod 임시 메뉴(`PROD_HREFS` · `board_only`)가 아직 있음 | `menu.py:46-66` · `web.py:424-427` |

→ 해피콜 설정 탭과 직원 스케줄 탭은 **같은 새 레일**(관리)을 전제로 한다. 레일 · 탭 정의 = `menu.py` 의 `RAIL` · `header_tabs` 한 곳.

### 4-2. 재사용할 부품(#369 뒤 위치)

| 부품 | 템플릿 | JS 모듈 | CSS |
|---|---|---|---|
| 오른쪽 사이드 틀 `aside.day-res-side` · `__tabs` · `.day-tab-panel` | 예약 현황 `partials/reservations_parts.html:169-170` · 원내 현황 `partials/hospital_board_side.html:9-13` · 시술실 관리 `partials/room_settings_side.html:24-25` | 탭 `js/ui/tabs.js` · 원내 현황 스크롤 지키기 `js/hospital-board.js:75-76` | `styles/res-board.css:745-754 · 885` · 폭 토큰 `--day-res-side-w: 280px`(`styles/tokens.css:191`) |
| 원내 현황 「상세」(시안 방문 상세의 본) | `partials/hospital_board_detail.html`(브리프의 `hospital_board_side/detail.html` 이 아니라 이 파일) · 매크로 `partials/hospital_board_ui.html` · 고객 카드 `partials/reservations_parts.html` | `js/hospital-board.js` | `styles/hospital-board.css:13-14` 등 `.day-hb-*` |
| 데이터 | 원내 현황 상세 = **방 기준** `RoomDetailData`(`detail.title · in_use · customers · holds`) — `services/hospital_board.py:76 room_detail · 86 page_with_detail` · `routers/hospital_board.py:102` | | |
| 검색 칸 · 콤보 · 체크 | `ui.search`(`ui.html:81` · `filter_list` 인자) · `ui.combobox`(`:144` — 예약 등록 · 고객 필터 · 고객 정보에서 씀) · `ui.check_all` · `ui.check_item`(`:182 · 187`) · `ui.tabs` · `ui.segment`(`:195 · 207`) · `ui.confirm_modal`(`:391`) | `js/ui/checks.js` · `js/ui/pop.js` · `js/ui/clear.js` · `js/ui/sort.js` | `styles/kit.css` |
| 설정 모달 본 | `partials/room_settings_dialogs.html` · `partials/staff_settings_editor.html`(research Q6) | `js/room-settings.js` · `js/staff-settings.js` | `styles/room-settings.css` · `staff-settings.css` |

### 4-3. 진료항목 검색 콤보

- **진료항목 목록 · 검색 쿼리는 없다.** `TreatmentItem` 을 읽는 곳 13 히트 = 작업 → 진료항목 과세 조인(`queries/customer_collection.py:45` · `reservation_inhouse.py:277` · `reservation_treatments.py:523`)과 ext 카탈로그(`services/ext_catalog.py:252-255` — 옵션에 걸린 진료항목 id 로 고르기). `TreatmentItem.title/code` 로 거르는 쿼리 · `ilike` 0(`ilike` 전체 = 고객 이름 검색 `reservation_detail.py:587-588` 뿐).
- 다섯 칸 원천(이름 · 코드 · 시술 · 약물 · 기기 · 용량)은 research Q4 그대로 — 쿼리만 새로.
- 「검색 옵션 ▾ + 검색창」 한 줄 = 기존 `ui.combobox` + `ui.search` 조합으로 그릴 수 있다(같은 한 줄 조합이 쓰인 화면은 **확인 안 됨**).

### 4-4. 새 화면 JS · CSS 넣는 규칙(레포 문서)

- JS 원본 = `backend/day/js/`(ES 모듈). `static/day.js` 는 **Rollup 생성물** — 손으로 안 고친다. 원본을 고친 뒤 `scripts/build-js.sh` 로 다시 만들고 생성물을 같이 커밋(검사가 재빌드와 대조). 생성물 첫 줄에 `source-sha256` · `output-sha256`(`static/day.js:1`). — `AGENTS.md:128-129`
- 진입 `index.js` = `import "./names.js";` 한 줄 · `names.js` = 줄 순서가 곧 실행 순서. **새 화면 JS = 새 모듈 파일 + `names.js` 맨 끝에 한 줄**(지금 끝 = `import "./hospital-board.js";`). 모듈끼리 직접 import 금지 — `names.js` 에서만. — `AGENTS.md:130-140` · lint `no-restricted-imports` · `tests/architecture/test_web_rules.py`
- CSS 원본 = `backend/day/styles/*.css` · 진입 `app.css` 의 `@import` 목록 **맨 끝**에 새 파일 한 줄(지금 끝 = `@import "./hospital-board.css";` · `app.css:41`) · 하위 폴더 금지 · 토큰은 `tokens.css` · 생성물 `static/day.css` = `scripts/build-css.sh`. — `AGENTS.md:158-165`
- 화면 규칙 정본: `docs/development/medikit-htmx-design-guide.md` · `docs/development/frontend-engineering.md`(AGENTS.md 목록).

---

## Q5. 매일 도는 일

```
git grep -n "schedule=\[" e10ee459 -- backend      → 5
git grep -n "cron" e10ee459 -- backend/day backend/runtime backend/common deploy scripts (glossary 뺌) → 0
```

- research Q7 이후 **바뀐 것 없음** — `tasks/emr.py:285 · 293 · 302 · 310`(구매 이력 · 일정 · 기준 정보 · 쓰기 큐 — 전부 `interval`) · `runtime/tasks.py:19`(ping). 정해진 시각 태스크 0.
- 참고(라이브러리 사실): 로컬 `.venv` 의 taskiq **0.12.6**(`pyproject` 고정 `>=0.12.6,<0.13`) `LabelScheduleSource` 는 `interval` 말고 `cron` · `time` 라벨도 받는다(`taskiq/schedule_sources/label_based.py:47 · 62-65`). 쓰는 곳은 없다.
- **「오늘 목록」 · 「기한 지남」 은 조회 때 계산으로 된다**: 줄에 해피콜 날짜(또는 방문일 + n)가 있으면 `날짜 = 병원 오늘` · `날짜 < 병원 오늘 ∧ 체크 안 됨` 조건이면 된다. 병원 날짜 계산 선례 = `queries/customers.py:157-158`(`func.timezone(zone, …)`). 병원 시간대는 **병원별 값이 아니라 설정 하나**(`common/config.py:325 hospital_zone`).
- 단 리마인드의 「오늘 목록」 은 **미래 예약 사본이 있어야** 계산된다(Q2 2-6) — 계산 자체가 아니라 원천이 빈다.

---

## 정할 것 (HAPPYCALL §4 항목에 코드 사실을 붙여서)

### §4-1 리마인드 생성 시점

| # | 무엇 | 코드 사실 | 갈래(결정 아님) |
|---|---|---|---|
| R-1 | **미래 예약을 DAY 가 어떻게 알게 할지**(선결) | 정기 · 소켓 = 오늘 창만(`emr_sync.py:338`) · 다른 날짜 = 사람이 열 때 한 번(`emr_date_sync.py` 「주기적 재최신화는 없다」) · 백필 = 미래 거부(`emr_backfill.py:155-157`). dev 미래 예약 30건 = 열어 본 날짜만 | 미래 n일 창 주기 읽기를 새로 둠(KOS 읽기 부하 · 간격 정해야 함) / 리마인드 범위를 「DAY 에서 잡거나 연 날짜의 예약」 으로 줄임 / 리마인드는 이번 범위에서 뺌 |
| R-2 | 줄을 미리 만들지 · 조회 때 계산할지 | 미리 = `apply_schedules` 안 앞뒤 비교 · 옮김은 사라짐 → 되살림을 거침 · 예약 상태 이력 없음(2-4). 계산 = 날짜 변경 · 취소 · 노쇼가 자동 반영, 체크 행만 저장 | 예약 때 미리(해피콜과 같은 모양) / 매일 조회로 계산 |
| R-3 | 예약 변경 · 취소 · 노쇼 · 삭제 때 줄 | 노쇼는 KOS 에서만 생김(2-1 I) · 취소 · 노쇼 = 행 살아 있고 상태만 · 삭제 = `deleted_at` | 체크 안 된 줄 지움 / 둠(목록에서 거름) |
| R-4 | 「선택 진료항목」 리마인드의 판정 원천 | 예약 때 진료항목 원천 = 희망 시술(KOS 입력분만) · 미리 만든 작업 — dev 예약 505 중 각각 3 · 1 방문. **DAY 예약 등록은 희망 시술을 KOS 에 안 보냄**(자유 글만) | 리마인드는 「모든 시술」 만 / 희망 시술 · 작업이 있으면 그것으로 / 예약 등록에 진료항목 입력을 더함(설계 밖) |
| R-5 | 리마인드 「방문」 의 기준 칸 | 방문 날짜 = `visit.reserved_start_at`(병원 시간대 설정 하나) | 그대로 |

### §4-2 목록의 같은 방문 여러 줄

| # | 무엇 | 코드 사실 | 갈래 |
|---|---|---|---|
| L-1 | 「아직 날짜가 안 온 줄 숨김」 · 「기한 지남」 | 조회 때 계산으로 된다(Q5) | 추천안 그대로 / 다른 안 |
| L-2 | 목록 탭 자리 | 고객 레일 탭이 `web.py:428` 에서 `"customer"` 로 고정 | 고객 레일 둘째 탭(분기 수정) / 다른 자리 |

### §4-3 「발송」 의 뜻

| # | 무엇 | 코드 사실 | 갈래 |
|---|---|---|---|
| S-1 | 직원 체크만인지 · 실제 발송인지 | DAY 고객 발송 코드 · 의존성 0. KOS 는 알림톡 자동 발송 규칙(예약됨 · 취소 · 노쇼 · 귀가 완료 · 「예약 알림」 n일 전)을 **조회**로만 보여 주고 발송 명령은 HAR 에 없음 | 직원 체크만(지금 시안) / KOS 「예약 알림」 자동 발송에 맡기고 DAY 리마인드는 체크만 / 실제 발송 = 업체 · 키 · 동의 · KOS 명령 HAR 부터(이번 범위 밖) |
| S-2 | KOS 자동 발송과 겹침 | KOS 에 「예약 알림」 · 「귀가 완료」 자동 발송이 있다 — 명동점에서 켜져 있는지 **확인 안 됨** | 사용자에게 명동점 KOS 「자동 발송 규칙」 화면 확인 요청 |
| S-3 | 발송 기록 원천 | KOS `get-sent-messages`(고객별) 조회 경로가 있음 · DAY 는 안 부름 · 항목 모양 확인 안 됨(HAR 빈 배열) | 안 씀 / 사본으로 들여와 「발송」 에 같이 보임 |

### §4-4 작은 것 · 화면 자리

| # | 무엇 | 코드 사실 | 갈래 |
|---|---|---|---|
| U-1 | 관리 레일 신설 | dev 에 관리 레일 · 직원 스케줄 탭 둘 다 없음 — 직원 스케줄(다른 조사)과 **같은 레일 · 같은 `menu.py` 변경** · 권한 기준(설정은 `can_manage_settings`) | 두 작업 중 먼저 가는 쪽이 레일을 만든다 / 레일만 먼저 따로 |
| U-2 | 방문 상세 데이터 | 마크업 · CSS 는 그대로 쓰되 원내 현황 상세 데이터는 방 기준 — 고객 · 방문 기준 묶음 조회는 새로 | 새 `queries/` 조회 |
| U-3 | 진료항목 검색 | 목록 · 검색 쿼리 없음 · 부품(`ui.search` · `ui.combobox` · 체크)은 있음 | 서버 검색(HTMX) / 받은 진료항목 전부 내려 브라우저 거르기(dev 226건) |
| U-4 | 목록 상담실장 빈 칸 「—」 · 「마케팅 수신」 라벨 · 고객 이름 링크 | 코드 사실 없음(문구 결정) | 사용자 |

## 확인 안 됨

- KOS 메시지 **발송 명령** 경로(HAR 에 `notification/…/commands` 없음).
- 명동점 KOS 의 자동 발송 규칙이 켜져 있는지 · 「예약 알림」 이 며칠 전인지(응답 값 안 봄).
- `get-sent-messages` 응답 항목 모양(HAR 에서 빈 배열).
- 명동점(prod)의 예약 때 희망 시술 · 미리 만든 작업 비율(prod 안 봄 · dev 는 DEMO).
- 「검색 옵션 ▾ + 검색창」 한 줄 조합이 기존 화면에 이미 있는지.
- research.md 의 「확인 안 됨」 4개(sequence 재사용 · KOS 진료항목 전체 수 · `published` 밖 값 · 용량 「해당 없음」) — 이번에 다시 보지 않음.
