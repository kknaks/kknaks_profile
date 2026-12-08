"""v2 request = v1 request + 고침 3 · 4 (contract_version 2 · 같은 key · scope_delta). 인자: fetched origin/main SHA · SPEC PR head SHA"""
import json, sys
BASE, HEAD = sys.argv[1], sys.argv[2]
D = "/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/delivery/"
SRC = ("[계약 원천 v2] mediness draft PR #981 브랜치 kknaksss/day-reservations-fix3-spec head " + HEAD +
 " — DAY-SPEC-007 고침 19(+ 보충 · 고침 2 · **보충 2 = 고침 3 사용자 12-08 추가 수정 E1 ~ E5 · 보충 3 = 고침 4 검수 3 WARN**) · 000 개정 ⑬(+ 보충 2) · 003 개정 ㉖(+ 보충 2 · 3) · 006 개정 ㉑ · 008 개정 ⑤(+ 보충 2) · 문서 검수 review-doc-1 · 2 · 3 반영 · 미머지(구현 끝난 뒤 사람이 머지 · 머지 뒤 같은 key · contract_version 3 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-000 · 003 · 006 · 007 · 008 은 개정 전이라 이 계약의 근거가 아니다. 사용자 결정 2026-12-08: 큰 묶음 3개 · 한 Issue 안에 BE · 웹 · 앱 · 테스트 = 건드린 부분만 · C 는 A migration 뒤 · B 독립 · 코드 기준 CENTURION_DAY origin/dev d855df18(alembic head 0044_prescriptions_checked).")
SCOPE = ("고침 3(사용자 12-08 추가 수정 E1 ~ E5 · 시안 승인) · 고침 4(검수 3 WARN 코디 기본값)로 결과 계약이 바뀜 — "
 "E5 통역 = 방문 칸(migration 0045 칸 customer → visit · 등록 처음 값 「통역 불필요」 · W4 같은 트랜잭션 갈래 → KOS 확인 뒤 붙임) · "
 "OQ-D79 닫음([예약 변경] 세 칸 · KOS update-reservation 최상위 desiredDischargeDateTimeUtc — 실물 = 완료 조건) · "
 "E3 [고객 정보 수정] SNS 한 줄 · 통역 빠짐 · E1 동행 후보 국적 한글 · E2 「유입 경로」 · E4 입력 중 = 초진 문진 줄(앱 = 서버 questionnaire.inputAt) · 계약 원천 SPEC head " + HEAD[:8])

def load(n): return json.load(open(D + n + "-request-v1.json"))
def sub(lst, old, new):
    hit = [i for i, x in enumerate(lst) if old in x]
    assert len(hit) == 1, (old, len(hit)); lst[hit[0]] = lst[hit[0]].replace(old, new)
def base(d):
    d["contract_version"] = 2; d["spec_baseline_revision"] = BASE; d["scope_delta"] = SCOPE
    d["target_delta"][0] = SRC; d["review_surface"][0] = SRC

# ---------------- A ----------------
A = load("a-book"); base(A)
A["title"] = "A. 예약 등록 · 통역 데이터 — 시작 시각 목록 · 지정원장 · 귀가희망시각(KOS) · 희망시술 · 통역(방문 칸) · [예약 변경] 세 칸 · 대행사 확정 복사 (DAY-SPEC-007 고침 19 R1 ~ R3 · 보충 2 E5 · OQ-D79 · 000 ⑬ · 008 ⑤)"
td = A["target_delta"]
sub(td, "· 처음 값 = 고른 고객 지금 통역(새 고객 = 「통역 불필요」 · OQ-D77 기본값) · 바꾸기 모드 = 세 칸 보기만(OQ-D79).",
 "· 처음 값 = 늘 「통역 불필요」(고객 값으로 채우지 않음 · RB-11 도 — 고침 19 보충 2 E5 · OQ-D77 닫음).")
sub(td, "· `emr/kos/writes.py:109` `BANNED_TOP` 에서 `reserve` 만 풂(`counselor` 와 같은 방식 · `update-reservation` 은 그대로 막음)",
 "· `emr/kos/writes.py:109` `BANNED_TOP` 에서 `reserve` · (OQ-D79 닫음) `update-reservation` 둘 다 풂")
