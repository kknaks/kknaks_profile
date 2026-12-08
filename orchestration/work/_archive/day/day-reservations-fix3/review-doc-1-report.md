# 리뷰 리포트 — day-reservations-fix3 / doc (2026-12-08)

- 검수: day reviewer_doc · read-only
- 대상: `mediness-mediness/day-reservations-fix3-spec` 미커밋 diff 8 파일(base `origin/main` `45a2e7e3`) — 007 고침 19 · 006 개정 ㉑ · 000 개정 ⑬ · 003 개정 ㉖ · 008 개정 ⑤ · `20-spec.md` · `10-decision.md` · `log.md`
- 대조: `_RESUME.md` §2(피드백 표 · 「조사 뒤 최종 판단」 · 결정 표) · `research-1-report.md` §0 ~ §15 · `design-1-report.md`(고침 2 포함) · `planner-1-report.md` · 코드 `CENTURION_DAY` `ec663a8b`(`git show` 만) · KOS HAR `2026-12-02-kos-har/예약등록.har`

## 판정: WARN

FAIL 없음. 결정 표의 번호(R1 ~ R3 · B1 · B2 · D1 · D3 ~ D7 · T1 ~ T5 · 최종 판단 ① ~ ③)는 모두 SPEC 문장으로 들어갔고 값도 결정과 같다. D2(안 함)는 「안 함」으로만 적혔다. 문서 사이 이름 · 칸도 맞는다. 다만 **코드 사실 1건이 틀렸고**(W1), **정책 근거가 약한 선택 1건**(W2), **뜻이 둘로 읽히는 문장 2건**(W3 · W4)이 있다. 여기에 **결정에는 없지만 WORK 전에 코디가 사용자에게 한 번 물어야 할 빈칸 1건**(W5 · OQ-D80)이 있다.

### lint

- `python3 scripts/lint-pipeline.py --strict` → **exit 0 · 0 error · 263 warning**
- `products/day/` 범위: **ERROR 0 · WARN 0**(출력에서 `products/day/` 0건)
- 무관: 263 WARN 은 모두 다른 제품(selly · charty 등의 frontmatter · `doc_no` 누락). planner 가 적은 기준판 수와 같다.

## FAIL

없음.

## WARN

### W1. 「지금 코드 이름」이라고 적은 `customer_not_linked` 는 코드에 없다 — 코드 사실 오류

- 자리: `spec-007-reservation-detail.md:593`(API 「고객 정보 저장」 409 `customer_not_linked` — 「지금 코드 이름」) · `:1199`(케이스 매트릭스)
- 근거: `ec663a8b` 의 `backend/day` 전체에서 `customer_not_linked` 를 grep 하면 0건이다. 가장 가까운 경로인 고객 차트 편집 `services/customer_profile.py` `save()` 는 같은 경우(`connection.vendor != KOS or customer.is_provisional` · `external_ids` 없음)에 `ProfileRejected("연결된 고객 정보를 확인할 수 없어요.", 409)` 를 던진다. 코드 이름은 없다. 비슷한 이름으로는 ext 쪽 `reservation_not_linked`(`routers/api/ext_write_contract.py:41`)만 있다.
- 고칠 방향: 「지금 코드 이름」을 지우고 「이름 제안」으로 적는다. 아니면 고객 차트 편집과 같은 409(코드 이름 없음 · 같은 글자)를 따른다고 적는다. 「새로 지음」과 「있는 것」을 섞어 쓰지 않는다.

### W2. D5 — 연결 없는 병원에서 KOS 칸을 고치면 503. 같은 경로인 고객 차트 편집은 DAY 에 바로 저장한다

