import json, sys
BASE = sys.argv[1]
SPECSHA = sys.argv[2]
VER = sys.argv[3] if len(sys.argv) > 3 else "v1"
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery/"

SRC = ("[계약 원천] mediness draft PR #987 브랜치 kknaksss/day-status-fix1-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋) — DAY-SPEC-007 고침 22 「고객 문진 웹 v2」 · 미머지(머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-007 §3 「고객 문진 웹」 「단계 · 화면」 = cc 그대로(언어 → 기본 → KOS 쪽마다 → 동의)라 이 계약의 근거가 아니다. 사용자 결정 2026-12-09(day-status-fix1 `_RESUME.md` §2 「D. 문진 /q v2」 · D 결정 ① ~ ⑦ · 「문진도 같이 가야해」 · 오늘 저녁 배포 = Code PR #354 에 같이) · 화면 꼴 · 글자 정본 = 시안 `day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` + `design-feedback.md` F1 ~ F47(F44 · F45 · F47 최종) · 코드 자리 = questionnaire-research.md(CENTURION_DAY 9e510895).")

D = {
 "idempotency_key": "day/day-status-fix1-d-questionnaire-v2",
 "title": "D. 고객 문진 웹 /q v2 — 시작(동의) → 기본 → 시술 → 건강 [제출] → 끝 n/4 · 질문 묶음 · 메신저 줄 · SNS 아이콘 · 달력 · 필수 화면만 · 이메일 = 양식 답 (DAY-SPEC-007 고침 22)",
 "product_id": "day", "document_root": "products/day", "contract_version": {"v1": 1, "v2": 2, "v3": 3}[VER], "risk_level": "L2",
 "target_specs": ["DAY-SPEC-007"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[쪽 구성] DAY-SPEC-007 §3 「고객 문진 웹 v2 — 고침 22」: 시작(인사 · 머리 언어 고르기 · KOS 약관 — 필수 약관(KOS `required`) 다 켜야 [시작]) → 1 기본 정보(이름 + 외국어 화면 `namePassport` 안내 · 생년월일 · 성별 · 이메일 · 국가번호 + 휴대폰 · 메신저 · 방문 유형 · 주소) → 2 시술 정보(원하시는 시술 · 예산 · 사용 가능한 언어 · 통역 · 못 묶은 질문) → 3 건강 정보(복수 먼저 → 이지선다 · [제출]) → 4 끝 · 단계 n / 4 · 동의 쪽 없앰 · [다음] · [제출] 늘 켜짐 · 누르면 빠진 필수 빨강.",
  "[질문 묶음] 한국어 질문 제목(KOS DEMO 원문 그대로 — 표 = SPEC) → 쪽 · 「이메일」 질문은 그리지 않음 · 표 밖 질문 = 시술 정보 쪽 끝 KOS 순서 · 쪽 머리 = `basic` 글자 · KOS 둘째 · 셋째 쪽 제목(` >> ` 앞 머리 · 뒤 설명) · 제출 본문 = 질문 id 로(쪽 무관 · 지금 꼴).",
  "[부품] 질문 카드 없음 · 1열 기본 · 선택지 2개 = 2열 · 사용 가능한 언어 = 3열 · 보충 글(`isSubText`) = 같은 줄 오른쪽 입력 칸(자리 글 = KOS `subText`) · 금속장치 「기타」 입력 칸 없음 · 「없음」 배타 그대로 · 메신저 = 맨 위 DAY 고르기(「선택해주세요」) → 줄 `[아이콘 이름][아이디][×]`(고른 것 빠짐 · 「없음」 = 줄 전부 지움 · 아이디 = 그 답 `subText`) · SNS 아이콘 4(시안 `qv2-sns.js` Simple Icons 13.21.0 CC0 → DAY 새 정적 에셋 + 라이선스 줄) · 생년월일 = DAY 달력 부품(외국어 = `Intl`) · 국가번호 = DAY 고르기 · 1 : 2 · 자동 `-` · 외국어 화면 나라 이름 = `Intl.DisplayNames`(화면 언어 · `dialOptions[].region`) · region null · 이름 없음 = `label` · 한국어 = `label` · 머리 언어 = DAY 고르기(6개 · 오른쪽 맞춤) · CSP 안(`style=\"\"` 문자열 없음).",
  "[필수 · 이메일 · 약관 · 글자] 필수 = 화면만(기본 4 이름 · 생년월일 · 성별 · 이메일 / 사용 가능한 언어 / 건강 8 / 필수 약관) · 이메일 → KOS 양식 「이메일」 INPUT_BOX 답 `inputText`(서버 스키마 무변경 · 양식에 없으면 안 보냄) · 약관 = KOS `get-questionnaire-agreements` 가 준 수 그대로 · 화면 글자 3키 `email` · `select` · `namePassport` = 시안 `qv2-text.js` 값(`presentation/questionnaire_text.py` 에 더함).",
  "[BE ↔ 웹 계약] 불러오기 응답 `GET /api/public/questionnaire` `dialOptions[]` += **`region`**(ISO 3166-1 지역 코드 · null 가능 · 허용 키 — 코디 12-09 추가 · 나머지 응답 칸 그대로) · `POST` 제출 본문 · 저장 · KOS 제출 — 변경 없음 · 페이지 `GET /q` 글자 JSON 에 3키 · 앱 해당 없음(같은 웹 주소)."],
 "acceptance": [
  "A1(서버): `questionnaire_text.py` 3키 · 6개 언어 · `/q` 글자 JSON 에 실림 · 불러오기 응답 `dialOptions[].region`(목록 국가번호마다 ISO 코드 · 모르면 null · 허용 키) — test_public_pages · test_public_questionnaire(바꾼 것만) · 제출 계약 무변경.",
  "A2(화면 · 로컬 실물 · 완료 조건): 로컬 스택 + KOS DEMO 실물 1회 — 시작 필수 약관 전 [시작] 꺼짐 · 기본 필수 4 빨강 · 외국어 여권 안내 · 메신저 두 줄 → 「없음」 · 달력 · 국가번호 1 : 2 · 언어 3열 · 시술 「기타」 같은 줄 입력 · 금속장치 「기타」 입력 없음 · 건강 8 빠짐 빨강 · [제출] → 끝 4 / 4 → DAY `questionnaire_history.answers` 에 이메일 답 · KOS 제출 `sent` · 예약 상세 「초진 문진」 제출됨 — 장면 캡처(390 · 820 폭) · 시안 장면과 대조.",
  "A2b(약관 2개 장면 · 완료 조건): 불러오기 응답 `agreements` 를 prod 꼴 2개(`prod-agreements-check.md` 표 — `PERSONAL_INFORMATION` required true · `ADVERTISEMENT` required false)로 바꾼 로컬 화면 1회 — 「필수」 배지 1개 · 개인정보만 켜면 [시작] 켜짐 · 제출 본문 `agreements[1].agreed = false` · 응답만 바꿈(KOS 쓰기 0) · 캡처.",
  "A3: 6개 언어 화면 한 번씩(글자 · 달력 `Intl` · 국가번호 나라 이름 `Intl`(region) · 약관 번역) · CSP 위반 콘솔 0.",
  "A4: 바꾼 파일 · 그 테스트만 · ruff · 정적 빌드(day.css)."],
 "non_goals": [
  "서버 필수 검사 · 이메일 DAY `customer.email` 저장 · 이메일 꼴 서버 검사 · 미리 채움 이메일(결정 ⑦).",
  "약관 짓기 · KOS 약관 설정 바꾸기(OQ-D97 닫음 — prod 명동점 2개 · DEMO 1개 · KOS 대로).",
  "공개 API 경로 · 제출 본문 · KOS 제출 경로 · 링크 수명 · 보안 규칙 변경 · 공개(open) KOS 새 경로.",
  "앱 변경 · 예약 상세 화면 변경 · 질문 · 선택지 글자 바꾸기.",
  "dev → prod 배포 · SPEC PR #987 머지 — 사람 gate.",
  "전체 테스트 스위트 반복 — 바꾼 파일 · 그 테스트만."],
 "review_surface": [SRC,
  "위험 L2 근거: 고객이 쓰는 공개 화면 전체 다시 그림(~700줄 JS) · migration · 외부 쓰기 경로 변경 없음 · 서버 계약 = 불러오기 응답 `dialOptions[].region` 하나만 더함.",
  "동작 변화: 동의가 시작 화면으로 · 쪽 넷 · 건강 8 · 언어 · 이메일 필수(화면) · 메신저 입력 꼴 · 약관 = KOS 개수(DEMO 1개 · prod 명동점 2개 — 개인정보 필수 · 마케팅 선택).",
  "기본값으로 구현하는 OQ: DAY-SPEC-007 OQ-D98 ~ D100(D97 닫음 — prod 약관 2개 · KOS 대로)."],
 "execution": {
  "code_surface": [
   "backend/day/static/day.js(`startQuestionnaire` :7637-8307 — 문진 화면 전부 · 달력 :2430-2560 · 위임 :5239 · :5277-5285 · day-combo :584-740 · 휴대폰 :8150-8183)",
   "backend/day/styles/app.css(`.day-q*` → 시안 `qv2.css`) · static/day.css 빌드",
   "backend/day/presentation/questionnaire_text.py(3키) · backend/day/routers/public_pages.py(:98-110 글자 싣기) · backend/day/schemas/public_questionnaire.py · policies/questionnaire.py `dial_options`(region 칸)",
   "SNS 아이콘 새 정적 에셋(시안 `qv2-sns.js` · 라이선스 줄 — 자리 = 구현)",
   "tests: backend/tests/day/web/test_public_pages.py · (그대로) test_public_questionnaire.py · _guard.py"],
  "domain_candidates": [],
  "dependencies": ["A(#352) 공용 콤보 `placePop` · `day.js` · `app.css` 같은 파일 — rebase", "SPEC PR mediness#987 머지 뒤 baseline 재결속(사람)"],
  "phases": ["P1 쪽 구성 · 질문 묶음 · 시작 동의 · n/4", "P2 부품(1/2/3열 · 보충 글 · 메신저 줄 · SNS 아이콘 · 달력 · 국가번호 · 머리 언어)", "P3 필수(화면) · 이메일 → 양식 답 · 글자 3키", "P4 로컬 KOS DEMO 실물 · 6개 언어 · 캡처"],
  "verification": ["uv run pytest -q test_public_pages · test_public_questionnaire*(바꾼 것 · 계약 확인)", "로컬 KOS DEMO 실물 제출 1회(A2)", "390 · 820 폭 장면 캡처 · 시안 대조 · CSP 콘솔"],
  "predeploy": [],
  "rollback": ["Code PR revert — 서버 계약 · DB 무변경(화면 · 글자만)"],
  "open_questions": ["DAY-SPEC-007 OQ-D98 ~ D100(기본값대로 · D97 닫음)"]}}

if VER == "v3":
    D["scope_delta"] = "검수 review-doc-3 W2(코디 · 사용자 위임 · mediness #987): 완료 조건에 약관 2개 장면(로컬 응답 prod 꼴 · 필수 배지 1 · 개인정보만 켜면 [시작] · 제출 agreements[1].agreed=false) 추가 · OQ-D97 닫음 반영(prod 명동점 약관 2개 · KOS 대로)."
if VER == "v2":
    D["scope_delta"] = "코디 12-09 추가(DAY-SPEC-007 고침 22 · mediness #987 2e8c32ac): 공개 문진 불러오기 응답 dialOptions[] 에 region(ISO 지역 코드 · null 가능) 칸 추가 · 외국어 화면 국가번호 나라 이름 = Intl(region) · 없으면 label — A1 · A3 · BE↔웹 계약 갱신 · v1 승인 전 갱신."
json.dump(D, open(OUT + "d-questionnaire-request-" + VER + ".json", "w"), ensure_ascii=False, indent=1)
print("ok")