sub(td, "통역 = 새 `customer.interpreter_language_code` — 기존 고객 = [예약 등록] 요청이 서버 검사를 통과해 쓰기 큐에 넣는 같은 트랜잭션에서 저장(400 · 409 = 저장 안 함 · W3 failed 와 무관 — 고침 19 보충 W4) · 새 고객 = W2 확인으로 `customer` 사본이 생기는 순간 붙임",
 "통역 = 새 **`visit.interpreter_language_code`**(고침 19 보충 2 E5 — 예약 단위) — 희망시술과 같이 쓰기 기록에 담았다가 KOS 확인으로 `visit` 사본이 생기는 순간 붙임 · `failed` = 버림 · 기존 · 새 고객 · RB-11 같음(~~고객 칸 · 같은 트랜잭션 저장~~ 뒤집힘)")
sub(td, "· `customer.interpreter_language_code`(FK → code · NULL = 통역 불필요 · 기존 행 NULL — 추정 채움 안 함)",
 "· **`visit.interpreter_language_code`**(FK → code · NULL = 통역 불필요 · 기존 행 NULL — 추정 채움 안 함 · 고침 19 보충 2 E5 · `customer` 에는 통역 칸을 두지 않음)")
sub(td, "· 통역 코드가 언어 표에 있으면 → `customer.interpreter_language_code`", "· 통역 코드가 언어 표에 있으면 → 그 방문 `visit.interpreter_language_code`(008 개정 ⑤ 보충 2)")
sub(td, "DB 칸 `interpreter_language` · `customer.interpreter_language_code` · `visit.desired_procedure_note` 는 C(상세 「국적/통역」 · 상세 두 줄 · 앱 JSON `customer.interpreterLanguage` · `reservation.desiredProcedureNote`)가 읽는다.",
 "[예약 변경] `PUT /reservations/visits/{visit_id}/schedule` form 더함 `discharge_at` · `desired_procedure` · `interpreter_language`(창 · 등록과 같은 이름 · 같은 검사) — 키 없음 = 그대로(옮기기) · 빈 값 = 비움(창 — 통역 · 희망시술) · DB 칸 `interpreter_language` · `visit.interpreter_language_code` · `visit.desired_procedure_note` 는 C(상세 「예약 정보」 「통역」 · 귀가희망시각 · 희망시술 줄 · 앱 JSON `reservation.interpreterLanguage` · `reservation.desiredProcedureNote`)가 읽는다.")
td.insert(len(td) - 1,
 "[OQ-D79 닫음 · DAY-SPEC-007 §3 「추가 수정 — 고침 19 보충 2」 · 보충 3 W2 · W3] [예약 변경] 창(U-1 바꾸기 모드)에 등록 창과 같은 세 칸(귀가희망시각 · 통역필요 · 희망시술) · 처음 값 = 그 방문 값 · 통역 · 희망시술 = DAY 만 — 서버 검사(400 · 409)를 통과하면 그 요청 안에서 그 방문에 바로 저장(KOS 결과와 무관 · W4 `failed` 여도 남음 · 일정 · 귀가희망시각은 KOS 값 그대로) · DAY 칸만 바뀌면 큐 없음 · 「예약을 바꿨어요」 · 창 닫힘 · 귀가희망시각 = W4 `update-reservation` 한 호출에 최상위 `desiredDischargeDateTimeUtc`(안 바꿨으면 키 없음) · 옮기기 = 세 칸 키 없음 = 그대로.")
sub(A["acceptance"], "· 처음 값 · 메모 자리 글 · 바꾸기 모드 세 칸 보기만 · 목록 밖 값 400",
 "· 처음 값 = 늘 「통역 불필요」(기존 고객 · RB-11 포함) · 메모 자리 글 · 목록 밖 값 400")
sub(A["acceptance"], "· `update-reservation` 은 여전히 막힘 ·", "·")
sub(A["acceptance"], "희망시술 = 확인 순간 새 visit 에 붙음 · failed = 버림 · 기존 고객 통역 = 큐 넣는 트랜잭션에서 저장 · 400 · 409(`reservation_overlap` · `reservation_past_date`) = 저장 안 함 · W3 failed 여도 남음 · 새 고객 = W2 확인 때 붙음 · RB-11 [이 고객으로 예약] = 바로 — pytest.",
 "희망시술 · 통역 = 확인 순간 새 visit 에 붙음(기존 · 새 고객 · RB-11 같음) · failed = 버림 · 400 · 409 = 쓰기 기록 없음 · 고객 값 안 바뀜 · 같은 고객 다른 예약 통역 무관 — pytest.")
