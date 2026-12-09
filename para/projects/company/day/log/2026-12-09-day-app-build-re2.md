# 작업 요약 — day-app-build-re2 (day)

기간: `2026-12-09` ~ `2026-12-09`
결과: DAY Dev iOS **0.3.3 (7)** TestFlight VALID · 내부 테스트 자동(12-09 09:34). 정식 앱 · Android · 심사 제출은 하지 않음(다음 prod 배포 때 서버와 짝). 코드 · 스펙 변경 없음.

## 1. 무엇을 했나

day-reservations-fix3(#345 · #346)가 dev 서버에 나간 뒤, 사용자가 앱도 dev · prod · Google 까지 올려 심사를 받자고 했다. 코디가 확인해 보니 prod 서버(stg/prod `639801ef`)에는 fix3 가 없고, dev 와의 앱 차이 5커밋 중 3개는 다른 개발자의 권한 · 문구 변경이었다. 이 사실을 알리자 사용자가 「지금 쓰는 앱은 문제없으니 정식은 다음 배포 때」로 정했고, DAY Dev 판만 iOS TestFlight 에 올려 써 보기로 했다. mobile 워커 한 번으로 `c7fbba19` 를 빌드해 0.3.3 (7)을 올렸다.

## 2. 적용한 기술·개념

- **앱 출시를 서버 배포와 짝으로 — 어느 서버에 붙는 판인지 먼저 본다** · [[client-server-release-pairing]]
  - 왜 이걸 골랐나: 정식 앱은 prod 서버에 붙는다. prod 에 fix3 가 없는데 정식 앱을 심사에 넣으면, iOS 는 수동 출시로 막을 수 있어도 Android 는 검토 통과 즉시 출시될 수 있다. 그러면 새 앱이 옛 서버에 붙는다. 새 API 경로는 없고 새 칸도 비어 있어도 되게 만들었지만, 옛 prod 서버에서 돌려 본 적은 없다. 반대로 DAY Dev 앱은 이미 fix3 가 나간 dev 서버에 붙으므로 지금 올려도 짝이 맞는다. 그래서 dev 만 먼저 올렸다. 지난 day-app-build-re1 에서 정한 「스토어 출시를 서버 배포 뒤로 묶기」와 같은 판단이다.
  - 무엇이 어려웠나: 「빌드해서 다 올리자」는 요청에 바로 발주하지 않고, 브랜치별 sha(`origin/stg` · `origin/dev`)와 `app/` 차이부터 봤다. 그 결과 다른 개발자의 앱 변경 3건이 섞여 있다는 것도 드러났다. 정식 빌드는 다음 prod 배포 sha 로 하면 그 변경도 서버와 함께 맞춰 나간다.
  - 근거: `git diff --stat origin/stg origin/dev -- app/`(12파일) · `git log origin/stg..origin/dev -- app/`(5커밋) · `mobile-build-1-report.md`

## 3. 막혔던 것 / 사고

- 없음. 빌드 · 검증 · 업로드 · 처리가 한 번에 끝났다. 경고는 지난번과 같다(90068 · 90725 · archive 경고 4개).

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-09 | ~~dev · prod 빌드 · Google 까지 올리고 심사~~ → 정식 · Android · 심사는 다음 prod 배포 때 서버와 짝 | 사용자 「담에 배포해도 되는 거네 · 지금 쓰는 앱 문제없잖아」(prod 서버에 fix3 없음 확인 뒤) |
| 2026-12-09 | DAY Dev 판만 iOS TestFlight | 사용자 |
| 2026-12-09 | 빌드 커밋 `c7fbba19`(origin/dev · #346) · 0.3.3 · 빌드 번호는 ASC 조회(→ 7) | 코디 |

## 5. 날짜별 로그

- `2026-12-09` prod 서버와 dev 의 앱 차이를 확인하고 정식은 다음 배포로 미룸 · mobile 발주 · DAY Dev iOS 0.3.3 (7) 업로드 09:32 · VALID · 내부 테스트 09:34

## 6. 산출물

- spec PR: 없음
- code PR: 없음(빌드만 · 코드 원천 CENTURION_DAY#345 `3be71269` · #346 `c7fbba19`)
- 앱: DAY Dev iOS `day.medisolveai.dev` 0.3.3 (7) — TestFlight 내부 `IN_BETA_TESTING`
- 리포트: `mobile-build-1-report.md`

## 7. 잔여

- 사용자 실기기에서 DAY Dev 0.3.3 (7) 확인
- 정식 앱(iOS · Android) 빌드 · 심사 = 다음 prod 배포 sha 와 짝. 다른 개발자 앱 변경 3건(시술 사진 열람 권한 · 수납 상태 문구 · 수납 표시 권한)이 같이 나간다
- 다음 DAY Dev iOS 빌드 번호 8 이상
- 2027-04 전: iOS 배포 대상 15.0 · Xcode 27(90068 · 90725)

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-app-build-re2/README|day-app-build-re2]]
<!-- work-links:end -->
