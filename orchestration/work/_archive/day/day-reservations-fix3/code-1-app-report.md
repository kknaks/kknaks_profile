# day-reservations-fix3 code 1루프 [mobile] 결과 보고
## 상태: done (커밋 · push 없음 — 워크트리에 변경만)

## 수행 — 파일 · 화면
순서 C → B(지시서 §3). 바꾼 파일은 `app/` 안만.

### C — 예약 상세(#342 D3 · D4 · D6 · D7 · T3 · OQ-D80)
- `lib/model/reservation.dart` — `InterpreterLanguage{code, name}` 새로 · `DetailCustomer.interpreterLanguage`(`interpreter_language` / `interpreterLanguage` 둘 다 읽음 · 이름이 비면 null) · `DetailReservation.desiredDischargeAt` · `desiredProcedureNote` · `Questionnaire.time` 주석 = `YYYY.MM.DD HH:MM`
- `lib/core/reservation_copy.dart` — `resDoctor` 「의사 지정」 → 「지정원장」 · `resInterpreterNeeded`(「통역필요」) 지움 · 새 라벨 「귀가희망시각」 · 「희망시술」(웹 등록 창 · 시안 D1 글자) · `resEmptyDash` 「—」
- `lib/ui/format.dart` — `dottedHm()` = KST `YYYY.MM.DD HH:MM`
- `lib/ui/display_flows.dart` — `detailRowButton(kind)` 새로(보이기 = `actions` 그대로) · `DetailButtons` = [태블릿에 보내기] + 진행 줄만(자리 그대로 · OQ-A87) · 진행 줄 시각 `hm()` → `dottedHm()`(「고객이 입력 중 · YYYY.MM.DD HH:MM」 · 「제출됨 · …」) · 태블릿 보내기 부제 「오늘 이미 제출함 · HH:MM」은 `submittedAt` ISO 의 시각만(아래 이슈 2)
- `lib/ui/reservation_detail.dart` — 「국적/통역」 = `{국적} / {언어 이름}` · 통역 없으면 국적만(추정 없앰) · [여권 스캔] = 「신분확인」 줄 오른쪽 · [문진 QR] = 「초진 문진」 줄 오른쪽 · 「초진 문진」 = 서버 `time` 그대로(없으면 `dottedHm(submittedAt)`) · 유입채널 아래 「귀가희망시각」 · 「희망시술」(값 없음 = 「—」 · 모든 단계 · 읽기만)

### B — 현황판(#341 B1)
- `lib/model/reservation.dart` — `ResvColumn.pastSpans`(`past_spans` / `pastSpans` · 없으면 빈 목록)
- `lib/ui/reservation_table.dart` — 태블릿 표에서 `pastSpans` 면을 닫힘 회색과 다른 배경(`resPastColor`)으로 그림 · [+] 없음 그대로 · 시간 칸(`timeGraySpans`) 무변화

### A — 앱 화면 변화 없음(등록 창 없음 · 「지정원장」 · 통역 표시는 C 에서 처리)

## 검증
- `flutter analyze` — No issues found(새 lint 1건은 고쳤음)
- 바꾼 시험 4파일(`reservation_model_test` · `reservation_ui_test` · `reservation_table_test` · fixture를 같이 쓰는 `scan_fix_test`) — 49 통과
- `flutter test` 전체 1회 — +583 ~81(skip) · 실패 0
- `flutter build ios --no-codesign` — ✓ Runner.app 21.4MB
- 새 시험: B1 pastSpans 파싱(snake · camel · 없음) · C 새 칸 파싱 · 상세 「미국 / 영어」 · 두 줄 값과 순서 · 버튼이 놓인 줄(descendant) · 「지정원장」 · 「—」×3 · 표 지난 시간 면 배경이 닫힘과 다름 · 다른 날 = 면 없음
- 서명 · TestFlight · 실기기 — 하지 않음(사용자 몫)

## 계약 대조
- `customer.interpreterLanguage{code, name}|null` 같음 · `questionnaire.time` = 서버 값 그대로 그림 같음 · `reservation.desiredDischargeAt` · `desiredProcedureNote` 같음 · `columns[].pastSpans[{startMin, endMin}]` 같음 · `graySpans` = 닫힘만으로 그대로 그림 같음 · `code-1-contract-view.md`(웹 snake 이름)도 모델이 읽음
- SPEC-003 개정 ㉖ ①~⑥ · 보충: ① ② ③ ④ ⑤ 반영 · ⑥ [고객 정보 수정] 앱에 없음(안 만듦)