sub(A["acceptance"], "· 기존 고객 NULL ·", "· `visit.interpreter_language_code` 기존 행 NULL · `customer` 에 통역 칸 없음 ·")
A["acceptance"].insert(len(A["acceptance"]) - 1,
 "A8([예약 변경] 세 칸 · OQ-D79): 창 처음 값 = 방문 값 · 통역 · 희망시술만 바꿈 = 바로 저장 · 큐 없음 · 귀가희망시각 바꿈 = W4 본문 최상위 `desiredDischargeDateTimeUtc` · 옮기기(키 없음) = 세 칸 그대로 · 창 빈 값 = 비움 · 400 · 409 = 저장 안 함 · 세 칸 + 예약일 · W4 failed = DAY 칸 남음 · 일정 그대로 — pytest · 화면 시험.")
sub(A["acceptance"], "· 새 고객 + 통역 · 희망시술 붙음 확인.",
 "· 새 고객 + 통역 · 희망시술 붙음 확인 · **[예약 변경]으로 귀가희망시각 바꿈 → `update-reservation` + `desiredDischargeDateTimeUtc` 받음 · 다시 읽기 일치 · 「선택」으로 비우는 꼴 · 키를 빼고 보낸 W4(옮기기 · 일정만)가 기존 귀가희망시각을 유지하는지**(OQ-D79 닫음 줄 · 고침 19 보충 3 — 받지 않으면 멈추고 보고).")
A["non_goals"] = [x for x in A["non_goals"] if not x.startswith("[예약 변경] 창에서 세 칸 고치기") and not x.startswith("예약 상세 화면(국적/통역")] + [
 "언어 표 행 추가 화면(OQ-13-1) · 직원 `interpreting_languages` enum 옮기기(OQ-13-2).",
 "예약 상세 보기 줄(「통역」 · SNS · 「유입 경로」 · 입력 중) · [고객 정보 수정] — C 몫."]
sub(A["review_surface"], "· 008 확정 복사가 고객 통역을 덮음(값 있을 때만).", "· 008 확정 복사가 그 방문 통역을 덮음(값 있을 때만) · (v2) [예약 변경]이 `update-reservation` 에 새 칸(실물 근거 없음 — 완료 조건).")
sub(A["review_surface"], "OQ-D77(통역 처음 값) · D78(희망시술 한도 — ext 와 같은 500자 후보) · D79(바꾸기 모드 보기만) · D81(귀가희망시각 검사 없음). 실물로 닫을 것 = OQ-D85 ①.",
 "D78(희망시술 한도 — ext 와 같은 500자 후보) · D81(귀가희망시각 검사 없음) · planner 기본값 2([예약 변경] DAY 칸 = 요청 안에서 바로 저장 — W4 failed 면 반쪽 상태). 닫힘: OQ-D77 · D79(고침 19 보충 2). 실물로 닫을 것 = OQ-D85 ① · [예약 변경] 귀가희망시각(쓰기 · 비우기 · 키 없음 유지).")
ex = A["execution"]
sub(ex["code_surface"], "· backend/day/emr/kos/writes.py(:109 `BANNED_TOP` · :143 reserve 갈래 · :356-383 reserve 본문)",
 "· routers/reservation_detail.py(:376 `PUT …/schedule` — 세 칸 form) · services/reservation_writes.py(예약 변경 W4) · backend/day/emr/kos/writes.py(:109 `BANNED_TOP` · :143 reserve 갈래 · :356-383 reserve 본문 · W4 update 본문)")
ex["phases"] = ["P1 migration 0045(표 · 시드 · `visit.interpreter_language_code` · `visit.desired_procedure_note` — customer 통역 칸 없음) · 동기화가 새 칸 안 건드림",
 "P2 R1 · R2 글자 · /agency", "P3 R3 화면 · 처음 값 「통역 불필요」 · 서버 검사 · 통역 · 희망시술 확인 순간 붙임",
 "P4 W3 `desiredDischargeDateTimeUtc` · BANNED_TOP reserve · update 풂 · 확인 조건",
 "P5 [예약 변경] 세 칸(창 · 저장 · 옮기기 키 없음 그대로 · W4 + 귀가희망시각)",
 "P6 008 확정 복사(방문 통역) · 바꾼 테스트만 · 로컬 KOS DEMO 실물(A7)"]
