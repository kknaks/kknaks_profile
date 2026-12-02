# 리뷰 리포트 — day-write-transaction / 코드 검수 2 (code 고침 1 · 2 재검수 · 2026-12-01)

대상: 워크트리 `day-write-transaction` · branch `kknaksss/day-write-transaction` · base `origin/dev` `dbd930fb` · 미커밋 변경(고침 1 · 2 반영 뒤).
기준: `review-code-1-instructions.md` §1 · §2 · `code-fix-1-be-instructions.md` · `code-fix-2-be-instructions.md` · 보고 `code-fix-1-be-report.md` · `code-fix-2-be-report.md` · SPEC-000 §2.2 · 008 · 009.
방법: read-only. F1 ~ F7 · W 항목 · 잠금 순서 · OpenAPI 는 reviewer 가 코드에서 직접 확인. 고침 1(연쇄 테스트 · 자동 조작 · 파일 삭제 · 이름 없음)과 verify-day-chart 증거는 갈래 검수 2개에 맡기고 **FAIL 은 전부 reviewer 가 코드에서 다시 확인**. 생성 OpenAPI = `create_ext_app().openapi()` 직접 호출(포트 안 엶). 테스트: `scripts/test.sh --pure` **2601 통과 · 0 실패**(격리). 실제 KOS · 사용자 포트 · 공유 DB 없음 · infra(PostgreSQL) 테스트 · TLC · Lean 은 다시 돌리지 않음(로그 확인).

## 판정: **FAIL**

FAIL 4 · WARN 11 · NOTE 4. 검수 1 의 F1 ~ F7 · W1 ~ W12 · W14 ~ W17 은 **지시대로 고쳐졌다**(아래 표). 다만 ① 고침 2 의 확인 반영 transaction 이동(W7)이 **새 잠금 역순(교착)** 을 들였고 ② 고침 1 의 연쇄 · 자동 조작에 **확인 뒤 잇는 쓰기 유실 · 원칙 ④ 남은 자리**가 있고 ③ 「방 배정 이름 없음」 회귀 테스트가 보고와 달리 **없고 방 테스트 4개가 지워졌다**.

## FAIL