- 자리: `spec-007-reservation-detail.md:593`(503 `kos_unavailable`(연결 없는 병원 · KOS 칸 — §2.2.0)) · `:1200`(케이스)
- 근거: SPEC 은 D5 KOS 쓰기를 「기존 `customer_personal.py` · 고객 차트 「기본 정보」 편집과 같은 경로 · 같은 한도」로 정했다(`:1018-1024` · research §8 · §13-12 「고객 차트 편집과 같은 조건」). 그런데 그 고객 차트 편집 `customer_profile.save()` 는 `connection is None` 이면 `apply_profile` 로 DAY 에 바로 저장하고 `CONFIRMED` 를 돌려준다(503 아님). 503 의 근거는 spec-000 §2.2.0 「예약 상세 쓰기 = 503」이다. 하지만 D5 는 SPEC 스스로 「방문 쓰기가 아닌 고객 단위 쓰기」(Rule 19)로 정한 것이라 그 줄에 들어가는지가 분명하지 않다. 결정 · research 어디에도 이 갈래는 없다.
- 고칠 방향: 어느 쪽이든 근거 한 줄을 적는다. (가) 고객 차트 편집과 같게 「연결 없음 = DAY 만 · 바로 confirmed」 (나) §2.2.0 「예약 상세 쓰기」에 D5 를 넣는다고 명시하고 503. 정하기 어려우면 OQ 로 내린다. 리뷰어 의견: 「같은 경로」를 내세운 이상 (가)가 덜 놀랍다.

### W3. 008 · 000 — 대행사 요청의 「표에 없는 통역 코드 = 고객 통역 비움」이 기존 값을 지우는 뜻으로 읽힌다. 바로 옆 OQ-Q44(null 일 때 지울지)와 어긋난다

- 자리: `spec-008-reservation-request.md:55` ②(「없는 코드 `zh-Hant` · `th` · `vi` = 고객 통역 비움」) · `:1110` Rule 15(「없는 코드 = 비움」) · `spec-000-data-model.md:3051` OQ-13-3(「고객 FK 는 비운다」) · `spec-008:1190` OQ-Q44
- 근거: research §13-8 추천은 「표에 없는 코드가 오면 고객 FK 는 비운다(T5 「추정 채움 안 함」과 같은 원칙)」이다. 뜻은 「추정해 채우지 않는다」다. 지금 문장은 「고객 FK 를 null 로 쓴다」로도 읽힌다. 그렇게 읽으면 고객에게 이미 `ja` 가 있어도 요청이 `th` 면 지워진다. 반면 요청이 null 일 때 지울지는 OQ-Q44 로 열어 두었다. 「모르는 코드 = 지움 / null = 미정」은 앞뒤가 맞지 않는다.
- 고칠 방향: 「표에 없는 코드 = 복사하지 않음(고객 값 그대로)」인지 「null 로 씀」인지 한 말로 적는다. 결정이 없으면 OQ-Q44 에 같이 넣는다(아래 OQ 의견 참고).

### W4. R3 — 기존 고객의 통역을 「[예약 등록] 요청 안에서 바로 저장」할 때, 요청이 400 · 409 로 끝나도 저장하는지가 빈칸

- 자리: `spec-007-reservation-detail.md:982`(「기존 고객 = [예약 등록] 요청 안에서 바로 DAY 저장(예약 성패와 무관)」) · 케이스 `:1186` 언저리(W3 `failed` 만 적힘)
- 근거: research §13-3 은 「예약 실패와 무관」(= KOS 결과와 무관)만 말한다. 같은 요청이 서버 검사에서 409 `reservation_overlap` · 409 `reservation_past_date` · 400 으로 큐에 안 들어갈 때 통역도 버리는지는 SPEC 에 없다. 이대로면 워커가 추측으로 메운다.
- 고칠 방향: 「서버 검사를 통과해 쓰기 큐에 넣을 때 같은 트랜잭션으로 저장 · 400 / 409 = 저장 안 함」처럼 한 줄과 케이스 한 행을 더한다. 리뷰어 의견이며, 다른 쪽을 골라도 된다. 한쪽으로만 정하면 된다.

### W5. OQ-D80 — 새로 받는 희망시술 · 귀가희망시각을 DAY 직원이 볼 곳이 한 군데도 없다(WORK 전 사용자 확인 권장)

- 자리: `spec-007-reservation-detail.md:986` · `:1329` OQ-D80 · `:617`(앱 JSON 「싣지 않음」)
- 근거: `ec663a8b` 에서 `desired_discharge_at` 을 읽는 곳은 ext 상세(`services/ext_detail.py:137`)뿐이다. 웹 · 앱 화면에는 없다. 희망시술 `desired_procedure_note` 는 새 칸이라 보여 주는 곳이 아예 없다. research §13-4 추천값(사용자 「응」)의 이유는 「같은 값이 상세에 보이게」였다. 그런데 승인 시안 D1 ~ D7 「예약 정보」에는 이 줄이 없다. 이대로 구현하면 등록 창에서 쓴 희망시술은 DAY 안에서 다시 볼 수 없다. 귀가희망시각은 KOS 에서만 보인다.
- 고칠 방향: SPEC 이 줄을 짓는 것은 발명이니 SPEC 은 지금처럼 OQ 로 둔다. 다만 OQ-D80 은 「비차단 · 나중」이 아니라 **WORK 전에 코디가 사용자에게 물을 것**으로 올린다(아래 OQ 의견).

