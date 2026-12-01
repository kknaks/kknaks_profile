# 리뷰 리포트 — day-reservations-fix2 / code 1루프 (2026-11-30)

- 대상: 워크트리 `kknaksss/day-reservations-fix2` 미커밋 변경(`git diff 48f224c3` · 73 파일 수정 + 새 파일 6개)
- 기준: Delivery #306 ~ #309 · SPEC 007 고침 10(+보충 2) · 006 개정 ⑰ · 002 개정 ㉝ · `code-1-contract-c-web.md` · research-1 · be-probe-1
- read-only. 관문 명령만 돌렸다(아래 표).

## 판정: **FAIL**

필수 검사 1건(architecture 2 실패 → `scripts/check.sh` 빨강)과 SPEC 항목 1건(⑧ ② 표 카드 먼저 넘김 없음)이 FAIL 이다.
두 건 다 범위가 작다. 나머지 계약(이름 · 셈)은 세 층이 같다. B ⑧ 순서 · 실패 전파 · 자동 완료 조건도 코드상 맞는다.

## 관문 — 명령과 수치

| 명령 | 결과 |
|---|---|
| `cd backend && uv run pytest -q <be pure 9파일>` | **108 passed** (0.73s) |
| `uv run ruff check day tests` | All checks passed |
| `PYTHONPATH=.:backend uv run pytest -q backend/tests/architecture` | **2 failed · 393 passed** ← F1 |
| infra(DB) | 지시대로 안 돌림. 새 infra 2파일(`board/test_reservation_chain_fix10.py` · `board/test_reservation_detail_fix10.py`)은 **아직 한 번도 안 돈 상태** |

## FAIL

| # | 심각도 | 파일:줄 | 근거 | 고칠 층 | 고칠 방향 |
|---|---|---|---|---|---|
| F1 | FAIL(필수 검사) | `backend/tests/day/web/test_reservation_detail_screen.py`(700줄 넘음 — `test_role_structure::test_owned_sources_and_jinja_follow_structure_rules`) · `backend/tests/architecture/test_screen_copy.py:627`(근거 없는 문구 `보내는 중` ← `reservations_detail.html:294` · `사용 중인 메신저 (복수 선택 가능)` ← `day.js` `MESSENGER`) | AGENTS.md 「활성 Python 파일 700줄 이하 · 필수 검사 통과 · baseline 추가 금지」 | frontend(화면 테스트 분리) + 근거 표(`test_screen_copy` VISIBLE / CUSTOMER_COPY — tests/architecture 는 누구 층인지 코디가 정함) | ① 화면 테스트를 책임별로 나눈다. ② 두 글자는 SPEC 글자다(`보내는 중…` = 007 ⑧ ② · OQ-D63 · 보충 2 ③ / 메신저 제목 = 007 ⑤ ①). 근거 표에 SPEC 절과 함께 넣는다. 글자를 빼서 통과시키면 안 된다 |
| F2 | FAIL(SPEC 다름) | 표 카드 그림 = `policies/reservations.py` `card_state(reservation_status, flow_step)` — 반영 대기(`pending`)를 안 봄. 모달만 `reservations_detail.html:30-34` `NEXT[d.pending.action]` 로 넘김 | SPEC-007 고침 10 ⑧ ② 「[접수] · [상담 대기] · [시술 대기] · [귀가 처리] 를 누르면 **모달 · 표 카드가** 바로 다음 단계 모양 + 보내는 중」 · L378 U-10 같은 말 | backend(표 값에 반영 대기 단계를 실음) + frontend(카드 모양) — 또는 코디가 SPEC 범위를 모달로 좁힘 | 지금은 FE 보고 미결 3 이 「웹 표는 받은 값으로만 그림」이라 적었고 BE 는 「서버는 detail.pending 그대로(화면 몫)」라 적었다. 둘 다 표 카드를 안 맡았다. 표 카드가 모양을 넘길 원천(반영 대기 action)을 표 조회에 실을지 정해야 한다. 이 SPEC 줄을 지키려면 `queries`/`presentation` 의 카드 상태에 열린 단계 쓰기 action 을 덮는다(확인 · 실패 때 SSE 로 다시 그림 — 지금 신호 그대로) |

## WARN