| # | 층 | 파일:줄 | 근거(SPEC) | 내용 · 실패 시나리오 | 고칠 방향 |
|---|---|---|---|---|---|
| N1 | be(고침 2 W7 · 새 결함) | `services/write_confirm.py:181-192` `_shared_factory`(첫 열 때 `lock_visits` = 순서 키 → 방문) → `services/memo_writes.py:181-183` `check_consultation_memo` → `ext_sync.save_visit_snapshot` → `ext_sync.py:354` `_save_scoped_schedules` → `lock_hospital`(`day:ext-write:{병원}`) | backend-reliability 잠금 순서 · 고침 2 지시 「교착 가능 경로를 테스트 또는 근거로 닫아라」 · 보고 W3·W6 「엇갈려 기다리지 않는다」 | 상담 메모 확인은 **순서 키(V) → 방문(V) → 병원 잠금(H)**. 반대로 ext 메모 `Writer.memo`(`ext_writes.py:249` H → `:131` `require_ready` 순서 키 V) · 웹 고객 차트 메모(`customer_visit_memos.py:110` H → `:159` 순서 키 V) · ext 상담 시작 · 펜차트 P3(H → 순서 키)는 **H → 순서 키**. 연동처가 상담 메모를 보내고(202 즉시) 1 ~ 2초 안에 같은 예약에 다시 쓰면: 요청 = H 쥐고 순서 키 대기 · worker 확인 = 순서 키 쥐고 H 대기 → PostgreSQL deadlock → 한쪽 abort(요청 500 · 또는 확인 실패 → 행 `sent` 로 남아 마무리 · 반영된 쓰기가 `unknown` 으로 보임). 고침 전엔 확인이 세션마다 커밋해 이 역순이 없었다 | 확인 shared 세션에서 병원 잠금이 필요한 일(사본 저장)을 `lock_visits` 앞에 두거나(H → 순서 키 → 방문 한 순서로 — `lock_visits` 앞에 `lock_hospital`), 사본 저장을 확인 transaction 밖으로 · 두 세션 교착 infra 테스트 |
| N2 | be(고침 1 · 새 결함) | `services/emr_sync.py:556-567`(연쇄 못 찾음 · 상세 실패 → `decide_unconfirmed` = `unknown`) → 매 회차 첫머리 `:402` `write_confirm.settle_unknown` → `_read_visit` · `outbox_rules.py:358-361`(`room_assign_added` = 새 sequence 보이면 맞음) → `_settle_in` confirmed + `apply_stages` | 000 §2.2.6 「새 `sequence` 가 다음 호출의 입력」 · §2.2.3 | 「방 배정」 만들기(`add-flow-tasks`)가 6초 안에 안 보여 `unknown` 이 된 뒤 다음 회차 `settle_unknown` 이 확인하면 **`follow_room_assign` 을 부르지 않는다**(`outbox_confirmation.py:76-78` 의 `room_assign_added` 수집은 일정 조회 `outbox.confirm` 에만). 행은 confirmed · 방 이동의 DAY 쪽은 반영되는데 「① 방 배정 → 원래 방 ② 나머지 → 새 방」 · 잇는 단계 쓰기 · 자동 완료 · 시술권(W13)이 **KOS 로 안 감** → 다음 일정 조회가 KOS 값으로 덮어 이동이 조용히 사라짐. 테스트 없음 | `settle_unknown`/`_settle_in` 에서 `room_assign_added` 확인 행은 `follow_room_assign` 까지(=`outbox.confirm` 과 같게) · 또는 그 행을 `settle_unknown` 에서 빼고 조회에 맡김 · 「unknown 만들기 → 나중 확인 → 잇는 쓰기 적재」 회귀 |
| N3 | be(고침 1 미결 3 남음) | `services/board_room_assign.py:520-524` `chain_complete`(`update VisitTask status=DONE, completed_at=now` — 「반영 중 값」) ← `board_rooms.py:357-367` `follow_room_assign`(worker · 시스템 조작 · savepoint · stage 없음) · `tests/day/board/test_reservation_chain_fix10.py:87`(확인 전 DONE 을 단언) | 000 §2.2.1 ④ · §2.2.8 「자동 조작 — 계정만 시스템」 · SPEC-002 규칙 41 · 고침 1 지시 3 | 고침 1 은 `complete_room_assigns` 만 stage 로 바꾸고 연쇄 판 자동 완료는 그대로 — [시술 대기] 연쇄의 자동 완료가 4xx · `unknown_timeout` 이어도 DAY 는 「방 배정」 완료로 보임. 테스트가 위반을 고정 | `complete_room_assigns` 처럼 `write_stage.rows_diff` → 그 조작 `payload.stage` · 테스트 기대를 「확인 전 DONE 아님 · 확인 뒤 DONE · 실패면 그대로」로 |
| N4 | be · 테스트 약화(고침 1 미결 9 · 고침 2) | `tests/day/board/test_board_room_api.py`(origin/dev 7 테스트 → 지금 3) · 보고 `code-fix-1-be-report.md` 「9」 | 고침 1 지시 「테스트를 약화하지 마라」 · 9 회귀 | 보고가 회귀로 든 `test_방배정_이름을_못_구하면_점유_이동은_거절` 이 **없다**(전체 `tests/` grep 0). 함께 지워짐: `test_이동은_방배정까지_전부_점유가_남지_않는다` · `test_방_이동_오류_코드`(`room_same` · `not_found` · `visit_not_on_board`) · `test_방배정이_없고_설정도_비면_점유_이동은_꺼지고_서버도_거절` · 첫 테스트의 복귀 절반(`room_not_held` 등). `invalid_request` 를 단언하는 테스트 0. 제품 코드(`board_rooms.py:179,185` `BoardConflict(INVALID_REQUEST)` · 웹 기본 토스트 · 앱 `copy.dart:26,153`)는 맞음. 파일 mtime 22:32(고침 1 보고 21:50 뒤 · 고침 2 보고 23:04 전 — 고침 2 가 「3곳」 고침)라 어느 고침에서 지웠는지는 worker 확인 필요 | 지운 테스트 되살리기(새 원칙에 맞게 기대만 바꿈) · 이름 없음 = 409 `invalid_request` + 웹 토스트 글자 단언 |

