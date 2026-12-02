# [mobile] 정식 DAY 0.3.1 빌드 · 업로드 결과 보고 — iOS TestFlight 0.3.1 (6) · Android alpha vc6

## 상태: done(일부 보충 범위 막힘)
- iOS `0.3.1 (6)` **UPLOAD SUCCEEDED + ASC VALID**
- Android alpha `6 (0.3.1)` **edits.commit ok**
- 보충 ①(0.3.1 버전 레코드 만들기와 빌드 연결)은 **Apple 이 409 로 거부**했다. 레코드가 없으니 빌드 연결도 하지 않았다. 아래 §iOS 버전 레코드에 원인을 적었다.

## 수행 범위
- 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart` · `kknaksss/day-accept-autostart` · HEAD `4a9db72a`.
- `git fetch origin` 뒤 `git rev-parse origin/dev` = **`8f13d7ba`**(#313 머지 · dispatch 값과 같음). `git diff 8f13d7ba --stat -- app/` = **빈 결과**, 전체 diff 도 빈 결과다. 머지된 dev 와 같은 트리에서 빌드했다.
- `app/ios/Runner/Info.plist` 에 「고객 여권의 정보면을 읽기 위해」 카메라 문구가 있다(IPA 안에도 같다).
- 진입점은 iOS · Android 둘 다 **`--target=lib/main.dart`** 로 명시했다.
- 하지 않은 것(전부 0회):
  - 소스 수정 · 커밋 · push · PR
  - 심사 제출 · 출시 · 0.1.0 철회/출시 · 외부 테스트 제출 · 테스터/그룹 변경 · Play 프로덕션 승격 · rollout 변경
  - prod 서버 · Key Vault · DB 접속
  - 기기 · 시뮬레이터 · 로컬 스택 접촉
- Key ID · Issuer · Team ID · 키 · 토큰은 적지 않았다. 값은 credentials 를 읽는 셸 변수로만 썼고, altool 로그는 가려서 저장했다. `~/.appstoreconnect/private_keys` 는 쓰지 않았다.
- 디스크 여유(`df -h ~`): 시작 6.7Gi → 빌드 중 9.8~15Gi → 끝 11Gi. 3Gi 밑으로 내려간 적이 없다. 이 워크트리에는 지난 `app/build/` 산출물이 없어서 지울 것도 없었다. 다른 워크트리 · 캐시는 손대지 않았다.

## 번호 확정(read-only 조회)
| 대상 | 조회 결과 | 확정 | 브리프 예상 |
|---|---|---|---|
| 정식 ASC builds(`day.medisolveai` · 6833456680) | 0.1.0 (1)(2)(3) · 0.3.0 (4) · **0.3.0 (5)**(2026-11-30 업로드) 모두 VALID. appStoreVersion `0.1.0` = **PENDING_DEVELOPER_RELEASE**(releaseType MANUAL) | **build 6** | 5 → **다름**(빌드 5 가 이미 있음) |
| DAY Dev ASC(`day.medisolveai.dev`) | 최대 0.3.0 (5) · appStoreVersion 1.0 PREPARE_FOR_SUBMISSION | 0.3.1 이상 없음 | — |
| Play `day.medisolveai` | production `3 (0.1.0)` · alpha **`5 (0.3.0)`** · beta/internal 없음 | **versionCode 6** | 5 → **다름**(vc5 가 alpha 에 이미 있음 · `out/DAY-0.3.0-5.aab` 2026-11-30) |
| Play `day.medisolveai.dev` | internal `5 (0.3.0)` | 0.3.1 이상 없음 | — |

- 0.3.1 이상은 어디에도 없어서 멈추지 않았다.
- 번호는 계약의 규칙(없는 다음 번호 · 모든 트랙 최대 + 1)에 따라 조회 결과로 정했다. 지난번(예상 3 → 실제 4)과 같은 처리다.
- 브리프는 0.1.0 을 WAITING_FOR_REVIEW 로 적었지만, 실제 상태는 **PENDING_DEVELOPER_RELEASE**(심사 통과 · 수동 출시 대기)다.

## iOS — 정식 DAY `day.medisolveai` 0.3.1 (6)
절차는 직전 정식 0.3.0 (4) 와 같다: config-only → 서명 없이 archive → 앱에만 `Runner.entitlements` ad-hoc 서명 → app-store-connect 자동 export → validate → upload. 각 단계 1회. 산출물과 로그는 `app/build/rel031/`(무시 폴더)에 있다.

| 단계 | 결과 |
|---|---|
| `fvm flutter build ios --release --config-only --target=lib/main.dart --build-name=0.3.1 --build-number=6` + define 4개 | OK. `Generated.xcconfig` = `FLUTTER_TARGET=lib/main.dart` · 0.3.1 · 6. DART_DEFINES 디코드 = `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` · `DAY_APNS_ENV=production`(직전과 같음 · 차이 0) |
| archive(`DAY_BUNDLE_ID=day.medisolveai` · `DAY_DISPLAY_NAME=DAY` · `CODE_SIGNING_ALLOWED=NO`) | **ARCHIVE SUCCEEDED**(284s) |
| ad-hoc entitlements 서명(앱만) | OK |
| export(app-store-connect · automatic · `-allowProvisioningUpdates` · DAY API 키) | **EXPORT SUCCEEDED** · `DAY.ipa` 22,616,935 bytes · sha256 `c3ed239316db4114fb3ae14ffba4f1ba658ed0723e3e3881014ce8e9e57eec03` |
| `altool --validate-app` | **VERIFY SUCCEEDED with no errors, 2 warnings**(90725 · 90068) |
| `altool --upload-app` | **UPLOAD SUCCEEDED with no errors, 2 warnings** · 13:51:49 KST · Delivery UUID `63b03d77-fd79-49c3-8e9b-088674deb4a0` |
| ASC 처리(45초 간격 GET) | 13:59:40 **VALID**(업로드 뒤 약 8분) |

### ASC 빌드 상태
| 항목 | 값 |
|---|---|
| build resource id | `63b03d77-fd79-49c3-8e9b-088674deb4a0` |
| 버전 · 빌드 | 0.3.1 · 6 |
| processingState | **VALID** |
| usesNonExemptEncryption · expired · minOs | false · false · 13.0 |
| 내부 · 외부 | `IN_BETA_TESTING`(기존 내부 그룹에 자동 배포 · 그룹/테스터 손대지 않음) · `READY_FOR_BETA_SUBMISSION`(제출 안 함) |

### iOS 버전 레코드(보충 ①) — Apple 거부
- `POST /v1/appStoreVersions`(platform IOS · versionString 0.3.1 · app 6833456680 · 문구 칸 없이) 결과:
  `HTTP 409 ENTITY_ERROR.RELATIONSHIP.INVALID — "The provided entity includes a relationship with an invalid value" · detail "You cannot create a new version of the App in the current state." · pointer /data/relationships/app`
- 원인: 0.1.0 이 **PENDING_DEVELOPER_RELEASE**(심사 통과 · 수동 출시 대기)라서 Apple 이 새 버전을 만들지 못하게 막는다.
- 레코드가 없으므로 빌드 연결도 하지 않았다. 다시 읽어 봐도 appStoreVersion 은 0.1.0 하나뿐이고 상태도 그대로다.
- 0.1.0 은 출시하지도 철회하지도 않았다. 사용자 결정이 필요하다(아래 체크리스트).
- 스크립트는 `app/build/rel031/asc_version_031.py` 에 있다(이미 있으면 그대로 두고 연결만 하며, 문구는 다루지 않는다). 0.1.0 을 처리한 뒤 그대로 다시 실행하면 레코드 생성과 빌드 연결까지 한다. 로그는 `asc-version.log`.

### IPA 확인
| 항목 | 값 | 결과 |
|---|---|---|
| `CFBundleIdentifier` · `CFBundleDisplayName` · `CFBundleName` | `day.medisolveai` · `DAY` · `DAY` | OK |
| `CFBundleShortVersionString` · `CFBundleVersion` | `0.3.1` · `6` | OK |
| `ITSAppUsesNonExemptEncryption` | `false` | OK |
| `NSCameraUsageDescription` | 「…고객 여권의 정보면을 읽기 위해 카메라를 사용합니다. 찍은 사진은 사진첩에 저장하지 않습니다.」 | OK |
| 아이콘 | `AppIcon60x60@2x.png` · `AppIcon76x76@2x~ipad.png` | OK |
| entitlements | **`aps-environment = production`** · `beta-reports-active = 1` · `get-task-allow = 0` · application-identifier `<가림>.day.medisolveai` | OK |
| 서명 | `Apple Distribution: Medisolve AI Co., Ltd. (<가림>)` · **`codesign --verify --deep --strict` 통과** · Frameworks 3개(App · Flutter · flutter_pcm_sound) 모두 배포 서명 | OK |
| 프로파일 | `iOS Team Store Provisioning Profile: day.medisolveai` · AppIDName `DAY` · aps production · ProvisionedDevices 없음 · 만료 2027-11-11(기존 것 재사용) | OK |
| 여권 스캔 네이티브 | `Runner` 가 `Vision.framework` · `AVFoundation.framework` 를 링크 | OK |
| 서버 주소(`App.framework`) | `https://day.medisolveai.com` 2 · `https://day-dev.medisolveai.com` 1 · `https://day.medisolveai.com/privacy` 1. 그 밖 호스트는 api/docs.flutter.dev · pub.dev · github.com, 서명 블록의 apple.com(certs · crl · ocsp · www)뿐 | OK |
| 촬영 target · fixture 혼입 | 양성 대조(UTF-16LE): `로그아웃` 3 · `통역하기` 1 · `시술현황` 1 · `여권` 6, (UTF-8): `interpret-open` 1 · `day/push` 1 → 검색이 제대로 동작함을 확인. 표지 `store_capture` · `prod.day.test` · `dev.day.test` · `keepalive` · `InterpDouble` · `MockClient` · `package:http/testing` · `test/support` · `FakeDay` 는 UTF-8 · UTF-16 **합계 0** | OK |

