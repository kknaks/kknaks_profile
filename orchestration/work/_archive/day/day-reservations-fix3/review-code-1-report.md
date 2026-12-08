# 리뷰 리포트 — day-reservations-fix3 / code 1 (2026-12-08)

대상: 워크트리 `kknaksss/day-reservations-fix3`(base `origin/dev` `d855df18`)의 커밋하지 않은 변경. 추적 파일 53개(+1026 / −214)와 새 파일 8개.
대조 기준: Delivery #340 · #341 · #342 본문, `code-1-instructions.md` §2, `code-1-contract-view.md`, SPEC draft #981(spec-007 고침 19), 시안 `design/*-after.html`, `_RESUME.md` §2, `research-1-report.md`.

## 판정: FAIL

FAIL은 3건이다. 그중 2건은 D5 [고객 정보 수정]과 RB-11에서 값을 조용히 덮어쓰는 문제다. 나머지 1건은 구조 검사 실패로, `check.sh`를 통과하지 못한다. 그 밖의 계약 이름 · migration · B · D1/D3/D4/D6/D7 · 앱은 SPEC과 같다.

## 실행한 명령과 수치

| 명령 | 결과 |
|---|---|
| `./scripts/test.sh -q` (바꾼 테스트와 새 테스트 16파일: fix3_detail · fix3_flow · fix3_screen · interpreter_language_migration · alembic · agency/screen_copy · outbox_reservation_rules · reservation_writes_plan · column_snapshot · models · care_rules · reservation_rules · book/detail/loop2 screen) | **266 passed** (73초 · 일회용 격리 PG/Redis, 무작위 포트 · 사용자 스택은 건드리지 않음) |
| `./scripts/test.sh --pure -q backend/tests/architecture` | **394 passed / 1 failed** — `test_role_structure::test_owned_sources_and_jinja_follow_structure_rules` (F3) |
| `flutter analyze` (fvm 3.44.8) | No issues found |
| `flutter test` reservation_model · reservation_ui · reservation_table · scan_fix | **49 passed** |
| KOS 실물 | 다시 하지 않음. backend 리포트 기록(A · B · C 모두 2xx이고 다시 읽은 값이 일치)을 인용 |

## FAIL

### F1. D5 저장이 바꾸지 않은 칸을 KOS에 씀 — 「바뀐 칸만」이 실제 form에서는 깨짐 (조용히 통과)
- 자리: `backend/day/templates/partials/reservations_detail.html:56`(`f_select`) · `:157-159`(dial · gender · nationality를 늘 보냄) · `backend/day/services/reservation_customer.py:59-69` · `:85-96`
- 근거: SPEC-007 API 「고객 정보 저장」은 「서버가 지금 사본과 견줘 **바뀐 칸만** 씀」이라고 정한다. 「통역만 바뀜 = DAY 저장 끝」도 같은 줄에 있다.
- 실패하는 경우:
  1. **국가번호**: KOS 사본의 `phone_country_code`는 KOS 원값 그대로 들어온다(`emr/kos/mapper.py:318`). 응답 고정본도 `"+82"` 꼴이다(`tests/day/emr/fixtures/kos_questionnaire_submit_legacy.json:7`). 그런데 서버는 `normalize_phone()` 결과 `("82", …)`를 원값 `"+82"`와 그대로 비교한다(`reservation_customer.py:68`). 그래서 직원이 **통역만** 바꿔 저장해도 `profile` 연락처 쓰기 큐가 1행 생기고, KOS에 쓰기가 나가며, [고객 정보 수정]이 반영 대기로 잠긴다. 고객 차트 편집(`customer_profile.py:139`)은 원값끼리 먼저 비교하므로 이 문제가 없다.
  2. **목록 밖 값**: `<select>`의 option은 `DIALS` · `NATIONS` 10개뿐이다(`policies/reservation_detail.py:20-43`). 현재 값이 목록에 없거나(태국 · 베트남 · +66 등) 비어 있으면 브라우저가 첫 option을 고른다. 그 결과 국적은 대한민국(KR), 국가번호는 82, 성별이 없던 고객은 여성(FEMALE)으로 KOS `passport` · `profile`에 쓰인다. **실제 고객 개인정보가 바뀐다.**
