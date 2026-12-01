# 작업 요약 — day-prod-build-re1 (day)

기간: `2026-11-27` ~ `2026-12-01`
결과: 정식 DAY 0.3.0 빌드를 iOS TestFlight (4)와 Play alpha vc4에 올렸다. 그 뒤 따로 올라간 (5)·vc5에 밀려 옛 빌드가 됐고, 심사·출시 없이 마감했다.

## 1. 무엇을 했나

day-app-re1에서 DAY Dev 0.3.0 (5)·vc5를 올린 뒤, 사용자가 배포 승인을 받기 위해 정식 앱(`day.medisolveai`) 빌드를 먼저 올려 달라고 했다(11-27).

mobile 워커 하나가 dev `3543d8b2` 코드로 정식 앱을 빌드했다(prod dart-define, `--target=lib/main.dart`).
- iOS: TestFlight 0.3.0 (4), VALID.
- Android: alpha 트랙 4 (0.3.0).

심사 제출, 출시, 프로덕션 승격은 하지 않았다. 12-01 확인해 보니 이 작업 밖에서 iOS 0.3.0 (5)(11-29)와 Android vc5(11-30)가 다시 올라가 있었다. 그래서 이번 빌드는 쓸 일이 없어졌고 이 자리에서 마감했다.

## 2. 적용한 기술·개념

- **정식 앱 빌드 번호 = 스토어 조회로 정한다** — 예상값을 브리프에 박지 않았다 — 개념 [[code-signing]]
  - 왜 이걸 골랐나: 메모에는 「다음 정식 빌드 3」이라고 적혀 있었다. 그런데 ASC 정식 앱에는 0.1.0 (1)~(3)이 이미 있었다. 워커가 조회해서 4로 정했고, 예상한 3으로 올렸으면 업로드가 거절됐을 것이다.
  - 무엇이 어려웠나: 없음. iOS·Android 모두 「조회 → 다음 번호」를 브리프 계약에 넣었다.
  - 근거: `mobile-build-report.md` §정식 ASC builds 표

## 3. 막혔던 것 / 사고

- 이 작업이 끝난 뒤 정식 앱 빌드가 이 작업 밖에서 다시 올라갔다(iOS (5)·Android vc5). 그래서 이 작업 산출물이 옛 것이 됐다. 사용자가 12-01에 「옛날 거 아니야」라고 짚었고, ASC·Play를 조회해 확인했다.
  - 다음에는 빌드 업로드가 끝난 작업을 바로 마감한다. 열어 둔 채로 두지 않는다.
- 코디 대기 명령 실수: `check --types`에 `ask`를 넣어 invalid_argument가 났다. `--ack`에 빈 값이 들어간 것도 겹쳤다. 받을 수 있는 type은 `worker_done,escalation`이다.

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-11-27 | 정식 앱은 빌드·업로드까지만 한다. 심사·출시·승격·prod 서버·FCM 키는 하지 않는다 | 사용자 「일단 빌드만 · 배포 승인 받아야 하니까」 |
| 2026-11-27 | Android 정식 앱은 alpha 트랙에 올린다 | `play_upload.py` 짝 검사(정식 = alpha만) |
| 2026-12-01 | 이 작업을 마감한다(빌드 (4)·vc4는 옛 것으로 둔다) | 사용자 「옛날 거 아니야 · 정리하고 마감」 |

## 5. 날짜별 로그

- `2026-11-27` 정식 DAY 0.3.0을 빌드했다. iOS TestFlight (4) VALID, Android alpha 4 (0.3.0) commit ok.
- `2026-12-01` ASC·Play를 다시 조회했다. iOS (5)와 Android vc5가 이미 올라가 있어 이번 빌드는 옛 것이 됐다. 마감했다.

## 6. 산출물

- code PR: 없음 (소스 변경 0, 빌드 전용)
- 커밋: 없음
- 리포트: `mobile-build-report.md`
- 빌드: iOS `day.medisolveai` 0.3.0 (4). Android AAB 사본은 `~/.config/day/android/out/DAY-0.3.0-4.aab`.

## 7. 잔여

12-01 조회 기준이다.

- **iOS 정식:**
  - App Store 버전은 0.1.0 (빌드 3) 하나다. 상태는 `PENDING_DEVELOPER_RELEASE`(승인됨, 수동 출시 대기)다.
  - 0.3.0 버전 레코드는 아직 없다. 최신 빌드는 0.3.0 (5)다.
- **Android 정식:** production은 3 (0.1.0)이고, alpha는 5 (0.3.0)다.
- **0.3.0 출시 전에 할 일:** prod 서버 배포(migration 0030)와 prod Key Vault FCM 키(`day-prod-fcm-service-account`).
- **OQ-A9 (국적 두 글자):** 사용자가 11-27에 「두 글자로 쓰는 것 같다」고 답했다. 스펙에서 닫는 PR은 아직 내지 않았다.

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-prod-build-re1/README|day-prod-build-re1]]
<!-- work-links:end -->
