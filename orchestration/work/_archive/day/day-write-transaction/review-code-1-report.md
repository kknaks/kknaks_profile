# 리뷰 리포트 — day-write-transaction / code 1 (2026-12-01)

대상: `CENTURION_DAY` 워크트리 `day-write-transaction` · branch `kknaksss/day-write-transaction` · base `origin/dev` `dbd930fb` · 미커밋 변경(170 파일 수정 + 새 파일 27). Delivery #315 A · #316 B · #317 C.
기준: SPEC PR #977 (spec-000 §2.2 정본 · 008 개정 ② · 009) · `delivery-1-report.md` 「계약」 · `code-1-contract-web.md` · 층별 보고 3개.
방법: read-only. 4갈래 병렬 검수(BE 원칙 · ext/OpenAPI · migration/펜차트 · 웹/앱/테스트) → **FAIL 은 전부 reviewer 가 코드에서 직접 다시 확인**. 생성 OpenAPI = `create_ext_app().openapi()` 직접 호출(포트 안 엶). 돌린 테스트(`--pure` · 격리): outbox_rules · outbox_system_token 15 · write_transaction_rules 등 27 · test_ext_contract 4 · test_models/column_snapshot/offline_sql 118 · node --test 166 · CSS `build.mjs --check` — 모두 통과. 실제 KOS · 사용자 포트 · DB 접속 없음.
제외(backend 고침 1 진행 중): 방 배정 연쇄 테스트 12 · 자동 조작 원칙 ④ · A6 · 6초 뒤 실패 파일 삭제 · 「방 배정 이름 없음」 토스트 · 데모 e2e.

## 판정: **FAIL**

FAIL 7 · WARN 17 · NOTE 다수. 원칙의 큰 틀(큐 하나 · 계정 · 4xx/5xx 분류 · 재전송 없음 · 공개 경로 = 문진 3개 · `partner_outbox` 제거 · 계약 이름)은 맞다. 다만 몇몇 쓰기 갈래가 계약대로 끝나지 않는다(상태 조회 404 · 영구 멈춤 · 반영 누락 · 409 누락 · 백필 불가).

## FAIL