ex["rollback"] = ["Code PR revert + migration 0045 downgrade(새 표 · 칸 drop — 그동안 넣은 통역 · 희망시술 값은 사라짐)", "KOS 에 이미 보낸 귀가희망시각은 KOS 에 남음(되돌리지 않음)"]
ex["open_questions"] = ["DAY-SPEC-007 OQ-D78 · D81(기본값대로) · OQ-D85 ① · [예약 변경] 귀가희망시각 실물(쓰기 · 비우기 · 키 없음 유지)"]

# ---------------- B ----------------
B = load("b-board"); base(B)
B["title"] = "B. 예약 현황판 — 오늘 지난 시간 [+] · 지난 시간 면(past_spans) · 우클릭 동행 추가 같은 상자 · 동행 후보 국적 한글 (DAY-SPEC-006 개정 ㉑ · 007 고침 19 B2 · 보충 2 E1 · 003 ㉖)"
B["target_delta"].insert(len(B["target_delta"]) - 1,
 "[E1 · DAY-SPEC-007 §3 「추가 수정 — 고침 19 보충 2」 E1] 동행 후보 국적 = 코드(`CN`) 대신 **한글 국적 이름**(지금 국적 이름표 `policies/reservation_detail.py:153` `NATION_NAMES` · `:178` `nation_name()` · 표 밖 코드 = 그대로) — 후보를 만드는 곳 `services/reservation_detail.py:297`(지금 날코드) 한 곳이라 우클릭 목록 · 예약 상세 「동행」 체크 목록이 같이 바뀜 · 자리 · 모양 그대로.")
B["acceptance"].insert(len(B["acceptance"]) - 1, "A6(E1): 우클릭 · 모달 동행 후보 외국인 국적 = 한글 이름(`CN` → 「중국」 · 표 밖 코드 = 코드) — 후보 조각 화면 시험.")
B["execution"]["code_surface"].append("backend/day/services/reservation_detail.py(:297 후보 `nationality` → `nation_name`) · tests/day/web/test_reservations_companion_screen.py")
B["execution"]["phases"].insert(len(B["execution"]["phases"]) - 1, "P4b E1 후보 국적 한글")

# ---------------- C ----------------
C = load("c-detail"); base(C)
C["title"] = "C. 예약 상세 — 예약 단계 바닥 · 지정원장 · 버튼 자리 · 고객 정보 수정(SNS) · 문진 날짜 + 시각 · 입력 중 · 「국적」 · 「유입 경로」 · 귀가희망시각 · 통역 · 희망시술 줄 (DAY-SPEC-007 고침 19 D1 · D3 ~ D7 · OQ-D80 · 보충 2 E2 ~ E5 · 보충 3 · 000 ⑬ · 003 ㉖)"
td = C["target_delta"]
sub(td, "· 그 자리 수정(성명(여권) 인풋 · 연락처 국가번호 셀렉트 + 번호(`phoneFormat`) · 생년월일 + 성별 · 국적 + 통역) · [취소] · [저장] · 고객 칸 6줄 보기 · 수정 모두 28px 줄",
 "· 그 자리 수정(성명(여권) 인풋 · 연락처 국가번호 셀렉트 + 번호(`phoneFormat`) · **(E3) SNS 종류 셀렉트 「선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타」 + 계정 인풋** · 생년월일 + 성별 · 국적(한 칸 전체 · **통역 빠짐 — E5**) · 두 칸 줄 = 반반 1fr 1fr) · [취소] · [저장] · 고객 칸 7줄 보기 · 수정 모두 28px 줄")
sub(td, "· KOS 칸 = `services/customer_personal.py:42-85` `queue()` 한 행(`profile` 이름 · 휴대폰 + `passport` 생년월일 · 성별 · 국적 · 순서 키 `customer:{id}`) · 통역 = DAY 만 · 고객 언어 안 건드림",
 "· KOS 칸 = `services/customer_personal.py:42-85` `queue()` 한 행(`profile` 이름 · 휴대폰 · **SNS `snsInfo{snsType, accountId}`(`emr/kos/mapper_personal.py:16` · `merge()` `:50-57` — 계정 비면 뺌)** + `passport` 생년월일 · 성별 · 국적 · 순서 키 `customer:{id}`) · form `sns_type` · `sns_id` · SNS 계정만 있고 종류 「선택」 = 400(OQ-D87 기본값) · 고객 언어 안 건드림")
