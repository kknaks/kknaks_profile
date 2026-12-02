# code 1 — mobile(app) 리포트

기준: `kknaksss/day-write-transaction` = `origin/dev` `dbd930fb` 위 작업 트리(커밋 없음). 계약 = DAY-SPEC-003 개정 ㉕(+ 고침 2 · 3) · DAY-SPEC-000 §2.2.5 · `code-1-contract-web.md`.

## A — 003 개정 ㉕

| SPEC | 앱 변경 | 파일 |
|---|---|---|
| ① `writeStatus` 네 값 | `WriteStatus`(pending · unknown · confirmed · failed) · 없거나 모르는 값 = null(관대한 읽기 · 옛 응답 꼴 그대로 읽힘) · `PhotoList` · `ChartSaved` · `ScanSaved` 가 읽음 | `lib/model/write_status.dart`(새) · `model/chart.dart` · `model/reservation.dart` |
| ① 6초 안에 못 끝남(`pending` · `unknown`) | 판 조작: **성공 토스트를 띄우지 않음**(DAY 값이 아직 옛 값 · 「반영 중」 글자 = OQ-W-5 비어 있음) · 마무리 = 지금처럼 `board` 스냅샷 · 실패 = SSE `kos_failed`(그대로) / 차트 저장: **응답(옛 DAY 값)으로 쓴 줄을 덮지 않음**(바뀐 줄로 남음 · 「최근 저장」 그대로) | `state/board_controller.dart` · `state/chart_controller.dart` |
| ① 실패 코드 · 409 `conflict` | 앱 토스트 표 = 웹 `board_messages.py`(backend 가 이번에 고친 판) 복제: `kos_rejected` = 기존 「KOS 반영 실패 — 데스크에서 KOS 를 확인하세요」 재사용 · `conflict` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` = 글자 미정(토스트 없음) · 사진 `kos_rejected` = C27 「KOS 반영에 실패했습니다」(웹 계약 ④ 와 같음) · 여권 저장 실패 = 기존 「저장하지 못했어요 · {글자}」 | `core/copy.dart` · `state/chart_controller.dart` |
| ② `reflecting` | 바꿀 것 없음(앱은 그리지 않음 · 버튼도 막지 않음 — 서버 409 가 정본) | — |
| ③ 사진 「KOS 미반영」 + [다시 시도] · `kosSynced` | 표시 · 버튼 · `retry()` · `PhotoItem.kosSynced` 없앰(옛 응답이 `kosSynced:false` 를 실어도 안 그림) | `ui/chart_photos.dart` · `state/chart_controller.dart` · `model/chart.dart` |
| ④ 여권 [사진 다시 올리기] · KOS 사진 「실패」 | 버튼 · `_retryKos` · `ReservationApi.kosRetry`(`/api/id-photos/{id}/kos-retry`) · `ScanSaved.kosPhoto/kosSynced/withRetry` · 글자 `scanRetryPhoto` · `scanRetrying` 없앰 | `ui/scan_screen.dart` · `data/reservation_api.dart` · `model/reservation.dart` · `core/reservation_copy.dart` |
| ⑤ 직원 토큰 없음 | 바꿀 것 없음(앱은 보통 `session_expired` · `staff_login_required` = 글자 미정) | — |
| SSE `write_settled` | 앱 스트림은 모르는 이벤트를 무시(그대로) — 003 ㉕ ① 은 앱 마무리 = `board` 스냅샷 · `kos_failed` | — |

새 화면 글자 0(기존 글자 재사용만). 새 KOS 경로 0.

## 검증(건드린 것만 · 각 1회)

- `flutter analyze` — No issues
- `flutter test` 건드린 9파일(write_status_test(새) · reservation_model_test · chart_controller_test · reservation_state_test · chart_test · reservation_ui_test · actions_test · room_move_test · board_messages_contract_test) — **128 통과 · 0 실패**
- `flutter build ios --no-codesign` — 통과(Runner.app 21.4MB). 서명 · TestFlight · 실기기 = 사용자 몫(pending)
- 새 테스트: writeStatus 네 값 · 관대한 읽기 / pending · unknown = 성공 토스트 없음 · confirmed = 있음 / 409 conflict = 토스트 없음 · kos_rejected = 기존 글자 / 차트 저장 pending · unknown = 쓴 줄 유지 / 사진 올리기 · 삭제 `kos_rejected` = C27 토스트 · 목록 그대로 / 「KOS 미반영」 · [다시 시도] · [사진 다시 올리기] · `kos-retry` 요청 0

## 사용자가 실물에서 만날 자리

- 시술현황 [시작] 등이 6초 안에 확인 안 되면 성공 토스트가 없다 → 1 ~ 6초 뒤(또는 동기화 마무리) 스냅샷으로 카드가 바뀌거나 「… KOS 반영 실패…」 토스트.
- 반영 대기 중 같은 방문을 다시 누르면 아무 토스트 없이 그대로(409 `conflict` 글자 미정).
- 차트 사진 · 여권 스캔에 「KOS 미반영」 · 다시 시도 · 다시 올리기 버튼이 없다 — KOS 실패면 사진이 안 남고 토스트(사진) / 확인 화면 오류(여권).

## 판단 · 미결(코디 확인)

1. **pending · unknown 성공 토스트 없앰**은 SPEC 이 직접 적지 않은 해석(근거: DAY 값은 `confirmed` 때 바뀜 · 「반영 중」 글자 비어 있음). 되돌리려면 `board_controller.dart` `run()` 한 줄.
2. **차트 저장 pending · unknown = 쓴 줄 유지**도 해석(응답 값이 옛 값이라 덮으면 쓴 글이 화면에서 사라짐). 다시 [저장] = 서버 409 `conflict`.
3. 앱 토스트 표 동기화는 backend 워커의 **작업 중** `board_messages.py` 기준 — backend 가 표를 또 바꾸면 `board_messages_contract_test` 가 깨진다(의도된 장치). 이 동기화에는 dev 에 이미 있던 표 차이(`reservation_overlap` · 예약 요청 스레드 6 코드 — 웹만 있고 앱 표에 없던 것)도 포함됐다. contract test 는 `"code": 상수이름` 꼴도 읽도록 고침.
4. 사진 응답 `kosError`(200 + KOS 실패 옛 꼴)를 읽는 코드는 관대한 읽기로 남김 — backend 가 칸을 없애면 그냥 안 쓰임.
5. B(#316) · C(#317) = 앱 몫 없음.
