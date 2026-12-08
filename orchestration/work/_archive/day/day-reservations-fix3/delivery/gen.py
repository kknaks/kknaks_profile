import json, sys
BASE = sys.argv[1]      # fetched origin/main
SPECSHA = sys.argv[2]   # PR head (SPEC commit)
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/delivery/"
SRC = ("[계약 원천] mediness draft PR #981 브랜치 kknaksss/day-reservations-fix3-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-007 고침 19(+ 보충 · 고침 2) · 006 개정 ㉑ · 000 개정 ⑬ · 003 개정 ㉖ · 008 개정 ⑤ · 문서 검수 review-doc-1 · 2 반영 · 미머지(최초 Delivery = spec-baseline:pending · 구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-000 · 003 · 006 · 007 · 008 은 개정 전이라 이 계약의 근거가 아니다. 사용자 결정 2026-12-08: 큰 묶음 3개(A 예약 등록 · 통역 데이터 · B 현황판 · C 예약 상세) · 한 Issue 안에 BE · 웹 · 앱 · 테스트 = 건드린 부분만 · C 는 A migration 뒤 · B 독립 · 코드 기준 CENTURION_DAY origin/dev d855df18(alembic head 0044_prescriptions_checked).")
COMMON_NG = [
 "D2(시술 목록 옆 [시술만 진행] 먼저) — 안 함(사용자 12-08 · 고침 10 ⑭ 그대로).",
 "공개(open) KOS 경로 호출 · 새 KOS 경로 — 없음(DAY 는 내부 API 만).",
 "화면 글자 짓기 — SPEC · 승인 시안(fix3-review)에 없는 글자는 비움(OQ-D17 방식).",
 "전체 테스트 스위트 반복 — 바꾼 파일 · 그 테스트만(사용자 12-08).",
 "dev → prod 배포 · migrate-prod · SPEC PR #981 머지 — 이 Delivery 밖(사람 gate).",
]
KOS_E2E = "로컬 스택 + KOS DEMO 지점 실물 e2e 1회(데모 지점 키만 · 명동점 금지 · KOS 화면 · DB · outbox 행 증거)"