| # | 층 | 파일:줄 | 근거(SPEC) | 내용 · 실패 시나리오 | 고칠 방향 |
|---|---|---|---|---|---|
| F1 | be | `services/emr_sync.py:341` · `:463` → `services/board_events.py:205-241` · `services/write_settle.py:143`(`handed_off` 부르는 곳 0) | 000 §2.2.5 W4 「요청 안(6초)에서 끝난 실패는 응답만 · SSE 실패 토스트 없음」 | `failed_messages` 가 `payload.handoff` 를 안 보고 모든 failed 에 `kos_failed` 를 낸다. `handed_off()` 는 정의만 있다(write_settle 머리 주석 「같은 조건으로 낸다」는 사실과 다름). 시나리오: [시작] KOS 400 → 요청은 409 `kos_rejected` 응답 토스트 + 같은 화면에 SSE `kos_failed` 토스트 = **두 번 알림**(예약 상세 · 고객 차트 메모 · 수납도 같음) | `failed_messages` 앞에서 `handed_off(action_event_ids)` 로 거름(요청 `wait` 와 같은 행 잠금 순서) · 「6초 안 실패 = SSE 0」 테스트 |
| F2 | be | `services/ext_writes.py:291-299`(`EventLog.type.startswith("ext_")`) · `services/ext_charty.py:111`(`type="charty.consultation_start"`) | 000 §2.2.9 N-1 「202 `{writeId,status}`」 · §2.2.8 N-1 「202 → 상태 조회」 · 008 `GET /writes/{writeId}` 공통 | 차티 상담 시작이 준 `writeId` 로 `GET /api/ext/writes/{writeId}` 를 부르면 **늘 404 `write_not_found`** — 결과를 알 길이 없다. 테스트 없음 | 상태 조회가 받는 종류를 목록(`ext_*` + `charty.consultation_start`, `ext_view` 제외)으로 · 상담 시작 → 상태 조회 테스트 |
| F3 | be | `services/consultation_checkout.py:281-286`(저장값 `record_of(row)` 로 판정 · `queued/registering` 이면 그냥 return) · `:65-79`(`mark` 는 `checkout_delivery.py:106` 확인 성공 때만 불림) · `:82-110`(`_effective` 는 읽기 때 겉모양만) | 000 §2.2.9 N-2 「4xx · 토큰 없음 = `failed` → 데스크 대기」 · 원칙 ④ 「처음부터 다시 누른다」 | 등록 쓰기가 `failed`/`unknown_timeout` 이어도 저장 상태는 `registering` 그대로 → 데스크 [등록]을 다시 눌러도 **아무 일도 안 함**(조용히 return) · 차티 계획 수정도 영구 거절. `needs_review` 분기(`:288`)는 도달 불가. 0038 이 옮긴 옛 `queued/registering` 행도 큐 행 없이 같은 상태로 갇힘 | worker 가 failed · unknown_timeout 때 `mark` 로 실패 상태 저장, 또는 `queue_registration` · `save_checkout` 이 `_effective` 값으로 판정 · 0038 진행 중 행 정리 · 「실패 뒤 다시 등록」 테스트 |
| F4 | be | `services/passport_scan.py:403-406`(stage 만) · `:454-456` → `:463-467` `_apply_now` → `services/write_settle.py:69`(`_queued()` = 큐 행 있어야 선택) | 000 §2.2.0 「큐 행이 없으면 바로 `confirmed`(DAY 만)」 · 007 고침 6 | 연결 있는 병원 · 손 입력 · 바뀐 칸 없음 · 사진 없음이면 큐 행이 없어 `apply_stages` 가 그 기록을 못 고름 → 응답은 `confirmed` 인데 **`identity_check` 가 저장되지 않음** · stage 는 영구히 남음 → [시술만 진행] 400 `reception_missing` | 큐 행 없으면 `write_stage.apply` 를 직접(또는 stage 를 만들지 않고 바로 넣기) · 테스트 |
| F5 | be | `services/reservation_request_actions.py:334-340`(`_visit` 은 단계만) · `:380` → `:421 queue_writes` → `:426 commit_and_kick` | 000 §2.2.5 F1 「현황판 · 앱 · **예약 요청** · ext 모든 쓰기 = 409 `conflict`」 | 예약 요청 스레드 [수정] · [취소]에 `lock_order_key` + `has_open` 이 없다 — 예약 상세 [변경]이 `unknown` 인 동안 [수정]을 누르면 같은 `visit:` 키에 두 번째 쓰기가 옛 DAY 값으로 쌓인다 | update · cancel 분기에 `lock_order_key` + `has_open` → `WritePending` · 테스트 |
| F6 | be | `services/pen_chart_backfill.py:63` → `emr/kos/photos.py:188`(`self._photo_writer()` — try 밖) · `emr/factory.py:110`(`KosAdapter(client, zone)` — writer 없음) | 009 「백필 — 펜차트 템플릿 단계」 · Issue #317 C2 | 백필 어댑터에 writer 가 없어 `download_photos` 가 `WriteNotSupportedError` 를 던지고 단계 전체가 멈춘다(`--dry-run` 도). 분류 · 양식 0행 → **P1 늘 빈 목록 · P3 늘 `template_not_found`**. 이 단계 테스트 0 | 서명 주소 GET 을 writer 에 기대지 않게(또는 백필 어댑터에 바이트 받기 수단) · fixture 단위 테스트(멱등 · 한 장 실패 건너뜀) |
| F7 | be | `emr/kos/ext_reads.py:104-124` · `services/ext_sync.py:231-256` · `:294-341` | 008 「방문 이력 칸 대조」 · Issue #316 B6 「DAY 에 없는 방문만 상세 보충」 | `fetch_ext_history` 가 `get-schedule-summaries` 만 부르고 상세 보충이 없다 → DAY 에 없던 지난 방문은 오더 메모 · 구역 · 의사 · 상담사 · 유입이 빈 사본으로 생기고 `consultationRequired` 등이 False 로 채워짐(외부 응답에 없는 값을 추정해 채움 — AGENTS.md 「emr」 위반 소지) (ext 갈래 검수가 확인 · reviewer 는 호출 부재만 재확인) | 부분 행 중 DAY 참조 없는 것만 `fetch_ext_visit` 로 보충 · 건수 상한(OQ-Q42) |

