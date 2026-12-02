# code 고침 3 — backend 리포트 (코드 검수 2 FAIL N1 ~ N4 · WARN W-a ~ W-k)

근거 `review-code-2-report.md` 「고칠 방향」. 같은 워크트리 · 커밋 · push · PR 없음. 경로 = `backend/` 기준
(verify-day-chart 는 저장소 루트 기준).

## 요약

FAIL 4 · WARN 11 전부 고침. 고치는 중 실결함 1(`write_stage.move_out` 이 앞 조작 기록을 다시 넣어 PK 겹침 —
W-d 회귀 테스트가 잡음)을 같이 고쳤다. verify-day-chart 는 staged 모델을 바꿨다(`pending` 집합 · W-k).
그래서 정상 · 고의 오류 · 실제 DB 증거를 모두 다시 만들었다(약화 없음).

## FAIL

| # | 고친 곳 | 내용 | 테스트 |
|---|---|---|---|
| N1 | `day/services/write_confirm.py:190` `_shared_factory` · `:202`(`lock_hospital` → `lock_visits`) | 종류별 확인의 shared 세션 = **병원(H) → 순서 키(K) → 방문(V)**. 확인 안의 사본 저장이 H 를 잡으므로 H 부터 잡는다. ext 메모 · 웹 고객 메모 · 상담 시작 · 펜차트(H → K)와 같은 순서라 엇갈림이 없다. 전수 표는 아래 「잠금 순서 전수」 | 상담 메모 확인 · ext 쓰기 · 고객 메모 테스트 전체(전체 스위트) · 순서 근거 = 아래 표 |
| N2 | `day/services/write_confirm.py:145`(`_read_visit` 가 맞은 「방 배정」 만들기의 새 sequence 를 모음) · `:253`(`_settle_in` confirmed 뒤 `board_rooms.follow_room_assign`) | `unknown` → 나중 회차 `settle_unknown` 확인도 일정 조회 `outbox.confirm` 과 같게 ① 새 「방 배정」 → 원래 방 ② 나머지 → 새 방 쓰기를 쌓는다. 연쇄의 `confirm_room_assign_added`(sent 일 때만)와 겹쳐도 한 번 | `tests/day/emr/test_room_move_chain.py` `test_unknown_이_된_방배정_만들기를_나중_회차가_확인하면_잇는_쓰기를_쌓아_보낸다`(고치기 전 코드면 실패 확인) |
| N3 | `day/services/board_room_assign.py:520`(`chain_complete`) | 원칙 ④ — `update … DONE` 을 지우고 `write_stage.rows_diff` → 그 조작 `payload.stage`. 반영 대기 동안 규칙 41 회차는 `_reflecting` 으로 건너뛴다. 실패 · 시간 초과면 stage 를 버린다 | `tests/day/board/test_reservation_chain_fix10.py` `test_고침10_8_3_…[confirmed/failed]` — 「확인 전 DONE 아님 · 확인 뒤 DONE · 4xx 면 그대로」(바뀐 시점 단언) |
| N4 | `tests/day/board/test_board_room_api.py` | 지운 4개 + 첫 테스트의 복귀 절반을 **되살림**(7 테스트 = origin/dev 와 같은 수). 새 원칙대로 기대만 바꿨다 — 복귀 쓰기 반영 대기 동안 DAY 그대로 → 확인 뒤 원래 방, `room_not_held` · 지운 「방 배정」 원래 방 판정 · `room_same` · `not_found` · `visit_not_on_board` · 400. 이름 · 설정 없음 = 409 `invalid_request`(`conflict` 는 반영 대기 뜻 — 고침 1 의 9 제품 변경과 맞춤) + 웹 「요청이 올바르지 않습니다」 토스트 | `test_방배정_이름을_못_구하면_점유_이동은_거절`(`invalid_request` · 웹 토스트 글자) · `test_방배정이_없고_설정도_비면_…` · `test_이동은_방배정까지_…` · `test_방_이동_오류_코드` · `test_점유_이동은_…`(복귀 절반) |

N4 — 어느 고침에서 지웠나: 이 워크트리의 고침 1(9 「이름 없음」 · 원칙 ④ 기대 변경) 작업 중 내가 지웠다.
보고에 회귀로 적은 테스트가 없었던 것은 내 잘못이다. 이번에 되살렸다.

## WARN