### 새 서명 자산
- Xcode 프로비저닝 프로파일 폴더 13개, 가장 최근 파일이 2026-11-30 이라 이번에 새로 생긴 것은 0이다.
- 인증서 · 기기 · App ID 변경 0.

### 경고 전문
- validate · upload(직전 0.3.0 · DAY Dev 0.3.0 과 **같음**):
  - **90725** `SDK version issue. This app was built with the iOS 26.2 SDK. Starting April 2027, iOS and iPadOS apps must be built with the iOS 27 SDK or later, included in Xcode 27 or later, in order to be uploaded to App Store Connect or submitted for distribution.`
  - **90068** `Deployment target too low. Your app targets iOS 13.0. Starting in April 2027, iOS apps must target 15.0 or later to be uploaded to App Store Connect or submitted for distribution.`
- archive(같음):
  - `AVKeyValueStatus` deprecated(`FVPAVFactory.h:38`)
  - flutter_tts `allowBluetooth` deprecated(`AudioCategoryOptions.swift:25`)
  - flutter_tts `Sendable` / non-Sendable `AVSpeechSynthesizer`(`SwiftFlutterTtsPlugin.swift:10`)
  - `appintentsmetadataprocessor … Metadata extraction skipped. No AppIntents.framework dependency found.`
- config: `flutter_pcm_sound, flutter_tts` 가 Swift Package Manager 를 지원하지 않는다는 안내(같음).
- 앱 코드 경고 0.