## 사용자가 실물에서 만날 자리
- 예약 상세: 버튼 둘이 줄 오른쪽으로 옮겨감 · 「통역필요」가 사라짐(기존 고객 = 국적만) · 문진 「제출됨」에 날짜가 붙음 · 예약 정보 두 줄이 더해짐 → 폰은 수납 칸이 조금 더 아래로 내려감
- 태블릿 예약현황(오늘): 지난 시간이 닫힘 회색보다 짙은 회색

## 이슈 · 코디가 확인할 것
1. **OQ-A96 색** — 앱은 원래 닫힘에 `Ms.gray200` 을 썼다. 닫힘은 그대로 두고 지난 시간 = `Ms.gray300`(웹처럼 지난 시간이 닫힘보다 짙음)으로 정했다. 웹은 닫힘 gray-100 · 지난 시간 gray-200 이다. 사람이 확인해야 한다.
2. 태블릿 보내기 시트 부제 「오늘 이미 제출함 · HH:MM」(cc launchers 글자)은 전에 `questionnaire.time` 을 썼다. 이 값이 이제 날짜 + 시각이라 「오늘 … 2026.12.08 10:00」이 되므로 `submittedAt` ISO 의 KST 시각만 쓰게 바꿨다(글자 그대로).
3. OQ-A97 — 폰에서 줄 오른쪽 버튼은 같은 줄 오른쪽(Row) 꼴이다. 좁은 폭에서 줄바꿈하는 꼴은 2루프 E2E 몫.
4. 앱은 서버 먼저 배포해야 한다. 새 칸이 없으면 null(국적만 · 「—」 · 지난 시간 면 없음)로 읽으므로 옛 서버에서도 깨지지 않는다. 다만 옛 서버의 `questionnaire.time` 은 `HH:MM` 이라 그 동안은 날짜 없이 보인다.

## 고침 3
### 바꾼 파일(app/ 만 — code 1 위에 덧댐)
- `lib/model/reservation.dart` — 통역을 `DetailCustomer` 에서 **`DetailReservation.interpreterLanguage`** 로 옮김(`reservation.interpreter_language` / `interpreterLanguage`) · `DetailCustomer.sns`(서버 글) · `Questionnaire.inputAt`(`input_at` / `inputAt` · 문진 행이 없고 이 칸만 와도 읽음)
- `lib/core/reservation_copy.dart` — 「국적/통역」 → 「국적」 · 「유입채널」 → 「유입 경로」 · 새 「통역」 · 「SNS」 · `resQuestionnaireTyping` 「입력 중 · …」 · `resCustomerTyping` 지움
- `lib/ui/reservation_detail.dart` — 고객 칸: 「국적」 = 국적 글자만 · 연락처 아래 「SNS」(null = 「미입력」) · 「초진 문진」 = `inputAt` 있으면 「입력 중 · {inputAt}」, 그 밖은 앞과 같음(제출 행 없음 = 「작성 필요」 · 건강정보 「문진 전」 판정도 제출 행 기준). 예약 정보: 「유입 경로」 → 귀가희망시각 → **「통역」**(null = 「—」) → 희망시술
- `lib/ui/display_flows.dart` — 진행 줄 문진 `opened` = 줄 없음(「고객이 입력 중」 뺌 · 앱이 `displays[]` 로 판정 안 함)
- 시험: `test/support/resv_fixtures.dart`(통역 = 예약 칸 · `sns`) · `test/model/reservation_model_test.dart` · `test/ui/reservation_ui_test.dart`(E4 새 시험 하나 · A-63 · C 시험 고침)

### 계약 v2 대조
- `reservation.interpreterLanguage{code,name}|null` 같음 · `customer.interpreterLanguage` 안 읽음 · `customer.sns` 같음 · `customer.contact` 그대로 그림(휴대폰만 = 서버 몫) · `questionnaire.inputAt` 같음(서버 글 그대로) · `questionnaire.time` · `desiredDischargeAt` · `desiredProcedureNote` · `pastSpans` 그대로
- [예약 변경] 세 칸 · [고객 정보 수정] SNS · 동행 후보 국적 = 앱에 없음(SPEC-003 ㉖ 보충 2 끝 줄)

### 시험 수치
- `flutter analyze` 0 · 바꾼 시험 4파일 50 통과 · `flutter build ios --no-codesign` ✓(서명 · TestFlight 사용자 몫)
- 이번엔 전체 `flutter test` 를 다시 돌리지 않음(지시서 「바꾼 · 새 시험만」). code 1 때 전체 1회는 583 통과.

