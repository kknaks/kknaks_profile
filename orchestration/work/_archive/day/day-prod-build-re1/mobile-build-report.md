# [mobile] 정식 DAY 0.3.0 빌드 · 업로드 결과 보고 — iOS TestFlight 빌드 4 · Android alpha vc4

## 상태: done — iOS `0.3.0 (4)` UPLOAD SUCCEEDED + ASC **VALID** · Android alpha `4 (0.3.0)` **edits.commit ok**

- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-prod-build-re1` · `kknaksss/day-prod-build-re1` · HEAD **`3543d8b2`** = `git fetch origin && git log -1 origin/dev`(일치 확인 후 빌드).
- `app/ios/Runner/Info.plist` 에 「고객 여권의 정보면을 읽기 위해」 카메라 문구 확인(IPA 안에도 같음).
- 진입점 **`--target=lib/main.dart`**(iOS · Android 둘 다 명시). 소스 수정 0 · 커밋 · push · PR 0.
- 심사 제출 · App Store 버전 레코드 생성/빌드 연결 · 출시 · 외부 테스트 제출 · 테스터/그룹 변경 · Play 프로덕션 승격 · rollout 변경 **0**. prod 서버 · Key Vault · DB 접속 0. 기기 · 시뮬레이터 · 로컬 스택 무접촉.
- Key ID · Issuer · Team ID · 키 · 토큰은 적지 않았다(credentials 에서 셸 변수로만 · altool 로그는 가려서 저장). `~/.appstoreconnect/private_keys` 는 쓰지 않았다.

## 번호 확정(read-only 조회)

| 대상 | 조회 결과 | 확정 | 브리프 예상 |
|---|---|---|---|
| 정식 ASC builds(`day.medisolveai` · 앱 6833456680) | 0.1.0 (1) · (2) · (3) 모두 VALID · appStoreVersion `0.1.0` = **WAITING_FOR_REVIEW** | **build-number 4** | 3 → **다름**(빌드 3 이 이미 있음 · 2026-11-12 업로드) |
| Play `day.medisolveai` 트랙 | production `3 (0.1.0)` · alpha `3 (0.1.0)` · beta/internal 없음 | **versionCode 4** | 4 → 같음 |

- 참고: 정식 앱 버전 0.1.0 이 지금 **심사 대기(WAITING_FOR_REVIEW)** 다. 이번 0.3.0 (4) 는 TestFlight 빌드만 생겼고 그 버전에 손대지 않았다.

## iOS — 정식 DAY `day.medisolveai` 0.3.0 (4)

절차 = 지난 정식 업로드와 같음(config-only → 서명 없이 archive → 앱만 `Runner.entitlements` ad-hoc → app-store-connect 자동 export → validate → upload). 모든 단계 1회. 산출물 · 로그 `app/build/prod3/`(무시 폴더).

| 단계 | 결과 |
|---|---|
| `fvm flutter build ios --release --config-only --target=lib/main.dart --build-name=0.3.0 --build-number=4` + define 4 | OK. `Generated.xcconfig` = `FLUTTER_TARGET=lib/main.dart` · 0.3.0 · 4 · DART_DEFINES 디코드 = `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` · `DAY_APNS_ENV=production` |
| archive(`DAY_BUNDLE_ID=day.medisolveai` · `DAY_DISPLAY_NAME=DAY` · `CODE_SIGNING_ALLOWED=NO`) | **ARCHIVE SUCCEEDED**(58s) |
| ad-hoc entitlements 서명(앱만) | OK |
| export(app-store-connect · automatic · `-allowProvisioningUpdates` · DAY API 키) | **EXPORT SUCCEEDED** · `DAY.ipa` 22,609,603 bytes · sha256 `0a6606c780d0f1e012281bee3cdcc2949d6b27ee14631a7e71d0c1c4e4b6dadb` |
| `altool --validate-app` | **VERIFY SUCCEEDED with no errors, 2 warnings**(90725 · 90068) |
| `altool --upload-app` | **UPLOAD SUCCEEDED with no errors, 2 warnings** · 22,609,603 bytes · 11:19:32 KST · Delivery UUID `de731189-566c-431b-922a-78a9a6506cb6` |
| ASC 처리(45초 간격 GET) | 11:22:43 **VALID**(업로드 뒤 약 3분) |

### ASC 빌드 상태(정식)
| 항목 | 값 |
|---|---|
| build resource id | `de731189-566c-431b-922a-78a9a6506cb6` |
| 버전 · 빌드 | 0.3.0 · 4 |
| processingState | **VALID** |
| usesNonExemptEncryption | false |
| expired · minOsVersion | false · 13.0 |
| 내부 · 외부 | `IN_BETA_TESTING`(기존 내부 그룹 자동 배포 — 그룹 · 테스터 손대지 않음) · `READY_FOR_BETA_SUBMISSION`(제출 안 함) |

### IPA 확인
| 항목 | 값 | 결과 |
|---|---|---|
| `CFBundleIdentifier` · `CFBundleDisplayName` · `CFBundleName` | `day.medisolveai` · `DAY` · `DAY` | OK |
| `CFBundleShortVersionString` · `CFBundleVersion` | `0.3.0` · `4` | OK |
| `ITSAppUsesNonExemptEncryption` | `false` | OK |
| `NSCameraUsageDescription` | 「채팅으로 보낼 사진과 차트에 올릴 시술 전후 사진을 찍고, 고객 여권의 정보면을 읽기 위해 카메라를 사용합니다. 찍은 사진은 사진첩에 저장하지 않습니다.」 | OK |
| 아이콘 | `AppIcon60x60@2x.png` · `AppIcon76x76@2x~ipad.png` | OK |
| entitlements | **`aps-environment = production`** · `beta-reports-active = 1` · `get-task-allow = 0` · application-identifier `<가림>.day.medisolveai` | OK |
| 서명 | `Apple Distribution: Medisolve AI Co., Ltd. (<가림>)` · **`codesign --verify --deep --strict` 통과** · Frameworks 3(App · Flutter · flutter_pcm_sound) 모두 배포 서명 | OK |
| 프로파일 | `iOS Team Store Provisioning Profile: day.medisolveai` · AppIDName `DAY` · aps production · ProvisionedDevices 없음 · 만료 2027-11-11(지난 정식 업로드 때 만든 것 재사용) | OK |
| 여권 스캔 네이티브 | `Runner` 가 `Vision.framework` · `AVFoundation.framework` 링크 | OK |
| 서버 주소(`App.framework`) | `https://day.medisolveai.com` 2 · `https://day-dev.medisolveai.com` 1 · `https://day.medisolveai.com/privacy`(개인정보 고정 링크 · 지난 빌드와 같음) · 그 밖은 Flutter 문서 · pub.dev · github | OK |
| 촬영 target · fixture 혼입 | 바이트 검색(UTF-8 · UTF-16LE) 양성 대조 `로그아웃` 3 · `통역하기` 1 · `시술현황` 1 · `interpret-open` 1 · `day/push` 1 · `여권` 6 → 검색 유효. 표지 26개(`store_capture` · `prod.day.test` · `dev.day.test` · `keepalive` · 데모 인물/문장 · `Fake*` · `InterpDouble` · `MockClient` · `package:http/testing` · `test/support` 등 지난 정식 업로드와 같은 목록) **합계 0** | OK |

