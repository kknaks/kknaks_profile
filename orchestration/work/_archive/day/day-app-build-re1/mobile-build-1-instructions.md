# [mobile] DAY Dev iOS TestFlight 빌드 · 업로드 — 쓰기 원칙(#318) 앱 반영

너는 day `mobile` 워커다. 역할 = 브리프 §1 의 role.md(+ 같은 폴더). 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-app-build-re1`. 빌드는 **`git fetch origin && git checkout --detach 03262824`** 위에서(= CENTURION_DAY#318 dev 스쿼시 — 앱 `writeStatus` · `GET /api/writes/{writeId}` 1초 조회 · 409 · 오류 토스트 글자 6 · KOS 미반영 · [다시 시도] 없앰). 뒤 dev 머지 #319 · #320 은 `app/` 변경 0 이라 앱 코드는 같다 — 확인만(`git diff --stat 03262824 origin/dev -- app` 비어야 함 · 아니면 멈추고 보고).

사용자 12-03: **dev 는 TestFlight(iOS)만**. Android internal · 정식 앱(`day.medisolveai`) 빌드 · 업로드 · 심사 제출 · 테스터 그룹 변경 금지.

## 절차 원천(그대로)
- DAY Dev 지난 업로드: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-app-re1/mobile-build-2-instructions.md` · `mobile-build-2-report.md` · 그 원천 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-mobile-v2/mobile-build-instructions.md` · `mobile-build-report.md` — iOS config-only(`--target=lib/main.dart`) → 서명 없는 archive → export → `altool --validate-app` → `--upload-app` → ASC 처리 VALID 까지(60초 이하 간격 · 최대 20분). 자격 `~/.config/day/apple/credentials.local.json`(값 · 키 id · issuer 출력 금지).
- dart-define = 지난 DAY Dev 와 같은 값(`DAY_LOGIN_ENTRY` · `DAY_ALLOWED_ORIGINS` = `https://day-dev.medisolveai.com` · `DAY_APNS_ENV=production` · `DAY_BUNDLE_ID=day.medisolveai.dev` · `DAY_DISPLAY_NAME=DAY Dev`).

## 값
- `--build-name 0.3.2` · iOS `--build-number` = DAY Dev ASC builds read-only 조회로 **아직 없는 다음 번호**(지난 0.3.0 (5) — 조회로 확정).

## 확인 · 보고
- 산출물 안 서버 주소 = dev 도메인만 · Info.plist 카메라 문구 · bundle · 버전 · 빌드 · `codesign --verify --deep --strict` · 업로드 결과 · TestFlight 처리 상태(VALID · 내부 테스트 `IN_BETA_TESTING` 이 지난번처럼 자동으로 붙는지).
- 끝나면 워크트리 `git checkout kknaksss/day-app-build-re1` 로 되돌리고 `git status` 깨끗. 사용자 기기 · 시뮬레이터 · 로컬 스택 · 실행 중 프로세스 건드리지 마라.
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-app-build-re1/mobile-build-1-report.md`. 완료 보고 = 브리프 §9 두 채널(subject 「mobile 완료: dev TestFlight」).

## 따로 하나(읽기만)
- 정식 앱(`day.medisolveai`) App Store Connect 의 **버전 0.3.1 심사 상태**(appStoreVersions · state)와 최신 정식 빌드 번호 · Play 정식 트랙 최대 versionCode 를 read-only 로 조회해 리포트에(바꾸지 마라).