### 참고(낮음 · 고쳐도 되고 안 고쳐도 됨)

- `spec-007-reservation-detail.md:176` RB-06 오른쪽 칸에 「지정 의사(D10 뒤집음 · D17)」가 남아 있다. 왼쪽 칸은 「지정원장」으로 바꿨다. 결정 출처 표기라 해롭지는 않지만 한 줄에 두 이름이 섞여 있다.
- `spec-006-reservation-board.md:917` OQ-R50 근거 파일 이름 `상담대기2.har`: HAR 폴더에 `상담대기2.har` · `상담대기_2.har` 가 둘 다 있다. research 도 `상담대기2.har` 를 썼으니 맞다. 다만 `_2` 와 헷갈리지 않게 경로를 한 번 확인할 것.
- `spec-007-reservation-detail.md:1252` Rule 20 「서버 한 곳」과 같은 줄 「앱 진행 줄만 ISO 를 같은 꼴로 그림」은 예외를 품고 있다(지금 코드 `display_flows.dart:87-88` 그대로라 사실은 맞다). 서버가 앱 JSON 에도 `openedClock` 류 글자를 실으면 예외가 없어지지만, 그건 구현 선택이다.

## 확인한 것 — 맞음

### 1. 누락 · 어긋남(_RESUME §2 대조)

