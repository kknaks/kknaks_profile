# QA 3 리포트: day-status-fix1 #357 D 문진 /q v2 (약관 1개 · 2개)

| # | 시나리오 | 결과 | 근거 | 스크린샷 |
|---|---|---|---|---|
| 1 | 예약 상세 [문진 QR]로 /q 링크 받기 | **PASS** | 시험 예약 2건(한국인 `7a1771a2` · 대만 `464fafd6` · 둘 다 「작성 필요」). [문진 QR] 팝오버의 「링크 복사하기 · 링크 열기」에서 [링크 열기]를 누르면 `/q#<토큰>` 이 새 탭으로 열린다. 열린 뒤 「초진 문진」 줄 = 「입력 중 · 18:33」. 4xx/5xx 0 · KOS 쓰기 없음 | `1-ko-문진QR-팝오버.png` · `1-*-예약상세-링크연뒤.png` |
| 2 | 시작 화면 | **PASS** | 언어 자동 선택: 한국인 = 한국어(`source: nationality`), 대만 = 简体中文(`source: kos_language` · 메모 1). 6개 언어 라디오 · 약관 1개(DEMO) + 「필수」 배지 1. 필수를 켜기 전 [시작] disabled, 켠 뒤 enabled. 머리 언어 콤보에 6개 언어 | `ko-S0a/S4a-390/820` ↔ `d-S0a-*` · `ko-S1g-*` ↔ `d-S1g-*` |
| 3 | 1 기본 · 2 시술 · 3 건강 | **PASS** | **기본**: 빈 칸에서 [다음]을 누르면 이름 · 생년월일 · 성별 · 이메일 4곳이 빨강. 외국어 화면에 여권 안내(en 「Please enter your name as shown on your passport (in English)」 · zh 「请填写护照上的英文姓名」). +82 선택 뒤 `01012345678` 입력 → `010-1234-5678`. 국가번호 : 휴대폰 = 820폭 205 : 411(**1 : 2** · 한 줄) · 390폭 위아래 쌓임(시안 390도 같음). 메신저 카카오톡 · 라인을 고르면 두 줄(아이콘 · 입력 · ×) → 「없음」을 고르면 0줄 · × 로 줄 삭제. 달력 머리 → 연도 → 월 → 일 동작 · 고른 값 `1992.03.17` · zh/en 화면은 Intl(「1992年3月」 · 「March 1992」). 국가 이름: ko 「대한민국」 · en 「South Korea」 · zh 「韩国」(region). **시술**: 「기타」 입력 칸이 같은 줄 오른쪽 · 언어 미선택 [다음] → 「사용 가능한 언어」 빨강 · 언어 3열. **건강**: 빈 채 [제출] → 8개 빨강 · 금속장치 「기타」에 입력 칸 0 · 「없음」은 배타 · 과거 시술력 「기타」 입력 1 | `ko-S1a/S1d/S1c/S1b/S2b/S4c/S2a/S3b/S3a-390/820` ↔ `d-*` · `cal-*` |
| 4 | **제출 1회**(한국인 `7a1771a2`) | **PASS** | [제출] → 끝 화면(✓ 감사합니다 · 시안 S5와 같음). DB `questionnaire_history` 1행: `source=web_submit` · `language=ko` · `crm_status=sent`(18:39:18 · 오류 없음). answers 각 항목에 `parentQuestionId`(질문 id) 있음 · 이메일 = 질문 6 「이메일」 INPUT_BOX `inputText`. 약관 `agreed=true`. `dateOfBirth` = yyyyMMdd. display_request = `done`. 예약 상세 = 「제출됨 · 2026.12.09 18:39 보냄」 | `sub-*-390.png` · `sub-S5-390.png` · `4-예약상세-초진문진-제출됨.png` |
| 5 | **A2b 약관 2개**(route로 GET 응답만 바꿈 · POST 막음) | **PASS** | 「모두 동의」 + 개인정보(「必填」 배지 **1**) + 마케팅. 개인정보만 켜도 [시작] enabled(체크 상태 `[모두 false, 개인 true, 마케팅 false]`). 막아 둔 제출 본문(390 · 820 둘 다): `agreements = [(PERSONAL_INFORMATION, required true, agreed true), (ADVERTISEMENT, required false, agreed false)]` → `agreements[1].agreed=false`. 서버에 POST 0 · KOS 쓰기 0 | `two-S4a-개인정보만-390/820` · `two-*` |
| 6 | 영어 · 중국어 화면 | **PASS** | en(390)과 zh-Hans(820 · 390) 모두 전 쪽 글자 번역 · 버튼 Next/Submit · 下一步/提交 · 「Required」 · 「必填」. 줄바꿈 깨짐 · 가로 넘침은 캡처에서 보지 못함. 시안 S6(English S1b)과 같음 | `en-*-390` · `zh-*-820` ↔ `d-S6-*` · `d-S0b-*` |
| 7 | 콘솔 · 4xx/5xx | **PASS** | 제출 실행 · 예약 상세 · 링크 받기 · 달력: 콘솔 오류 0 · 4xx/5xx 0 · CSP 위반 0. 막은 실행에만 `ERR_FAILED` 1건이 있는데, QA가 POST를 abort해서 생긴 것이다 | — |

- 대상: 로컬 `http://127.0.0.1:11440` · 워크트리 `day-status-fix1` 미커밋 D 코드 · KOS DEMO · 2026-12-09.
- 도구: Playwright 1.56(headless Chromium · scratchpad) · psql SELECT만.
- 쓰기: KOS 문진 제출 1회(시나리오 4) + DAY display_request 2건(링크 열기 · DAY 안). 예약 생성 0 · 스택 조작 0 · 레포 수정 0 · 커밋 0. 나머지 제출은 모두 route로 막았다.
- 남은 상태: 대만 예약 `464fafd6` 문진 요청은 「입력 중」(열린 채) 그대로다. 시한이 지나면 처음 모양으로 돌아간다.
- 스크린샷 이름: `d-<장면>-<폭>` = 시안, `<ko|en|zh|two|sub>-<장면>-<폭>` = 실물(장면 이름은 시안 `?s=` 와 같다). 화면의 고객 이름은 KOS DEMO 합성 데이터다. full-page 캡처라서 고정 머리 · 버튼 줄이 중간에 찍힌 것은 캡처 때문이다(시안 캡처도 같음).

## 메모 (FAIL 아님)

1. **대만 고객의 자동 언어 = 简体中文**: 불러오기 응답 `language.source = kos_language`(KOS 고객 언어가 zh-CN 쪽). 국적 TW → zh-Hant 규칙보다 KOS 언어가 먼저 적용된다. D 변경과 무관한 기존 우선순위로 보인다.
2. **생년월일 손 입력**: 숫자 8자리를 치면 `19920417` 그대로 보인다(점 자동 없음). 시안도 같다. 보내는 값 yyyyMMdd는 맞다.
3. **약관 제목 밑줄**: 실물은 약관 제목이 링크(밑줄)다. KOS `link` 가 있어서이고, 시안은 밑줄이 없다.
4. **달력 이전 · 다음 버튼 `aria-label` 빈 값**(접근성 작은 점).
5. 워크트리에 `backend/day/static/SIMPLE-ICONS-LICENSE.txt`(??)가 시작 때 git status에 없었는데 지금은 있다. QA가 만든 것이 아니다(FE 작업으로 추정).