sub(td, "· 진행 줄 「고객이 입력 중 · YYYY.MM.DD HH:MM」 · 「제출됨 · …」(`services/displays.py:572-573`)",
 "· 진행 줄 「제출됨 · …」(`services/displays.py:572-573`) · **(E4) 문진 입력 중 = 「초진 문진」 줄 값 「입력 중 · YYYY.MM.DD HH:MM」(열린 문진 요청 `opened_at` · 「작성 필요」 · 「6개월 경과」 자리) · 진행 줄에서 「입력 중」 뺌 · [문진 QR] 그대로(같은 링크)**")
sub(td, "[D7 · T3] 「국적/통역」 = `{국적} / {언어 이름}` · 비면 국적만 · 「외국인 = 통역필요」 추정 없앰",
 "[D7 · T3 → 보충 2 E5] 고객 칸 「국적/통역」 → **「국적」**(국적 글자만) · 「외국인 = 통역필요」 추정 없앰 · 통역 = 「예약 정보」 「귀가희망시각」 아래 **「통역」 줄**(`visit.interpreter_language_code` → 언어 표 `name` · 없음 「—」)")
sub(td, "[OQ-D80 · 사용자 결정 12-08] 「예약 정보」 유입채널 아래 보기 전용 두 줄 「귀가희망시각」(`visit.desired_discharge_at` KST `HH:MM`) · 「희망시술」(`visit.desired_procedure_note` 여러 줄) · 라벨 = 등록 창 라벨 · 없음 「—」 · 모든 단계 · 웹 · 앱 · 고치는 동작 없음(OQ-D79).",
 "[OQ-D80 · E2 · E5] 「예약 정보」 줄 이름 「유입채널」 → **「유입 경로」**(웹 · 앱) · 그 아래 보기 전용 「귀가희망시각」(`visit.desired_discharge_at` KST `HH:MM`) · **「통역」** · 「희망시술」(`visit.desired_procedure_note` 여러 줄) · 없음 「—」 · 모든 단계 · 웹 · 앱 · 고치는 길 = [예약 변경](A 몫 · OQ-D79 닫음). [E3 보기] 연락처 아래 **「SNS」 줄** = `{종류 이름} · {계정}` · 비면 「미입력」 · 「연락처」 = 휴대폰만(SNS 대체 없앰).")
sub(td, "앱 `GET /api/reservations/visits/{visit_id}`: `customer.interpreterLanguage{code, name} | null` · `questionnaire.time` 값 꼴 = `YYYY.MM.DD HH:MM`(칸 이름 그대로)",
 "앱 `GET /api/reservations/visits/{visit_id}`(DAY-SPEC-007 「앱 JSON 짝」 고침 19 보충 2 · 3 · DAY-SPEC-003 ㉖ 보충 2 · 3): **`reservation.interpreterLanguage{code, name} | null`**(~~`customer.interpreterLanguage`~~) · **`customer.sns`**(서버 글 `{종류 이름} · {계정}` | null · OQ-A98) · `customer.contact` = 휴대폰만 · **`questionnaire.inputAt`**(서버 글 `YYYY.MM.DD HH:MM` | null · 문진 행이 없어도 열린 요청이 있으면 `questionnaire` 를 싣고 이 칸만 채움) · `questionnaire.time` 값 꼴 = `YYYY.MM.DD HH:MM`(칸 이름 그대로)")
sub(C["acceptance"], "수정 꼴 · 28px · 통역만 = DAY 저장 · KOS 칸 = 큐 한 행(profile + passport)",
 "수정 꼴(SNS 줄 · 반반 · 국적 한 칸 · 통역 없음) · 28px · KOS 칸(SNS 포함) = 큐 한 행(profile + passport) · SNS 계정 지움 = `snsInfo` 뺌 · 계정만 + 종류 「선택」 = 400")
sub(C["acceptance"], "A3(D6 · D7 · OQ-D80): 날짜 + 시각(오늘 · 지난 날) · 진행 줄 · 통역 줄 · 국적만 · 두 줄 「—」 · 모든 단계 — pytest.",
 "A3(D6 · E2 ~ E5 · OQ-D80): 날짜 + 시각(오늘 · 지난 날) · 입력 중 = 초진 문진 줄 · 진행 줄에 입력 중 없음 · 「국적」 = 국적만 · 「유입 경로」 · 「통역」 줄(방문 값 · 「—」) · SNS 줄(「미입력」) · 연락처 휴대폰만 · 세 줄 「—」 · 모든 단계 — pytest.")