| # | 결정 | SPEC | 판정 |
|---|---|---|---|
| R1 | 시작 시각만 · 그룹 간격 · 지난 시각 보임 | 007 §3 R1 · U-1 · RB-06(「HH:MM」) · 간격 · 지난 시각 = 지금 그대로(research §14-3) | 같음 |
| R2 | 「지정원장」 | 007 R2 · D3 표 · RB-06 · U-1 | 같음 |
| R3 | 세 칸 · 순서 · 귀가희망시각 = 시각만 · 예약 단위 · 통역 = T 표 · KOS 안 보냄(귀가희망시각만 최종 판단 ①로 보냄) | 007 R3(순서 그대로 · 표 · W3) · 000 ⑬ ③ ④ · 매핑 표 | 같음 |
| B1 | 오늘 지난 시간 [+] · 배경만 다름 · 지난 날짜 = 그대로(최종 판단 ③) | 006 ㉑ ① ~ ⑤ · U-3 · U-10 · 케이스 · OQ-R51 · 007 달력 그대로 | 같음 |
| B2 | 같은 상자 안 「‹ 동행 추가」 + 목록 · 없으면 「같은 시간 예약 없음」 | 007 B2 · U-11 · RC-01 · 006 RV-47 | 같음 |
| D1 | 예약 상태에서만 바닥 셀렉터 뺌 · 접수부터 그대로 | 007 D1 · U-5 · 경계 표(오늘 · 앞날 둘 다) | 같음 |
| D2 | 안 함 | 007 머리 · §3 머리 · D1 끝 · 10-decision 「D2 안 함」 — 바꾼 계약 없음 | 같음(들어가지 않음) |
| D3 | 쓰는 곳 전부(웹 · 앱 · /agency) · 이전 방문 카드 | 007 R2 · D3 표(값 단추 title · 알림 포함) · 003 ㉖ ④ · 008 ⑤ ① · 이전 방문 카드 = 없음(research §14-6) · 「담당의」 그대로(research §13-19) | 같음 |
| D4 | 버튼 자리 · 문진 QR 조건(작성 필요 · 6개월 경과 · 재진) | 007 D4 · U-3 · RD-02 · 003 ㉖ ② — 조건 그대로(research §14-7) | 같음 |
| D5 | 이름 옆 · 그 자리 · 고칠 칸 4 · 안 고칠 칸 3 · 크기 안 변함 · 모든 상태 · `customer_personal.py` · 통역은 빼고 | 007 D5 표 · 28px(시안 고침 2 #1 · measure D1 = D2) · Rule 19 · 000 §2.2.6 행 | 같음(W1 · W2 는 오류 갈래 세부) |
| D6 | 늘 날짜 + 시각 · 입력 중도 · 웹 · 앱 | 007 D6 · F4 표 · OQ-D48 닫음 · 앱 JSON 짝 · 003 ㉖ ③ | 같음 |
| D7 | 저장된 통역 값 · 추정 없앰 | 007 D7 · Rule 17 · 003 ㉖ ① | 같음 |
| T1 ~ T5 | 표(코드 · 이름 · 순서 · 4행) · 고객 FK · KOS 안 보냄 · 대행사 코드 · 「미국 / 영어」 · 입력 2곳 · 기존 = 빈 값 | 000 ⑬ ① ② · `interpreter_language` 표 · 007 D7 · T4 · 008 ⑤ ② | 같음 |
| 최종 판단 ① ② ③ | | 007 W3 · R3 표 · 000 ④ · 매핑 표 / 007 D5 · D7 · Rule 17 · 000 `customer.language` 줄 / 006 ㉑ · OQ-R51 | 같음 |

### 2. 발명

- 화면 글자: 새 글자(「지정원장」 · 「지정원장 바꾸기」 · 「지정원장 · {값}」 · 「통역 불필요」 · 「선택」 · 「‹ 동행 추가」 · 「날짜 / 지점 / 특이사항」 · 「제출됨 · YYYY.MM.DD HH:MM」 · 「고객 정보 수정」 · [취소] · [저장])는 모두 결정 표 · 시안 · 지금 코드에서 왔다. 「지정원장 바꾸기」 · 알림은 D3 「이 말 쓰는 곳 전부」를 그대로 펼친 것이다. 시안에 없는 글자(오류 글자 · 통역만 바뀐 알림)는 비워 두었다.
- 새 칸 · 경로 · 키(`interpreter_language` · `interpreter_language_code` · `desired_procedure_note` · `past_spans` · `pastSpans` · `interpreterLanguage{code, name}` · `discharge_at` · `desired_procedure` · D5 두 경로)는 모두 「이름 제안」으로 표시했다. `customer_not_linked` 만 「지금 코드 이름」으로 잘못 붙었다(W1).
- KOS 경로 · 키: `desiredDischargeDateTimeUtc`(`예약등록.har` `reserve` 200 · 최상위 키 · ISO `…T11:00:00.000Z` 꼴 — 직접 확인) · `update-visitor-personal-information`(research §8 · 기존 코드) 밖의 KOS 경로는 없다. 공개(open) 경로도 없다.

### 3. 코드 사실(`ec663a8b` 직접 확인)

| SPEC 이 적은 것 | 코드 | 판정 |
|---|---|---|
| `BANNED_TOP` = `doctor` · `counselor` · `desiredDischargeDateTimeUtc`(`writes.py:109`) · `reserve` 만 풂 = `counselor` 와 같은 방식 | `writes.py:109` · `write_open` RESERVE `BANNED_TOP - {"counselor"}`(`:143`) · UPDATE_RESERVATION 은 전체 막음(`:163`) | 맞음 — W4 는 그대로 막힌다는 문장도 맞음 |
| `visit.desired_discharge_at` ← `reservation.desiredDischargeDateTimeUtc`(`mapper.py:595`) | `mapper.py:595` | 맞음 |
| `customer_personal.queue()` 가 `profile` + `passport` 를 한 호출 · 한 큐 행 · 순서 키 기본 `customer:{id}` | `customer_personal.py:42-85` — 한 `outbox.enqueue` · `order_key or outbox.customer_key(...)` | 맞음 |
| `customer.language` ≠ 통역(고객 차트 「고객 언어」 · `zh-CN` · `zh-yue`) | `customer_profile.py:49-67` `LANGUAGES` | 맞음 |
| 권한 `reservation.detail` edit = 고객 차트 편집과 같음 | `customer_profile.save()` → `DETAIL_KEY` = `"reservation.detail"`(`policies/permissions.py:20`) | 맞음 |
| 한도 `customer_profile.py:36-48` | `LIMITS` | 맞음 |
| `gray_spans` = 운영 전 · 쉬는 시간 · 꺼진 요일 · 휴무 · 지난 시간 `_merge` · 지난 날 = 운영 끝까지 · 오늘 = `_slot_floor`(30분 칸 시작) | `policies/reservations.py:129-161` · `_slot_floor` | 맞음 |
| `time_gray_spans` 따로 | `:173-194` | 맞음 |
| 앱 JSON 열 `graySpans` · `axis.timeGraySpans` | `schemas/reservations.py:34` · `:181` · `:189` | 맞음 — 새 `pastSpans` 는 이름 제안 |
| 에이전시 `agency_day.py:92` 가 지난 시각을 따로 뺌 | `if start <= now or any(... gray)` | 맞음 — `gray_spans` 를 닫힘만으로 바꿔도 지난 시각은 빠짐 |
| R1 `label` = `services/reservation_detail.py:324` | `f"{s:%H:%M} - {e:%H:%M}"` | 맞음 |
| D6 `questionnaire_reads.py:74` `%H:%M` · `displays.py:572-573` `openedClock` · `closedClock` · `dotted()` `%Y.%m.%d` | 맞음 | 맞음 |
| `_link_visit` `reservation_request_settle.py:66-80` | 맞음(확인 뒤 `visit_id` 붙임 · 사본 없으면 다음 회차) | 맞음 |
| `agency_text.py:100` 「지정 원장」 | 맞음 | 맞음 |
| `reservations_ctx_companions.html:9` 「같은 시간 예약 없음」 | 맞음 | 맞음 |
| 409 `customer_not_linked` 「지금 코드 이름」 | **없음** | **W1** |
| 연결 없는 병원 = 503 | 고객 차트 편집은 DAY 바로 저장 | **W2** |

### 4. 문서 사이 정합

- 007 ↔ 000: `interpreter_language`(code · name · sort_order · 4행) · `customer.interpreter_language_code` · `visit.desired_procedure_note` · `desired_discharge_at` 쓰기 방향 · §2.2.6 D5 행(한 행 · `customer:{id}`) · 「보냄 / 안 보냄」 표 = 007 R3 · D5 표와 같다.
- 007 ↔ 006: R1 글자 · [+]로 연 시각 = 처음 값 · 툴팁 그대로 · B2 RV-47 가리킴 · 지난 날짜 그대로(달력 · D46) — 서로 같다.
- 006 ↔ 003: `past_spans` ↔ `pastSpans` · 열 `graySpans` = 닫힘만 · 앱 [+] 없음 그대로 · 색 = OQ-A96 — 같다.
- 007 ↔ 003(앱 JSON 짝): `customer.interpreterLanguage{code, name} | null` · `questionnaire.time` 값 꼴만 · 진행 줄 = 앱이 ISO → KST · `actions` 그대로 · 「지정원장」 글자 · R3 · D5 안 실음 — 같다.
- 007 ↔ 008: 「지정원장」(/agency) · 확정 복사(Rule 15 = 007 T4 가리킴) · 웹 상세 「국적/통역」이 그 값을 보임 — 같다(W3 은 008 · 000 안의 낱말 문제).
- `10-decision.md` 「새 escalation 없음 · DAY-ESC-001 범위 안 넓힘」 · `20-spec.md` 두 줄 · `log.md` 한 행 — 결정과 같다.

### 5. B1 지난 시간 면 끝(planner 「검수 때 확인 권장」 2)

승인 시안 B1 은 12:10 에 12:30 까지 칠했다. planner 는 지금 규칙(`_slot_floor` → 12:00 · 개정 ⑰)을 그대로 두었다. design-1 12번은 「지금 서버 규칙 그대로」라고 적었고, 시안 「기존」 캡처도 같은 12:30 이었다. 따라서 시안의 12:30 은 계약을 바꾸려는 뜻이 아니라 가짜 값의 차이로 본다. 판단: **SPEC 이 맞다**(결정 표에 끝 규칙을 바꾸는 줄이 없음). 코디가 사용자에게 한 줄로 알리면 충분하다.

### 6. 케이스 매트릭스 · OQ 목록

- 케이스: 007 +27행 · 006 +5행. 결정 번호마다 기본 · 경계 · 오류 행이 있다. 빠진 것은 W4(기존 고객 통역 + 400 / 409) 한 칸이다.
- OQ: 007 D77 ~ D85 · 006 R50 ~ R52 · 003 A96 · A97 · 008 Q44 · 000 13-1 ~ 13-3. 결정 · 시안 · research 추천값으로 이미 닫힌 것을 다시 연 곳은 없다. OQ-D48 은 D6 으로 닫혔다. 닫을 수 있는 것은 아래 의견에 적었다.

## OQ 의견

| OQ | 의견 | 이유 |
|---|---|---|
| **OQ-D80** 상세에 희망시술 · 귀가희망시각 줄 | **열어 두되 WORK 전에 사용자에게 묻기(코디)** | research §13-4 추천(사용자 「응」)의 이유가 「상세에 보이게」였지만 승인 시안에는 줄이 없다. 지금 웹 · 앱 어디에도 이 두 값을 보여 주는 곳이 없다(`desired_discharge_at` = ext 만). SPEC 이 자리 · 글자를 지으면 발명이다. 시안 한 장면(예: 「예약 정보」 유입채널 아래 두 줄)을 더 받거나, 「이번엔 저장만」을 사용자가 정해야 닫힌다. 비차단으로 미루면 구현 뒤 「쓴 게 안 보인다」 피드백이 거의 확실하다 |
| **D83** 내국인 이름 고치기 | **열어 둠(비차단)** | 결정 D5 의 고칠 칸은 「성명(여권)」이고, 이 줄은 외국인만 있다(U-3). 시안에도 내국인 수정 장면이 없다. 이름 줄 자체를 인풋으로 바꾸는 꼴은 결정에도 시안에도 없어 SPEC 으로 닫을 수 없다. 고객 차트 「기본 정보」 편집(본명)에 이미 입구가 있으니 급하지 않다 — OQ 「지금」 칸에 「내국인 이름 = 고객 차트 편집」을 한 줄 적으면 좋다 |
| **OQ-Q44** 확정 복사 때 null · 빈 희망시술 | **열어 두되 W3 과 함께 한 규칙으로** | T5 · research §13-8 의 원칙은 「추정 채움 안 함」이다. 「지우기」에 대한 결정은 없다. 추천 후보: 「요청 값이 있을 때만 덮고, null · 표 밖 코드 · 빈 글 = 건드리지 않음」. 이 한 규칙이면 W3 과 Q44 가 같이 닫힌다. 다만 결정이 아니므로 코디 확인 뒤 닫는다 |
| **OQ-R50** KOS 몇 시간 전 `reserve` | **열어 둠 — 완료 조건 그대로** | 근거는 「같은 날 5분 전」 200 2건뿐이다(research §3 · §15). 문서로 닫을 수 없고 실물 확인이 필요하다. Delivery 완료 조건에 넣은 것이 맞다 |
| **D85** KOS 데모 실물 확인 | **열어 둠 — 완료 조건 그대로** | ① `desiredDischargeDateTimeUtc` HAR 1건(직접 확인: 최상위 키 · ISO `.000Z` 꼴 · 200) ② `BANNED_TOP` 에 넣은 이유는 주석 · 커밋에 없다(`writes.py:108` 주석은 `doctor` 만 설명) ③ `profile` + `passport` 한 행은 코드로는 한 요청이지만, 두 칸 묶음 실물은 없다. 셋 다 문서로 닫을 수 없다 |
| OQ-D84 「‹」 머리 누름 | 닫을 수도 있음(코디 판단) | 시안은 이것을 `day-menu__row` 단추로 그렸다(design-1 4 · `data-day-res-ctx-back`). 「‹」는 흔히 돌아가기를 뜻한다. 다만 design-1 이 「동작은 결정표에 없음」이라고 적었으니 planner 가 연 채로 둔 것도 틀리지 않다 |

## 직원이 실물에서 만날 자리

- 등록 창에서 쓴 희망시술 · 귀가희망시각이 예약 상세에서 안 보인다(W5 · OQ-D80).
- 대행사 요청이 「태국어」(표 밖)이면, 문장을 「지움」으로 읽고 구현했을 때 고객에게 있던 통역 값이 사라질 수 있다(W3).
- 오늘 지난 시각으로 예약을 넣었는데 KOS 가 거절하면 실패 토스트만 뜬다(OQ-R50 — 완료 조건 확인 전).
- 국적을 KR ↔ 외국으로 고치면 신분증 체크 ↔ [여권 스캔] · 성명(여권) 줄이 바뀐다. 신분확인 「O」는 그대로 남는다(SPEC 에 적힘 · 의도된 동작).
- 지난 시간 면 끝은 12:10 에 12:00 이다(시안 캡처 12:30 과 다름 — §5).

## 참고(기존 부채)

- 무관 lint WARN 263(다른 제품) — 이번 범위 밖.