### 새 서명 자산
- 프로비저닝 프로파일 폴더 12 → 12(새 파일 0) · 인증서 · 기기 · App ID 변경 0. 기존 클라우드 배포 인증서 · App Store 프로파일 재사용.

### 경고 전문
- validate · upload(DAY Dev 0.3.0 과 **같음**):
  - **90725** `SDK version issue. This app was built with the iOS 26.2 SDK. Starting April 2027, iOS and iPadOS apps must be built with the iOS 27 SDK or later, included in Xcode 27 or later, in order to be uploaded to App Store Connect or submitted for distribution.`
  - **90068** `Deployment target too low. Your app targets iOS 13.0. Starting in April 2027, iOS apps must target 15.0 or later to be uploaded to App Store Connect or submitted for distribution.`
- archive(DAY Dev 0.3.0 과 같음): `AVKeyValueStatus` deprecated(video_player_avfoundation-2.12.1 `FVPAVFactory.h:38`) · flutter_tts `allowBluetooth` deprecated(`AudioCategoryOptions.swift:25`) · flutter_tts `Sendable` non-Sendable `AVSpeechSynthesizer`(`SwiftFlutterTtsPlugin.swift:10`) · `appintentsmetadataprocessor … Metadata extraction skipped. No AppIntents.framework dependency found.`
- config: `flutter_pcm_sound, flutter_tts` Swift Package Manager 미지원 안내(같음). 앱 코드 경고 0 · Vision 관련 0.

## Android — 정식 DAY `day.medisolveai` 0.3.0 (versionCode 4)

| 단계 | 결과 |
|---|---|
| `google-services.json` 복사(무시 파일 확인) → 빌드 → **지움** | OK |
| `fvm flutter build appbundle --release --target=lib/main.dart --build-name 0.3.0 --build-number 4` + `DAY_APPLICATION_ID=day.medisolveai` · `DAY_APP_NAME=DAY` · `DAY_UPLOAD_KEY_PROPERTIES` · `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` | ✓ 72.3MB |
| 사본 `~/.config/day/android/out/DAY-0.3.0-4.aab`(600) | 72,291,309 bytes · sha256 `f5e272c8afc17a3fca8a7fc4d649936edfc867df25d001681d66e6e193c9da28`(빌드 출력과 같음) |
| `play_upload.py upload --package day.medisolveai --track alpha … --expect-version-code 4 --release-name '4 (0.3.0)' --dry-run` | bundles.upload vc 4 · tracks.update · **edits.validate ok** · edit 삭제 |
| 같은 명령 실제 | **edits.commit ok** → `alpha: name='4 (0.3.0)' versionCodes=['4'] status=completed notes='ko-KR: 0.3.0 — 차트 웹 기능 · 예약현황 탭 · 문진 QR · 여권 스캔 · 태블릿에 보내기'` · 11:24 KST |
| 커밋 뒤 트랙 다시 읽기 | production `3 (0.1.0)` **그대로** · alpha `4 (0.3.0)` · beta/internal 없음 |