- 시험이 이를 못 잡은 이유: `test_reservation_fix3_flow.py:216` · `:232` · `:289`가 `{"interpreter_language": "en"}` 같은 부분 dict로 서비스를 부른다. 화면 form이 보내는 「6칸 전부 · 값 그대로」 경우는 시험하지 않았다.
- 고칠 층: backend(비교는 정규화한 값끼리 · 지금 값이 목록 밖이면 그 칸을 패치하지 않음)와 frontend(지금 값이 목록 밖이거나 null이면 그 값 또는 빈 option을 넣어 선택). 시험에는 「화면 form 그대로 + 아무것도 안 바꿈 → 큐 0 · KOS 0」과 「+82 · 목록 밖 국적 · 성별 null」을 더한다.

### F2. RB-11 [이 고객으로 예약]이 저장된 통역을 「통역 불필요」로 지움 (조용히 통과)
- 자리: `backend/day/static/day.js:4616-4622`(dup pick이 `resBookInterp`를 부르지 않음) · `:4320`(새 고객 모드 = 빈 값으로 초기화) · `backend/day/services/reservation_book.py:243` · `:315`
- 근거: Issue #340 R3 「처음 값 = 고른 고객 지금 통역」과 A4 「RB-11 = 기존 고객 규칙(바로)」.
- 실패하는 경우: 직원이 새 고객으로 입력한다. 중복 안내에서 [이 고객으로 예약]을 누르는데, 그 고객의 DAY 사본에는 통역 `en`이 있다. 이때 통역 콤보는 새 고객 모드의 「통역 불필요」로 남아 있다. 서버는 `existing = local`에 `interpreter_language_code = None`을 저장하고, 저장된 통역이 사라진다. 서버 dup 카드(`reservation_book.py:251` `customer_card(local)`)에는 `interpreter_language`가 들어 있지만 화면이 그 값을 쓰지 않는다.
- 고칠 층: frontend(dup pick 때 카드의 통역 값으로 `resBookInterp`)가 기본이다. 필요하면 backend도 고친다(RB-11에서 form에 그 칸이 없으면 덮지 않음).

### F3. 구조 검사 실패 — 활성 Python 파일이 700줄을 넘음 (`check.sh` 불통과)
- `backend/day/routers/reservation_detail.py` = **701줄**. frontend D5 라우터에 코디가 `ProfileRejected` 처리를 더하면서 넘었다. frontend 리포트에는 이 실패가 없다.
- `backend/tests/architecture/test_screen_copy.py` = **701줄**.
- 근거: `AGENTS.md` 「활성 Python 파일은 700줄 이하로 나눈다」 · `scripts/devtools/architecture.py:43`. 실행 결과는 `test_role_structure::test_owned_sources_and_jinja_follow_structure_rules` FAILED이고, 두 파일이 모두 메시지에 나온다.
- 고칠 층: frontend(라우터를 책임별로 나눔. 예: 고객 정보 수정 GET/PUT을 `routers/reservation_customer.py`로) · 시험(`test_screen_copy.py`의 근거 표를 나누거나 줄임). 기준선 추가나 파일 제외로 통과시키는 것은 금지다.

## WARN