## 검수 1 지적 — 고침 확인(직접)

| # | 판정 | 확인한 곳 |
|---|---|---|
| F1 | 고침 | `board_events.py:208-256` — `failed_messages` 끝에 `_handed_off`(`EventLog` `FOR UPDATE` · `payload.handoff == true` 만) · 요청 `write_results.wait:115-123` 이 같은 행 잠금으로 handoff 를 남김 → 순서 맞음 · 막힌 직원 조작도 같은 조건 · 테스트 `test_board_sse.py:117` |
| F2 | 고침 | `ext_writes.py:313-337` — `ext_*`(−`ext_view`) + `charty.consultation_start` · 펜차트 `ext_signed_agreement(_delete)` 도 `ext_` 로 잡힘 |
| F3 | 고침 | `consultation_checkout.py:132-143` `_current` → `save_checkout:201` · `queue_registration:302` 가 큐 행 결과로 판정 · failed → 데스크 · `unknown` = `needs_review`(저장 안 함) · 큐 행 없는 등록 중 → 데스크 |
| F4 | 고침 | `passport_scan.py:402-410` — 보낼 것 없음 = stage 없이 같은 transaction 에 `write_stage.apply` |
| F5 | 고침 | `reservation_request_actions.py:342-354` `_visit` 순서 키 + `has_open` → `WritePending` |
| F6 | 고침 | `emr/kos/photos.py:190` writer 없으면 시스템 클라이언트 `get_bytes`(서명 주소 · `follow_redirects=False`) · `pen_chart_backfill.py:57-` KOS → DB 읽기(닫음) → 저장소 → DB 쓰기 |
| F7 | 고침(+WARN W-a) | `ext_sync.py:239-281` DAY 에 없는 방문만 상세 · 상한 10 · 실패 · 상한 밖 = 만들지 않음 · KOS 읽기 전 `rollback` |
| W1 | 고침 | `reservation_detail.py:96` · `queries/reservations.py:252` · `board_room_assign.py:200` = `OPEN_OUTBOX_STATUSES` |
| W2 | 고침 | `board_transactions.py:74-94` `_lock_visit` 잠금 직후 `has_open` 기록 · `no_open_write` · `test_board_api_transitions.py:227` `code == "conflict"` 되살림 |
| W3 · W6 | 대체로 고침 — **N1 · W-b 예외** | `sync_tasks.lock_visits:117-135`(순서 키 전부 → 방문 전부) · `_lock_visit` · `_settle_in:222` · `apply_stages:76` · `_confirm_now` · `ext_charty._writable_visit`(H → 순서 키 → 방문) |
| W4 · W5 | 고침 | `pen_charts.py:393-397` 저장소 뒤 순서 키 + `has_open` 재검사 → 409 · except 범위 = `_commit` 커밋까지 |
| W7 · W8 | 고침(N1 을 들임) | `write_confirm.py:167-247` `_NoCommit` · `_check_kind_and_settle` 한 transaction · `outbox_delivery._confirm_now` |
| W9 | 고침 | `outbox_delivery.py:430-446` 새 id 없음 = `unknown`(`NO_CREATED_ID`) |
| W10 | 고침(코디 OK) | `outbox_rules.py:89-99` `decide_no_system_token` — 180초 안 = 다음 회차(pending · attempts 그대로) · 뒤 = `failed(unknown_timeout)` · `outbox_delivery.py:355-366` |
| W11 | 고침 | `reservation_care_writes.py:436-466` 잠그지 않고 검사 · `rollback` 뒤 KOS 읽기 → `writable_visit` · 다시 검사 |
| W12 | 고침 | `emr_sync.py:493-516` dirty 표시(60초) · 바쁜 회차 끝에서 이어 돎(최대 `OUTBOX_PASSES`) — 경합 순서 따져 봐도 표시가 빠지는 길 없음 |
| W14 | 고침 | `ext_writes.py:223-232` 연결 있는 병원 = 순서 키 + `has_open` 이 같은 값 지름길보다 먼저 |
| W15 | 고침 | 아래 「OpenAPI」 |
| W16 | 고침(+WARN W-c) | `ext_writes.precheck:138` → 본문 · P3 `ext_pen_chart.py:146-147` precheck 뒤 `read_photo_form` |
| W17 | 고침 | `0038:34-56` upgrade 첫머리 가드(`pending/sent` · 수납 `queued/registering`) · offline 건너뜀 |
| W13 · A6 | 범위 밖(코디 결정) | 보고에 「DAY 단독 운영 별도 SPEC」 남김 확인 |