### 주의
- 시험 고칠 때 보인 것: A-63 시험이 줄이 늘어 스크롤에 걸림. 동행 이름을 누르면 그 상세가 **앞 목록 스크롤 자리 그대로** 열린다(기존 동작 · `resv-detail-list` 키 PageStorage). 시험은 위로 올리게 고쳤고 동작은 바꾸지 않았다. 처음 위치로 열어야 하면 따로 정해 달라.
- backend 가 아직 v2 칸을 싣기 전이라 앱은 계약 이름으로만 지었다. 칸이 없으면 통역 「—」 · SNS 「미입력」 · 입력 중 없음으로 그려진다.

## 고침 5

- 해당 없음 — 앱에 [상담 대기]를 누르는 곳이 없다. 앱이 보내는 쓰기 경로(`lib/state/board_controller.dart` · `lib/data/*`)에 단계 바꾸기 · `consultation_waiting` 요청이 없다(마취 · 호출 · 작업 · 귀가 · 방 이동 · 바로 시작 · 원장만). `consultation_waiting` 은 칸 색 고르기(`board_rooms.dart` · `reservation_table.dart`)에만 쓰인다. 코드 · 시험 바꾼 것 없음.

## 고침 7 (앱 몫 F2 — 진행 줄 → 초진 문진 줄 · 신분확인 줄)

브랜치 `kknaksss/day-reservations-fix3-ci` · 커밋 없음. 원천 = 서버 `questionnaireRequest` · `scanRequest`(`displays[]` 한 줄 꼴 · 취소 = null · `ReservationDetailResponse`). 모양 = 시안 #fix7 G1 ~ G6.

- `lib/model/reservation.dart` — `ResvDetail.questionnaireRequest` · `scanRequest`(snake · camel 둘 다) · 진행 줄용 `lastDisplay` 지움. `displays[]` 로 채우지 않음.
- `lib/ui/display_flows.dart` — 진행 줄(`progressLine` · `resv-progress`) 없앰 · `DetailButtons` = [태블릿에 보내기]만. 새 `RequestCountdown`(서버 `expiresAt` 까지 1초마다 · 지나면 처음 상태) · `cancelRequestButton`(`close canceled` → 다시 읽기).
- `lib/ui/reservation_detail.dart`
  - 초진 문진 줄: `inputAt` 있으면 「입력 중 · …」(그대로) · 아니고 요청 pending + `expiresAt` = 「대기 · 남은 시간 mm:ss」 + 태블릿이면 아래 「{기기}에 표시 중」 + [문진 QR] 그대로(G3) · 그 밖 = 작성 필요 · 6개월 경과 · 제출됨(G1 · G5 · G6 기존).
  - 신분확인 줄: 확인 안 됨 + 요청 pending = 「{기기}에 보냈어요 · 여는 중…」 · opened = 「{기기}에서 스캔 중 · 촬영 대기 중…」 + [취소](G2 · G3) · 확인 = 「O」(G5).
  - 시간 지남(서버 `expired` · 앱에서 `expiresAt` 지남) = 「시간이 지났어요」 없이 처음 상태(작성 필요 · 미확인 + 버튼 — G1 · G4).
- 글자: `resWaitingLeft` = 「대기 · 」 + 기존 `qrLeft`(「남은 시간 mm:ss」) · `resCancelRequest` 「취소」(시안 G2 · G3 글자) · 안 쓰게 된 `resExpired` 지움.
- G6 [다시 보내기]: 앱에 문진 KOS 다시 보내기 쓰기가 없음(읽기 전용) → 「실패」 뱃지만(지금 그대로).

검증:
- `flutter analyze` 0.
- 바꾼 시험 1회: `reservation_model_test.dart` · `reservation_ui_test.dart` → **37 passed**. 새 시험: 모델 F2 파싱 1 · 화면 F2 1(대기 · 표시 중 · 여는 중 + [취소] → close canceled → 미확인 · 시간 지남 = 처음 상태 · 진행 줄 없음). A-73 은 `scanRequest` 로 바꿈.
- `./scripts/check.sh --static`: ruff · format · mypy · taut audit/check 통과 · **frontend 단계에서 멈춤** — `Generated CSS differs`(`backend/day/styles/app.css` 바뀜 · `static/day.css` 다시 안 만듦 — frontend 작업 중 파일, 앱 몫 아님 · 손대지 않음).
