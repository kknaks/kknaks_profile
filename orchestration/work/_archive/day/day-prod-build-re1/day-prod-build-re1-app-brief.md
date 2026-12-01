
# [mobile] 정식 DAY 0.3.0 빌드 · 업로드 — iOS TestFlight · Android alpha (심사 제출 금지)

너는 **day `mobile` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-app/orchestration/roles/day/mobile/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-prod-build-re1` (= `origin/dev` `3543d8b2` · #295 · #296 · #298 포함). 빌드 전 `git fetch origin && git log -1 origin/dev` 가 `3543d8b2` 인지 확인 — 다르면 멈추고 보고.

**이번 task 에 한해 정식 앱(`day.medisolveai`) 서명 · export · 업로드 허용**(사용자 11-27 「배포 승인 받아야 하니까 먼저 빌드 올려달라」). **심사 제출 · 출시 · 테스터 그룹 변경 · Play 프로덕션 승격 금지.**

## 1. SSOT — 먼저 읽을 것

- 정식 iOS 지난 업로드(성공 절차): `/Users/kknaks/orca/workspaces/kknaks_profile/day-app/orchestration/work/_archive/day/prod-deploy-re1/mobile-prod-upload-brief.md` · 같은 폴더 `mobile-prod-upload-report.md` — 빌드 계약 · 단계 그대로(경로는 `_archive/day/` 아래로 읽어라)
- 정식 Android 지난 업로드: `/Users/kknaks/orca/workspaces/kknaks_profile/day-app/orchestration/work/_archive/day/android-app/app-6-report.md`(play_upload.py · 정식 = alpha 트랙만)
- 이번 DAY Dev 0.3.0 업로드(같은 코드 · 확인 항목 기준): `/Users/kknaks/orca/workspaces/kknaks_profile/day-app/orchestration/work/_archive/day/day-app-re1/mobile-build-2-report.md`
- 자격: `~/.config/day/apple/credentials.local.json` · `~/.config/day/android/`(업로드 키 · `google-services.json` · `play-service-account.json`). `~/.appstoreconnect/private_keys` 의 키는 DAY 키가 아니다 — 쓰지 마라.

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY Dev 0.3.0 (5) / vc5 는 이미 올라갔다. 같은 코드로 정식 앱을 만들어 올려 둔다(사용자가 배포 승인을 받기 위한 빌드). prod 서버는 아직 `de0d0dab`(0030 없음)이라 정식 앱으로 새 기능 실물 확인은 하지 않는다 — 빌드 · 서명 · 업로드 · 처리 상태까지만.

## 3. 계약

- 진입점 **`--target=lib/main.dart`** 명시(촬영용 target 이 섞이면 업로드 금지)
- `--build-name 0.3.0`
- iOS `--build-number` = 정식 ASC builds 를 read-only 조회해 **아직 없는 다음 번호**(예상 3 · DAY Dev 와 혼동 금지)
- Android versionCode = 정식 `day.medisolveai` 모든 트랙의 최대 versionCode + 1(예상 4 · 조회로 확정)
- dart-define: `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` · iOS `DAY_APNS_ENV=production` · iOS `DAY_BUNDLE_ID=day.medisolveai` · `DAY_DISPLAY_NAME=DAY` · Android `DAY_APPLICATION_ID=day.medisolveai` · `DAY_APP_NAME=DAY` — 지난 정식 빌드 값과 다르면 지난 값을 따르고 차이를 보고
- Android 업로드 = `play_upload.py upload --package day.medisolveai --track alpha … --expect-version-code <N> --release-name '<N> (0.3.0)'` · 먼저 `--dry-run` 으로 validate ok 확인 뒤 실제. 출시 노트(ko-KR) = 「0.3.0 — 차트 웹 기능 · 예약현황 탭 · 문진 QR · 여권 스캔 · 태블릿에 보내기」(DAY Dev 와 같은 글)
- AAB 사본 `~/.config/day/android/out/DAY-0.3.0-<N>.aab`(600)

## 4. 먼저 읽을 핵심 파일

- `app/ios/Runner/Info.plist` — 「고객 여권의 정보면을 읽기 위해」 카메라 문구가 있어야 한다
- `app/android/play_upload.py` — 트랙 짝 검사

## 5. allowed_paths — 이 밖은 건드리지 마라

- `app/build/` 아래 생성물 · 로그(무시 폴더) · 빌드 중 복사한 `app/android/app/google-services.json`(끝나면 지움)
- `~/.config/day/android/out/` 사본 하나
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-app/orchestration/work/day-prod-build-re1/mobile-build-report.md`
- app/ 소스 · backend · env 수정 금지

## 6. 구현 단계

1. origin/dev sha · Info.plist 문구 확인
2. 정식 ASC builds 조회 → iOS 번호 · Play 정식 트랙 조회 → versionCode 확정
3. iOS: config-only(계약 define · target) → 서명 없는 archive → 앱에만 `Runner.entitlements` ad-hoc → app-store-connect 자동 export → `altool --validate-app` → `--upload-app` → ASC 처리 VALID 까지(60초 이하 간격 · 최대 20분)
4. Android: google-services.json 복사 → `flutter build appbundle --release`(계약 define · 업로드 키) → 지움 → 사본 → dry-run → 실제 alpha 업로드
5. 산출물 확인 — iOS: bundle · 이름 · 버전 · 빌드 · `aps-environment=production` · 암호화 false · 프로파일 · `codesign --verify --deep --strict` · App.framework 서버 주소 = prod(+dev 허용 origin)만 · Vision 링크. Android: package · vc · versionName · **google_app_id = 정식 앱 id(dev id 없음)** · CAMERA · PassportScanActivity · ML Kit · `DayMessagingService` · 서명 = 업로드 키 · libapp.so 서버 주소
6. 워크트리 정리 — google-services.json 지움 · 풀어 본 폴더 지움 · `git status` 깨끗

## 7. 범위 제약 — 하지 말 것

- 심사 제출 · App Store 버전 레코드에 빌드 연결 · 출시 · 외부 테스트 제출 · 테스터 그룹 변경 · Play 프로덕션 승격 · 트랙 rollout 변경 금지(사용자 몫)
- prod 서버 · Key Vault · DB 접속 금지(이번 범위 아님)
- 사용자 기기 · 시뮬레이터 · 로컬 스택 · 실행 중 프로세스 무접촉
- 커밋 · push · PR 금지
- 키 id · issuer · Team ID · 키 내용 · 토큰 출력 금지(리포트 마스킹)

## 8. 검증

- 수용: iOS UPLOAD SUCCEEDED + ASC VALID · Android edits.commit ok + alpha 트랙에 `<N> (0.3.0)`. 실패면 Apple · Google 메시지 그대로 보고 — 성공으로 추정하지 않는다
- 경고는 전문을 리포트에(DAY Dev 때와 같은 90068 · 90725 · KGP 는 「같음」으로 표기 가능)
- 리포트 끝에 「사용자가 다음에 할 것」: iOS 0.3.0 버전 레코드 · 빌드 연결 · 심사 제출 / Android alpha → 프로덕션 승격 — 그리고 **prod 서버(0030) · prod FCM 키가 출시 전에 먼저 필요**하다는 한 줄

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_414d6113-407d-486b-ab54-10a4a6b455cb --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "mobile 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_414d6113-407d-486b-ab54-10a4a6b455cb \
  --text "[worker_done] mobile 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_414d6113-407d-486b-ab54-10a4a6b455cb --text "[질문] mobile: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