## Android — 정식 DAY `day.medisolveai` 0.3.1 (versionCode 6)
| 단계 | 결과 |
|---|---|
| `google-services.json` 복사(`.gitignore:23` 무시 확인) → 빌드 → **지움** | OK(파일 없음 확인) |
| `fvm flutter build appbundle --release --target=lib/main.dart --build-name 0.3.1 --build-number 6` + `DAY_APPLICATION_ID=day.medisolveai` · `DAY_APP_NAME=DAY` · `DAY_UPLOAD_KEY_PROPERTIES` · `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` | ✓ 72.3MB(948s) · 직전 값과 같음 · 차이 0 |
| 사본 `~/.config/day/android/out/DAY-0.3.1-6.aab`(600) | 72,332,710 bytes · sha256 `f6066f4d77301fd2c2ae302e669c59c3cd17216d2d9d9d8f7d97b429b4fc4683`(빌드 출력과 같음) |
| `play_upload.py upload --package day.medisolveai --track alpha --aab …/DAY-0.3.1-6.aab --expect-version-code 6 --release-name '6 (0.3.1)' --notes '0.3.1 — 예약현황 30분 행 · 겹침 막기 · 건강 뱃지 · 문진 개선' --dry-run` | bundles.upload vc 6 · tracks.update · **edits.validate ok** · edit 삭제 |
| 같은 명령 실제 실행 | **edits.commit ok** → `alpha: name='6 (0.3.1)' versionCodes=['6'] status=completed notes='ko-KR: 0.3.1 — 예약현황 30분 행 · 겹침 막기 · 건강 뱃지 · 문진 개선'` |
| 커밋 뒤 트랙 다시 읽기 | production `3 (0.1.0)` **그대로** · alpha `6 (0.3.1)` · beta/internal 없음 |