| # | 자리 | 내용 | 근거 | 층 |
|---|---|---|---|---|
| W1 | `backend/day/policies/reservation_detail.py:143` · `reservations_detail.html:143` | 반영 대기 중이면 [고객 정보 수정] 단추가 **사라진다**(`customer_edit=False` → 그리지 않음). SPEC은 「모든 단계 · 날짜에서 보인다」이고, 반영 대기는 409 `conflict`로 정했다. 다른 쓰기의 결과 전 잠금은 disabled다. 사라짐과 잠김 중 무엇이 맞는지 사람이 확인해야 한다 | SPEC-007 :447 · :596 | backend · frontend |
| W2 | `backend/day/static/day.js:3040-3060`(`resSnapshot` · `resRestore`) | 수정 칸을 연 동안 그 방문의 SSE(동기화 · 다른 직원 쓰기 · 띄우기 진행)가 오면 상세를 다시 받는다. 그러면 보기 모드로 돌아가고 **입력한 값이 사라진다**. 고객 form 칸은 `data-day-res-val`이 아니라서 되살릴 대상에 없다 | D5 「그 자리 수정」 · B16 패턴 | frontend |
| W3 | `backend/day/services/reservation_request_settle.py:99` | 008 [예약 생성] 확정 순간 `thread.visit_id`가 비어 있으면 희망시술 복사를 건너뛴다. 확정 처리는 한 번뿐이라 다시 시도하지 않는다. backend도 「드묾」으로 보고했다. 남은 경로가 없어 조용히 잃는다 | 008 개정 ⑤ ② | backend |
| W4 | `backend/day/services/reservation_book_attach.py:84-101` | 확인 처리(`settle()`)마다 `event_log`를 `hospital_id · type · occurred_at ≥ now-2d` 조건으로 읽는다. 이 조건에 맞는 인덱스가 없다(`models/task.py:283-298`). 같은 꼴(`write_settle.py:81`)이 이미 있어 새 부채는 아니지만, #337 「DB 부담 줄이기」 방향과 맞는지 볼 것. 2일 창이 지난 unknown은 희망시술 · 새 고객 통역이 붙지 않는다(backend 보고 5) | backend-reliability | backend |
| W5 | `.agents/skills/verify-day-web/features/reservations.md` | RV-06만 고쳤다. **D5 [고객 정보 수정]**(새 기능) · **B1 오늘 지난 시간 [+]**(RV-08 「접수 가능한 날짜」 문장) · R3 등록 창 새 칸 · D6 날짜 꼴(RV-11)이 기능 지도에 없다 | AGENTS 「웹 실행 검증 · 기능 지도」 | frontend |
| W6 | 시험 | A5 「동기화 회차가 새 칸을 지우지 않음」을 직접 시험하는 곳이 없다. 구조상으로는 맞다: `sync_persistence.py:34`가 명시한 칸만 upsert하고, `sync_schedule_customers.py:94`는 name만 바꾼다. Issue 완료 조건은 시험을 요구한다 | #340 A5 | backend |
| W7 | `reservations_book.html` 귀가희망시각 콤보 | 한 번 고르면 「선택」(빈 값)으로 되돌릴 option이 없다. 그룹을 바꿔야만 비워진다. 시안 A1과는 같다. Issue R3의 「빈 값 「선택」」을 option으로 읽을지 사람이 확인해야 한다. 바꾸기 모드에서 값이 없을 때 읽기 전용 글자가 「선택」으로 보이는 것도 함께 본다 | #340 R3 · 시안 A1 | frontend(결정 뒤) |
| W8 | `backend/day/services/reservation_book.py:315` | 기존 고객의 통역은 form에 `interpreter_language` 키가 없어도 None으로 덮인다(`form.get` → None). 지금 화면은 늘 보내므로 동작은 맞다. 다른 호출자가 생기면 W3(「값 있을 때만」)과 충돌할 수 있다 | 보충 W4 | backend |
| W9 | `scripts/frontend/tests/fixtures/reservations-page.html` | frontend가 allowed_paths 밖의 생성물을 다시 썼다(`DAY_UPDATE_FIXTURES=1` · 손으로 고치지 않음). 우클릭 마크업이 바뀌어 필요한 변경이고, 코디가 확인할 일이다 | 지시서 §1 층 나눔 | 코디 |

## 대조 — 같음 (PASS 항목)