## 고침 1 항목 확인

- **연쇄 테스트 12**: 기대 변경(`follow_sent` · 7회 × 1초 뒤 `unknown` · 5xx `unknown` · 확인 전 방 = KOS 값 · `decide_on_poll` None)은 §2.2.3 · ④ 와 맞고 제품 `_read_visit` 가 실제로 돈다(`fetch_ext_visit` 호출 · `full_detail` 은 사본 저장까지). 약화 아님. 단 W-d(가짜 범위)·N2(확인 뒤 잇기 없음).
- **자동 조작 원칙 ④**: `complete_room_assigns`(stage · 실패면 버림 · `_reflecting` 에 unknown) · `kos_calls._start`(첫 시작만 savepoint) · `follow_room_assign`(`add_changes`) · `move_out` PK 고침(savepoint 안 생긴 행만) 맞음. **`chain_complete` 남음 = N3**.
- **6초 뒤 실패 파일**: `outbox_files.failed_files` = 그 병원 · `FAILED` · `file_keys` 만 · `files_dropped` 표시 + `skip_locked` 로 한 번 · 커밋 뒤 삭제 · `unknown_timeout` 길 테스트(`test_board_photos.py:417-437`) 맞음. (W-f 참고)
- **「방 배정 이름 없음」**: 제품 맞음 · 테스트 없음 = N4.

## WARN