## WARN

| # | 층 | 파일:줄 | 근거 | 내용 | 고칠 방향 |
|---|---|---|---|---|---|
| W1 | be→fe | `services/reservation_detail.py:95` · `queries/reservations.py:252` | 007 고침 11 F1(D52 일반화) · 000 §2.2.5 F1 | 예약 상세 잠금 · 표 「보내는 중…」이 `[PENDING, SENT]` 만 봄 — `UNKNOWN` 빠짐(현황판 `queries/board.py:217` · `has_open` 은 넣음). `unknown` 중 모달을 다시 열면 버튼이 켜져 있고 누르면 빈 토스트 409 (reviewer 확인) | 두 조회에 `UNKNOWN` · 테스트 |
| W2 | be · 테스트 약화 | `services/board_transactions.py:372-375` · `tests/day/board/test_board_api_transitions.py:227` | §2.2.5 F1 「옛 값으로 판정하면 틀리기 때문」 | 규칙 검사 뒤 맨 끝에서 `has_open` → 반영 대기 중 [시작]의 시작 취소는 `conflict` 가 아니라 `task_not_doing`. 테스트가 코드 단언을 지우고 `status_code == 409` 만 남김(조용히 통과) | KOS 쓰기 조작은 방문 잠금 직후 `has_open` · 테스트에 `code == "conflict"` |
| W3 | be | `board_transactions.py:372-375`(`has_open` 앞 `lock_order_key` 없음) | §2.2.5 F1 · AGENTS 「사전 조회만으로 불변식 보호 금지」 | 현황판은 `board:` 방문 잠금만, 사진 · 여권 · 메모 · 수납 · ext 는 순서 키 잠금만 — 서로 직렬화 안 됨 → 같은 키에 반영 대기 행 둘 가능 | `_finish` 에서 `lock_order_key` 먼저 |
| W4 | be | `services/pen_charts.py:317-319`(검사 뒤 `rollback` 으로 xact 잠금 풀림) · `:376-411`(`_commit` 재검사 없음) | 009 검사 순서 ⑦ · §2.2.5 F1 | P3 업로드 몇 초 사이 같은 방문 쓰기가 끼면 둘 다 202 — 409 계약이 동시 요청에서 깨짐(`visit_photos.py:322-324` 는 재검사함) | `_commit` 첫머리 `lock_order_key` + `has_open` → 409 + 파일 지움 |
| W5 | be | `services/pen_charts.py:329-348` · `services/visit_photos.py:280-284` | §2.2.4 「파일 = DAY 저장소 키」 | `except BaseException: delete_quietly` 가 커밋 뒤 단계까지 감쌈 → 큐 행은 살아 있는데 파일만 지워질 수 있음(드물게 KOS 반영 뒤 깨진 파일) | except 범위를 커밋 전까지로 |
| W6 | be | `services/write_confirm.py:177-190` → `write_settle.py:78 lock_visits` vs `sync_schedules.py:167 lock_visits` → `emr_sync.py:314 outbox.confirm` | backend-reliability 잠금 순서 | 확인(큐 행 UPDATE → 방문 잠금)과 동기화(방문 잠금 → 큐 행 UPDATE)의 순서가 반대 → 교착 가능. 지면 동기화 회차가 날아가거나 행이 `sent` 로 남아 180초 뒤 `unknown_timeout` (코드 경로 판단 · 재현 안 함) | `_settle` 에서 방문 잠금을 큐 행 UPDATE 앞에 |
| W7 | be | `services/image_writes.py:184-189` · `customer_personal.py:111-118` · `memo_writes.py:182-190` · `checkout_delivery.py:105-113` | §2.2.3 `sent → confirmed` 「같은 transaction 에 반영」 · `write_confirm.py:4-5` | 종류별 확인 함수가 DAY 행을 상태 전이와 다른 transaction 에서 먼저 커밋 → 전이가 실패하면 쓰기는 failed 인데 DAY 행은 생김 | 확인 반영을 전이 transaction 안으로 |
| W8 | be | `emr/outbox_delivery.py:465-477` · `:335-340` · `:189-196` | §2.2.3 · §2.2.5 | 4xx 뒤 재읽기 confirmed · 「상담 이미 넘어감」 confirmed 는 `apply_stages` 가 회차 끝으로 밀림 → 요청은 confirmed 인데 응답 판은 옛 값 · 판 신호 늦음 | 확인한 transaction 안에서 반영 · 집계 포함 |
| W9 | be | `emr/outbox_delivery.py:387-407` | §2.2.3 「2xx + 확인 안 맞음 = `unknown`」 | 새 고객 · 새 예약 2xx 인데 응답에 새 id 없음 → `failed(kos_rejected)` → KOS 엔 생겼는데 DAY 는 실패 → 사람이 다시 눌러 중복 | `unknown` 으로 |
| W10 | be | `emr/outbox_delivery.py:117-124`(docstring 「다음 회차」) vs `:321-329`(`decide_no_token` → failed + blocks_later) | §2.2.2 · 자동 조작 = 시스템 계정 | 시스템 토큰을 못 받으면(KOS 로그인 5xx 잠깐) 자동 조작이 `failed(staff_login_required)` + 같은 방문 직원 조작 `blocked` — 오류 종류도 틀림. (자동 조작 원칙 ④ 적용과는 별개 — 고침 1 이 건드리는 자리) | 시스템 토큰 실패는 다음 회차 · 또는 별도 error_kind |
| W11 | be | `services/reservation_care_writes.py:428` → `:453` | §2.2.5 「transaction · 행 잠금 쥐지 않음」 | [시술만 진행]이 `Visit FOR UPDATE` + 순서 키 잠금을 쥔 채 KOS 읽기 — 이번 변경으로 순서 키 잠금까지 쥠 | 읽기를 잠금 밖으로 |
| W12 | be | `emr/outbox_kick.py:8` · `services/emr_sync._run` | §2.2.5 「바로 보내기(kick)」 · 6초 | worker 가 병원 잠금 중(다른 쓰기 재읽기 최대 6초)이면 kick 을 건너뜀 → 바쁜 병원에서 6초 안에 보내지도 못하고 `pending` 응답이 잦음 | 잠금 해제 직후 다시 돌기(dirty 플래그) |
| W13 | be | `services/consultation_checkout.py:331-334` | §2.2.0 「연결 없는 병원 = 바로 `confirmed`」 | 연결 없는 병원의 데스크 수납이 `awaiting_desk` + 「CRM 연결을 확인해 주세요」 | DAY 만 반영 · confirmed (A6 처럼 범위 결정 필요하면 코디 판단) |
| W14 | be | `services/ext_writes.py:191-197` | §2.2.5 F1 · 검사 순서 ⑦ | 같은 값 언어 쓰기가 ⑥ ~ ⑧ 앞에서 바로 202 `confirmed` → 반영 대기 중 다른 값이 있으면 호출자가 틀린 최종값을 믿음 | 연결 있는 병원은 `has_open` 먼저 |
| W15 | be/OpenAPI | `routers/api/ext_write_contract.py:35`(`str \| None`) · `:37-47`(`WRITE_RESPONSES` description 만) · `ext_pen_chart.py:101`(Request 직접) · `ext.py:369` | 008 · 009 OpenAPI 글 표 「`X-Ext-Staff-Id` 필수(uuid)」 · 오류 본문 · P3 multipart | 생성 OpenAPI: 쓰기 6경로 헤더 `required: false` · `string\|null`; 400/404/409 `content` 비어 있음(`ExtErrorResponse` 덮어씀); P3 `requestBody` 없음(Swagger 에서 업로드 시험 불가); `payment-requests` 헤더 설명이 「(선택)」으로 바뀜(이번 diff); checkout 등록 상태 설명 누락; 상담 시작 409 `visit_not_today` · `visit_stage_changed` · P3 400 `photo_type` · P6 404 예약 없음 설명 누락; P1 · P4 에 502 표기(SPEC 「없음」) | `openapi_extra`/후처리로 required · uuid · `model=ExtErrorResponse` · multipart 스키마 · 설명 보충 |
| W16 | be | `routers/api/ext.py:597-650` · `ext_pen_chart.py:113` | §2.2.5 검사 순서 ⑤ 는 ② ~ ④ 뒤 | 본문 검증(FastAPI · `read_photo_form` 413)이 직원 · 대상 검사보다 먼저 — 다른 병원 직원 + 잘못된 본문 = `staff_not_found` 대신 `invalid_request`. 무흔적은 지켜짐 | 본문을 서비스 ⑤ 자리에서 검증 · 또는 SPEC 에 예외 한 줄(코디) |
| W17 | be | `migrations/versions/20261201_0038_drop_partner_outbox.py:55-64` | Issue #315/#316 rollback 「배포 전 반영 대기 행 0 확인」 | 반영 대기 `partner_outbox` 행이 있어도 막지 않고 drop(0031 `_stop_on_duplicate_keys` 같은 장치 없음) → 확인을 빠뜨리면 ext 쓰기 유실 · 수납 F3 상태로 고정 | upgrade 첫머리에서 `pending/sent`(수납은 `queued/registering`) 있으면 중단 · offline 은 건너뜀 |

