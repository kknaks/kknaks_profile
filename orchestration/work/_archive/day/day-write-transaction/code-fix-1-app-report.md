# code 고침 1 — mobile(app) 리포트 · 레드팀 1 H3 · L10

같은 워크트리 · 커밋 없음. 바꾼 파일: `app/lib/ui/scan_screen.dart` · `app/test/ui/reservation_ui_test.dart` · `app/test/ui/actions_test.dart`.

## H3 — 여권 스캔 반영 대기

- 저장 응답 `writeStatus` 가 `pending` · `unknown` 이면 새 단계 `ScanStage.reflecting`: 「저장했어요」(saved)로 넘어가지 않는다 · **원본 사진 · 읽은 값 · KOS 지금 값을 버리지 않는다** · 확인 화면 그대로 칸 · [다시 찍기] · [저장] 잠금 · [저장] 글자 = 기존 「저장 중…」(새 글자 0) · [닫기] · 뒤로 = 된다.
- `confirmed`(또는 칸 없는 옛 응답)일 때만 saved + 원본 버림(D-50 그대로).
- 반영 대기에서 닫으면 받은 띄우기 요청을 `canceled` 로 닫지 않는다(쓰기는 이미 보냄 — 서버 `passport_scan.py` 「반영 중이면 그대로 — 끝나면 사람이 닫음」) · 웹 [취소] 신호 감시도 saving 과 같이 건너뜀.

## L10 — 판 조작 응답 pending 의 새 값

- 앱 판 조작(`BoardController.run`)은 응답 본문을 화면 값으로 쓰지 않는다 — `acceptedTaskIds` · `callId` 를 읽는 앱 코드 0(grep). 화면 = 다음 `board` 스냅샷 · 실패 = SSE `kos_failed`. code 1 에서 pending · unknown = 성공 토스트 없음.
- 차트 저장 `tasks`(pending · unknown) = code 1 에서 이미 덮지 않음(`chart_controller.dart` · 테스트 있음).
- 남긴 것: 바로 시작 `rejected[]` 거절 토스트는 pending 이어도 띄운다 — 쓰기에 들어가지 않은 줄의 확정된 거절이라 새 값이 아님(되돌리려면 `run()` 의 `onOk` 를 settling 때 건너뛰면 됨).
- 테스트: pending · unknown 응답에 `acceptedTaskIds` · `callId` 를 실어도 토스트 없음 · 카드 그대로([시작] 남음).

## 검증

- `flutter analyze` — No issues
- 바꾼 테스트 `reservation_ui_test.dart` · `actions_test.dart` — 41 통과(새 H3 pending · unknown 2건 포함)
- `flutter build ios --no-codesign` — 통과. 서명 · TestFlight · 실기기 = 사용자 몫(pending)

## 미결 · 주의

- **반영 대기 스캔 화면은 스스로 풀리지 않는다** — 앱이 그 쓰기의 결과를 알 길이 없다: 상세 `identity.confirmed` 는 고객 단위(전에 확인된 고객이면 구분 불가) · 앱용 쓰기 상태 조회 없음 · `write_settled` 는 앱 스트림 밖. 지금은 「잠금 + 상태만」(브리프 허용) → 사용자가 [닫기] 후 상세에서 확인 · 실패면 다시 스캔. 자동 마무리가 필요하면 backend 가 응답에 쓰기 id + 앱 상태 조회(또는 예약 스트림에 그 방문 `write_settled`)를 주어야 함 — 계약 추가라 코디 결정.
