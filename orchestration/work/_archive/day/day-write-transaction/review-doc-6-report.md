# 리뷰 리포트 — day-write-transaction / doc 검수 6 (spec-sync 1 `f68e5ce8` · 2026-12-02)

- 검수자: day `reviewer_doc` (read-only) · task `task_87fa7e935298` · dispatch `ctx_b211fc3636d6`
- 대상: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` 커밋 `f68e5ce8`(6 파일 · +41 −14)
- 기준: 코드 정본 CENTURION_DAY PR #318 `1561f183`(`git show` 만) · `planner-spec-sync-1-instructions.md` · `planner-spec-sync-1-report.md`
- 줄 번호 = 지금 파일 기준 · `products/day/20-spec/` 밑은 파일 이름만

## 판정: **FAIL (2건 · 둘 다 고칠 곳이 정해져 있음 · 새 결정 필요 없음)**

적은 것 대부분은 코드와 같다(① 표). 남은 FAIL 은 둘이다.

- **Y1**: P3 재시도 키 검사 자리가 코드와 다르다. 그 차이로 「반영 대기 중 같은 키로 다시 보냄」의 결과가 달라진다.
- **Y2**: 「연결 없는 병원 = 모든 쓰기 DAY 만」이라는 옛 줄 둘이 새 §2.2.0 「이번 범위」와 어긋난 채 살아 있다. 브리프 3 「모순 줄 고침」에서 빠졌다.

## ① 적은 것 ↔ 코드 `1561f183`

| 항목 | SPEC 자리 | 코드 | 결과 |
|---|---|---|---|
| 앱 `GET /api/writes/{writeId}` | 000 §2.2.5 「앱 쓰기 결과 조회」 행 · 003 개정 ㉕ spec-sync 1 ② · 003 API 표 새 행 | `routers/api/writes.py` — 직원 세션 · `ext_writes.write_state(app=True)` · 같은 `ExtWriteState` · 그 병원 · `ext_view` 뺀 모든 조작 · uuid 아님 / 모름 = 404 `write_not_found` | 같음 |
| `error.code` 다섯 값 | 000 · 003 | `schemas/ext.py:493` `WriteErrorCode` = `kos_rejected` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` | 같음 |
| 앱 응답 `writeId` 목록 | 000 · 003 ① | `schemas/{displays,photos,board_charts,board_responses,responses}.py` — 여권 스캔 · 사진 올리기 · 삭제 · 차트 저장 · 호출 · 수락 · `ok` 응답(바꾼 것 없으면 null) | 같음 |
| 여권 반영 대기 `identity` · `photo` null | 003 ④ · 003:692 | `schemas/displays.py` `PassportScanResponse` — `confirmed` 때만 · 반영 중 null · `writeId` 늘(연결 없는 병원 포함) | 같음 |
| 앱 1초 · 180초 · 멈춤 | 003 ③ | `app/lib/data/write_watch.dart` `every = 1s` · `limit = 180s` · 세션 끝 = `onSessionEnd` · 404 = 멈춤 | 같음(L1: 403 도 멈춤) |
| 「저장했어요」 글자 | 003 ④ | `reservation_copy.dart:206` `scanSaved` · SPEC 앞 판에도 있음 | 새 글자 아님 |
| P3 `Idempotency-Key` | 009 P3 행 · 「P3 재시도 키」 · 008 OpenAPI 표 | `routers/api/ext_pen_chart.py:144~155` 선택 · 1~128 · `^\S+$` · 설명 글 그대로 · `pen_charts.save` 같은 키 + 같은 digest = 앞 결과(같은 `writeId` · ids · `status` = `result_of` 지금 값) · 다른 본문 = 409 `idempotency_conflict` · 동시 = 유일 인덱스 `uq_event_log_pen_chart_request_key`(병원 + `requestKey` · migration 0040) → 늦은 쪽 파일 지우고 앞 결과 | 내용은 같음 · **자리는 다름 → Y1** |
| NUL = 400 | 000 §2.2.5 「이상한 입력」 · 008:804 | `session.reject_nul` — `\x00` · `%00` · `\u0000` · 경로 · 질의(모든 메서드) · 본문(POST · PUT · PATCH · 폼 · JSON) · multipart 제외 · 웹소켓 제외 · `runtime/main.py:65`(웹 · 앱) · `routers/api/ext.py:297`(ext) · `public.py`(공개 문진) | 같음 |
| ext 메모 5,000 · 언어 64 | 000 · 008:804 | `schemas/ext_visit.py` `MEMO_MAX = 5000`(오더 · 상담) · 언어 `max_length=64` · 넘으면 400 | 같음(L2: 「앞뒤 공백 뺌」) |
| 빈 상담 메모 | 000 §2.2.6 · OQ-W-9 · 008:804 | `ExtConsultationMemoRequest` 설명 「빈 문자열 = 메모 비우기 · KOS 데모 확인 2026-12-02 · 상담 기록 없는 예약의 빈 글은 보낼 것 없어 바로 반영」 | 같음 |
| 503 범위 | 000 §2.2.0 「이번 범위」 · 007:46 · 007:932 · 008:848 | `reservation_write_base.vendor_of` 호출 15곳 = `book` · `reception` · `consultation_waiting` · `set_counselor` · `set_room` · `procedure_waiting` · `set_order_memo` · `discharge` · `change_schedule` · `set_doctor` · `cancel` + 내부 `_plan_all` · `_remaining` + 예약 요청 `_create_intents` · `press` | 이름 11 + [예약 생성] = 같음(planner 「15 = 내부 함수 포함」 맞음) |
| 데스크 수납 `awaiting_desk` | 000 §2.2.0 · 000:378 · 007:46 | `consultation_checkout.py:355~358` — 연결 없음 · 방문 / 고객 KOS id 없음 → `awaiting_desk` · 사유 「이 방문의 CRM 연결을 확인해 주세요」 | 같음(planner 가 브리프 「503」 대신 코드대로 적은 것 = 맞는 판단) |
| OQ-W-17 ~ W-20 | 000 §6 | 레드팀 2 W5 ~ W8 「남김」 | 성격만 적었고 정책 없음 · 맞음 |