| # | 고친 곳 | 내용 | 테스트 |
|---|---|---|---|
| W-a | `day/services/ext_sync.py:238` `HISTORY_DETAIL_BUDGET_SECONDS = 4.0` · `:268` | 상세 보충은 시간 예산 안에서 받은 만큼 저장한다. 넘으면 멈추고, 각 상세는 남은 시간으로 끊는다. 다음 요청은 저장된 방문을 건너뛰고 이어 간다 | `tests/day/test_ext_history_budget.py`(새 파일 · 700줄 상한) `test_history_detail_budget_saves_what_arrived`(늦은 상세 하나에도 200 · 받은 것만 저장) |
| W-b | `day/services/consultation_checkout.py:439` `_lock_visit` · `:380` · `:432` | `_register` 2단계 · `_settle` = 병원 → 순서 키 → 방문 → 수납 행(확인과 같은 순서) | `test_consultation_checkout.py` 전체 |
| W-c | `day/services/ext_writes.py:154`(`precheck` 끝 `rollback`) | ② ~ ④ 는 읽기만 한다. 본문(P3 multipart)을 받는 동안 DB 연결 · transaction 을 쥐지 않고, 저장은 새 transaction 에서 다시 검사한다 | ext 쓰기 · 펜차트 테스트 |
| W-d | `tests/day/board/test_board_room_assign_reread.py`(새 파일 · 700줄 상한) `ReReadKos` · `test_자동_완료는_진짜_회차로_확인돼야_…[confirmed/rejected/timeout]` · `tests/day/emr/test_outbox.py` `test_move_out_은_savepoint_안에서_생긴_큐_행_기록만_옮긴다` | 진짜 worker 회차(보내기 → 2xx 뒤 다시 읽기 → 확인 → stage) 회귀: 맞으면 DONE · 4xx(`kos_rejected`) · 확인 시간 초과(`unknown_timeout`)면 stage 버림. `move_out` 회귀가 **실결함**을 잡았다(아래) | 위 테스트 |
| W-e | `tests/day/board/test_board_room_assign_auto.py`(귀가 대기 409) | `headers.get("x-day-error", "conflict")`(늘 참) → `code(blocked) == "conflict"` | 같은 테스트 |
| W-f | `day/services/passport_scan.py:351` · `:356` | 파일 지우기 except = 큐 행 커밋 전까지. `_write` 는 커밋 뒤 `QUEUED` 를 돌려주고, 보내기 · 기다리기 · `raise_failed` 는 try 밖에서 한다 | 여권 스캔 테스트(전체 스위트) |
| W-g | `day/services/outbox_files.py:59` `failed_files`(읽기만) · `:88` `drop_files`(지운 행 id) · `:105` `mark_dropped` · `day/services/write_confirm.py:409` | 지운 뒤에만 `files_dropped` 를 표시한다. 저장소 장애면 표시 없이 다음 회차가 다시 지운다(지우기는 멱등). docstring 을 지금 동작대로 고쳤다 | `tests/day/board/test_board_photos.py` `test_실패한_올리기_파일_지우기가_저장소_장애면_표시하지_않고_다음_회차가_다시` |
| W-h | `scripts/devtools/verification_binding.py` `STAGED_FUNCTIONS` · `staged_binding` · `validate_specs` · `source-map.json` `staged_model.functions` | staged 안전 함수 6개(`no_open_write` · `has_open` · `lock_order_key` · `apply_stages` · `_confirm_now` · `_settle_in`)를 AST hash 로 묶었다. `staged_model.sha256` · 실행기 hash 를 필수 pure 검사가 읽고, `binding()` 에도 합쳤다 | `backend/tests/devtools/test_verification_formal.py` `test_staged_model_safety_functions_are_bound`(반영 대기 409 끔 · 확인 반영 잠금 뺌 → 멈춤) · `test_staged_model_and_runner_hash_are_checked[model/runner]` |
| W-i | `.agents/skills/verify-day-chart/scripts/staged_tlc.py`(실행기 · 스킬 폴더) | 실행기를 저장소에 두었다. 고친 전 대조군은 대상이 바뀌면 멈추는 글자 치환이다. `evidence.json` 에 모델 · 대조군 · 실행기 · jar hash, 이미지, 묶인 함수 AST hash, 조합별 cfg · 로그 hash, `accepted` 를 남긴다. 표기 = **「모델 + PG 회귀」**(DB bridge 없음 · PG 쪽 = `test_board_chart_conflicts.py:309` · `:328`) | 아래 증거 |
| W-j | `.agents/skills/verify-day-chart/SKILL.md` 「연결 병원의 반영 대기 저장(staged)」 절 | 순서 키 → 방문 잠금, 잠금 직후 반영 대기 409, 커밋 = 큐 행 + stage, 확인 때 방문 잠금 뒤 반영, `ChartSaveStaged.tla`, 실행기, 보고 표기, binding | — |
| W-k | `.agents/skills/verify-day-chart/specs/ChartSaveStaged.tla` | `pending` 한 칸 → **집합**(행이 여럿 쌓일 수 있는 실제와 같게 · `Confirm` = 그중 하나 · `AtMostOneSave` = 이력 + 반영 대기 수 ≤ 1). 잠금 없는 대조군 2명 판이 Deadlock 이 아니라 `NoStaleCommit` 위반으로 끝난다. 모델을 약화하지 않았다(성질 · cfg 그대로 · 정상 4조합 통과) | 실행기 판정이 `NoStaleCommit` 정확히를 요구 |