- **계약 이름**(§2 · contract-view): form `discharge_at` · `desired_procedure` · `interpreter_language`(`routers/reservation_detail.py` BOOK_FIELDS) · 보기 값 `book.interpreter_languages / interpreter_language / discharge_at / desired_procedure` · `customer.interpreter_language` · `detail.customer.interpreter_language{code,name}` · `reservation.desired_discharge_at / desired_procedure_note` · `editable.customer_edit` · `customer_form{…}` · 웹 `past_spans` / 앱 `pastSpans` · 앱 JSON `interpreterLanguage` · `desiredDischargeAt` · `desiredProcedureNote` · `questionnaire.time` = `YYYY.MM.DD HH:MM`. 웹 · backend · 앱이 모두 일치한다. 앱 모델은 snake와 camel을 둘 다 읽는다.
- **migration 0045**(`20261208_0045_interpreter_language.py`): `down_revision = 0044_prescriptions_checked` · head 테스트 통과 · 표(code varchar16 PK · name · sort_order · created/updated) · 시드 4행 en/ja/zh/yue 순서 · `customer.interpreter_language_code` FK · NULL(기존 행 NULL — T5) · `visit.desired_procedure_note` text NULL · downgrade는 역순(칸 → FK → 칸 → 표). 「표 밖 코드 FK 거절」 시험이 있다.
- **W2**: 연결 없는 병원은 DAY에 바로 저장한다(`reservation_customer.py:137-142`). **W3**: 008 복사는 값이 있을 때만 하고, 표 밖 코드 · 빈 글 · null은 건드리지 않는다(`reservation_request_settle.py:87-107`). 취소 확정에서는 복사하지 않는다. **W4**: 기존 고객의 통역은 `queue_writes` 뒤 같은 트랜잭션에서 저장한다. 400 · 409(겹침 · 이중 제출 · 지난 날짜)는 그 전에 던지므로 저장되지 않는다(`reservation_book.py:213-216` · `:313-315`).
- **BANNED_TOP**: `write_open` reserve에서만 `DISCHARGE`를 뺀다(`emr/kos/writes.py:145-147`). `update-reservation`은 그대로 막는다(시험 있음). 확인 조건 `discharge`가 `reservation_met`에 있다(`outbox_rules.py:357`).
- **통역 ≠ `customer.language`**: 새 칸만 쓴다. `customer.language`나 `customer_profile.LANGUAGES`를 건드린 곳은 없다. KOS 고객 카드는 `interpreter_language: None`이다.
- **D1**: `consult_pick = … stage == "reception"` · 템플릿 `picks … and s != "reserved"`. 접수부터는 그대로다. [접수]는 고른 값을 싣지 않는다(hx-include 없음). 앞날 바닥이 비는 것 = OQ-D82(사람 확인).
- **B1**: `closed_spans`(지난 날짜 = 운영 끝까지 회색 그대로) · `past_spans`(오늘만 · `_slot_floor` · 닫힘 뺌) · 에이전시는 합친 `gray_spans` 그대로(`agency_day.py:81`) · `time_gray_spans`는 바뀌지 않음 · 웹 `.day-res-past` = `--ms-gray-200` · [+]와 빈 칸 누르기는 지난 시간 면 위에서도 됨 · 옮기기 놓기는 지난 시간 면 막음(`day.js:4109` `past=true`).
- **B2**: 같은 상자 안 「‹ 동행 추가」 + 구분선 + 후보 조각 · 머리 누르면 세 줄 메뉴로(`day.js:4502`) · 호버로 여는 것과 `.day-res-ctx__sub` CSS를 뺐다.
- **D3 표면 전수**: 화면 글자 「의사 지정」 · 「지정 의사」 · 「지정 원장」(/agency)이 웹 · 앱 · /agency에서 0건이다. 남은 곳은 코드 주석과 docstring뿐(`policies/reservation_detail.py:4` · `permissions.py:19` · `day.js:5091` 등 — 화면 밖이라 부채로만 본다). 「담당의」는 범위 밖이라 그대로다.
- **D7 「통역필요」 추정**: 웹(`reservations_detail.html:165-167`)과 앱(`reservation_detail.dart:324-327`)에서 모두 없앴다. 앱 `resInterpreterNeeded`도 지웠다. 남은 「통역 필요」는 대행사 요청 글자(`agency_text.py:69` · `reservation_request_reads.py:92`)로, 저장된 값을 근거로 하므로 대상이 아니다.
- **D6**: `questionnaire_reads.py:75` · `displays.py:_clock` · 앱 `dottedHm`이 모두 `YYYY.MM.DD HH:MM`이다. 앱 태블릿 시트의 「오늘 이미 제출함 · HH:MM」은 ISO 값에서 시각만 쓴다(app 보고 2).
- **D4**: 웹 `qr_button` · `scan_button`이 줄 오른쪽에 있고 조건 · 팝오버는 그대로다. 앱 `detailRowButton`도 같다.
- **화면 글자 발명**: 새 글자(지정원장 · 귀가희망시각 · 통역필요 · 통역 불필요 · 희망시술 · 고객 정보 수정 · 지정원장 바꾸기 · ‹ 동행 추가 · 「날짜 / 지점 / 특이사항」 · 자리 글 `010-0000-0000` · `YYYY.MM.DD` · 「—」)는 모두 SPEC이나 시안 A1 · D2에 있다. 발명한 글자는 없다.
- **계층 · 웹 규칙**: 라우터에 DB 접근이 없다. 인라인 script나 style 0 · CSRF는 `ui.write_attrs`로 처리 · `day.css`는 빌드 산출물(fe가 `--check`로 같음을 확인).