| # | 파일:줄 | 근거 | 고칠 층 | 고칠 방향 |
|---|---|---|---|---|
| W1 | `day/web_errors.py:181-206` `handlers()` 에 `ReservationOverlap` 없음 · `routers/board_messages.py:32` `UNSET_MESSAGES` 에 `reservation_overlap` 없음 | 007 ③ ② 「오류 토스트 글자 = 비움(OQ-D17 공용 처리)」 · §3 L552 | backend(`web_errors`) + frontend(`board_messages` — BE 미결 1) | 지금 웹 409 는 `runtime/main.py:47` JSON 처리로 떨어진다(`X-Day-Error` · `HX-Reswap none` 없음). 등록 창은 `resWriteRefused`(`day.js:2927`)가 잠금만 풀어 결과적으로 「글자 없음」이 된다. 공용 처리를 거치지 않으므로 **옮기기(끌어 놓기 · RC-02)** 경로가 409 때 카드를 되돌리는지 확인되지 않았다. `ReservationPastDate` 처럼 `board_error_handler` 에 등록하고 `UNSET_MESSAGES` 에 넣는다 |
| W2 | `services/reservation_care_writes.py:459-461` `chain_made` → `_remaining` · `queries/reservation_treatments.py:292-305` | 007 ⑧ ④ 「그 상태에서 [시술 대기] 를 다시 누르면 이미 있는 작업은 다시 만들지 않는다」 | backend · frontend 같이 | ① **웹에서 닿지 않는다**: 일부 성공 뒤 상세 = 스냅샷(⑮)이라 줄이 `pickable=False` → 「오늘」 ✓ 없음 → [시술만 진행] 숨김 → [시술 대기] 를 못 누른다. 서버도 `picked` 가 비면 400(`:454`). 지금 실제 복구 길은 [다시 시도] 하나다. ② 판정이 「그 방 열린 방 배정 ∧ 살아 있는 시술 작업」이다. 그래서 **방 배정 방 지정(W9)이 실패한** 일부 성공(사본 `room_id` null)이나 다른 방을 고른 경우는 판정이 거짓이 되고, 방 배정 · 작업을 **다시 만든다**. 화면 길을 정할지(코디) · 판정 원천을 「이 방문의 앞 [시술 대기] 이벤트가 만든 작업」으로 좁힐지 정한다 |
| W3 | `services/board_rooms.py:348-357` · `services/board_room_assign.py:461-537` | 002 ㉝ ① 「체인 op 은 **[시술 대기] 요청 때 함께 쌓는다**」 | backend(문서 · 테스트) | 구현은 요청 때 **표시만**(`chain_marker`) 쌓고, 실제 op 은 시술 작업 확인 뒤 `follow_room_assign` 에서 쌓는다. 같은 회차에 단계 op 이 pending 이라 규칙 41 ③ 은 그대로 걸린다. 효과는 같지만 SPEC 글자와 다르다(코디 확인 — SPEC 이 맞추든 둔다). `chain_complete` 가 False(업체 미지원 · 시스템 계정 없음 · 대상 방 배정 못 찾음)면 **로그 없이** 넘어간다 → 아래 「조용히 통과」 1 |
| W4 | `queries/reservation_detail.py:280-306` `overlapping_visit` → `reservation_book.py:247` · `reservation_writes.py:190` | AGENTS.md 「공유 상태의 불변식은 사전 조회만으로 보호하지 않는다」 | backend(또는 코디가 받아들임 기록) | 겹침 막기는 사전 조회 하나다. 두 데스크가 같은 고객을 동시에 등록하면 둘 다 통과한다(KOS 는 시작 · 끝이 같을 때만 막음 — be-probe 3-R2). SPEC 이 「DAY 사본 판정」으로 정했으니 UX 가드로 받아들일지 코디가 적는다(받아들이면 참고로 내림) |
| W5 | `templates/partials/reservations_book.html:59-61`(국가번호 → 국적 짝) | 007 ⑪ | frontend | 짝을 라벨 글자 비교(`"+" ~ code ~ " " ~ n.name`)로 짓는다. `dial_options` 라벨 꼴이 바뀌면 조용히 짝이 0이 된다 → 짝은 `DIALS`(nation, dial) 쌍으로 서버가 주는 편이 안전하다 |
| W6 | `templates/partials/reservations_display.html:15` | 007 ⑬ 「세 버튼([문진 QR] · [예약 변경] · [예약 취소])」 | — (사용자 확인) | 같은 매크로라 [여권 스캔] 도 outline 으로 바뀌었다(FE 미결 4). 의도 확인만 |
| W7 | 새 infra 테스트 2파일 미실행 | Issue #307 A3 · #308 · testing-strategy | 코디(Docker 복구 뒤) | 체인 자동 완료 · 일부 성공 · 스냅샷 · 이전 방문 수납 셈 · 겹침 409 · rereads 가 **DB 로는 한 번도 확인되지 않았다**. 이 리뷰의 B ⑧ 판정은 코드 읽기 기준이다 |