## ② §2.2.0 범위 ↔ 001 ~ 009 다른 줄

`연결 없는` / `연결이 없는` / `연결 없으면` 을 001 ~ 009 전부에서 찾았다(30곳 + 000). 고침된 줄: 000:245 · 250 · 321 · 378 · 007:46 · 932 · 008:51 · 848 · 009:25. 현황판 · 사진 · 공지 · 여권 · ext · 펜차트 줄(002:66 · 474 · 1352 · 1370 · 003:113 · 006:62 · 008:803 · 009 전부 · 000:1544 · 1567 · 1705)은 「이번 범위」 안이라 맞다. 옛 범위가 그대로인 곳 두 줄 → **Y2**.

## FAIL

| # | 파일:줄 | 지적 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| Y1 | `spec-009-pen-chart.md:153` 「P3 재시도 키」 끝 문장 | **「키 검사 자리 = 위 표 9 뒤 · 10 의 저장 전」은 코드와 다르다.** 코드는 ⑤ ⑥(양식 · 파일 읽기) 뒤, **⑦ `reservation_not_linked` · ⑧ `conflict` · ⑨ `staff_login_required` 앞**에서 키를 본다. 다른 결과가 나온다. ① 처음 저장이 아직 반영 대기(`pending` · `unknown` 큐 행)일 때 같은 키로 다시 보내면, 코드는 앞 결과(202 · 같은 `writeId`)를 준다. SPEC 대로면 8 에서 409 `conflict` 가 된다 — 「응답을 잃고 다시 보냄」 이 가장 자주 생기는 때다. ② 그 사이 직원 토큰이 끝났을 때도 코드 = 앞 결과 · SPEC = 409 `staff_login_required` | `backend/day/services/pen_charts.py` `save` — `images = …  # ⑥` → `digest` → `if request_key: again = await _replay(…)` → `conn = …` → `# ⑦` → `require_ready(…)  # ⑧ ⑨` | 문장을 「키 검사 자리 = 위 표 6 뒤 · 7 앞(병원 잠금 안 — 같은 키의 앞 저장이 있으면 7 ~ 9 를 보지 않고 그 결과를 돌려준다)」로 고친다 |
| Y2 | `spec-007-reservation-detail.md:54` 고침 11 ⑨ · `spec-000-data-model.md:361` §2.2.8 머리 | **옛 「연결 없는 병원 = 모두 DAY 만」이 살아 있다.** ⓐ 007 고침 11 ⑨ 는 예약 상세 쓰기에 「연결 없는 병원 = DAY 만 · 바로 반영 · 같은 화면(§2.2.0)」이라고 적었다. 바로 위 007:46 · 007:932 는 503 이라고 적는다. ⓑ 000 §2.2.8 머리 「연결 없는 병원은 **모든 행**이 「2xx 맞음」 열과 같은 결과(바로 `confirmed`)」 — 그 표에는 「예약 상세 쓰기」 행과 「데스크 수납 시술권 등록(N-2)」 행이 있다. 둘 다 이번 범위 밖이다(503 · `awaiting_desk`). planner 는 000:378(§2.2.9 머리)의 「모두」는 그었는데 이 두 줄은 놓쳤다 | 000 §2.2.0 「연결 없는 병원 — 이번 범위」(000:250 ~ 252) · 코드 `vendor_of` · `consultation_checkout._register` | 007:54 ⑨ 에 「(→ 2026-12-02 spec-sync 1 — 이번엔 503 `kos_unavailable` · 위 spec-sync 1 머리 · DAY 만은 다음 작업)」를 붙인다(여권 스캔은 DAY 만 그대로). 000:361 은 「모든 행」 → 「이번 범위(§2.2.0) 안의 행」으로 고치고 「예약 상세 쓰기 = 503 · 데스크 수납 = `awaiting_desk`」를 붙인다 |

