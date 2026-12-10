import json, sys
BASE = sys.argv[1]      # fetched origin/main (full SHA)
SPECSHA = sys.argv[2]   # PR #987 head (SPEC commit)
VER = sys.argv[3] if len(sys.argv) > 3 else "v1"
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery/"

SRC = ("[계약 원천] mediness draft PR #987 브랜치 kknaksss/day-status-fix1-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-007 고침 21 · 003 개정 ㉗ · 000 개정 ⑲ · 011 고침 5 · 010 개정 ⑥ · 문서 검수 review-doc-1 W1 ~ W4 반영 · 미머지(최초 Delivery = spec-baseline:pending · 구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-000 · 003 · 007 · 010 · 011 은 개정 전이라 이 계약의 근거가 아니다. 사용자 결정 2026-12-09(day-status-fix1 `_RESUME.md` §2 「수정 범위 표」 A1 ~ A6 · B1 ~ B4): 큰 묶음 2개(A 고객 정보 모달 셋 · 예약 일시 / B 원내 현황 · 시술실 관리) · 한 Issue 안에 BE · 웹 · 앱 · 테스트 = 건드린 부분만 · A · B 독립 · migration 없음(기존 칸만 — 생기면 멈추고 보고) · 코드 기준 CENTURION_DAY origin/dev 4a507d0c · 코드 자리 = research-day-status-fix1.md.")
COMMON_NG = [
 "공개(open) KOS 경로 호출 · 새 KOS 경로 — 없음(DAY 는 내부 API 만 · 발음 쓰기 = 기존 `visitor_personal` 경로).",
 "화면 글자 짓기 — 범위 표 · SPEC 글자 밖 글자는 비움(OQ-D17 방식).",
 "migration · 새 칸 — 없음(기존 칸만 · 생기면 멈추고 보고).",
 "전체 테스트 스위트 반복 — 바꾼 파일 · 그 테스트만(사용자 12-09).",
 "dev → prod 배포 · SPEC PR #987 머지 — 이 Delivery 밖(사람 gate).",
]
KOS_E2E = "로컬 스택 + KOS DEMO 지점 실물 1회(데모 지점 키만 · 명동점 금지 · KOS 화면 · DB · outbox 행 증거)"