## 고치는 중 찾은 결함

- `write_stage.move_out`: 이 조작이 쌓은 큐 행이 **앞 조작의 기록**(`event_id`)을 가리키면 그 기록까지 다시
  INSERT 하려다 `pk_event_log` 겹침이 났다(savepoint 되돌리기에 안 사라지는 행). savepoint 안에서 생긴 기록만
  다시 넣게 고쳤다(`day/services/write_stage.py:320`). W-d 회귀가 고치기 전 코드에서 `UniqueViolationError` 로
  실패하는 것을 확인했다.

## 잠금 순서 전수(N1 · W-b)

전역 순서 = **병원 ext 쓰기 잠금 H(`day:ext-write:{병원}`) → 순서 키 K(`outbox:visit:{id}` 등) → 방문 V
(`board:{id}`) → 행 `FOR UPDATE`**. 둘 이상을 잡는 경로 전부(grep `lock_hospital` · `lock_order_key` ·
`lock_visits` · `_lock_visit` · `with_for_update` · `outbox.enqueue`(K 를 잡음)):

| 경로 | 파일:줄 | 순서 | 판정 |
|---|---|---|---|
| 일정 동기화 회차 | `emr/sync_schedules.py:97` → `:167` · (같은 tx) `kos_calls._queue_flow` enqueue · `follow_room_assign` · `complete_room_assigns`(`board_room_assign.py:333`) | H → K·V(정렬 묶음) → (이미 잡은 방문의) K → 행 | 맞음 |
| 날짜 동기화 | `services/emr_date_sync.py:205` `apply_schedules`(H → K·V) → `sync_schedule_sales.py:69` · `:235` `lock_visits` → `apply_kos_keys`(`sync_kos_keys.py:688` H 재진입) | H → K·V → (같은 일정 묶음의 방문) K·V | 맞음 — 아래 주의 1 |
| 예약 사본 저장(요청 · 확인 사본) | `services/ext_sync.py:365` → `apply_schedules`(H 재진입 → K·V) · `:162`(고객) | H → K → V | 맞음 |
| **종류별 확인(상담 메모 · 사진 · 고객 · 수납 · 공지)** | `services/write_confirm.py:202`(H) → `lock_visits` → 사본 저장(H 재진입) · `_settle_in` 전이 · `apply_stages` | **H → K → V → 행**(고침 전: K → V → H — N1) | 고침 |
| 호출 확인(`_read_visit` · `_settle`) | `write_confirm.py` `_read_visit`(세션마다 따로: 사본 저장 H → K·V) · `_settle_in` `lock_visits` | 세션마다 한 순서 · `_settle` = K → V → 행 | 맞음 |
| 보내기 길 즉시 확인 | `emr/outbox_delivery.py:291` `_confirm_now` → 훅 `apply_stages`(`write_settle.py:78` → `:89` 행 `skip_locked`) | K → V → 행 | 맞음 |
| 회차 끝 반영 | `write_confirm.finish_round` → `apply_stages` | K → V → 행 | 맞음 |
| ext 언어 · 오더 · 상담 메모 | `services/ext_writes.py:207` · `:252`(H) → `:227` · `:131`(K) → enqueue | H → K | 맞음 |
| ext 상담 시작 · 차티 결제 | `services/ext_charty.py:61`(H) → `:62` `lock_visits` | H → K → V | 맞음 |
| 데스크 수납 저장 · 등록 · 마무리 | `consultation_checkout.py` `_writable_visit`(H → K → V) · `_register:380` · `_settle:432` → `_lock_visit:439`(H → K → V) → 수납 행 | H → K → V → 행(고침 전 2단계: 행 → K — W-b) | 고침 |
| 웹 고객 차트 메모 | `services/customer_visit_memos.py:110`(H) → `:159`(K) | H → K | 맞음 |
| 펜차트 P3 · P6 | `services/pen_charts.py:294` · `:440`(H) → `:395`(K) | H → K | 맞음 |
| 현황판 KOS 쓰기 조작 · 차트 저장 | `services/board_transactions.py:76`(K) → `:78`(V) → 행 · enqueue(K 재진입) | K → V → 행 | 맞음 |
| 예약 상세 쓰기 | `services/reservation_write_base.py:359` `lock_visits` → `Visit` `FOR UPDATE` | K → V → 행 | 맞음 |
| 사진 · 여권 · 예약 요청 · 공지 | `visit_photos.py:328` · `:408` · `passport_scan.py:407` · `reservation_request_actions.py:351` · `reservation_notice.py:200`(K) → enqueue(재진입) | K 하나 | 맞음 |
| 예약 요청(외부) | `reservation_request_ext.py:408` · `:450` · `:526` · `:552`(H) → 스레드 행 | H → 행(K · V 안 잡음) | 맞음 |
| 판 카드 순서 | `board_order.py:35` · `:95`(`board-order:{병원}` 하나) | 다른 이름공간 하나 | 해당 없음 |