## WARN · 가벼움 — 코드 단계 / 다음 spec-sync 로 둬도 됨

| # | 자리 | 내용 |
|---|---|---|
| L1 | 003 개정 ㉕ spec-sync 1 ③ | `write_watch.dart:41` 은 **403 에도 멈춘다**(「404 · 403 = 멈춤」). SPEC 은 404 만 적었다. 「멈춤(… · 404 · 403)」으로 한 낱말 더하면 된다 |
| L2 | 008:804 「언어 **64자**(앞뒤 공백 뺌)」 | 코드는 `max_length=64` 를 공백을 지우기 **전** 값에 건다(pydantic 제약 → after-validator `_strip`). 「앞뒤 공백 뺌」을 길이 계산 조건으로 읽으면 틀린다. 「64자 상한 · 저장할 땐 앞뒤 공백 뺌」처럼 둘로 나누거나 그대로 둬도 실해는 작다 |
| L3 | 코드 쪽(SPEC 아님) | `customer_visit_memos.py:117~118` — 고객 차트 상담 메모(웹 · N-6)는 상담 기록이 없고 빈 글이면 거절하고, 글자 `CONSULT_MEMO_BLANK` = 「KOS 는 상담 메모를 비울 수 없어요」를 쓴다. ext 쪽은 같은 경우를 「보낼 것 없음 · 바로 성공」으로 한다. 데모 결과(KOS 가 비움)와 글자가 어긋난다. 코디가 다음 코드 고침에서 볼 것(SPEC 이번 범위 밖) |
| L4 | 이전 검수 5 L1 ~ L6 | 그대로 열림(이번 커밋 범위 밖) · 고침 5 L9(600초 → `failed(unknown_timeout)` · 408 · 429 = `unknown`)도 planner 보고대로 다음 spec-sync 로 남음 |

## ③ 새 정책 · 글자 발명

없음. 인용한 글자(「이 방문의 CRM 연결을 확인해 주세요」 · 「저장했어요」 · 「반영 중」 · `Idempotency-Key` 설명 글)는 모두 코드나 SPEC 앞 판에 이미 있다. OQ-W-17 ~ W-20 은 「남김 · dev 확인 필요」로만 적었다. planner 가 브리프와 다르게 적은 두 곳(데스크 수납 = `awaiting_desk` · 「15개」 수 안 적음)은 코드가 맞고, 그대로 받아도 된다.

## ④ lint

```
python3 scripts/lint-pipeline.py --strict   (워크트리 루트)
→ 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 다른 제품)
```

## allowed_paths

이 리포트 1개만 만들었다. 워크트리 · 코드 레포는 고치지 않았다(lint 1회 · `git show` 만).