A = {
 "idempotency_key": "day/day-status-fix1-a-customer-info",
 "title": "A. 고객 정보 모달 셋 · 예약 일시 — 발음 줄 모든 고객 · 두 칸 줄 반반 · 공용 콤보 목록 · 예약 일시 시작만 (DAY-SPEC-007 고침 21 A1 ~ A6 · 003 ㉗ · 000 ⑲)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L3",
 "target_specs": ["DAY-SPEC-007", "DAY-SPEC-003", "DAY-SPEC-000"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[A4] DAY-SPEC-007 §3 「고객 정보 모달 셋 · 예약 일시 — 고침 21」 A4 · U-3 · D5 · API 「고객 정보 저장」 · 앱 JSON 짝: ① 예약 상세(모든 단계 · 모든 날짜) 고객 칸 첫 줄 = 외국인 「성명(여권)/발음」 · 내국인 「이름/발음」 한 줄 두 칸(왼쪽 `customer.name` · 오른쪽 `customer.name_pronunciation`) · 보기 `{이름} / {발음}` · 빈 발음 「—」(OQ-D89) · 국적 빈 고객 = 「이름/발음」(OQ-D90) · 수정 = 글 인풋 두 칸 · 발음 빈칸 허용(빈 값 = null) · 저장 form `name_pronunciation` 을 허용 칸(`routers/reservation_customer.py` `CUSTOMER_FIELDS`)에 더함 · 바뀌면 D5 `visitor_personal` 한 행 `profile` 에 실음(KOS `phoneticName` — `emr/kos/mapper_personal.py` `SCALARS` 기존) · 한도 = `services/customer_profile.py` `LIMITS[\"name_pronunciation\"]` · `\\x00` 거절 · 내국인 이름 수정 가능(OQ-D83 닫음) · 연결 없는 병원 · KOS 고객 연결 없음 = D5 갈래 그대로.",
  "[A1] A4 두 칸 줄로 ① 성명 칸 「L..」 줄어듦 해소(이름 칸 = 줄 폭의 반) — 따로 고치지 않음.",
  "[A3] DAY-SPEC-007 §3 고침 21 A3 · D5 「모양」 · E3 「줄 맞춤」 · U-1 RB-05: 세 모달(① 예약 상세 [고객 정보 수정] · ② 예약 등록 창 새 고객 `reservations_book.html` · ③ 고객 차트 「기본 정보」 편집 `customer_info_editor.html`) 두 칸 줄(성명/발음 · 연락처 · SNS · 생년월일/성별) = 진짜 반반(1fr 1fr · 패딩 · 테두리 차이로 폭이 달라지지 않음) · 한 모달 안 오른쪽 칸 시작선 하나 · 입력 · 콤보 글자 들여쓰기 같음 · ② 줄 = 이름*/한글 발음 → 연락처 → SNS → 생년월일/성별 → 국적*(한 칸 전체 · OQ-D95 닫음) · 연락처 · SNS 왼쪽 150px → 반반 · ③ 본명/한국어 발음 · 국가번호/휴대폰 · SNS 종류/아이디 → 반반 · 우편번호/주소 그대로 · ③ 국가번호 = 글 인풋 그대로(OQ-D91) · 간격 = 모달마다 지금 값(OQ-D93).",
  "[A6] ① ② 생년월일 빈 칸 자리 글 「YYYY.MM.DD」 다 보임(지금 ① 「YYYY.MM...」) · 달력 단추 · 값 꼴 그대로 · ③ 칸 없음.",
  "[A2] DAY-SPEC-007 §3 고침 21 A2 · Rule 21: 공용 콤보 부품 한 곳(`static/day.js` `placePop` 목록 폭 고정 → 트리거 폭 이상 · `.day-combo__opt` 글자 한 줄)에서 고침 — 화면마다 따로 고치지 않음 · 목록 내용 · 순서 · 글자 · 열리는 방향 · 왼쪽 맞춤 그대로 · 쓰는 화면 = 예약 등록 · [예약 변경] 창 `pick()` · 예약 상세 `f_select()` · 시술실 관리 사이드 · 공용 `ui.combobox()` 15곳(고객 목록 · 고객 필터 · 고객 차트 편집 · 직원 설정 · 구매 창 · kit) · 에이전시 페이지 JS 콤보.",
  "[A5] DAY-SPEC-007 U-4 · §3 고침 21 A5 · 003 개정 ㉗ ②: 예약 상세 「예약 일시」 = `{날짜} {시작 HH:MM}`(예 「2026.12.09 16:00」 · 모든 단계 · 모든 날짜 · `reservations_detail.html:234`) · 앱 예약 상세 같은 글자(`app/lib/ui/reservation_detail.dart:436`) · 그대로 = 서버 `reservation.end` · ext API `end` · DB `reserved_end_at` · 현황판 [+] 툴팁.",
  "[② ③ A4 배치] ② 등록 창 「이름*」 · 「한글 발음」(form `name` · `phonetic_name` 그대로) 한 줄 두 칸 · ③ 「본명」 · 「한국어 발음」(`name` · `name_pronunciation`) 한 줄 두 칸 — 배치만(글자 · 검사 · 저장 그대로).",
  "[BE ↔ 웹 · 앱 계약 — 이름 그대로 · DAY-SPEC-007 「앱 JSON 짝」 고침 21 · DAY-SPEC-003 개정 ㉗] 웹 저장 form `name_pronunciation`(`PUT /reservations/visits/{visit_id}/customer`) · 웹 보기 값 = 서비스 `detail[\"customer\"]` 에 발음 값 · 수정 값 `customer_form` 에 `name_pronunciation` · 앱 `GET /api/reservations/visits/{visit_id}` 고객 `customer.phoneticName`(문자열 | null — 차트 JSON 과 같은 이름) · `reservation.end` 그대로 싣고 앱은 `{date} {start}` 만 그림."],
 "acceptance": [
  "A1(A4 서버): 보기 값 · 수정 값에 발음 · 허용 칸 `name_pronunciation`(없으면 400 회귀 막음) · 바뀌면 `visitor_personal` 한 행 `profile` `name_pronunciation` · 빈 값 = null · 한도 400 · 내국인 이름 저장 · 연결 없는 병원 = 바로 confirmed — 바꾼 파일의 pytest 만(reservation_customer · reservation_detail).",
  "A2(A4 · A1 · A3 · A6 웹 화면): 외국인 · 내국인 · 국적 빈 고객 줄 이름 · 보기 `{이름} / —` · 수정 두 칸 · ① ② ③ 두 칸 줄 반반(오른쪽 시작선 하나) · 들여쓰기 같음 · ② 줄 순서 · 국적 한 칸 · 생년월일 자리 글 다 보임 — 바꾼 화면 시험만(test_reservation_detail_screen · test_reservation_book_screen · 고객 차트 편집 화면 시험 · `is-pair` 클래스 세는 test_reservation_fix3_screen 그대로 통과).",
  "A3(A5): 웹 모든 단계 「예약 일시」 `{날짜} {시작}`(test_reservation_detail_screen 범위 글자 기대값 바꿈) · 앱 같은 글자 · 응답 `reservation.end` 남음 — 바꾼 시험만.",
  "A4(앱 A4 · A5): 앱 모델 `customer.phoneticName` 파싱 · 줄 이름 · 「—」 · 예약 일시 시작만 — 바꾼 앱 시험만(`reservation_model_test.dart` · `reservation_ui_test.dart`).",
  "A5(A2 렌더 검수 · 완료 조건): 공용 콤보를 쓰는 화면 **전부** 렌더 확인 — 예약 등록 · [예약 변경] 창 · 예약 상세 수정 · 시술실 관리 사이드 · 고객 목록 · 고객 필터 · 고객 차트 「기본 정보」 편집 · 직원 설정 · 구매 창 · kit · 에이전시 폼: 항목 한 줄 · 목록 폭 ≥ 트리거 · 화면 오른쪽 끝 넘침 없음(왼쪽 맞춤 그대로) — 화면 캡처 증거.",
  "A6(완료 조건 · 실물): " + KOS_E2E + " — [고객 정보 수정]으로 발음 값 저장 → KOS `get-visitor` `phoneticName` 일치 · DAY 사본 일치 · 발음 빈 값으로 지우기 → KOS `phoneticName` 빔 · 사본 null(OQ-D96 닫음 — 거절이면 결과 기록 · 범위는 사람이 다시 정함). 결과는 spec-sync 에서 SPEC 반영."],
 "non_goals": COMMON_NG + [
  "③ 고객 차트 국가번호를 셀렉트로 바꾸기(OQ-D91) · 머리 이름 규칙(OQ-D94).",
  "앱 [고객 정보 수정](앱 읽기 전용) · 현황판 [+] 툴팁 · ext API `end` · 서버 `reservation.end` 빼기.",
  "원내 현황 · 시술실 관리 — B 몫."],
 "review_surface": [SRC,
  "위험 L3 근거: 새 웹 입구(예약 상세)가 KOS 고객 개인정보 `phoneticName` 을 쓴다(기존 `visitor_personal` 경로 · 내국인 이름 쓰기도 새로 열림) · 공용 콤보 부품 변경이 화면 15곳 이상에 닿음.",
  "동작 변화: 예약 상세 고객 첫 줄이 모든 고객에게 생김(내국인 「이름/발음」) · 등록 창 칸 짝 바뀜(「이름*/한글 발음」 · 「생년월일/성별」 · 「국적*」 한 칸) · 고객 차트 편집 칸 폭 반반 · 모든 콤보 목록이 글자만큼 넓어짐 · 예약 일시 끝 시각 사라짐(웹 · 앱).",
  "기본값으로 구현하는 OQ: DAY-SPEC-007 OQ-D89(보기 꼴) · D90(국적 빈 고객) · D91(③ 국가번호 그대로) · D93(간격). 실물로 닫을 것 = OQ-D96."],
 "execution": {
  "code_surface": [
   "backend/day/services/reservation_detail.py(:259-282 `detail[\"customer\"]` 보기 값 · :289 `reservation.end` 그대로 · :348-368 `customer_form`)",
   "backend/day/routers/reservation_customer.py(:47-49 `CUSTOMER_FIELDS` · :60-63) · backend/day/services/reservation_customer.py(:121-138 `profile_patch` · `_apply_day`) — 재사용: services/customer_profile.py `LIMITS` · services/customer_personal.py `queue` · emr/kos/mapper_personal.py(변경 없음)",
   "backend/day/templates/partials/reservations_detail.html(:52-61 `kv_line` · `kv_pair` · `f_input` · :181 성명 줄 · :186-192 두 칸 줄 · :196 보기 줄 · :234 예약 일시)",
   "backend/day/templates/partials/reservations_book.html(:62 이름 · :70-80 연락처 · SNS · :83-95 한글 발음 · 생년월일 · 국적 · 성별 줄) · backend/day/templates/partials/customer_info_editor.html(:45-46 · :76-83 · `cc-profile-pair`)",
   "backend/day/static/day.js(:575-610 `placePop` 목록 폭) · backend/day/styles/app.css(:1011-1039 `.day-combo__opt` · :621-624 `.day-input--ss` · :7164-7180 `is-line` · `is-pair` · :3317-3322 생년월일 · :8006-8010 `.day-res-bk__ct` · :6348-6355 `cc-profile-pair`) · backend/day/templates/ui.html(:151 combobox)",
   "backend/day/schemas/reservation_detail.py(앱 JSON 고객 `phoneticName`) · app/lib/model/reservation.dart(:274-297) · app/lib/ui/reservation_detail.dart(:366 성명 줄 · :436 예약 일시)",
   "tests: backend/tests/day/web/test_reservation_detail_screen.py(:346 범위 글자) · test_reservation_book_screen.py · test_reservation_fix3_screen.py(is-pair 셈 · 그대로) · 고객 정보 저장 시험 · 고객 차트 편집 화면 시험 · app/test/model/reservation_model_test.dart · app/test/ui/reservation_ui_test.dart"],
  "domain_candidates": [],
  "dependencies": ["B 와 계약 겹침 없음(독립) · `day.js` · `app.css` 같은 파일 = rebase", "SPEC PR mediness#987 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 A4 서버(보기 값 · 수정 값 · 허용 칸 · profile 패치) · 앱 JSON", "P2 ① 템플릿 성명/발음 · 이름/발음 두 칸 줄 · A5 예약 일시", "P3 A3 · A6 CSS(두 칸 줄 반반 · 들여쓰기 · 생년월일 자리 글) · ② ③ 배치", "P4 A2 공용 콤보 목록 폭 · 한 줄 → 쓰는 화면 전부 렌더 확인", "P5 앱 화면 · 바꾼 테스트만 · 로컬 KOS DEMO 실물(A6)"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(reservation_customer · reservation_detail screen · reservation_book screen · 고객 차트 편집)", "flutter test 바꾼 앱 시험만", "공용 콤보 쓰는 화면 전부 렌더 캡처(A5)", "로컬 KOS DEMO 지점 실물 1회(A6)"],
  "predeploy": ["앱 = 서버 먼저 배포(새 JSON 칸 `customer.phoneticName` — 없으면 null 로 읽게)"],
  "rollback": ["Code PR revert — migration 없음 · KOS 에 이미 쓴 발음 · 이름은 되돌리지 않음", "앱은 칸 없음 = null 로 읽음 · `reservation.end` 는 계속 실음(옛 빌드 안전)"],
  "open_questions": ["DAY-SPEC-007 OQ-D89 · D90 · D91 · D93(기본값대로) · OQ-D96(실물)"]}}

B = {
 "idempotency_key": "day/day-status-fix1-b-hospital-board",
 "title": "B. 원내 현황 · 시술실 관리 — 붙은 직원 배지 = 직무 이름 · 도면 깜빡임 없음(바뀐 방만 · 판 번호) · 방 누르기 = 사이드만 (DAY-SPEC-011 고침 5 B1 ~ B3 · 010 개정 ⑥ B4)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-011", "DAY-SPEC-010"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[B1] DAY-SPEC-011 §2 「붙은 직원」 표 · 아래 두 줄 · 방 상세 「시술」 섹션 · Rule 4 · OQ-HB-15 닫음: 붙은 직원 배지 = 그 직원 직무 이름(`staff.job_role_id` → `job_role.name` — 간호 · 관리와 같은 원천) · 고정 `COUNSELOR_BADGE` 「실장」 · `DOCTOR_BADGE` 「원장」 폐기(`policies/hospital_board.py:67-68` · :153-163) · 방 상세 「시술」 섹션 [원장] 배지(`hospital_board_detail.html:36` `job(\"원장\")`) = 그 원장 직원 직무 이름 · 「상담」 섹션 「실장」 · 「원장」 글자 = 그대로 · 직무 없는 직원 = 배지 없이 이름만(지금 `badge = \"\"` 동작) · 같은 사람 직원 행 둘 = 합치지 않음(데이터).",
  "[B2] DAY-SPEC-011 직원 탭 묶음 순서: 태그 다섯 밖 직무(관리자 등) = 뒤 — 지금 그대로 · 확인만(코드 변경 없음 · 시험으로 막음).",
  "[B3] DAY-SPEC-011 §2 「실시간 갱신」 ① ~ ④ · Rule 10: ① 도면 자리 놓기(`day.js` `hbLayout`) = 끼운 직후 · 그리기 전(지금 `htmx:load` settle 뒤 :12628-12637) ② 판 번호로 같은 판 신호 건너뜀(가진 판 ≥ 신호 판 = 안 받음 · 시술 현황 `signalDecision` 과 같은 방식 · 조각에 판 번호) ③ 도면 = 바뀐 방 칸만 갈아 끼움(칸마다 견줌 · 「n분」 글자는 견주기에서 뺌 · n분 = 화면이 시각으로 계산) · 머리 · 사이드 지금 탭 = 지금처럼(스크롤 유지) ④ 다른 날짜 `reservation` 신호는 원내 현황이 받지 않음(`hospital_board_side.html:11` `hx-trigger=\"sse:reservation\"` · `routers/reservations_streams.py:105` · `:129-130`).",
  "[B4] DAY-SPEC-010 §2 「화면 다시 그리기」 · Rule 13 · OQ-RS-28 닫음: 동기화 신호 안 받음(지금 그대로) · 방 누르기(도면 칸 · 목록 줄) · 사이드바 탭(「구역 / 방」 · 「룸 설정」) = 사이드만 받기(도면 · 줌 · 편집 선택 · 스크롤 유지 · 지금 `go()` `#room-settings` 전체 교체 `day.js:11831-11840`) · 구역 탭 = 도면도 그 구역 것으로 바꾸되 자리 놓기 끼운 직후 · 사이드 스크롤 유지 · 자리 놓기(`rsOnHtmxLoad` :12526-12529) = 끼운 직후 · 저장 뒤 = 전체 교체 유지 · 「저장하지 않은 내용」 확인 창 먼저 그대로.",
  "[BE ↔ 웹 계약 — 이름 그대로 · DAY-SPEC-011 「붙은 직원」 · 「실시간 갱신」 · DAY-SPEC-010 「화면 다시 그리기」] 붙은 직원 값 `badge` = 직무 이름(빈 글 = 직무 없음) · 방 상세 시술 줄 원장 배지 = 같은 원천 값 · 원내 현황 조각에 판 번호(이름 = 구현 · 시술 현황 `#board-version[data-day-version]` 꼴) · 방 칸마다 견줄 서명(이름 = 구현 · n분 글자 뺌) · 시술실 관리 사이드 조각 응답(경로 이름 = 구현) — 앱 해당 없음(원내 현황 · 시술실 관리 = 웹만)."],
 "acceptance": [
  "A1(B1 서버 · 화면): 상담 대기 · 상담 진행 · 시술 진행 붙은 직원 배지 = 직무 이름(관리자 · 상담총괄실장 예) · 직무 없음 = 이름만 · 방 상세 「시술」 배지 = 직무 이름 · 「상담」 글자 그대로 — 바꾼 policies · 화면 시험만(test_hospital_board_* ).",
  "A2(B2): 태그 밖 직무 묶음 = 뒤 — 시험으로 고정(코드 변경 없음).",
  "A3(B3 · 완료 조건): 신호 수 vs 실제 교체 수 — 같은 판 신호 · 연결 직후 · 재연결 = 교체 0 · 다른 날짜 `reservation` 신호 = 교체 0 · 한 방만 바뀜 = 그 방 칸만 교체 · n분만 흐름 = 교체 0(dev 또는 로컬 스트림 몇 분 받아 수치 기록) · 도면 번쩍임 없음(끼운 직후 자리 놓기 — 놓기 전 모양 프레임 없음 · 캡처 · 녹화 증거).",
  "A4(B4): 줌 · 팬 뒤 다른 방 누름 = 사이드만 · 배율 · 위치 · 목록 스크롤 그대로 · 사이드바 탭 = 사이드만 · 구역 탭 = 도면 바뀜 · 번쩍임 없음 · 사이드 스크롤 유지 · 저장 뒤 전체 교체 · 확인 창 먼저 — 바꾼 화면 시험만(test_room_settings_screen) + 화면 확인.",
  "A5: 바꾼 파일 · 그 테스트만(pytest · 웹 화면 시험) · ruff · 아키텍처 import 경계."],
 "non_goals": COMMON_NG + [
  "같은 사람 두 직원 행 합치기(데이터 — 이름 추정 금지) · 시술실 관리가 동기화 신호를 받게 하기.",
  "방 상세 「상담」 섹션 「실장」 · 「원장」 역할 글자 바꾸기 · 직원 앱 · 예약 현황 스트림 동작 변경.",
  "고객 정보 모달 · 예약 일시 · 공용 콤보 — A 몫."],
 "review_surface": [SRC,
  "위험 L2 근거: 외부 쓰기 · migration 없음 · 화면 갱신 방식(판 번호 · 칸 단위 교체 · 사이드만 받기)이 바뀌는 넓은 behavior change.",
  "동작 변화: 원내 현황 배지가 직무 이름(「관리자 이건학」 등) · 도면이 바뀐 방만 다시 그려짐 · 시술실 관리 방 누르기에 도면 · 줌 · 스크롤 유지.",
  "알고 감: SPEC-010 · 011 은 main 판 draft(Delivery #335 spec-baseline:pending 과 같은 SPEC) — 이 Delivery 도 #987 머지 뒤 재결속. `reservation`(다른 날짜) 신호를 가르는 값이 지금 이벤트 data 에 없다(research §7-3 H4) — 구분 방법 = 구현."]
 ,
 "execution": {
  "code_surface": [
   "backend/day/policies/hospital_board.py(:67-68 고정 배지 · :140-170 `_person` · 붙은 직원 · :71-77 · :290-292 묶음 순서) · backend/day/templates/partials/hospital_board_detail.html(:36 시술 원장 · :46 직원 배지)",
   "backend/day/templates/partials/hospital_board_side.html(:11 `data-day-hb-refresh` hx-trigger) · hospital_board_plan.html(:1-2 · :14 · :18 칸 · 서명) · backend/day/routers/hospital_board.py(:162-174 stream) · routers/reservations_streams.py(:88-151) · services/board_events.py(판 번호 · reservation_changed)",
   "backend/day/static/day.js(:12581-12605 `hbLayout` · :12608-12637 `hbOnHtmxLoad` · 스크롤 · :1421-1447 `signalDecision` 선례 · :42-43 · :11831-11840 `go()` · :11783-11800 `armRooms`/`layoutRooms`/`applyView` · :11749-11758 `rsView` · :12346 · :12358 · :12377 · :12526-12529 `rsOnHtmxLoad`)",
   "backend/day/routers/room_settings.py(사이드 조각 응답) · templates/partials/room_settings_side.html · room_settings_main.html · room_settings_board.html",
   "tests: backend/tests/day/web/test_hospital_board_screen.py · hospital_board 정책 시험 · test_room_settings_screen.py"],
  "domain_candidates": [],
  "dependencies": ["A 와 계약 겹침 없음(독립) · `day.js` 같은 파일 = rebase", "SPEC PR mediness#987 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 B1 배지 = 직무 이름(정책 · 상세 시술 섹션) · B2 시험", "P2 B3 ① 자리 놓기 끼운 직후 · ④ 다른 날짜 신호 무시", "P3 B3 ② 판 번호 건너뜀 · ③ 바뀐 방만 교체(n분 뺌)", "P4 B4 사이드만 받기 · 구역 탭 · 자리 놓기 끼운 직후", "P5 바꾼 테스트만 · 신호 수 vs 교체 수 측정 · 번쩍임 확인(A3)"],
  "verification": ["uv run pytest -q 바꾼 파일의 테스트만(hospital_board · room_settings screen)", "신호 수 vs 실제 교체 수 측정(A3) · 화면 녹화 · 캡처"],
  "predeploy": [],
  "rollback": ["Code PR revert — migration 없음 · 외부 쓰기 없음(화면 · 조각 응답만)"],
  "open_questions": ["다른 날짜 `reservation` 신호 구분 방법(이벤트 data 에 값 없음 — 구현에서 정하고 Issue 에 적음)"]}}

for name, d in (("a-customer-info", A), ("b-hospital-board", B)):
    json.dump(d, open(OUT + name + "-request-" + VER + ".json", "w"), ensure_ascii=False, indent=1)
print("ok")