## 볼 것별 대조

### 1. 피드백 18건 × 층 (빠진 표면)

| # | BE | 웹 | 앱 | /agency · 고객 차트 · ext | 결과 |
|---|---|---|---|---|---|
| 1 30분 행 | `ROW_MINUTES=30` · 회색 `_slot_floor` 2곳 | `RES_ROW_MIN` · `--day-res-slot 70` · 옛 조각 `ROW=30` · `app.css:3336` | `resRowMinutes` · `phoneRows` 대체 30 | /agency = `row_starts` 그대로 | research 「하드코딩 60 8곳」 전부 닿음 · 같음 |
| 2 미리보기 5장 · 열 폭 | — | `resGhostSeat` · `resGeom(ghost)` · 옮기기도 같은 함수 | 앱 미리보기 없음 | — | 같음(끌기 중 출렁임 = 실물 확인) |
| 3 last_error · 409 | `_error_of` · `overlapping_visit` | 처리 없음(공용) | 앱 등록 없음 | 스레드 · ext 안 막음 | 같음 · **W1** |
| 4 /q 국가번호 | `dialOptions` · `prefill_dial` · 400 `phone.countryCode` · 숫자만 | select · 빈 첫 option · [다음] 꺼짐 | 앱 /q 없음 | /agency 목록 그대로(범위 밖) | 같음 |
| 5 메신저 · 쪽 제목 · 튐 · 없음 | 답 그대로 저장(subText) | `hasSub` · `>>` 앞 · `view` 카운터 · 「없음」 배타 | — | — | 같음 |
| 6 건강 뱃지 | `risk_badges` 하나 · `risks: list[str]` | 상세 `cc-risk` 뱃지 · 고객 차트 · 고객 정보 2곳 | `health: List<String>` 뱃지 | ext health 그대로(범위 밖) | 같음 |
| 7 신분 고객 단위 | `identity_confirmed` 판정 1곳 → 상세 · 상담/시술 대기 400 · 여권 스캔 · 고객 차트 | 템플릿 그대로 | 서버 값 | ext 그대로 | 같음(조회는 2곳 `reservation_treatments.py:53` · `customers.py:444` 이지만 판정 함수는 하나 · 정렬 같음) |
| 8 먼저 넘김 · 동시 · 체인 | 아래 3 | 모달 `NEXT` · `보내는 중…` · `res-queued` 다시 받기 | 앱 단계 쓰기 없음 | — | **F2(표 카드)** · W2 · W3 |
| 9 · 17 이전 방문 | `reception_at` · `procedure_doctors`(시스템 뺌) · `skipped` · `paid`(`visit_amounts().received`) · `discharge_reason` | 카드 줄 · 「미진행」 배지 · 수납 0 숨김 | 같은 칸 · camel/snake | 고객 차트 원장 칸 시스템 뺌(`customers.py:409`) | 같음 |
| 10 시술권 다시 읽기 | `sale_rereads` 전 · 뒤 비교 → `rereads` 메시지 | — | — | — | 같음(DAY 귀가 쓰기는 사본 단계를 미리 안 바꿔 「새로 귀가」로 잡힘 — 확인함) |
| 11 등록 창 | — | `resBookMissing` · 툴팁 `{칸} 남음` · 깜빡임 · 국가번호 → 국적 | — | — | 같음 · W5 · 「연락처 · SNS 남음」 글자 = 사용자 확인 |
| 13 outline | — | 세 버튼 + [여권 스캔] | — | — | W6 |
| 14 오늘 먼저 | — | 「오늘」 늘 켜짐 · 표 아래 [시술만 진행] · 바닥 줄에서 없앰 | — | — | 같음(참고 3) |
| 15 · 16 스냅샷 · 회차 | `snapshot_rows/lines` · `round{used,total,current}` · 취소 = `current−1` | `used ?? current` · ✓ = `used+1` 파랑 | `TreatmentRound.text` | ext 그대로 | 같음 |
| 18 토스트 하나 | — | `toastDedupe`(들어온 뒤 · retry 토스트 제외) | 앱 이미 한 장 | — | 같음 |
| 19 KOS 문진 읽기 | `due_customers` = DAY 행 없는 고객만 · 내부 `legacy` 경로 | — | — | — | 같음 |

### 2. 계약 이름 · 셈 (세 층)

