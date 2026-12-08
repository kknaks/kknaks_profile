# 리뷰 리포트: day-reservations-fix3 code 검수 3 (고침 3 — E1 ~ E5 · [예약 변경] 세 칸 · SNS · 통역 = 방문 칸 · 2026-12-08)

대상: 워크트리 `kknaksss/day-reservations-fix3`의 커밋하지 않은 변경(69개 경로) 가운데 고침 3이 건드린 곳.
대조 기준: Delivery v2(#340 · #341 · #342) · `delivery-2-report.md` 계약 이름 표 v2 · `code-fix-3-instructions.md` · SPEC 007 §3 「추가 수정 — 고침 19 보충 2」(spec 워크트리 head `73345010` · f7cc09ce 다음 Delivery 기록 커밋) · `_RESUME.md` §2 「추가 수정」 행 · 워커 리포트 be · fe · app 「고침 3」.

## 판정: FAIL (1건 · backend 한 함수만 고치면 됨) · WARN 3 · N 3

통역을 고객에서 방문으로 옮기는 일은 웹 · 앱 · 시험 · verify-day-web 전부에서 빠짐없이 끝났다. migration 0045, 옮기기에서 키를 안 보내면 그대로 두는 동작, SNS 「바뀐 칸만」, `input_at` ↔ `inputAt` 원천, E1 · E2도 계약대로 되어 있다. 시험과 정적 검사는 모두 통과했다.
FAIL로 둔 까닭은 하나다. [예약 변경] 창은 그룹 목록 밖에 있는 지금 귀가희망시각을 처음 값으로 채워 둔다. 그런데 서버가 이 **안 바뀐 값**을 그룹 목록과 맞춰 보고 400을 낸다. 그래서 그런 예약은 시각이나 통역만 바꿔도 저장되지 않는다(F1). 검수 2의 N4와 같은 꼴(「바뀌지 않은 값을 검사해서 막는 것」)이다.

## 실행한 명령과 수치

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh -q` + 바꾼 · 새 backend 시험 17파일(일회용 격리 PG/Redis — fix3_flow · fix3_detail · **fix3_schedule** · sync_fix3_columns · interpreter_language_migration · alembic · column_snapshot · models · outbox_reservation_rules · reservation_writes_plan · care_rules · reservation_rules · book · detail · display · loop2 · fix3_screen) | **297 passed** (75.9초) |
| `./scripts/test.sh --pure -q backend/tests/architecture` | **395 passed** |
| `uv run --frozen mypy` | **0 error (967 files)** — 검수 2 N1 닫힘 |
| `uv run --frozen ruff check backend scripts` | 통과 |
| `node --test tests/res-fix3.test.mjs` | **3 pass** |
| `flutter analyze` (fvm 3.44.8) | **No issues found** |
| `flutter test` 바꾼 3파일(model · table · ui) | **44 passed** |

## 범위 항목별 확인

| # | 상태 | 확인한 자리 · 근거 |
|---|---|---|
| 1 통역 고객 → 방문 전수 | **같음** | `grep interpreter_language\|interpreterLanguage`(backend · app/lib · app/test · scripts · .agents): `customer.interpreter_language_code` · `customer.interpreterLanguage` **0**. `models/customer.py`에서 칸이 빠짐(남은 `:45 · :48`은 언어 표 `InterpreterLanguage` 모델). 「국적/통역」은 화면 코드 0이고, 남은 것은 없는지 확인하는 시험(`fix3_screen.py:322` · 앱 `reservation_ui_test.dart:134`)과 문구 근거 글(N1)뿐이다. RB-11: `reservation_book.py:359` 고객 카드 `interpreter_language: None` · F2 되돌림(`resBookInterp` 없음 · JS 시험 「RB-11 = 통역 안 건드림」 통과). W4 「큐 트랜잭션 고객 통역 저장」 없음(`book()`은 `attach.payload`로 조작 기록에만 담음 · `:303`). 008 확정 복사: `reservation_request_settle.py:96-120` 방문 칸 · 값 있을 때만 · 사본 없으면 `deferred`. verify-day-web RV-13 · RV-14 갱신 |
| 2 migration 0045 | **같음** | `20261208_0045_interpreter_language.py`: down_revision `0044_prescriptions_checked`(0044를 잇는 것은 0045 하나 · origin/dev 앞서간 커밋 없음) · 표 + 시드 4행 · `visit.interpreter_language_code` FK(이름 고정) · `desired_procedure_note` · 고객 칸 없음. downgrade는 역순. `test_interpreter_language_migration.py`: up → 시드 순서 · 기존 방문 NULL · **고객 칸 count 0** · FK가 표 밖 `th` 거절 · down → up head. `test_alembic.HEAD` = 0045. 통과 |
| 3 [예약 변경] 세 칸 | **대체로 같음 · F1 · W1** | `reservation_writes.py:243-268 _three_fields`: 키가 없으면 그대로, 빈 값이면 비움(희망시술 `desired_procedure("")` = None · 통역 `parse("")` = None · 귀가 `clear`). DAY 칸은 `commit_and_kick(visit_now=)`(`reservation_write_base.py:348-351`)로 savepoint를 되돌린 **뒤** 같은 커밋에서 UPDATE한다. 그래서 W4가 `failed`여도 남고, 확인 때 되돌리는 차이(stage)에도 들어가지 않는다(시험 `fix3_schedule.py:96-101`). 400은 커밋 전에 나므로 DAY 칸도 큐도 쓰지 않는다(시험 `:166`). 귀가희망시각만 W4 최상위 키로 보낸다(`emr/kos/writes.py` 값 = `kos_time` · 비움 = `""` · 안 바꿈 = 키 없음 · `write_open`은 null을 막음 — 실물 ③ 근거). KOS 칸이 하나도 안 바뀌면 큐 없이 `confirmed`이다(`combine([])` = CONFIRMED · 시험 `:105`). 옮기기는 라우터 `SCHEDULE_FIELDS`가 들어온 키만 넘긴다. 드래그 폼은 start · group_id만 보낸다(시험 `:120` — 본문에 `desiredDischargeDateTimeUtc` 없음 · DAY 두 칸 그대로) |
| 4 SNS | **같음 · W2** | 라우터 `CUSTOMER_FIELDS`에 `sns_type` · `sns_id`(통역 = 400). `reservation_customer.py:98-113 _sns_patch`: 계정만 + 종류 빈 값 = 400 `sns_type` · 목록 밖 · 한도 = 400 · 계정이 비면 SNS 없음. `mapper_personal.merge`는 계정이 비면 `snsInfo`를 뺀다. 바뀐 칸만: `customer_profile.values()`가 계정이 빈 종류를 None으로 맞춘 뒤 비교한다. 시험 `fix3_flow.py:334-346`(안 바꾼 SNS = 큐 0) 통과. **F1(검수 1) 회귀 없음** |
| 5 `input_at` ↔ `inputAt` | **같은 원천 · W3** | `reservation_detail.py:200-205`: `questionnaire_reads.input_at(shown)` 하나를 웹 `detail.questionnaire.input_at`과 앱 `schemas/reservation_detail.py:316 inputAt`이 같이 쓴다. 문진 행이 없으면 `EMPTY`에 실는다. 진행 줄에서 「입력 중」을 뺌: 웹 `reservations_display.html`(opened를 그리지 않음 · 시험 `display_screen.py:62`) · 앱 `display_flows.dart`(시험 `ui_test.dart:235`) |
| 6 E1 · E2 | **같음** | E1: 후보 `reservation_detail.py:365 nation_name` · 체크 목록 `:135`. E2: 웹 상세 `reservations_detail.html:250` · 앱 `reservation_copy.dart:104` · 앱 schema 설명 · 「유입채널」 화면 코드 0. (에이전시 `/agency`의 「유입 채널」(`agency_text.py:71`)은 008 화면이라 E2 범위(SPEC 007 §3 E2 「예약 상세 예약 정보 줄 이름」) 밖으로 보았다) |
| 7 검수 1 · 2 회귀 | **없음** | F1(바뀐 칸만 · 정규화 비교) 유지 + 원값 먼저 비교(`_same_phone` — 검수 2 N4 닫힘). F2는 E5 결정으로 뒤집힘(의도). F3 · N1(mypy 0) 닫힘. N3: `customer_form.dial`을 숫자만 남긴 값으로(`reservation_detail.py:299-300`) 바꿔 닫힘. W1 · W2 · W5 ~ W8 구조 그대로. architecture 395 |

## 지적

### F1 (FAIL) [예약 변경] — 목록 밖에 있는 지금 귀가희망시각을 처음 값으로 채우고, 서버는 그 안 바뀐 값을 400으로 막음
- 자리: `backend/day/services/reservation_writes.py:253-258`(`_three_fields`) → `reservation_book_attach.py:38-59 discharge_at`(`:57` 그룹 시간표 칸 밖 = 400). 화면 `templates/partials/reservations_book.html:144-147`은 「고른 열 목록 밖 시각이면 그 시각 한 줄을 앞에 둔다」 대로 `leave_now`를 골라 둔 채 보낸다.
- 실패하는 경우: 이미 저장된 귀가희망시각이 그 그룹의 예약 시작 칸이 아닌 예약이다. 예: KOS에서 직접 넣은 14:15, 마지막 시작 칸(17:30) 뒤인 18:00, 그 요일 시간표가 꺼진 날. 직원이 [예약 변경]에서 **시각 · 통역 · 희망시술만** 바꾸고 [변경 저장]을 누르면 `400 discharge_at is not a group slot`이 나고 빈 글자 토스트가 뜬다. 창에는 문제가 없어 보이니 직원은 까닭을 모른다. 귀가희망시각을 「선택」으로 비우거나 목록 칸으로 바꿔야만 저장된다. 이 경우를 잡는 시험은 없다. 화면 시험(`fix3_screen.py:172`)은 목록 밖 값을 **그리는** 것만 보고, 저장은 보지 않는다.
- 근거: SPEC 007 §3 OQ-D79 「처음 값 = 그 방문 값」 · 보충 3 W2 「키 없음 · 안 바꿈 = 그대로」 · 같은 종류인 검수 2 N4(「바뀌지 않은 값은 검사 없이 그대로」 — `_same_phone`). 바뀌지 않은 값을 검사해서 다른 칸 저장까지 막으면 안 된다.
- 고칠 층: **backend**. `_three_fields`에서 form 시각(`HH:MM`)이 지금 `desired_discharge_at`의 KST 시각과 같으면 칸 검사를 건너뛴다. 예약일이 같으면 「안 바뀜」, 예약일이 바뀌었으면 새 날짜의 같은 시각으로 옮긴다. 시험을 하나 더한다(목록 밖 귀가 + 시각만 바꿈 = 저장 · 귀가 키 없음).

### W1 (WARN) [예약 변경] `failed` 반쪽 상태 · 409 「저장 안 함」 시험이 없음
- 자리: `backend/tests/day/board/test_reservation_fix3_schedule.py` — 400(`:166`)과 pending(`:74`)만 있다.
- 내용: 브리프가 짚은 두 경우를 시험이 잡지 않는다. ① W4가 6초 안에 `failed`인데 통역 · 희망시술은 이미 저장된 반쪽 상태(SPEC 「KOS 결과와 무관」) ② 409(`visit_stage_changed` · `reservation_overlap` · `reservation_past_date`)에서 DAY 칸을 쓰지 않음. 코드로는 둘 다 맞다. 409는 전부 커밋 전에 나고, `failed`는 커밋 뒤 `raise_failed`에서 난다. 다만 회귀를 막는 시험이 없다.
- 고칠 층: backend(시험). `reservation_overlap` 한 경우와 결과를 `failed`로 둔 경우 한 경우를 더한다.

### W2 (WARN) [고객 정보 수정] — KOS SNS 종류가 우리 목록 밖이면 아무 칸을 저장해도 400
- 자리: `backend/day/services/reservation_customer.py:100-110`(`_sns_patch` — 400 검사가 「안 바뀜」 비교 `:111`보다 먼저) · 동기화 `emr/kos/mapper.py:321` `sns_type=SNS_TYPES.get(...)`(목록 밖 = None, 계정은 그대로 남음).
- 실패하는 경우: KOS `snsInfo {snsType: "telegram", accountId: "x"}`(고정본 `test_reservation_writes_plan.py`에 있는 꼴)인 고객은 DAY 사본이 `(None, "x")`다. 수정 칸은 종류 「선택」과 계정 「x」로 그려진다. 직원이 생년월일만 고치고 [저장]하면 「계정만 + 종류 선택」 400(`sns_type`)이 난다. 그 고객은 SNS 종류를 새로 고르기 전에는 어떤 칸도 저장하지 못한다.
- 근거: SPEC 007 E3 · 「바뀐 칸만」(검수 1 F1 · 검수 2 N4 원값 먼저 비교).
- 고칠 층: backend. `_sns_patch`에서 `(kind_raw, account)`가 지금 값과 같으면(계정이 같고 form 종류가 빔 = 지금 종류 None) 검사 없이 `{}`를 돌려준다. 시험을 하나 더한다.

### W3 (WARN · 낮음) 「입력 중」 판정이 웹과 앱에서 갈림 — 유효한 제출 행 + 열린 요청
- 자리: 웹 `reservations_display.html:106` `qv.input_at and (not qv.time or qv.expired)` ↔ 앱 `app/lib/ui/reservation_detail.dart:335` `inputAt != null` 이면 바로 「입력 중」.
- 내용: 6개월 안의 제출 행이 있는데 오늘 열린 문진 요청도 있으면, 웹은 「제출됨 · …」을, 앱은 「입력 중 · …」을 그린다. 앱이 서버 값을 그대로 쓴다는 Rule 20에 맞추려면, 판정을 서버 한 곳에서 해야 한다. 문진 QR은 제출 전까지만 보이므로 드물다. 태블릿 보내기 등으로 생길 수는 있다.
- 고칠 층: backend(유효한 제출 행이 있으면 `input_at`을 None으로) → 웹 조건은 그대로 두어도 같아진다.

### N1 (낮음) 문구 근거 표의 「통역필요」 근거가 옛 「국적/통역」 시안을 가리킴
- 자리: `backend/tests/architecture/test_screen_copy.py:424` — 「시안 v9 detailV6Html 국적/통역 「{국적} / 통역필요」」. 지금 「통역필요」는 등록 · 변경 창 칸 이름(R3 · OQ-D79)이다. 시험은 통과하지만 근거가 뒤집힌 결정을 가리킨다.
- 층: frontend(시험 근거 글).

### N2 (낮음) [예약 변경] DAY 칸만 바뀐 저장은 판 · 다른 화면 신호가 없음
- 자리: `reservation_writes.py:220-227` — 큐가 없으면 worker 확인 신호도 없다. 다른 직원이 연 상세 모달이나 앱 상세는 다시 열기 전까지 옛 통역 · 희망시술을 보여 준다. 저장한 직원 화면은 응답으로 닫히고 새로 그려진다. 데이터는 맞다.
- 층: backend(원하면 `board_events.board_changed` 같은 상세 갱신 신호) — 사람 판단.

### N3 (참고) spec head
- 브리프의 SPEC head `f7cc09ce` 다음에 `73345010`(Delivery 기록 갱신 · 30-work)이 하나 더 있다. 20-spec 본문 대조는 지금 head로 했다.

## 직원이 실물에서 만날 자리

1. **[예약 변경]**: 창이 그 방문의 귀가희망시각 · 통역 · 희망시술로 채워진다. 통역이나 희망시술만 바꾸면 KOS 쓰기 없이 바로 「예약을 바꿨어요」가 뜨고 창이 닫힌다. 귀가희망시각을 바꾸거나 비우면 KOS 예약에도 반영된다(실물 ① ③).
   - **F1**: KOS에서 넣은 14:15 같은 목록 밖 귀가희망시각이 있는 예약은 창을 열면 그 시각이 맨 앞에 골라져 있다. 이 상태로는 무엇을 바꿔도 [변경 저장]이 빈 토스트로 실패한다. 「선택」으로 비우거나 목록 시각으로 바꿔야 저장된다.
   - KOS가 6초 안에 실패하면 오류 토스트가 뜬다. 그런데 통역 · 희망시술은 이미 바뀌어 있다(SPEC대로의 반쪽 상태 — 시각은 그대로, 상세의 통역 줄은 새 값).
2. **끌어 옮기기**: 귀가희망시각 · 통역 · 희망시술은 그대로이고 KOS 귀가희망시각도 유지된다(실물 ②).
3. **예약 등록**: 통역은 늘 「통역 불필요」로 시작한다. 기존 고객을 고르거나 중복 안내에서 [이 고객으로 예약]을 눌러도 바뀌지 않는다. 고른 통역은 KOS 확인으로 방문이 생긴 뒤 상세 「통역」 줄에 보인다.
4. **상세 고객 칸**: 「국적」 줄에는 국적 글자만 있다. 연락처 아래 「SNS」(`카카오톡 · 계정` · 없으면 「미입력」)가 있다. 예약 정보에서는 「유입 경로」 → 귀가희망시각 → 「통역」(없으면 「—」) → 희망시술 순서다. 앱도 같다.
5. **[고객 정보 수정]**: 통역 칸이 없고 SNS 한 줄(종류 + 계정)이 있다. 연락처 · SNS · 생년월일/성별 줄은 반반으로 나뉜다. 계정만 넣고 종류를 「선택」으로 두면 400 토스트가 뜬다. 안 바꾼 SNS는 KOS에 쓰지 않는다. **W2**: KOS SNS 종류가 우리 목록 밖인 고객은 다른 칸만 고쳐도 400이 난다. 종류를 골라야 저장된다.
6. **초진 문진**: 고객이 문진을 여는 중이면 「입력 중 · YYYY.MM.DD HH:MM」이 보이고, 진행 줄에는 「입력 중」이 없다. (W3: 유효한 제출이 있는 고객이면 웹 「제출됨」과 앱 「입력 중」으로 갈릴 수 있다.)
7. **동행 추가 목록**: 국적이 「중국」처럼 한글로 보인다.
8. **배포 순서**: migration 0045 → 서버 → 앱(검수 1 그대로). 0045는 배포 전에 고친 것이라 이미 0045를 올린 DB(로컬 · 격리 말고)가 있으면 down → up을 다시 해야 한다.
