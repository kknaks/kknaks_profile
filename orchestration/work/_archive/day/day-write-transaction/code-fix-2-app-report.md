# code 고침 2 — mobile 리포트 (반영 대기 화면 1초 조회로 마무리)

계약 = backend 고침 4 「앱 쓰기 결과 조회」: `GET /api/writes/{writeId}` → `{writeId, status, error?}`. 같은 워크트리 · `app/` 만 · 커밋 · push · PR 없음.

## 바꾼 파일

| 파일 | 내용 |
|---|---|
| `lib/data/write_watch.dart`(새) | `WriteWatch.until(writeId, alive:)` — 1초 간격 조회 · `confirmed` · `failed` = 그 값 · 멈춤(null) = 상한 180초(서버 unknown 마무리 상한) · `alive` false(화면 떠남) · 404 `write_not_found` · 403 · 세션 끝(401 → `onSessionEnd`). 응답 없음 · 시간 초과 등은 다음 회차에 다시. `writeFailedText(code, message)` = 그 화면 기존 실패 글자 · 글자가 비는 코드(`unknown_timeout` · `staff_login_required` …) · 코드 없음 = 기존 `kosFailedMessage`(새 글자 없음) |
| `lib/model/write_status.dart` | `writeIdOf(body)` · `WriteState.parse`(모르는 status = null → 계속 조회) |
| `lib/data/day_api.dart` · `reservation_api.dart` | `writeState(...)` = `GET /api/writes/{id}` |
| `lib/model/reservation.dart` · `chart.dart` | `ScanSaved` · `ChartSaved` · `PhotoList` 에 `writeId` |
| `lib/ui/scan_screen.dart` | 반영 대기 + `writeId` → 조회. `confirmed` = 「저장했어요」 · 원본 · KOS 값 버림(반영 대기 응답은 `photo` null 이라 사진 줄은 보낸 것으로 — 손 입력 아니면 사진 있음) · `failed` = 확인 화면 + 기존 `scanSaveFailed(...)` 글자 · 값 · 원본 그대로 · [저장] 다시 켜짐 · 멈춤 = 반영 대기(「저장 중…」 잠금) 그대로 · [닫기] = 조회 멈춤 |
| `lib/state/chart_controller.dart` | 차트 저장 반영 대기 → 조회 동안 그 탭 [저장] · 칸 잠김(`isSaving`) · 닫기는 됨(`busy` 아님). `confirmed` = 차트 GET 다시 읽어 그 탭 줄 · 「최근 저장」 확정 · `failed` = 기존 저장 실패 글자 · 쓴 줄은 바뀐 줄로 남음 · 멈춤 = 잠금만 풂. 사진 올리기 · 삭제 반영 대기 → `confirmed` = 목록 다시 읽기 · `failed` = 기존 사진 실패 글자(C27). 창 닫힘(dispose) = 멈춤 |
| `lib/state/board_controller.dart` | 판 조작 반영 대기 → 조회. 화면 값은 늘 다음 `board` 스냅샷(L10 그대로) · `confirmed` = 미뤄 둔 성공 토스트(있는 조작만) · `failed` = 기존 실패 글자 · 화면 떠남(`alive`) · 판 닫힘 = 멈춤 |

## 테스트

- `test/data/write_watch_test.dart`(새 5): pending → confirmed(1초 간격 · 첫 조회 1초 뒤 · 뒤로 없음) · failed + 글자 · 404 멈춤 · 화면 떠남 멈춤 · 상한 180초 · 응답 없음 다시 · 401 세션 끝.
- `test/state/chart_controller_test.dart`(+5): 차트 pending → confirmed(다시 읽기 · 잠금 · 닫기 됨) · failed · 404 · dispose 멈춤 · 사진 올리기 confirmed · failed.
- `test/ui/actions_test.dart`(+1): 판 조작 confirmed 토스트 · failed 글자 · 404 토스트 없음.
- `test/ui/reservation_ui_test.dart`(+4): 여권 스캔 confirmed · failed · 404 · 화면 떠남.

## 검증

- `flutter analyze` — No issues found
- 바꾼 테스트 4 파일 — 73 통과
- `flutter build ios --no-codesign` — 성공(Runner.app 21.4MB · 서명 · TestFlight 는 사용자 몫)

## 판단 · 주의

1. 판 조작 `failed` = 조회 토스트 + SSE `kos_failed` 토스트가 함께 올 수 있다(토스트 칸 하나 · 새 장이 덮음 — 겹쳐 보이지는 않음). 하나로 줄이려면 어느 쪽을 뺄지 코디 결정.
2. `failed` 의 글자가 비는 코드(`unknown_timeout` · `staff_login_required` · `blocked` · `unsupported`)는 조용히 두지 않고 기존 「KOS 반영 실패」 글자로 보였다. 웹과 다르게 하고 싶으면 `writeFailedText` 한 곳.
3. 상한 180초 = 조회 시작부터 앱 시계. 멈춘 뒤 다시 들어오면 그 화면이 원래 읽기(차트 GET · 사진 목록 · 판 스냅샷)로 그때 값을 본다 — 여권 스캔은 다시 들어오면 새 스캔.
4. 판 조작 반영 대기 동안 버튼 잠금은 두지 않았다(서버 409 `conflict` = 토스트 없음).