| 이름 | BE | 웹 | 앱 | 결과 |
|---|---|---|---|---|
| `round{used,total,current}` | `policies/reservation_treatments.py:190` · `schemas/reservation_detail.py:84` | `reservations_detail.html:211-213` | `TreatmentRound` | 같음 · 셈 = contract-c-web 「회차 셈」 그대로 |
| `previousVisits[]` 5칸 | `schemas/reservation_detail.py:126-136` | dict 키 = contract-c-web | parse camel/snake | 같음 · `receptionAt` = `HH:MM`(앱 미결 2 해소) |
| `health` / `risks` | `list[str]` 같은 함수 | 뱃지 | `List<String>` | 같음 |
| `dialOptions` · 400 `phone.countryCode` | 있음 | 읽음 | — | 같음 |
| 409 `reservation_overlap` | `ErrorCode` · `ReservationOverlap` | 공용 처리 안 탐 | — | **W1** |
| `last_error` | `HTTP 400 InvalidRequestException startDateTime:NotAvailable` 꼴 · 120자 | 화면 안 보임 | — | 같음 |

### 3. B ⑧ (코드 읽기 기준 — infra 미실행)

- **KOS 순서 두 쌍**: 방 배정 추가 → (follow) W9 방 → 시술 작업 추가 → (follow) 시술 작업 방 → `PROCEDURE_WAITING` → 체인 완료(assignees → complete). 「시술 작업 → 단계」 · 「작업 → 방 지정」 둘 다 지킨다 ✓
- **동시 op = 오더 메모만**: 요청 때 `independent=True` 로 방 배정 추가 뒤 seq 에 쌓음 · `send_pending` 이 SENT 를 건너뛰고 다음으로 가서 같은 회차에 나감 ✓ (방 배정 추가가 재시도 중이면 그동안은 안 나감 — 받아들일 만함)
- **방 배정 추가만**: 방 배정 추가 실패 → `blocks_later` → 메모 포함 뒤 op failed ✓ · 메모 실패 → `blocks_later=False` + 루프 `continue` ✓ (`outbox_rules.py:39-46` · `outbox_delivery.py:217-219`) · `expect_met`/`touched` 에서 `independent` 표시 뺌 ✓
- **자동 완료 = 단계 2xx ∧ 방 배정 추가 2xx**: 완료 op 은 단계 op 뒤 seq · 단계가 2xx 가 아니면 `break` 로 안 나감 ✓ · 출처 이벤트 `room_assign.auto_complete` → `system_origin` → 시스템 토큰 ✓ · 대상 = 체인이 지정한 방(`roomId` 표시) ✓
- **일부 성공 → [다시 시도] 남은 op 만**: 지금 동작(failed 행만) 그대로 ✓ · [시술 대기] 다시 누름 = **W2**
- **보내는 중 버튼 꺼짐**: 모달 ✓ · 표 카드 = **F2**

### 4. 7 · 15 · 19
- 7 판정 한 곳 ✓ (위 표) · 「1년 안 재진」 인자 없앰 ✓
- 15 경계: 작업 있으면 그 방문 작업만(`visit_id` 한정 · `is_room_assign` 뺌 · `PROCEDURE` · 취소 포함) · [시술 대기] 검사는 `treatment_lines` ✓
- 19: DAY 살아 있는 행이 하나라도 있으면 안 읽음 · 내부 경로만 ✓

### 5. 금지 위반
- 문구 짓기: 새 글자 = `보내는 중…`(SPEC) · `미진행` · `수납` · `귀가 사유`(SPEC) · 툴팁 `{칸} 남음`(SPEC 꼴). 지은 글자 없음. F1 은 근거 표 누락이다
- 공개 KOS 경로 0 · migration 0 · 12 손 안 댐 · 인라인 `<script>`/`style=` 추가 0 · `day.css` = 빌드 산출(FE `--check` 같음)
- 층 경로: BE = `backend/day` 비화면 + `routers/api` · FE = templates/static/styles/`tests/day/web` · 앱 = `app/` — 넘은 곳 없음

## 조용히 통과하는 자리 (테스트가 못 보는 것)