| # | 층 | 파일:줄 | 내용 | 고칠 방향 |
|---|---|---|---|---|
| W-a | be(고침 2 F7) | `ext_sync.py:251-262` × `:74-90` `_refresh_once`(`asyncio.timeout(8)`) | 이력 요약 + 상세 **최대 10번을 차례로** 8초 안에. 한 번 0.7초만 넘어도 전체가 시간 초과 → 보충한 것도 저장 전이라 **다음 요청이 같은 10건을 다시** → 새 방문 많은 고객은 이력이 계속 실패(진전 없음) | 남은 시간 예산으로 끊고 받은 만큼 저장 · 또는 동시 상한 있는 병렬 |
| W-b | be(W3·W6 남음) | `consultation_checkout.py:376-381` `_register` 2단계 = 수납 행 `FOR UPDATE` → 순서 키 | 확인(`checkout_delivery.check` → `mark`)은 순서 키 → 방문 → 수납 행. 데스크 [등록] 두 번(또는 데스크 + 차티) 이 KOS 준비 읽기 동안 겹치면 교착 → 500 또는 확인 실패 | 2단계도 `_writable_visit`(순서 키 → 방문) 뒤 행 잠금 |
| W-c | be(W16) | `ext_pen_chart.py:146-147` | precheck 가 연 transaction 을 쥔 채 multipart 업로드(여러 장 × 5MB)를 받음 — 느린 업로드가 DB 풀 연결을 잡음 | precheck 뒤 `rollback` |
| W-d | be 테스트 | `tests/day/board/conftest.py:364-382` `kicked` 기본 = `kos_accepts`(PENDING → confirmed 바로 · 다시 읽기 없음) · `test_room_move_chain_rules.py:64-80` `shallow_detail`(partial → 사본 저장 안 됨) | 자동 완료 · 자동 시작의 `expect_met` 과 연쇄의 「다시 읽기 사본 저장」이 그 테스트들에서 안 돎 · 자동 조작 실패 · `unknown_timeout` 때 stage 버림 · `move_out` PK 고침 테스트 없음 | 실패 · timeout 회귀 각 1 · 다시 읽기 거치는 가짜 |
| W-e | be 테스트 약화 | `tests/day/board/test_board_room_assign_auto.py:528` | 앱 JSON 에 `headers.get("x-day-error", "conflict") == "conflict"` — 그 헤더는 웹 오류에만 → 늘 참 · 409 만 실제 단언 | `code(blocked) == "conflict"` |
| W-f | be | `passport_scan.py:350` | 파일 지우기 except 가 커밋 · kick · `wait` 까지 감쌈 → 커밋 뒤 예외(클라이언트 끊김 · `send_now` 오류)면 큐 행이 사는데 파일 삭제 → worker `FileMissing` (W5 를 사진 · 펜차트만 고침) | except 범위를 커밋 전까지 |
| W-g | be | `outbox_files.failed_files` | `files_dropped` 를 지우기 전에 표시 — 저장소 장애면 파일 영영 남음(고아) · docstring 「6초 안 실패는 요청이 지우고」가 지금과 다름 | 지운 뒤 표시 · 또는 실패 시 다음 회차 |
| W-h | verify-day-chart | `.agents/skills/verify-day-chart/specs/source-map.json` `staged_model` · `scripts/devtools/verification_binding.py:59` | `ChartSaveStaged.tla` 의 안전을 받치는 `no_open_write` · `has_open` · `lock_order_key` · `apply_stages` · `_confirm_now` · `_settle_in` 이 `functions` hash 에 없고 `staged_model.sha256` 을 아무 검사도 안 읽음 → 이 함수들을 무력화해도 binding 32 통과(SKILL.md 78-80 「필수 pure 검사가 본다」와 어긋남) | 묶인 함수에 추가 · `staged_model.sha256` 검사 |
| W-i | verify-day-chart | `.local/verification/chart-staged-tlc/run.py` · `summary.json` | staged = TLC 만(DB bridge 없음 — source-map 에 밝힘) · 실행기 미커밋 · `evidence.json` hash 목록 없음(SKILL.md 99 · 103-104 절차 아래) · 「고친 전」 대조군이 `run.py` 안 글자 치환이라 재현 불가. PG 회귀 2개(`test_board_chart_conflicts.py:309,328`)가 일부 보완 | 실행기 커밋 · hash 증거 · 보고에 「모델 + PG 회귀」로 표기 |
| W-j | verify-day-chart | `SKILL.md:14-19` | 프로토콜 설명이 옛 순서(방문 잠금 → 이력 → 비교 → 커밋) · 순서 키 · 반영 대기 409 · 연결 병원 staged 커밋 · `ChartSaveStaged.tla` 언급 없음 | 짧은 절 추가 |
| W-k | verify-day-chart(낮음) | `chart-staged-tlc/nolock-stale-e2-i0/tlc.log` | 잠금 없는 대조군 2명 판이 `NoStaleCommit` 대신 **Deadlock** 으로 끝남(`pending` 한 칸 모델 산물) — 3명 판은 `NoStaleCommit` · 전부 `AtMostOneSave` 위반이라 검출은 됨. source-map 글과 다름 | `-deadlock` 끄고 돌리거나 `pending` 을 집합으로 |

## verify-day-chart 확인(약화 없음 · 정상 · 고의 오류 · 실제 DB)

- 바뀐 것: `source-map.json`(hash 6 · 추상화 글 `Acquire` · `Commit` · `OpenWrite` · `StagedCommit` · `staged_model`) · 새 `ChartSaveStaged.tla`. `ChartSave.tla` · `ChartGuard.lean` · `GuardContract.lean` · `SKILL.md` 는 origin/dev 와 같음(보고 「ChartSave.tla = updated」는 바인딩 · 추상화 글 갱신을 뜻함).
- 약화 없음: cfg 성질(`TypeOK` · `NoStaleCommit` · `AtMostOneSave` · `OneWinnerAtCompletion` · `AllRequestsFinish`) 그대로 · hash = 지금 코드(`test_verification_formal` · `integrity` pure 32 통과).
- 시각: 묶인 파일 마지막 수정 22:07 ~ 22:08 → 증거 22:37 ~ 22:39(뒤). 그 뒤 바뀐 4파일(`OPEN_OUTBOX_STATUSES` 이동)은 묶이지 않음.
- 정상 · 고의 오류 · 실제 DB(`chart-formal/evaluation.json` accepted): 정상 8조합 TLC 0 · HTTP 200 1 + 나머지 409 · `pg_blocking_pids` advisory 대기(실제 PostgreSQL READ COMMITTED) · 잠금 제거 대조군 TLC `NoStaleCommit` 위반 + 200 여러 개. Lean: 커널 확인 · 정상 `propext` 만 · 뒤집은 3정리 실패. 상태도 재생성 hash 일치.
- 추상화 글 ↔ 코드 일치(`_lock_visit:74-86` · `save_chart_tab` → `no_open_write` → 이력 · `lock_visits:117-135`). 남은 것 = W-h ~ W-k.