교착 근거: H 를 잡는 길은 모두 H 를 맨 먼저 잡는다(H 를 쥐지 않은 채 K · V · 행을 쥐고 H 를 기다리는 길이
없다 — 고침 전 유일한 예외가 N1 이었다). K · V 는 `lock_visits` 가 정렬 묶음으로 잡는다. 한 방문만 잡는 길은
K → V 순서다. 행 잠금은 늘 advisory 잠금 뒤다(고침 전 예외 = W-b).

주의 1(낮음 · 남김): 날짜 동기화의 매출 반영(`apply_task_refs` · `apply_prescriptions`)은 첫 `lock_visits` 뒤
두 번째 묶음을 잡는다. 대상은 같은 일정 묶음의 방문이라 보통 이미 잡은 것(재진입)이다. 일정 반영이 건너뛴
방문이 섞이면 H 없이 여러 방문을 잡는 `apply_stages` 와 정렬 묶음이 어긋날 수 있다. 실제 재현은 없고, 이번
고칠 방향 밖이라 기록만 남긴다.

## verify-day-chart (결과 분류)

| 검사 | 분류 | 증거 |
|---|---|---|
| ChartSave.tla(TLA+ · **실제 PostgreSQL**) | in sync(묶인 함수 hash 변화 없음) · binding 에 staged 함수 hash 를 더해 다시 돌림 | `verification_formal evaluate` accepted · DB bridge 실행 — 정상 8조합 TLC 통과 + HTTP 200 1 · 나머지 409, 잠금 제거 대조군 `NoStaleCommit` + 200 여러 개 · 상태도 재생성(`.local/verification/formal-fix3.log` · `statechart-fix3.log`) |
| ChartGuard.lean | in sync | 커널 확인 · 정상 `propext` 만 · 뒤집은 비교 3정리 실패(`proof-fix3.log`) |
| ChartSaveStaged.tla(**모델 + PG 회귀**) | **updated**(`pending` 집합 · W-k) | 실행기 accepted: 정상(`UseLock TRUE`) 4조합 통과(45 · 45 · 391 · 391 상태) · 잠금 제거 4조합 `AtMostOneSave` 위반 · 고친 전 2·3명 `AtMostOneSave` · `NoStaleCommit`-만 대조군 4개(고친 전 2·3 · 잠금 제거 2·3) 모두 정확히 `NoStaleCommit` 위반(2명 Deadlock 없어짐) · `.local/verification/chart-staged-tlc/evidence.json`(hash 목록) · PG 회귀 `test_board_chart_conflicts.py:309` · `:328` 통과 |

갱신 전 `source-map.before-fix3.json` · `ChartSaveStaged.before-fix3.tla` 보관. 약화 없음: 성질 · cfg 그대로고,
대조군 판정을 더 엄격하게 했다(정확히 `NoStaleCommit`).