## 직원이 실물에서 만날 자리 (사용자 E2E 전에 볼 것)

1. **[고객 정보 수정] → 통역만 바꾸고 [저장]** (F1): KOS `+82` 고객은 연락처 KOS 쓰기가 생기고 단추가 반영 대기로 사라진다. 국적이 목록 밖인 외국인이나 성별이 비어 있는 고객은 KOS 국적이 「대한민국」으로, 성별이 「여성」으로 바뀐다. **고치기 전에는 실물 E2E에서 실제 고객으로 누르지 말 것.**
2. 중복 안내 → [이 고객으로 예약] (F2): 그 고객에게 있던 통역이 사라진다.
3. 수정 칸을 연 채 다른 직원이 그 예약을 건드리거나 동기화가 돌면 입력이 사라진다(W2).
4. 반영 대기 중에는 [고객 정보 수정] 단추가 보이지 않는다(W1).
5. 예약 상세: 외국인 「통역필요」가 사라지고 국적만 보인다(T5 · 의도). 문진은 「제출됨 · 2026.11.30 14:46」. 예약 단계 바닥에서 상담사 · 관리실이 없어진다(앞날 = 바닥 줄 없음 · OQ-D82). 유입채널 아래에 귀가희망시각 · 희망시술 두 줄.
6. 현황판: 오늘 지난 시간 = gray-200 면 위에 [+]. 지난 날짜는 그대로 막혀 있다. KOS는 오늘 지난 시각 reserve를 받는다(be 실물 B). 앱 태블릿에서는 지난 시간 = gray300(OQ-A96 사람 확인).
7. 등록 창: 귀가희망시각을 고르면 KOS 예약 상세에 보인다. 희망시술은 KOS 확인 뒤 상세에 붙는다(unknown이면 동기화가 마무리할 때). 새 고객 통역은 KOS 고객 생성이 확인된 뒤 붙는다. 귀가희망시각은 「선택」으로 되돌릴 수 없다(W7).
8. 배포 순서: migration 0045 → 서버 → 앱.

## 참고 (기존 부채 · 무관)

- `event_log`에 `hospital_id · type · occurred_at` 인덱스가 없는 상태에서 창으로 읽는 꼴은 이전부터 있었다(`write_settle.py:81` · `kos_calls.py:131`).
- 코드 주석에 「의사 지정」 · 「지정 의사」가 남아 있다(화면 밖).
- 실패 중 이번 변경과 무관한 것은 없다. 아키텍처 1건은 이번 변경 때문이다(F3).