## OpenAPI(생성본 직접) — SPEC 008 · 009 표 대조

- 쓰기 6경로(언어 · 오더 메모 · 상담 메모 · 상담 시작 · P3 · P6): `X-Ext-Staff-Id` `required: true` · `format: uuid` · 설명 「작성 직원 — DAY 직원 UUID(필수)」 · 202 `ExtWriteAccepted`/`SignedAgreementAccepted` · 400 · 404 · 409 = `ExtErrorResponse` + SPEC 코드 목록(`reservation_not_linked` · `conflict` · `staff_login_required` · 상담 시작 `visit_not_today` · `visit_stage_changed` · P3 `photo_type` · `template_not_found` · 413 `photo_too_large` · P6 `signed_agreement_not_found`) — **맞음**.
- P3 `requestBody` `multipart/form-data`(`files[]` binary · `templateIds[]` uuid · required) — 맞음. P1 · P4 502 없음 — 맞음. 조회 경로 헤더 = 「조회 직원 감사 식별자(선택)」 — 맞음.
- 앱 설명 = SPEC 008 표 글 그대로 · `ExtWriteState` status enum 4 · `ExtWriteError.code` enum 5(`kos_rejected` = 「병원 시스템이 거절함」) — 맞음. checkout `status` 설명 「병원 시스템」 — SPEC 「KOS 말 안 씀」과 맞음. `payment-requests` 헤더 「연동처 직원 감사 식별자」 되돌림 — 맞음.
- NOTE: `GET /writes/{writeId}` 404 에 본문 스키마 없음(설명만) · P3 · P6 에 일반 502 표기(SPEC 언급 없음 · 무해).

## NOTE

- 연쇄 상세 실패 길은 `add-flow-tasks` 를 `sent` 로 둠(`test_room_move_chain.py:355` 주석 「10초 조회」) — 다른 길(`unknown`)과 다름. `emr_sync.py:573` 주석 「첫 신호에 점유 띠」 낡음.
- `follow_room_assign` 에서 `op.event_id is None` 이면 DAY 방을 정하지 않음.
- 확인 실패한 공지 다시 읽기의 사본 반영도 이제 rollback(동기화가 다시 맞춤 · 무해).
- `staged_model` 대조군 범위 글 「정상 4조합」은 `UseLock=TRUE` 4 만(나머지 4 는 실패해야 하는 대조군).

## 사용자 실물 자리

- **연동처(차티 · 링키)**: 상담 메모를 보내고 곧바로 같은 예약에 다시 쓰면 가끔 500 · 또는 반영된 쓰기가 `unknown` → 나중 `confirmed`(N1). 새 방문 많은 고객의 이력 조회가 계속 실패(W-a).
- **현황판 · 예약 상세**: 점유 이동 「방 배정」이 늦게 보인 경우 방 이동이 KOS 에 안 가고 다음 조회에 되돌아감(N2). [시술 대기] 연쇄 자동 완료가 실패해도 「방 배정」 완료로 보임(N3).
- **데스크 수납**: [등록] 두 번 · 데스크 + 차티 동시면 드물게 500(W-b).
- **앱 · 웹 방 이동 거절**: 「방 배정 이름 없음」 = 「요청이 올바르지 않습니다」 토스트(제품 맞음 · 테스트 없음 N4).