## 검증

- 마지막 전체 한 번(`scripts/test.sh backend/tests` · 격리 PostgreSQL · Redis): **3560 통과 · 0 실패**(11분 8초).
  (그 앞 전체에서 1건 — 테스트 파일 2개가 700줄 상한을 넘어 새 파일로 나눔 → 다시 전체 = 위 수치.)
- 바꾼 · 새 테스트 파일별: room_move_chain 8 · chain_fix10 4 · board_room_api 7 · room_assign_auto · reread 30 ·
  ext_reads · history_budget 24 · board_photos 22 · outbox 14 · devtools pure 221(binding · 무력화 · hash) — 통과.

- `scripts/check.sh --pure`: ruff · format · **mypy(저장소 전체 strict) 통과** · contracts 통과 · **Taut check
  실패(enforced 16 — 아래 미결 1)**. 이번에 처음 `check.sh` 를 돌려 보니 고침 1 · 2 의 테스트 파일에
  mypy 오류 27이 있었다. 전부 고쳤다(`conftest` · `test_kos_photo_mapper` 의 쓰지 않는 ignore · Optional ·
  타입 표기 · `test_kos_calls_races` 값 dict). Taut 26 중 10은 고쳤다: 쓰지 않는 오류 코드 6 삭제(부르던 길이
  이 브랜치에서 없어짐 · 앱 · 웹은 글자 코드로 그대로), `ext_not_configured` = `ErrorCode` 사용, 직접 시계 →
  `utc_now`, 함수 안 import, `agreement` 부분 인덱스 `text` → `column(...).is_(None)`.
- N2 · `move_out` 회귀는 고치기 전 코드에서 실패하는 것을 확인했다.

## 계약 준수

오류 코드 · 상태 이름 그대로(새 이름 없음). `invalid_request` 는 고침 1 의 제품 동작을 테스트가 따라간
것이다. 공개 KOS 쓰기 없음 · 새 화면 글자 없음 · 웹 라우터 · 템플릿 변경 없음. 허락 범위 밖 파일 없음
(`.agents/skills/verify-day-chart/` · `scripts/devtools/verification_binding.py` 만).

## 미결 · 주의점

1. **Taut check enforced 16 남음 — 이 브랜치가 들였다(origin/dev = 0 · 같은 방법으로 확인).** 공유 계약 구조를
   바꾸는 리팩토링이라 이번 범위(N · W 표) 밖으로 두고 코디 결정을 받는다:
   - EXC001 「한 오류 코드 = 한 예외」: `WritePending` 과 `BoardConflict`(conflict) · `WriteFailed` 와 `KosRejected`
     (kos_rejected) · `StaffHeaderInvalid` 와 `InvalidRequest`(invalid_request) — `errors.py:16` · `:98` · `:107` ·
     `:120` · `:253` · `ext_writes.py:63`. `schemas/ext.py:514` `ExtWriteError` 가 등록 예외 계층 밖.
   - SCHEMA003 응답 매핑: `board_responses.py:643` · `:656` · `:673` · `:676`(`writeStatus` 붙은 응답 · 자동 복사) ·
     `responses.py:38` · `:74` · `ext_agreements.py:41` · `:59`(`from_internal` 없음).
   - LOG001 `emr/kos/client.py:241` `get_signed_bytes` 의 `http.stream` 이 등록된 외부 호출 로그 맥락 밖(F6 에서
     모듈 함수로 옮김 · 고치려면 `taut.toml` wrappers 등록 또는 구조 변경 — 허락 범위 밖 파일).
2. 잠금 전수의 주의 1(날짜 동기화의 두 번째 방문 묶음) — 낮음 · 기록만.
3. W-d 의 「연쇄의 다시 읽기 사본 저장」은 `shallow_detail`(partial) 가짜를 그대로 두었다. 자동 완료의 다시
   읽기 · 실패 · 시간 초과 회귀는 진짜 회차로 더했다.
4. 검수 NOTE(연쇄 상세 실패 길 `sent` · `emr_sync.py:573` 낡은 주석 · `op.event_id` None · 공지 사본
   rollback · OpenAPI `GET /writes` 404 본문)는 이번 범위(N · W 표) 밖이라 손대지 않았다.
5. OQ-W-11 · 자동 조작 실물(KOS 데모)은 고침 1 대로 pending(시스템 기기 대기).
