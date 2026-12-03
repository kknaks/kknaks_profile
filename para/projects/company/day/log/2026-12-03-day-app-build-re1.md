# 작업 요약 — day-app-build-re1 (day)

기간: `2026-12-03` ~ `2026-12-03`
결과: prod 서버 `03262824` 배포(12-03 밤 · migration 0034 ~ 0040 · 명동점 펜차트 64) · DAY Dev 0.3.2 (6) TestFlight · 정식 0.3.2 — iOS (7) 심사 제출(수동 출시) · Android production `7 (0.3.2)` 검토 제출. 코드 · 스펙 변경 없음.

## 1. 무엇을 했나

day-write-transaction(#318)이 앱 15 파일을 바꿨다 — 쓰기 결과 네 값 · `GET /api/writes/{writeId}` 1초 조회 · 409 · 오류 토스트 글자 · 사진 · 여권 [다시 시도] 없앰. 새 앱은 새 서버(`/api/writes`)를 전제로 하므로 서버와 앱을 짝으로 내보내야 했다.

- dev = iOS TestFlight 만(사용자). DAY Dev 0.3.2 (6) VALID · 내부 테스트 자동.
- 정식 0.3.1 은 이미 출시돼 있어(READY_FOR_SALE) 심사 충돌이 없었다. 정식 0.3.2: iOS 는 낮에 심사 제출(수동 출시 고정), Android 는 alpha 에 올려 두었다가 사용자 지시로 서버 배포 중 production 제출.
- prod 서버: 병원 마감 뒤 옛 worker · scheduler 를 멈추고 migrate-prod(0033 → 0040) → `03262824` push → deploy-prod 성공 → 15분 감시(ERROR 0 · 401 0) → 명동점 펜차트 백필(분류 5 · 양식 64 · Blob 64/64).

## 2. 적용한 기술·개념

- **이전과 배포가 따로 도는 prod — 옛 코드가 새 스키마를 만나는 창** · [[database-migration]]
  - 왜 이걸 골랐나: 지난 prod 배포들은 더하기만 하는 이전이라 「migrate-prod → deploy-prod」 사이 15 ~ 20분이 문제가 없었다. 이번 판은 0037 이 쓰기 큐 칸 이름을 바꾸고(`expect → confirm`) 0038 이 옛 동기화가 읽는 `partner_outbox` 를 지웠다. 그 창 동안 옛 코드의 쓰기 큐 · 10초 동기화가 오류를 낸다. 병원 마감 뒤 옛 worker · scheduler 를 멈추고 이전 → 배포로 dev 의 「이전 → 바로 새 코드」를 손으로 만들었다.
  - 무엇이 어려웠나: 사용자는 「dev 에 이미 올렸잖아」 — dev 는 한 실행 안에서 이전 → 새 코드라 창이 몇 초다. 두 환경의 배포 꼴 차이를 표로 보여 주고 나서야 정리됐다. 같은 이유로 **이미지만 되돌리는 롤백이 이 판에는 안 통한다**(downgrade 먼저 · 실물 미검증).
  - 근거: `backend/migrations/versions/20261201_0037_*` · `20261201_0038_*` · `.github/workflows/deploy-prod.yaml:3` · migrate-prod run 47091768508 · deploy-prod run 47092031402

- **스토어 출시를 서버 배포 뒤로 묶기**
  - 왜 이걸 골랐나: 새 앱이 옛 prod 서버에 붙으면 `/api/writes` 가 없다. iOS 는 수동 출시(MANUAL)로 심사를 먼저 걸 수 있지만, Android 는 검토 통과 즉시 출시될 수 있다. 그래서 iOS 는 먼저 제출, Android 는 서버 배포 뒤로 미루려 했다.
  - 무엇이 어려웠나: Android 를 미룬 건 내가 혼자 정한 순서였고, 사용자 「안드로이드 지금 제출해 · 뭔 소리야」. 검토가 몇 시간 걸리고 배포가 이미 진행 중이라 위험은 거의 없었다. `play_upload.py` 는 정식 앱을 alpha 로만 묶어 두어 워커가 저장소 밖 스크립트로 production 트랙을 지정했다(소스 무수정).
  - 근거: `mobile-build-2-report.md` · `mobile-build-3-report.md`

## 3. 막혔던 것 / 사고

- **Android 제출을 묻지 않고 미룸** — 위 §2. 「순서상 안전」이라도 사용자가 「제출하라」고 한 것을 코디가 늦추면 안 된다. 위험을 한 줄로 말하고 바로 했어야 했다.
- **prod 준비 점검을 배포 직전에야 함** — 「배포하자」 직전에 migration 을 열어 보고 창 문제를 찾았다. 전날 「준비됐다」 판단 때 0037 · 0038 을 봤어야 했다.
- **dev 에 다른 개발자 머지(#319 · #320)** — 배포 대상을 사용자 지정 sha(`03262824`)로 고정해 그 둘은 prod 에 안 나갔다. #314(0034 ~ 0036)는 이 판에 같이 나갔다.

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-03 | 앱도 새로: dev 빌드 · prod 빌드 · prod 심사 재제출 | 사용자 |
| 2026-12-03 | dev = iOS TestFlight 만 | 사용자 |
| 2026-12-03 | 앱 sha = `03262824`(#319 · #320 은 app 변경 0) · 0.3.2 | 코디 |
| 2026-12-03 | iOS 지금 심사 제출 · 수동 출시 | 사용자 「어차피 바로 적용 안 되잖아」 |
| 2026-12-03 | ~~Android 는 서버 배포 뒤 제출~~ → 지금 제출 | 사용자 「안드로이드 지금 제출해」 |
| 2026-12-03 | prod 배포 = 병원 마감 뒤 · 옛 worker · scheduler 멈춤 → 이전 → 배포 · 대상 `03262824` | 사용자 「마지막 손님 갔다 · 배포하자」 · 코디(0037 · 0038 창) |
| 2026-12-03 | prod 예약현황 메뉴 막힘 유지(임시 board_only) | 사용자 「안 눌리는 게 맞아」 |

## 5. 날짜별 로그

- `2026-12-03` dev TestFlight 0.3.2 (6) · 정식 0.3.2 빌드 · iOS 심사 제출(MANUAL) · Android alpha → production 제출 · prod 서버 `03262824` 배포(옛 worker · scheduler 멈춤 · migrate 0040) · 15분 감시 · 명동점 펜차트 백필 64

## 6. 산출물

- code PR: 없음(빌드 · 배포만 — 코드 원천 CENTURION_DAY#318 `03262824`)
- spec PR: 없음
- 앱: DAY Dev iOS 0.3.2 (6) · 정식 iOS 0.3.2 (7) · Android `7 (0.3.2)`(사본 `~/.config/day/android/out/DAY-0.3.2-7.aab`)
- 리포트: `mobile-build-1-report.md`(dev · 정식 상태 조회) · `mobile-build-2-report.md`(정식 빌드 · iOS 제출) · `mobile-build-3-report.md`(Android production)

## 7. 잔여

- **iOS 0.3.2 심사 통과 시 수동 출시**(누가 누를지 사용자 답 대기)
- Android `7 (0.3.2)` Google 검토 결과
- 롤백 경로: 이미지만 되돌리면 안 됨 · downgrade 0040 → 0033 실물 미검증
- KOS 값 목록 밖 경고 2종(`reservation_rule.zone_occupancy_policy=MULTIPLE_ZONES_ALLOWED` · `reservation_rule_event.event_type=…ReservationRuleTitleChangedEvent`) — 허용 목록 추가(작은 후속)
- `play_upload.py` 정식 production 승격 명령 없음(이번엔 저장소 밖 스크립트)
- prod 예약현황 메뉴 임시 막힘(`menu.board_only`) — 열 때 코드 변경 필요
- 2027-04 전: iOS 27 SDK · 배포 대상 15.0(90725 · 90068)

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-app-build-re1/README|day-app-build-re1]]
<!-- work-links:end -->