sub(C["acceptance"], "A4(앱): `interpreterLanguage` · `questionnaire.time` 꼴",
 "A4(앱): `reservation.interpreterLanguage` · `customer.sns` · `questionnaire.inputAt` · `questionnaire.time` 꼴 · 「국적」 · 「유입 경로」 · 「통역」 · SNS 줄")
sub(C["acceptance"], "[고객 정보 수정]으로 이름 · 연락처 · 생년월일 · 성별 · 국적을 한 번에 저장",
 "[고객 정보 수정]으로 이름 · 연락처 · SNS · 생년월일 · 성별 · 국적을 한 번에 저장")
sub(C["acceptance"], "· 통역 · 상세 두 줄 표시 확인.", "· KOS 고객 SNS 일치 · 「통역」 · 귀가희망시각 · 희망시술 줄 표시 확인.")
C["non_goals"] = [x.replace("· 상세 두 줄 고치기(OQ-D79).", "· [예약 변경] 세 칸 · migration — A 몫.") for x in C["non_goals"]]
C["non_goals"].append("동행 후보 국적 한글(E1) — B 몫(후보 만드는 곳 한 곳 · 모달 목록도 같이 바뀜).")
sub(C["review_surface"], "새 웹 입구가 KOS 고객 개인정보를 쓴다(`update-visitor-personal-information` — 이름 · 연락처 · 생년월일 · 성별 · 국적",
 "새 웹 입구가 KOS 고객 개인정보를 쓴다(`update-visitor-personal-information` — 이름 · 연락처 · SNS · 생년월일 · 성별 · 국적")
sub(C["review_surface"], "의존: A 의 migration(언어 표 · `customer.interpreter_language_code` · `visit.desired_procedure_note`) 뒤에 구현 · 시험.",
 "의존: A 의 migration(언어 표 · `visit.interpreter_language_code` · `visit.desired_procedure_note`) 뒤에 구현 · 시험.")
sub(C["review_surface"], "· 외국인 「통역필요」 사라짐(기존 고객 = 국적만) ·", "· 「국적/통역」 → 「국적」 · 통역 = 예약 정보 줄 · 「유입 경로」 · SNS 줄 · 입력 중이 초진 문진 줄로 ·")
sub(C["review_surface"], "· D83(내국인 이름 = 고객 차트) · D79 · DAY-SPEC-003 OQ-A97.",
 "· D83(내국인 이름 = 고객 차트) · D87(SNS 짝 검사 기본값) · DAY-SPEC-003 OQ-A97 · A98(앱 SNS 줄 기본값) · planner 기본값 1(연락처 = 휴대폰만).")
cx = C["execution"]
sub(cx["code_surface"], "(:120-141 버튼 · 고객 줄 · :130 국적/통역 · :184 · :188 · :286-302 바닥 · 예약 정보 유입채널 아래)",
 "(:120-141 버튼 · 고객 줄 · :130 국적 · SNS 줄 · :184 · :188 · :286-302 바닥 · 예약 정보 유입 경로 · 통역 줄)")
sub(cx["code_surface"], "· services/customer_personal.py(:42-85 `queue`)", "· services/customer_personal.py(:42-85 `queue`) · emr/kos/mapper_personal.py(SNS · 지금 코드 그대로) · enums/customer.py `SnsType`")
cx["phases"] = ["P1 D1 · D3 · D4 템플릿 · 글자 · E2 「유입 경로」", "P2 D6 · E4 입력 중 · E5 「국적」 · 「통역」 줄 · 세 줄 · SNS 보기 줄 · 앱 JSON(`reservation.interpreterLanguage` · `customer.sns` · `questionnaire.inputAt`)",
 "P3 D5 경로 · 그 자리 수정(SNS · 반반 · 통역 없음) · 고객 차트 편집 갈래 재사용 · 28px", "P4 앱 화면", "P5 바꾼 테스트만 · 로컬 KOS DEMO 실물(A5)"]
cx["open_questions"] = ["DAY-SPEC-007 OQ-D82 · D83 · D87 · DAY-SPEC-003 OQ-A97 · A98(기본값) · OQ-D85 ③(실물)"]

for n, d in (("a-book", A), ("b-board", B), ("c-detail", C)):
    json.dump(d, open(D + n + "-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