### AAB 확인
| 항목 | 값 | 결과 |
|---|---|---|
| package · versionCode · versionName | `day.medisolveai` · 4 · `0.3.0`(merged release manifest · AAB proto manifest 의 package 문자열) | OK |
| Firebase `google_app_id` | 리소스 있음 · **정식 앱 id 있음 · dev 앱 id 없음**(google-services.json 과 바이트 대조 · 값 미출력) · `DAY Dev` 문자열 0 | OK |
| CAMERA | `android.permission.CAMERA` · `android.hardware.camera.any` | OK |
| 여권 스캔 | `day.medisolveai.PassportScanActivity` · ML Kit(`MlKitInitProvider` · `MlKitComponentDiscoveryService` · `TextRegistrar`) · `libmlkit_google_ocr_pipeline.so` · CameraX `libimage_processing_util_jni.so` · `libsurface_util_jni.so` | OK |
| 푸시 | `DayMessagingService` · `AcceptReceiver` · `POST_NOTIFICATIONS` · c2dm RECEIVE | OK |
| 서명 | `jar verified` · SHA-256 `92:75:54:AE:…:F9:A9:69:AD` = **업로드 키 keystore 지문과 일치**(대조 · 지난 빌드와 같음) | OK |
| 서버 주소(`libapp.so`) | `https://day.medisolveai.com` 2 · `https://day-dev.medisolveai.com` 1 · `/privacy` 고정 링크 · 그 밖 Flutter 문서 · pub.dev | OK |

### 빌드 경고 전문(DAY Dev 0.3.0 과 **같음**)
- KGP: `WARNING: Your app uses the following plugins that apply Kotlin Gradle Plugin (KGP): flutter_image_compress_common, flutter_tts, photo_manager` — 「Future versions of Flutter will fail to build …」
- `Warning: SDK processing. This version only understands SDK XML versions up to 3 but an SDK XML file of version 4 was encountered. …`

## 계약 대조
| 항목 | 결과 |
|---|---|
| `--target=lib/main.dart` · `--build-name 0.3.0` | 같음 |
| iOS build-number = 없는 다음 번호 | 4(브리프 예상 3 과 다름 — 조회 결과가 정본) |
| Android vc = 모든 트랙 최대 + 1 | 4(같음) |
| dart-define · 식별자 · 이름 | 브리프 계약 그대로. 지난 정식 iOS(0.1.0)와 같은 값 · 차이 0. Android 는 `DAY_REQUIRE_ENVIRONMENT=true` 를 브리프대로 넣었다(DAY Dev Android 리포트엔 이 define 언급 없음) |
| 출시 노트 | DAY Dev 와 같은 글 |

## 정리 · git
- `app/android/app/google-services.json` 지움 · 풀어 본 IPA · AAB 폴더 지움. 산출물 · 로그는 `app/build/prod3/`(무시 폴더): `config.log` · `archive.log` · `export.log` · `validate.log` · `upload.log` · `poll.log` · `aab.log` · `play-*.log` · `asc-builds-before.log` · `DAY.xcarchive` · `ipa/` · `profile.plist` · `ExportOptions.plist`(600 · teamID) · `env.sh`(값 없음 · 실행 시 credentials 읽음) · GET 전용 조회 스크립트 2.
- `config.log` 에 Flutter 가 고른 로컬 개발 서명 identity 이름 한 줄이 있다(무시 경로 · 지난번과 같음).
- `git status` = `nothing to commit, working tree clean` · HEAD `3543d8b2`.

## 사용자가 다음에 할 것
1. **iOS**: App Store Connect 에서 0.3.0 버전 레코드를 만들고 빌드 `0.3.0 (4)`(id `de731189-…`) 연결 → 심사 제출. 지금 0.1.0 이 WAITING_FOR_REVIEW 이므로 0.1.0 심사를 어떻게 할지(취소 후 0.3.0 으로 갈지 등) 먼저 정해야 한다.
2. **Android**: Play Console 에서 alpha `4 (0.3.0)` → 프로덕션 승격.
3. **출시 전에 prod 서버(0030 포함 배포)와 prod FCM 키가 먼저 필요하다** — 지금 prod 서버는 `de0d0dab`(0030 없음)이라 정식 앱 새 기능 실물 확인을 하지 않았다.
4. 2027-04 전: iOS 배포 대상 15.0 · Xcode 27(90068 · 90725) · KGP 플러그인 3개 갱신.