## 그 밖 WARN(낮음) · NOTE

- **fe/be 공지 unknown**(`routers/reservations.py:139-157` · `services/reservation_notice.py:240-247`): pending/unknown 이면 조각을 옛 DAY 사본으로 그려 **쓴 글이 칸에서 사라짐** · 다시 저장하면 409 가 「저장하지 못했습니다 [다시 시도]」(R58) 실패 줄로 보임 → 반영 중이면 편집 상태 유지(`HX-Reswap: none`) · 글자 OQ-W-5. (WARN)
- **app 여권 스캔**(`app/lib/ui/scan_screen.dart:266-270,288` · `services/passport_scan.py:355-357`): `ScanSaved.writeStatus` 를 안 읽고 pending/unknown 에도 「저장됨 ✓」 · 원본 사진 버림 · 띄우기 요청은 confirmed 때만 닫혀 열린 채 남음(판 조작은 pending 성공 토스트를 뺀 것과 불일치). (WARN)
- **테스트 덮개 소실**: `tests/day/test_ext_reads.py` 의 `test_reservation_detail_distinguishes_gone_from_temporary_failure` 통째 삭제(`reservation_gone` 검사 0) · 삭제된 `test_charty_consultation_sync.py` 가 덮던 N-1 「보내기 전 읽기 → 이미 넘어감 confirmed(`consultation_overtaken`)」 · 「동시 두 요청 = 큐 1행」 검사 0. 펜차트 서비스 · 백필 · 0037/0038 데이터 migration 테스트 0(빈 DB 왕복만). (WARN)
- **백필 transaction**(`pen_chart_backfill.py:77-105`): DB transaction 을 연 채 저장소 업로드(009 규칙 8 「transaction 밖」). (WARN)
- **P5 감사 기록 없음**(`ext_pen_chart.py:137-151`): 009 규칙 7 「P4 · P5 = `ext_view`」 — P4 만 기록. (WARN)
- NOTE: `kos_failed` 가 아닌 `unknown` 오분류 — 보내기 전 시스템 읽기 5xx · 비 EmrError 예외 · writer 미설정 `WriteNotSupportedError` 가 `unsupported` 가 아닌 `unknown`(`outbox_delivery.py:463`) · 외부 id 없어 건너뛴 현황판 조작은 연결 있는 병원에서도 바로 반영(`board_transactions.py:368-371`) · 확인 루프가 예외로 끊기면 남은 `sent` 종류 행은 재읽기 없이 unknown_timeout · 반영 대기 중 DAY 전용 차트 저장도 409(`board_charts.py:216-220` — 정형 검증 결함 고침으로 의도됨 · SPEC F1 「DAY 전용은 막지 않음」과 다름 → 코디 판단) · day.js `write_settled` 가 `day:res-queued` 보다 먼저 오면 등록 창 잠김(좁은 경합) · 앱 차트 저장 pending 뒤 「미저장」 확인 · 0038 downgrade 상태 전부 `pending` · 0037 downgrade 의 비-call 반영 대기 행 방치 · offline downgrade 의 `sa.inspect` · 낡은 docstring(`reservation_request_actions.py:6` retry · `kos/__init__.py:337` 차티 · `models/task.py:306-307` · `test_sync.py`) · 남은 코드 `NoFailedWrite`/`no_failed_write` · `KosExtReads.fetch_visit_agreements` · 백필 `created_at` = now(SPEC = KOS 생성 시각) · 상담 메모 「첫 상담」 고를 때 KOS `deleted` 상담을 거르지 않음(실물 확인 필요).