1. `board_room_assign.chain_complete` 가 False 면 로그도 테스트도 없다(`board_rooms.py:349` 반환값 버림). 대상 방 배정을 못 찾으면(사본 `room_id` 가 아직 그 방이 아님 등) 체인 완료가 안 쌓인다. 10초 뒤 규칙 41 회차가 대신 완료하므로 화면은 정상처럼 보인다. 「체인에서 바로」가 실제로 도는지는 infra 테스트 · 실물에서 `event_log.payload.chain = true` 행으로만 확인된다.
2. `risk_badges` 는 질문 제목 **한국어 원문 전체**가 8개 키와 같을 때만 뱃지를 낸다(`policies/questionnaire.py:146-155`). 다른 지점 양식 제목이 조금만 달라도(공백 · 「(복수 선택 가능)」 유무) 빈 목록이 된다. 고객 차트는 「기록된 주의 사항이 없어요」로 보이고, 상세 건강정보는 빈칸이 된다. 테스트는 데모 지점 제목만 쓴다. 예/아니오형도 답 글자가 `예` 일 때만 잡는다.
3. 메신저 아이디 칸도 같다 — 제목 문자열 비교(`day.js` `MESSENGER`).
4. `prefill_dial` · 웹 `ccOf` 는 목록 밖 국가번호를 빈 값으로 만든다. KOS 에 `65` 로 저장된 고객은 /q 에서 국가번호를 다시 골라야 한다(SPEC 대로다. 다만 화면에 이유 글자가 없다).
5. 겹침 409 는 웹에서 JSON 처리로 떨어지고, 화면 테스트가 「토스트 없음」을 「공용 처리」로 착각해도 초록이다(W1).
6. `due_customers` 는 `now` · `settings` 를 받고 `del` 한다 — 기간 판정이 빠진 것을 호출부 시그니처로는 알 수 없다(의도된 변경 · 독스트링에 있음).

## 직원이 실물에서 만날 자리

- 예약 현황 · 앱 표 · /agency 시간 표가 30분 줄이 된다 — 하루 표가 세로로 두 배 길다 · 오늘 회색이 11:40 → 11:30 까지.
- 새 예약 · 옮기기 미리보기가 움직일 때마다 그 열 폭 · 행 높이가 바뀐다(끌기 중 표 출렁임 — 눈 확인).
- [시술 대기] 를 누르면 **모달은** 바로 「시술 대기」 모양 + `보내는 중…` 이다. **표 카드는 확인될 때까지 「접수」 그대로**다(F2).
- 같은 고객 · 겹치는 시간 등록 · 변경 = 아무 글자 없이 막힘(창 그대로). 옮기기(끌어 놓기)에서는 카드가 어떻게 돌아오는지 확인해야 한다(W1).
- 일부 성공(방 배정 · 작업 생김 · 단계 실패) 뒤 상세가 스냅샷이라 「오늘」 ✓ · [시술만 진행] 이 없다 → 복구는 실패 토스트 [다시 시도] 뿐이다(W2).
- 쓰기 큐 실패 사유 `last_error` 에 `startDateTime:NotAvailable` 같은 KOS 사유가 붙는다(시술 현황 · 문진 · 사진 쓰기도).
- 신분 「O」 가 고객 단위다 — 한 번 확인한 외국인은 다음 방문에도 「O」 · [여권 스캔] 안 보임. 내국인이 체크를 풀면 다음 방문도 「미확인」이다.
- 이전 방문 카드에 접수 시각 · 원장 여러 명 · 「미진행」 · 수납 · 귀가 사유가 보이고, 「시스템」 원장은 사라진다.
- 고객 차트 「주의/불만」이 `라벨 · 값` → 값만 뱃지로 바뀐다(옛 평평한 키 답은 더 안 보임).
- /q: 국가번호가 고르기 칸 · 미리 채움이 목록 밖이면 빈 칸 · 번호가 있으면 국가번호 전엔 [다음] 꺼짐(이유 글자 없음).
- KOS 에서만 다시 낸 문진은 DAY 에 안 들어온다(DAY 행 있는 고객은 더 안 읽음).

## 참고(기존 부채 · 범위 밖)

1. `policies/reservation_detail.py:71` `today_check` 주석이 「시술만 켬일 때」로 옛말이다. 판정(`:130` `write and today_open`)은 재진 조건이 없다. SPEC ⑭ 본문은 「재진 ∧ …」, 같은 절 끝은 「초진에 시술권 = RP-05 확인 창 그대로」라 초진도 ✓ 가 열린다. 지금 구현이 후자를 따른다 — SPEC 문장 정리만 필요.
2. `policies/questionnaire.health_lines` 는 쓰는 곳이 KOS mapper 테스트뿐이다(BE 미결 6).
3. ext 상세 health · 이전 방문 · 신분 · 회차는 SPEC 범위 밖이라 그대로다(ext 와 웹 · 앱 값이 이제 다르다).
4. `_error_properties` 의 `reason` 에 무엇이 실리는지는 KOS 오류마다 확인되지 않았다(OQ-D54). 지금은 40자 · 120자 상한만 있다.