- 출시 노트는 브리프 문장 그대로다. 모든 항목이 #311 PR 제목(「30분 행 · 겹침 막기 · … · 건강 뱃지 · … · 문진 /q」) 안에 있다.

### AAB 확인
| 항목 | 값 | 결과 |
|---|---|---|
| package · versionName | 매니페스트에 `day.medisolveai` 11 · `day.medisolveai.dev` 0 · `0.3.1` 1 · Play 가 받은 vc 6(`--expect-version-code 6` 통과) | OK |
| Firebase `google_app_id` | 리소스 1개 · **정식 앱 id 있음 · dev 앱 id 없음**(google-services.json 의 client 별 바이트 대조 · 값 미출력) · `DAY Dev` 문자열 0 | OK |
| CAMERA | `android.permission.CAMERA` · `android.hardware.camera.any` | OK |
| 여권 스캔 | `PassportScanActivity` · ML Kit(`MlKitInitProvider` · `MlKitComponentDiscoveryService`) · `libmlkit_google_ocr_pipeline.so` · `libimage_processing_util_jni.so` · `libsurface_util_jni.so` | OK |
| 푸시 | `DayMessagingService` · `AcceptReceiver` · `POST_NOTIFICATIONS` | OK |
| 서명 | `jar verified` · SHA-256 `92:75:54:AE…F9:A9:69:AD` = **업로드 키 keystore 지문과 일치**(직전과 같음 · Flutter jdk-dir 의 openjdk@17 keytool 사용) | OK |
| 서버 주소(`libapp.so`) | `https://day.medisolveai.com` 3(`/privacy` 포함) · `https://day-dev.medisolveai.com` 1. 그 밖 호스트는 api/docs.flutter.dev · pub.dev · github.com 뿐 | OK |

### 빌드 경고 전문(직전 0.3.0 과 **같음**)
- KGP: `WARNING: Your app uses the following plugins that apply Kotlin Gradle Plugin (KGP): flutter_image_compress_common, flutter_tts, photo_manager` / `Future versions of Flutter will fail to build if your app uses plugins that apply KGP.`
- `Warning: SDK processing. This version only understands SDK XML versions up to 3 but an SDK XML file of version 4 was encountered. …`