## 확인했고 맞음

- **원칙 ②**: services · routers 에 큐 밖 직접 KOS 쓰기 0 — 쓰기는 `outbox_delivery._deliver → adapter.send` 한 곳. `partner_outbox` 모델 · 코드 0(0038 드롭). 공개(open) KOS 경로 = 문진 3개뿐(`emr/kos/identity.py:33,34,37` · demo 제외 · `write_open` 이 내부 아닌 쓰기 거절). `POST /api/ext/reservations` · 그 스키마 OpenAPI 에서 사라짐.
- **원칙 ①**: `SYSTEM_ORIGIN_EVENTS` = 자동 조작 셋(charty 빠짐) · 직원 토큰 없음/401 = 바로 `failed(staff_login_required)` · 401 세션 끝 · 읽기 = 시스템.
- **원칙 ③ ④**: 4xx = `kos_rejected` · 5xx · 네트워크 · 시간 초과 · 2xx+안 맞음 = `unknown` · attempts 0/1 · `sent→pending` · `failed→pending` 경로 없음 · 1초 × 6초 · unknown 회차마다 재읽기 · 180초 `unknown_timeout` · blocked 연쇄 · 앞 행 unknown 이면 뒤 행 대기 · 같은 단계 400 → 재읽기 confirmed. 6초 대기 = 커밋 뒤 새 세션(transaction · 잠금 없음) · `handoff` 행 잠금.
- **쓰기 결과 종합**(`write_results.combine`) = §2.2.3 그대로 · `sent` 밖으로 안 나감 · DB 없는 단위 테스트 있음.
- **order_key** `visit:` · `customer:` · `notice:{병원}:{날짜}` · 펜차트 `visit:` · (order_key, seq) 살아 있는 행 부분 유일 · seq advisory 잠금.
- **migration**: 0036 → 0037 → 0038 → 0039 체인 · 0037 order_key 채움 · `expect→confirm` · enum `unknown` 추가와 downgrade(unknown→failed · 인덱스 재생성) · 0038 수납 계획 무손실 이관 · 0039 표 셋 칸 = SPEC-000 §3 07 · 업체 칸 0(KOS id = `external_ref` 만) · 저장소 `agreement` jpg|png.
- **펜차트 P3/P6**: 여러 장 = 한 행(`images_register`) · 32 hex 파일 이름 → 재읽기 → 행 + `external_ref` · P6 재읽기 없음 → 소프트 삭제 · 연결 없는 병원 바로 confirmed · 검사 순서.
- **ext 계약**: 검사 순서 ② ~ ④ · ⑥ ~ ⑧ 서비스 안 · 걸리면 무흔적 · 202 `{writeId,status}` · P3 `signedAgreementIds` · `status`/`error.code` enum(`unsupported` 포함) · 다른 병원 writeId = 404 · 상담 메모 = 첫 상담 · 방문 이력 = 내부 `get-schedule-summaries` · N-3 checkout 헤더 자유 글자.
- **웹 · 앱 계약 이름 일치**: `writeStatus` 네 값(웹 HX-Trigger · 앱 `/api` 응답 · ext `status`) · `write_settled {visitId,writeId,action,status}` 서버 publish(`write_settle.announce`) = 스트림 라우터 = day.js · 오류 코드 철자 · retry 경로 4개 + 앱 `kos-retry` 호출 0 · 인라인 스크립트 0 · CSS 재현 통과 · 문서 `AGENTS.md:110` · `backend-reliability.md:28` 갱신(A 완료 조건).
- 로그 · `last_error` 에 토큰 · 비밀 · 고객 이름 없음.