A = {
 "idempotency_key": "day/day-reservations-fix3-a-book",
 "title": "A. 예약 등록 · 통역 데이터 — 시작 시각 목록 · 지정원장 · 귀가희망시각(KOS) · 희망시술 · 통역 언어 표 · 대행사 확정 복사 (DAY-SPEC-007 고침 19 R1 ~ R3 · T · 000 ⑬ · 008 ⑤)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L3",
 "target_specs": ["DAY-SPEC-007", "DAY-SPEC-000", "DAY-SPEC-008", "DAY-SPEC-003"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[R1] DAY-SPEC-007 §3 고침 19 「R1 · B1」 · U-1: 예약 시간 콤보 옵션 글자 = 시작 `HH:MM` 만(`services/reservation_detail.py:324` `label` 구간 글자 없앰) · 간격 = 그룹 `interval_minutes` · 지난 시각 보임 = 지금 그대로 · 달력 지난 날 못 고름 그대로 · 상세 「예약 일시」 · 현황판 [+] 툴팁 글자는 그대로.",
  "[R2] 「지정 의사」 → 「지정원장」(등록 창 칸 · 콤보 이름 `templates/partials/reservations_book.html:131` · `:133` · 머리 주석) · /agency 「지정 원장」 → 「지정원장」(`presentation/agency_text.py:100` — DAY-SPEC-008 개정 ⑤ ① · D3 /agency 몫) · 화면 글자 대조 시험 기대값.",
  "[R3] DAY-SPEC-007 §3 고침 19 「R3」 · U-1 · RB-06 · RB-09: 등록 창 칸 순서 = 그룹 · 유입 · 지정원장 / 귀가희망시각 · 통역필요 / 희망시술(textarea · 안내 글자 없음) / 예약 메모(자리 글 「날짜 / 지점 / 특이사항」) · 귀가희망시각 목록 = 예약 시간 목록과 같은 옵션(고른 그룹 · 빈 값 「선택」) · 통역필요 목록 = 「통역 불필요」 + 언어 표 · 처음 값 = 고른 고객 지금 통역(새 고객 = 「통역 불필요」 · OQ-D77 기본값) · 바꾸기 모드 = 세 칸 보기만(OQ-D79).",
  "[R3 KOS · 「조사 뒤 최종 판단」 ①] 귀가희망시각 = W3 `reserve` 최상위 `desiredDischargeDateTimeUtc`(예약일 + 고른 시각 · KST → UTC · 꼴 = HAR `예약등록.har` ISO · 「선택」 = 키 없음) · `emr/kos/writes.py:109` `BANNED_TOP` 에서 `reserve` 만 풂(`counselor` 와 같은 방식 · `update-reservation` 은 그대로 막음) · 확인 조건 + `reservation.desiredDischargeDateTimeUtc` = 보낸 값 · DAY 칸 = 지금 `visit.desired_discharge_at`(동기화 · 다시 읽기가 채움 — DAY 가 따로 쓰지 않음).",
  "[R3 DAY 칸 · Rule 18] 희망시술 = 새 `visit.desired_procedure_note`(KOS 안 보냄 · 동기화 밖) — 예약 만들기 쓰기 기록(쓰기 큐 행 · event_log)에 담았다가 KOS 확인으로 `visit` 사본이 생기는 순간 붙임(`services/reservation_request_settle.py:66-80` `_link_visit` 꼴) · `failed` = 버림. 통역 = 새 `customer.interpreter_language_code` — 기존 고객 = [예약 등록] 요청이 서버 검사를 통과해 쓰기 큐에 넣는 같은 트랜잭션에서 저장(400 · 409 = 저장 안 함 · W3 failed 와 무관 — 고침 19 보충 W4) · 새 고객 = W2 확인으로 `customer` 사본이 생기는 순간 붙임 · 서버 검사 = 귀가희망시각 그룹 목록 안 · 통역 = 표 `code` · 밖이면 400.",
  "[T1 · T2 · T5 · DAY-SPEC-000 개정 ⑬] migration 0045(head `0044_prescriptions_checked` 다음 · 이름 제안): 새 표 `interpreter_language`(공통 · `code` varchar(16) PK = 대행사 `interpreter_language` 와 같은 값 · `name` · `sort_order` · `created_at` · `updated_at`) + 시드 4행 `en` 영어 · `ja` 일본어 · `zh` 중국어 · `yue` 광둥어 · `customer.interpreter_language_code`(FK → code · NULL = 통역 불필요 · 기존 행 NULL — 추정 채움 안 함) · `visit.desired_procedure_note`(text · NULL) · KOS 동기화(`emr/sync_tables.py` 칸 목록 · 고객 · 방문 upsert)가 새 칸을 건드리지 않음 · `customer.language`(KOS 고객 언어)와 다른 칸.",
  "[008 개정 ⑤ ② · Rule 15 · W3] 대행사 요청 확정([예약 생성] · [예약 수정] KOS 확인 — `_link_visit` 자리) 때 복사 = 요청 값이 있을 때만 덮음 — 희망 시술 글 → `visit.desired_procedure_note` · 통역 코드가 언어 표에 있으면 → `customer.interpreter_language_code` · null · 표 밖 코드(`zh-Hant` · `th` · `vi`) · 빈 글 = 건드리지 않음 · 메모 합치기(RQ28) · ext 계약(7코드) 그대로.",
  "[BE ↔ 웹 · 앱 계약 — 이름 그대로 · C 가 읽음] 등록 창 form `discharge_at`(`HH:MM` · 빈 값 = 안 보냄) · `desired_procedure`(글) · `interpreter_language`(언어 표 `code` · 빈 값 = 통역 불필요) — DAY-SPEC-007 API 「예약 등록」 줄 · DB 칸 `interpreter_language` · `customer.interpreter_language_code` · `visit.desired_procedure_note` 는 C(상세 「국적/통역」 · 상세 두 줄 · 앱 JSON `customer.interpreterLanguage` · `reservation.desiredProcedureNote`)가 읽는다."],
 "acceptance": [
  "A1(R1 · R2): 예약 시간 옵션 글자 = `HH:MM` 만 · 「지정원장」(등록 창 · /agency) — 바꾼 화면 시험 · 글자 대조 시험만(pytest).",
  "A2(R3 화면): 칸 순서 · 귀가희망시각 목록 = 고른 그룹 예약 시간 옵션 · 통역 목록 = 「통역 불필요」 + 표 4행 · 처음 값 · 메모 자리 글 · 바꾸기 모드 세 칸 보기만 · 목록 밖 값 400 — 화면 시험.",
  "A3(KOS W3): 귀가희망시각 고름 → reserve 본문 최상위 `desiredDischargeDateTimeUtc`(UTC ISO) · 「선택」 = 키 없음 · `update-reservation` 은 여전히 막힘 · 확인 조건 일치 → `visit.desired_discharge_at` — writes · 큐 시험.",
  "A4(DAY 칸 붙임): 희망시술 = 확인 순간 새 visit 에 붙음 · failed = 버림 · 기존 고객 통역 = 큐 넣는 트랜잭션에서 저장 · 400 · 409(`reservation_overlap` · `reservation_past_date`) = 저장 안 함 · W3 failed 여도 남음 · 새 고객 = W2 확인 때 붙음 · RB-11 [이 고객으로 예약] = 바로 — pytest.",
  "A5(migration): 0045 upgrade · downgrade · 시드 4행 · 기존 고객 NULL · 동기화 회차가 새 칸을 지우지 않음 · alembic 시험 · 칸 스냅샷 시험 — pytest(infra 포함).",
  "A6(008 복사): 확정 때 값 있을 때만 덮음 · null · 표 밖 코드 · 빈 글 = 그대로 · 메모 합치기 그대로 — pytest.",
  "A7(완료 조건 · 실물): " + KOS_E2E + " — 귀가희망시각을 고른 예약 등록 → KOS 예약 상세 귀가희망시각 일치 · DAY 사본 일치(OQ-D85 ① 닫음 · `BANNED_TOP` 이유 확인 결과 기록 ②) · 새 고객 + 통역 · 희망시술 붙음 확인. 결과는 spec-sync 에서 SPEC 반영."],
 "non_goals": COMMON_NG + [
  "예약 상세 화면(국적/통역 줄 · 상세 두 줄 · [고객 정보 수정]) — C 몫.",
  "현황판 지난 시간 [+] — B 몫.",
  "[예약 변경] 창에서 세 칸 고치기(OQ-D79) · 언어 표 행 추가 화면(OQ-13-1) · 직원 `interpreting_languages` enum 옮기기(OQ-13-2)."],
 "review_surface": [SRC,
  "위험 L3 근거: migration 0045(새 표 1 · 칸 2 · 시드) · KOS 외부 쓰기 본문에 새 칸(`desiredDischargeDateTimeUtc` — 막아 둔 이유 근거 없음 · HAR 200 1건) · 008 확정 복사가 고객 통역을 덮음(값 있을 때만).",
  "동작 변화: 등록 창 칸 3개 · 메모 자리 글 · 예약 시간 글자 · 「지정원장」 · 대행사 확정 뒤 상세에 통역 · 희망시술이 보임(C 뒤).",
  "기본값으로 구현하는 OQ — 사용자 확인 축: DAY-SPEC-007 OQ-D77(통역 처음 값) · D78(희망시술 한도 — ext 와 같은 500자 후보) · D79(바꾸기 모드 보기만) · D81(귀가희망시각 검사 없음). 실물로 닫을 것 = OQ-D85 ①."],
 "execution": {
  "code_surface": [
   "backend/day/services/reservation_detail.py(:305-336 `_book_values` · :324 label · `book_view` :351-385 · `edit_view` :387-)",
   "backend/day/templates/partials/reservations_book.html(:92-140 예약 정보 묶음 · :131 · :133 · :138 메모 자리 글) · backend/day/static/day.js(:4340-4365 `resBookSlots` — 귀가희망시각 목록도 같은 거름)",
   "backend/day/services/reservation_book.py(:197-305 `book` · 큐 넣기 트랜잭션) · backend/day/emr/kos/writes.py(:109 `BANNED_TOP` · :143 reserve 갈래 · :356-383 reserve 본문)",
   "backend/day/services/reservation_request_settle.py(:66-80 `_link_visit`) · backend/day/policies/reservation_request.py · services/reservation_request_actions.py(:375 메모 합치기 그대로)",
   "backend/day/models/customer.py · models/visit.py · 새 models(interpreter_language) · backend/migrations/versions/2026xxxx_0045_* · emr/sync_tables.py · emr/sync_schedule_customers.py(#337 바뀜 — 새 칸 안 건드림 확인)",
   "backend/day/presentation/agency_text.py(:100) · tests/architecture/test_screen_copy.py · test_agency_screen_copy.py · tests/day/web/test_reservation_book_screen.py · tests/migrations/test_alembic.py · tests/day/test_column_snapshot.py"],
  "domain_candidates": ["interpreter_language(공통 코드 표)", "visit.desired_procedure_note(DAY 전용 예약 칸)"],
  "dependencies": ["C 가 이 migration 의 칸을 읽음 — C 는 A migration 뒤", "SPEC PR mediness#981 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 migration 0045 · 모델 · 시드 · 동기화가 새 칸 안 건드림", "P2 R1 · R2 글자 · /agency", "P3 R3 화면 · 서버 검사 · 기존 고객 통역 저장(트랜잭션) · 새 고객 · 희망시술 확인 순간 붙임", "P4 W3 `desiredDischargeDateTimeUtc` · BANNED_TOP reserve 만 · 확인 조건", "P5 008 확정 복사 · 바꾼 테스트만 · 로컬 KOS DEMO 실물(A7)"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(reservation_book · writes · settle · migrations · screen_copy)", "ruff · 아키텍처 import 경계", "로컬 KOS DEMO 지점 실물 e2e 1회(A7)"],
  "predeploy": ["migration 0045 dev 적용 확인 · 시드 4행"],
  "rollback": ["Code PR revert + migration 0045 downgrade(새 표 · 칸 drop — 그동안 넣은 통역 · 희망시술 값은 사라짐)", "KOS 에 이미 보낸 귀가희망시각은 KOS 에 남음(되돌리지 않음)"],
  "open_questions": ["DAY-SPEC-007 OQ-D77 · D78 · D79 · D81(기본값대로) · OQ-D85 ①(실물)"]}}

B = {
 "idempotency_key": "day/day-reservations-fix3-b-board",
 "title": "B. 예약 현황판 — 오늘 지난 시간 [+] · 지난 시간 면(past_spans) · 우클릭 동행 추가 같은 상자 (DAY-SPEC-006 개정 ㉑ · 007 고침 19 B2 · 003 ㉖)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-006", "DAY-SPEC-007", "DAY-SPEC-003", "DAY-SPEC-008"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[B1 · 「조사 뒤 최종 판단」 ③] DAY-SPEC-006 개정 ㉑ U-3 · U-10 · Rule 18: 열 `gray_spans` = 닫힘만(운영 전 · 쉬는 시간 · 꺼진 요일 · 그룹 휴무 · 지난 날짜 = 운영 끝까지 그대로 — `policies/reservations.py:129-161` 에서 오늘 지난 시간 덧붙임 :157-160 빼냄) · 새 열 값 `past_spans`(오늘 운영 시작 ~ 지금 든 30분 칸 시작 — 개정 ⑰ `_slot_floor` 그대로 · 닫힘 뺀 칸 · 오늘 아니면 빈 목록) · 왼쪽 시간 칸 `axis.time_gray_spans` 그대로.",
  "[B1 웹] 지난 시간 면 배경 = 시안 B1 `--ms-gray-200`(닫힘 `--ms-gray-100` 과 다름) · 지난 시간 면 위 = 빈 곳과 같음(호버 [+] · 툴팁 「{그룹} | {시작} ~ {끝}」 · 누름 → 그 시각으로 등록 창) · 닫힘 위 = 지금처럼 없음 · 지난 날짜 = 그대로(회색 · [+] 없음 · 쓰기 409 — D46) · 옮기기 놓을 자리 = 개정 ㉑ 전과 같음(지난 시간 면에 못 놓음 — OQ-R52) · `day.js:3835-3872`(`resSlotAt` 회색 판정) · `:4703-4708`([+]) · `:4446-4462`(누름).",
  "[B1 앱 · 에이전시] 앱 태블릿 표 = `columns[].pastSpans` 를 `graySpans` 와 다른 배경(앱 DS 색 = OQ-A96) · [+] 없음 그대로 · 에이전시 시간 표 「닫힘」 = 지난 시각을 `agency_day.py:92` 가 따로 빼므로 동작 그대로 — 시험으로 막음.",
  "[B2] DAY-SPEC-007 §3 고침 19 「B2」 · U-11: 우클릭 [동행 추가] = 하위 상자 없이 같은 메뉴 상자 안 내용이 「‹ 동행 추가」 머리 + 같은 시간 예약 체크 목록 + [취소] · [저장](후보 없음 = 「같은 시간 예약 없음」 · [취소]) · 머리 누름 = 세 줄 메뉴로 돌아감(OQ-D84 닫음 · 시안 `data-day-res-ctx-back`) · 후보 · 저장 경로 · 권한 · 알림 그대로(`GET /reservations/visits/{visit_id}/companions` · `PUT /reservations/companions/group`) · `day.js:4135-4215` · `templates/partials/reservations_dialogs.html:62-69` · `reservations_ctx_companions.html` · CSS `app.css:7733-7742`.",
  "[BE ↔ 웹 · 앱 계약 — 이름 그대로 · DAY-SPEC-006 「API 계약」 개정 ㉑ 줄] 웹 보기 값 `columns[].past_spans[{start_min, end_min}]` · 앱 JSON `columns[].pastSpans[{startMin, endMin}]` · `gray_spans` / `graySpans` = 닫힘만 · `axis.time_gray_spans` / `timeGraySpans` 그대로 — 전체 · 조각 · `poll=1` · `GET /api/reservations` 같은 값."],
 "acceptance": [
  "A1(서버): `gray_spans` 닫힘만 · `past_spans` = 오늘 지난 시간(지금 11:40 → 운영 시작 ~ 11:30) · 쉬는 시간 겹침 = 닫힘 · 지난 날짜 = 운영 끝까지 gray · 다른 날짜 past 빈 목록 · time_gray_spans 무변화 — 바꾼 rules · queries 시험만(pytest).",
  "A2(웹): 지난 시간 면 배경 · [+] · 툴팁 · 누름 → 등록 창 시각 · 닫힘 위 [+] 없음 · 지난 날짜 [+] 없음 · 옮기기 놓기 지난 시간 면 막힘 — 화면 시험.",
  "A3(앱 · 에이전시): 앱 모델 `pastSpans` 파싱 · 그리기 시험 · 에이전시 지난 시각 「닫힘」 그대로 시험.",
  "A4(B2): 같은 상자 안 머리 · 목록 · [취소] · [저장] · 후보 없음 · 머리 누름 = 세 줄 메뉴 · 저장 뒤 닫고 표 다시 받기 — 화면 시험 · verify-day-web RV-06 갱신.",
  "A5(완료 조건 · 실물): " + KOS_E2E + " — 오늘 몇 시간 전 시각 [+] 예약 등록이 KOS 에 들어가는지(OQ-R50 — 거절이면 KOS 400 사유가 실패 토스트 · `last_error` 로 · 결과를 기록하고 범위는 사람이 다시 정함)."],
 "non_goals": COMMON_NG + [
  "지난 날짜 예약 열기(OQ-R51 — 이번 범위 밖) · 옮기기 놓을 자리 넓히기(OQ-R52).",
  "예약 등록 창 칸 — A 몫 · 예약 상세 — C 몫.",
  "현황판 카드 「담당의」 글자(D3 범위 밖)."],
 "review_surface": [SRC,
  "동작 변화: 오늘 지난 시간 칸에서 예약을 새로 넣을 수 있다 · 지난 시간 배경이 닫힘 회색과 달라진다 · 우클릭 동행 추가가 옆 상자 대신 같은 상자 안.",
  "KOS 가 몇 시간 전 시각 reserve 를 받는지 근거 = 「같은 날 5분 전」 200 2건뿐 — A5 실물이 완료 조건(OQ-R50).",
  "알고 감: 지난 시간 면 끝 = 지금 규칙(지금 든 30분 칸 시작 · 12:10 → 12:00) · 시안 B1 캡처(12:30)와 다름(시안 기존 캡처도 같아 계약 변경 아님 — 검수 review-doc-1 §5).",
  "기본값으로 구현하는 OQ: DAY-SPEC-006 OQ-R52 · DAY-SPEC-003 OQ-A96(앱 색)."],
 "execution": {
  "code_surface": [
   "backend/day/policies/reservations.py(:129-161 `gray_spans` · :157-160 · :173-194 `time_gray_spans` · `_slot_floor`) · backend/day/services/reservations.py(:114 보기 값) · backend/day/schemas/reservations.py(:34 Column · :181-189)",
   "backend/day/templates/partials/reservations_parts.html · backend/day/static/day.js(:3835-3872 · :4446-4462 · :4703-4708 · 옮기기 놓을 자리 판정) · styles/app.css(지난 시간 면 배경)",
   "backend/day/policies/agency_day.py(:70-94 · :92) — 동작 그대로 · 시험만",
   "app/lib/model/reservation.dart(:52-59) · app/lib/ui/reservation_table.dart(:397 · :432) · app 시험",
   "backend/day/templates/partials/reservations_dialogs.html(:62-69) · reservations_ctx_companions.html · static/day.js(:4135-4215 · :4466-4470) · styles/app.css(:7733-7742)",
   "tests/day/test_reservation_rules.py · test_reservation_queries.py · web/test_reservations_screen.py · test_agency_day_* · board/test_reservation_app_displays.py · .agents/skills/verify-day-web/features/reservations.md"],
  "domain_candidates": [],
  "dependencies": ["A · C 와 계약 겹침 없음(독립) · `day.js` 같은 파일 = rebase", "SPEC PR mediness#981 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 서버 gray / past 나눔 · 보기 값 · 앱 JSON", "P2 웹 배경 · [+] · 누름 · 옮기기 판정 유지", "P3 앱 pastSpans · 에이전시 시험", "P4 B2 같은 상자 · 머리 = 메뉴로", "P5 바꾼 테스트만 · 로컬 KOS DEMO 실물(A5)"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(reservation_rules · queries · reservations_screen · agency_day)", "flutter test 바꾼 앱 시험만", "로컬 KOS DEMO 지점 실물 e2e 1회(A5)"],
  "predeploy": ["앱 = 서버 먼저 배포(새 `pastSpans` 칸 — 없으면 앱이 빈 목록으로 읽게)"],
  "rollback": ["Code PR revert — migration 없음 · `pastSpans` 는 더한 칸(하위 호환)"],
  "open_questions": ["DAY-SPEC-006 OQ-R50(실물) · R52 · DAY-SPEC-003 OQ-A96"]}}

C = {
 "idempotency_key": "day/day-reservations-fix3-c-detail",
 "title": "C. 예약 상세 — 예약 단계 바닥 · 지정원장 · 버튼 자리 · 고객 정보 수정 · 문진 날짜 + 시각 · 저장된 통역 · 귀가희망시각 · 희망시술 줄 (DAY-SPEC-007 고침 19 D1 · D3 ~ D7 · T3 · OQ-D80 · 000 ⑬ · 003 ㉖)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L3",
 "target_specs": ["DAY-SPEC-007", "DAY-SPEC-003", "DAY-SPEC-000"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[D1] DAY-SPEC-007 §3 고침 19 「D1」 · U-5 · U-9 · 경계 표: 예약 단계(오늘 · 앞날) 바닥 [상담사 ▴] · [관리실 ▴] 없음 · 접수부터 그대로 · 서버 쓰기 그대로([접수] = W6 한 건) · `templates/partials/reservations_detail.html:286-302` 조건 · 앞날 빈 바닥 줄 모양 = OQ-D82(SPEC 미정 — 구현 때 모양을 Issue 에 적고 사람 확인).",
  "[D3] 「의사 지정」 → 「지정원장」: 상세 줄 이름(`reservations_detail.html:184`) · 값 단추 title 「지정원장 바꾸기」(:188) · 알림 「지정원장 · {값}」(`routers/reservation_detail.py:112`) · 앱 `app/lib/core/reservation_copy.dart:98` · 글자 대조 시험 · 「담당의」 그대로.",
  "[D4] [여권 스캔] = 「신분확인」 줄 오른쪽 · [문진 QR] = 「초진 문진」 줄 오른쪽(`reservations_detail.html:120-123` `display_buttons` → `:131-141`) · 조건 · 팝오버 그대로 · 앱 같은 자리(`app/lib/ui/reservation_detail.dart:155` · `:243-251` · `:349` · `display_flows.dart`).",
  "[D5] DAY-SPEC-007 §3 고침 19 「D5」 · Rule 19 · API 두 줄: 이름 줄 오른쪽 [고객 정보 수정](모든 단계 · 모든 날짜 · `reservation.detail` edit) · 그 자리 수정(성명(여권) 인풋 · 연락처 국가번호 셀렉트 + 번호(`phoneFormat`) · 생년월일 + 성별 · 국적 + 통역) · [취소] · [저장] · 고객 칸 6줄 보기 · 수정 모두 28px 줄(모달 크기 안 변함 — 시안 measure D1 = D2) · `GET /reservations/visits/{visit_id}/customer/edit` · `PUT /reservations/visits/{visit_id}/customer`(이름 제안) · 바뀐 칸만 · KOS 칸 = `services/customer_personal.py:42-85` `queue()` 한 행(`profile` 이름 · 휴대폰 + `passport` 생년월일 · 성별 · 국적 · 순서 키 `customer:{id}`) · 통역 = DAY 만 · 고객 언어 안 건드림 · 갈래 = 고객 차트 편집 `services/customer_profile.py` `save()` 와 같음(연결 없는 병원 = DAY 바로 저장 · confirmed / KOS 고객 연결 없음 = 409 코드 이름 없음 · 「연결된 고객 정보를 확인할 수 없어요.」) · 한도 = `customer_profile.py:36-48` · `normalize_phone` · 방문 날짜 · 단계 검사 없음 · 결과 SSE.",
  "[D6] 「제출됨 · YYYY.MM.DD HH:MM」(`services/questionnaire_reads.py:74` 값 꼴 · `dotted()`) · 진행 줄 「고객이 입력 중 · YYYY.MM.DD HH:MM」 · 「제출됨 · …」(`services/displays.py:572-573`) · 앱 진행 줄 = ISO → KST 같은 꼴(`display_flows.dart:87-88`) · OQ-D48 닫음.",
  "[D7 · T3] 「국적/통역」 = `{국적} / {언어 이름}` · 비면 국적만 · 「외국인 = 통역필요」 추정 없앰(`reservations_detail.html:130` · 앱 `reservation_detail.dart:316-318` · `reservation_copy.dart:73-74`).",
  "[OQ-D80 · 사용자 결정 12-08] 「예약 정보」 유입채널 아래 보기 전용 두 줄 「귀가희망시각」(`visit.desired_discharge_at` KST `HH:MM`) · 「희망시술」(`visit.desired_procedure_note` 여러 줄) · 라벨 = 등록 창 라벨 · 없음 「—」 · 모든 단계 · 웹 · 앱 · 고치는 동작 없음(OQ-D79).",
  "[BE ↔ 웹 · 앱 계약 — 이름 그대로 · DAY-SPEC-007 「앱 JSON 짝」 고침 19 · 보충 · DAY-SPEC-003 개정 ㉖] 앱 `GET /api/reservations/visits/{visit_id}`: `customer.interpreterLanguage{code, name} | null` · `questionnaire.time` 값 꼴 = `YYYY.MM.DD HH:MM`(칸 이름 그대로) · `reservation.desiredDischargeAt`(`HH:MM` | null) · `reservation.desiredProcedureNote`(글 | null) · `actions` 그대로 · D5 수정 칸 · 경로는 앱에 없음."],
 "acceptance": [
  "A1(D1 · D3 · D4): 예약 단계 바닥 셀렉터 없음 · 접수 그대로 · 「지정원장」 셋 · 버튼 자리 — 상세 화면 시험 · 글자 대조 시험(기대값 바꾼 것만).",
  "A2(D5 웹): 버튼 모든 단계 · 날짜 · 권한 없으면 없음 · 수정 꼴 · 28px · 통역만 = DAY 저장 · KOS 칸 = 큐 한 행(profile + passport) · 연결 없는 병원 = 바로 confirmed · KOS 연결 없음 = 409 글자 · 400 한도 · 반영 대기 409 conflict · 국적 바꿈 판정 · [취소] — pytest · 화면 시험.",
  "A3(D6 · D7 · OQ-D80): 날짜 + 시각(오늘 · 지난 날) · 진행 줄 · 통역 줄 · 국적만 · 두 줄 「—」 · 모든 단계 — pytest.",
  "A4(앱): `interpreterLanguage` · `questionnaire.time` 꼴 · 진행 줄 ISO → 날짜 + 시각 · 두 줄 · 「지정원장」 · 버튼 자리 — 바꾼 앱 시험만(`reservation_ui_test.dart` · `reservation_model_test.dart`).",
  "A5(완료 조건 · 실물): " + KOS_E2E + " — [고객 정보 수정]으로 이름 · 연락처 · 생년월일 · 성별 · 국적을 한 번에 저장 → KOS `update-visitor-personal-information` 한 행 200 · `get-visitor` 다시 읽기 일치 · DAY 사본 일치(OQ-D85 ③ 닫음) · 통역 · 상세 두 줄 표시 확인. 결과는 spec-sync 에서 SPEC 반영."],
 "non_goals": COMMON_NG + [
  "내국인 이름 수정 칸(OQ-D83 — 지금 = 고객 차트 편집) · 상세 두 줄 고치기(OQ-D79).",
  "앱 [고객 정보 수정](앱 읽기 전용).",
  "등록 창 · migration — A 몫 · 현황판 — B 몫."],
 "review_surface": [SRC,
  "위험 L3 근거: 새 웹 입구가 KOS 고객 개인정보를 쓴다(`update-visitor-personal-information` — 이름 · 연락처 · 생년월일 · 성별 · 국적 · 모든 단계 · 지난 날 방문에서도) · 앱 JSON 칸 더함.",
  "의존: A 의 migration(언어 표 · `customer.interpreter_language_code` · `visit.desired_procedure_note`) 뒤에 구현 · 시험.",
  "동작 변화: 예약 단계 바닥 셀렉터 사라짐 · 외국인 「통역필요」 사라짐(기존 고객 = 국적만) · 문진 글자에 날짜 · 상세에 귀가희망시각 · 희망시술 줄 · 고객 정보를 상세에서 고침.",
  "사람 확인 OQ: DAY-SPEC-007 OQ-D82(앞날 빈 바닥 — SPEC 미정) · D83(내국인 이름 = 고객 차트) · D79 · DAY-SPEC-003 OQ-A97. 실물로 닫을 것 = OQ-D85 ③."],
 "execution": {
  "code_surface": [
   "backend/day/templates/partials/reservations_detail.html(:120-141 버튼 · 고객 줄 · :130 국적/통역 · :184 · :188 · :286-302 바닥 · 예약 정보 유입채널 아래) · reservations_display.html(:27-44 · :55-100) · policies/reservation_detail.py(:69 · :104-134 · :127 · :219 `dotted`)",
   "backend/day/services/reservation_detail.py(detail_view · 고객 · 예약 정보 값) · services/questionnaire_reads.py(:74) · services/displays.py(:572-573) · routers/reservation_detail.py(:112 · 새 customer edit · 저장 경로)",
   "backend/day/services/customer_profile.py(`save` 갈래 · 한도 :36-48 — 같은 갈래 재사용) · services/customer_personal.py(:42-85 `queue`) · policies/phone.py `normalize_phone`",
   "backend/day/schemas/reservation_detail.py(:39-40 · :271-272 · :349-353 앱 JSON) · routers/api/reservations.py",
   "backend/day/static/day.js(고객 정보 수정 그 자리 · `phoneFormat` :3240) · styles/app.css(28px 고객 줄)",
   "app/lib/ui/reservation_detail.dart · display_flows.dart · core/reservation_copy.dart · model · app/test/ui/reservation_ui_test.dart · test/model/reservation_model_test.dart · tests/day/web/test_reservation_detail_*_screen.py · tests/architecture/test_screen_copy.py"],
  "domain_candidates": [],
  "dependencies": ["A 의 migration 0045 · 모델 칸 뒤(실제 순서)", "SPEC PR mediness#981 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 D1 · D3 · D4 템플릿 · 글자", "P2 D6 · D7 · OQ-D80 두 줄 · 앱 JSON", "P3 D5 경로 · 그 자리 수정 · 고객 차트 편집 갈래 재사용 · 28px", "P4 앱 화면", "P5 바꾼 테스트만 · 로컬 KOS DEMO 실물(A5)"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(reservation_detail screen · customer_profile · questionnaire · displays · screen_copy)", "flutter test 바꾼 앱 시험만", "로컬 KOS DEMO 지점 실물 e2e 1회(A5)"],
  "predeploy": ["A migration 먼저 · 앱 = 서버 먼저 배포(새 JSON 칸 — null 허용)"],
  "rollback": ["Code PR revert — 이 Delivery 자체 migration 없음 · KOS 에 이미 쓴 고객 정보는 되돌리지 않음", "앱이 새 JSON 칸을 읽으므로 서버 먼저 · 앱은 칸 없음 = null 로 읽음"],
  "open_questions": ["DAY-SPEC-007 OQ-D79 · D82 · D83 · DAY-SPEC-003 OQ-A97(기본값) · OQ-D85 ③(실물)"]}}

for name, d in (("a-book", A), ("b-board", B), ("c-detail", C)):
    json.dump(d, open(OUT + name + "-request-v1.json", "w"), ensure_ascii=False, indent=1)
print("ok")