## 계약 대조
| 항목 | 결과 |
|---|---|
| `--target=lib/main.dart` · `--build-name 0.3.1` | 같음 |
| iOS build-number = 없는 다음 번호 | **6**(예상 5 와 다름 · 0.3.0 (5) 가 이미 있음) |
| Android vc = 모든 트랙 최대 + 1 | **6**(예상 5 와 다름 · alpha vc5 가 이미 있음) |
| dart-define · 식별자 · 이름 | 직전 정식 0.3.0 (4) 와 같음 · 차이 0 |
| AAB 사본 이름 | `DAY-0.3.1-6.aab`(600) |
| 보충 ① 버전 레코드 0.3.1 + 빌드 연결 | **Apple 409 로 막힘**(위 원문) · 문구 칸 손대지 않음 |
| 보충 ② Android alpha 까지 | 같음 · 프로덕션 승격 안 함 |

## 정리 · git
- `app/android/app/google-services.json` 지움. 풀어 본 IPA · AAB 폴더 지움.
- 산출물 · 로그는 `app/build/rel031/`(무시 폴더 · `app/build` 전체 1.5G)에 있다:
  - 빌드 로그: `config.log` · `archive.log` · `export.log` · `validate.log` · `upload.log` · `poll.log` · `aab.log`
  - 조회 · 업로드 로그: `asc-builds-before/after.log` · `asc-version.log` · `play-*.log`
  - 산출물: `DAY.xcarchive` · `ipa/` · `profile.plist` · `ExportOptions.plist`(600 · teamID 포함)
  - 스크립트: `env.sh`(값 없음 · 실행할 때 credentials 를 읽음) · `asc_builds.py` · `asc_poll.py`(GET 전용) · `asc_version_031.py`
- `config.log` 에 Flutter 가 고른 로컬 개발 서명 identity 이름이 한 줄 있다(무시 경로 · 지난번과 같음).
- ASC 스크립트는 `uv run --no-project --with pyjwt --with cryptography --with requests` 로 실행했다(시스템 python 에 jwt 가 없음).
- `git status` = `nothing to commit, working tree clean` · HEAD `4a9db72a`.

## 사용자가 제출 때 할 것(체크리스트)
**먼저: prod 서버에 #313(`8f13d7ba`)까지 배포돼 있어야 한다.** 지금 prod 서버는 `48f224c3` 이고, 정식 앱 새 기능은 실물로 확인하지 않았다.

### iOS(App Store Connect → 앱 DAY)
- [ ] **0.1.0 상태부터 정리**: 지금 「Pending Developer Release(개발자 출시 대기)」라서 새 버전(0.3.1)을 만들 수 없다(Apple 409). 둘 중 하나를 고른다.
  - (가) 0.1.0 을 「이 버전 출시」로 내보낸다.
  - (나) 0.1.0 을 출시하지 않을 거면 「Remove from sale / 이 버전 거부(Reject This Version)」로 개발자 거부 처리한다.
  - 어느 쪽이든 그 뒤에 새 버전을 만들 수 있다.
- [ ] 「+ 버전」으로 iOS **0.3.1** 버전을 만든다. 또는 `app/build/rel031/asc_version_031.py` 를 다시 실행하면 레코드 생성과 빌드 연결을 한 번에 한다.
- [ ] 빌드 섹션에서 **0.3.1 (6)** 선택(id `63b03d77-…`)
- [ ] 「이 버전의 새로운 기능(What's New)」 문구 입력. 첫 출시 뒤 버전부터 필수이고, 워커는 비워 둔다.
- [ ] 스크린샷은 0.1.0 의 것이 새 버전으로 그대로 따라온다. 화면이 크게 바뀐 경우에만 교체하면 되고, 필수는 아니다.
- [ ] 출시 방식(수동/자동)을 확인한 뒤 「심사에 제출」

### Android(Play Console → DAY → 테스트 및 출시)
- [ ] 「비공개 테스트 → Alpha」 트랙에서 `6 (0.3.1)` 출시의 **「출시 승격(Promote release) → 프로덕션」**. 또는 「프로덕션 → 새 버전 만들기 → 라이브러리에서 추가」에서 vc6 선택 → 출시 노트 확인 → 검토 후 출시.

### 2027-04 전
- iOS 배포 대상 15.0 · Xcode 27(90068 · 90725) · KGP 플러그인 3개 갱신.