## 직원 · 연동처가 실물에서 만날 자리

1. **현황판 · 예약 상세 · 고객 차트 · 수납**: KOS 거절이면 오류 토스트와 SSE 실패 토스트가 **두 번**(F1).
2. **차티(연동처)**: [상담 시작] 뒤 상태 조회 늘 404(F2) · Swagger 에서 `X-Ext-Staff-Id` 가 선택으로 보이고 오류 본문 모양 없음 · P3 를 Swagger 로 시험 못 함(W15).
3. **데스크 수납**: 등록 실패(토큰 만료 등) 뒤 [등록]을 다시 눌러도 반응 없음 · 차티 계획 수정 영구 거절(F3) · 연결 없는 병원은 「CRM 연결을 확인해 주세요」(W13).
4. **여권 스캔**: 손 입력 · 바뀐 칸 없음이면 「확인됨」인데 [시술만 진행]이 신분 미확인으로 막힘(F4) · 앱은 반영 중에도 「저장됨」 + 원본 버림.
5. **예약 요청 스레드**: 예약 상세 쓰기 반영 대기 중 [수정] · [취소]가 409 없이 쌓임(F5).
6. **펜차트**: 백필이 오류로 끝나 P1 빈 목록 · P3 늘 `template_not_found`(F6) · 빠른 두 번 저장 = 둘 다 202(W4).
7. **ext 고객 이력**: 처음 들어온 과거 방문의 메모 · 담당 칸이 빈 채(F7).
8. **예약 상세**: KOS 장애(unknown) 뒤 모달을 다시 열면 버튼이 켜져 있고 누르면 빈 토스트(W1).
9. **현황판**: 반영 대기 중 다른 기기 조작에 `conflict` 대신 「진행 중인 시술이 아닙니다」 같은 상태 문구(W2).
10. **공지**: KOS 가 느리면 저장한 글이 칸에서 사라지고, 다시 저장하면 실패 줄(낮은 WARN).
11. 바쁜 시간대 6초 안 확인이 자주 안 되어 「반영 중」(W12) · 409 `conflict` · `staff_login_required` · `blocked` 토스트는 빈 글자(OQ-W-5 — 계약대로).

## 참고(기존 부채 · 확인 못 함)

- 데모 실물(OQ-W-11 · OQ-W-15 · P8 — KOS 가 `AGREEMENT` · 32 hex 파일 이름을 받는지 · 시스템 계정 이미지 권한)은 미확인(제외 항목 · e2e 때 확인).
- W6 교착 · N1(day.js 경합)은 코드 경로 판단 · 재현 안 함.
- 정형 검증 ChartSaveStaged 의 실제 DB 대조 없음(BE 보고 미결 10) — 이번 검수 범위 밖.
