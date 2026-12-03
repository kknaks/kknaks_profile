# 정식 DAY 0.3.2 빌드 · 업로드 · iOS 심사 제출 결과 보고 — iOS 0.3.2 (7) WAITING_FOR_REVIEW(MANUAL) · Android alpha vc7

## 상태: done
- iOS `0.3.2 (7)` **UPLOAD SUCCEEDED → VALID** → App Store 버전 **0.3.2** 생성(**releaseType MANUAL**) · 빌드 7 연결 · What's New 입력 → **심사 제출 · `WAITING_FOR_REVIEW`**(14:32 KST).
- Android alpha `7 (0.3.2)` **edits.commit ok**. production 은 `6 (0.3.1)` 그대로.

## 수행 범위
- 빌드 sha `03262824`(dev 빌드와 같은 코드 · `git checkout --detach 03262824`). 진입점 iOS · Android 모두 `--target=lib/main.dart`.
- 하지 않은 것(0회): 소스 수정 · 커밋 · push · PR / iOS 출시(Release) / Play production 승격 · rollout 변경 / 테스터 · 그룹 변경 / prod 서버 · DB · Key Vault / 기기 · 시뮬레이터 · 로컬 스택.
- Key ID · Issuer · Team ID · 키 · 토큰 미기재(셸 변수로만 · altool 로그 가림).

## 번호 확정(read-only 조회)
| 대상 | 조회 | 확정 |
|---|---|---|
| 정식 ASC builds | 최대 0.3.1 (6) · App Store 버전 0.3.1 · 0.1.0 모두 READY_FOR_SALE · 열린 reviewSubmission 없음 | **build 7** |
| Play `day.medisolveai` | production `6 (0.3.1)` · alpha `6 (0.3.1)` · beta/internal 없음 | **vc 7** |

- 주의: ASC `filter[bundleId]=day.medisolveai` 는 `day.medisolveai.dev` 도 같이 돌려준다. 조회 스크립트에서 bundleId 정확히 일치를 강제했다(첫 결과를 쓰면 Dev 앱을 고를 수 있음).

## iOS — 정식 DAY `day.medisolveai` 0.3.2 (7)
산출물 · 로그 · 스크립트: `app/build/rel032/`(무시 폴더).

| 단계 | 결과 |
|---|---|
| config(`--build-name=0.3.2 --build-number=7`) | OK. `Generated.xcconfig` FLUTTER_TARGET=lib/main.dart · DART_DEFINES 디코드 = `DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` · `DAY_APNS_ENV=production` |
| archive(`DAY_BUNDLE_ID=day.medisolveai` · `DAY_DISPLAY_NAME=DAY` · `CODE_SIGNING_ALLOWED=NO`) | **ARCHIVE SUCCEEDED** |
| 앱만 `Runner.entitlements` ad-hoc 서명 → export(app-store-connect · 자동) | **EXPORT SUCCEEDED** · `DAY.ipa` 22,626,183 bytes · sha256 `b064d36ba7222105b8b57466e07a387c3badb32f76e802a90cf61af93ea9de31` |
| `altool --validate-app` | **VERIFY SUCCEEDED** · 오류 0 · 경고 2(90725 · 90068 — 지난번과 같음) |
| `altool --upload-app` | **UPLOAD SUCCEEDED** · 14:26:47 KST · Delivery UUID `828593b9-3ad1-4cd9-af94-359078f80256` |
| ASC 처리(60초 간격) | 14:30:01 **VALID** · 내부 IN_BETA_TESTING · 외부 READY_FOR_BETA_SUBMISSION(제출 안 함) |

### IPA 확인
| 항목 | 값 | 결과 |
|---|---|---|
| `CFBundleIdentifier` · `CFBundleDisplayName` · `CFBundleName` | `day.medisolveai` · `DAY` · `DAY` | OK |
| 버전 · 빌드 | `0.3.2` · `7` | OK |
| `ITSAppUsesNonExemptEncryption` | `false` | OK |
| `NSCameraUsageDescription` | 「…고객 여권의 정보면을 읽기 위해 카메라를 사용합니다. 찍은 사진은 사진첩에 저장하지 않습니다.」 | OK |
| 아이콘 | `AppIcon60x60@2x.png` · `AppIcon76x76@2x~ipad.png` | OK |
| entitlements | `aps-environment = production` · `beta-reports-active = 1` · `get-task-allow = 0` | OK |
| 서명 | `Apple Distribution: Medisolve AI Co., Ltd. (<가림>)` · `codesign --verify --deep --strict` 통과 | OK |
| 프로파일 | `iOS Team Store Provisioning Profile: day.medisolveai` · 새 프로파일 0 | OK |
| 서버 주소(`App.framework`) | `https://day.medisolveai.com` 2 · `https://day-dev.medisolveai.com` 1 · `/privacy` 1 · 그 밖 api/docs.flutter.dev · pub.dev · github.com | OK(0.3.1 과 같음) |
| #318 반영 | `/api/writes/` 1 | OK |
| 혼입 표지 | `store_capture` · `prod.day.test` · `dev.day.test` · `MockClient` · `package:http/testing` · `FakeDay` · `DAY Dev` 모두 0 | OK |

archive 경고 = 지난번과 같은 4종(appintents metadata · `AVKeyValueStatus` · flutter_tts `allowBluetooth` · non-Sendable `AVSpeechSynthesizer`). 앱 코드 경고 0.

### App Store 버전 0.3.2 · 심사 제출
| 단계 | 결과 |
|---|---|
| `POST /v1/appStoreVersions`(IOS · 0.3.2 · **releaseType MANUAL** · build 0.3.2 (7)) | 201 · PREPARE_FOR_SUBMISSION |
| 메타 이어받기(0.3.1 → 0.3.2 Apple 자동 복사 · 손대지 않음) | 저작권 `2026 Medisolve AI Co., Ltd.` · ko 설명 283자 · 키워드 22자 · 지원 URL · 스크린샷 iPhone 6.7 5장 · iPad Pro 12.9 5장 · 심사 정보(연락처 · 데모 계정 필요 · 데모 계정 · 메모 3889자) — 0.3.1 과 같음 |
| What's New(ko) `PATCH` | 「0.3.2 — 변경 반영 확인이 빨라지고, 반영 중 · 오류 안내 문구를 개선했습니다.」 |
| `POST /v1/reviewSubmissions` → `reviewSubmissionItems`(appStoreVersion) → `PATCH submitted=true` | submittedDate 2026-12-03T05:32:31Z(14:32 KST) |
| **다시 읽기** | appStoreState **`WAITING_FOR_REVIEW`** · appVersionState `WAITING_FOR_REVIEW` · **releaseType `MANUAL`** · build 7 · reviewSubmission state `WAITING_FOR_REVIEW` |

→ 심사를 통과해도 **`PENDING_DEVELOPER_RELEASE`(개발자 출시 대기)에서 멈춘다**. 사용자가 「이 버전 출시」를 눌러야 나간다.
- 주의: 심사 메모(3889자)는 0.3.1 것을 그대로 썼다(브리프 「그 밖 메타는 0.3.1 것 그대로」). 내용이 0.3.1 기능을 말하고 있어도 바꾸지 않았다.
- 심사관은 prod 서버(`day.medisolveai.com`)로 로그인한다. prod 서버에 `/api/writes` 가 아직 없으면 심사 중 쓰기 결과 조회가 실패할 수 있다(그 경우 리젝 사유가 될 수 있음) — prod 배포가 심사 착수 전에 되면 안전하다.

## Android — 정식 DAY `day.medisolveai` 0.3.2 (vc 7)
| 단계 | 결과 |
|---|---|
| `google-services.json` 복사(무시 경로 확인) → 빌드 → **지움** | OK(파일 없음 확인) |
| `fvm flutter build appbundle --release --target=lib/main.dart --build-name 0.3.2 --build-number 7` + `--android-project-arg` `DAY_APPLICATION_ID=day.medisolveai` · `DAY_APP_NAME=DAY` · `DAY_UPLOAD_KEY_PROPERTIES` + define 3개(LOGIN_ENTRY · ALLOWED_ORIGINS · REQUIRE_ENVIRONMENT — 0.3.1 과 같음) | ✓ 72.3MB |
| 사본 `~/.config/day/android/out/DAY-0.3.2-7.aab`(600) | 72,342,411 bytes · sha256 `d0a2bf590bc9c705538d351f1c9834b6b67891e3bd2f656a19b40b0cdf611247` |
| `play_upload.py upload --package day.medisolveai --track alpha … --expect-version-code 7 --release-name '7 (0.3.2)' --notes '<위 글>' --dry-run` | bundles.upload vc 7 · tracks.update · **edits.validate ok** · edit 삭제 |
| 같은 명령 실제 | **edits.commit ok** · 14:31 KST → `alpha: name='7 (0.3.2)' versionCodes=['7'] status=completed notes='ko-KR: 0.3.2 — 변경 반영 확인이 빨라지고, 반영 중 · 오류 안내 문구를 개선했습니다.'` |
| 다시 읽기 | production `6 (0.3.1)` **그대로** · alpha `7 (0.3.2)` · beta/internal 없음 |

### AAB 확인
| 항목 | 값 | 결과 |
|---|---|---|
| package · versionName | 매니페스트 `day.medisolveai` 11 · `day.medisolveai.dev` 0 · `0.3.2` 1 · Play 가 받은 vc 7 | OK |
| Firebase | 정식 앱 id 있음 · dev 앱 id 없음(google-services.json 대조 · 값 미출력) · `DAY Dev` 0 | OK |
| CAMERA · 여권 스캔 · 푸시 | `android.permission.CAMERA` · `PassportScanActivity` · `DayMessagingService` | OK |
| 서명 | `jar verified`(자체 서명 업로드 키라 PKIX 경고는 정상) · SHA-256 `92:75:54:AE:…:F9:A9:69:AD` = 업로드 키(지난번과 같음) | OK |
| 서버 주소(`libapp.so`) | `https://day.medisolveai.com` 2 · `/privacy` 1 · `https://day-dev.medisolveai.com` 1 · `/api/writes/` 1 | OK |

빌드 경고 = 지난번과 같음(KGP 플러그인 3개 · SDK XML version 4).

## 정리 · git
- `app/android/app/google-services.json` 지움 · 풀어 본 IPA · AAB 폴더 지움.
- `app/build/rel032/`: `config/archive/export/validate/upload/aab.log` · `play-dryrun/commit.log` · `DAY.xcarchive` · `ipa/` · `ExportOptions.plist`(600 · teamID 포함) · `asc.py`(조회) · `ascv.py`(버전 생성 · What's New · 제출 · 상태 — 값 없음 · 실행 때 credentials 읽음) · `create/whatsnew/submit/status.log`.
- `git status`:
```
On branch kknaksss/day-app-build-re1
nothing to commit, working tree clean
```

## 다음(코디 · 사용자)
- **prod 서버 배포(오늘 밤)** — 그 전에 iOS 출시 · Android production 승격 금지.
- iOS: 심사 통과 → `PENDING_DEVELOPER_RELEASE` → prod 배포 확인 뒤 App Store Connect 「이 버전 출시」.
- Android: prod 배포 뒤 Play Console Alpha `7 (0.3.2)` → 「출시 승격 → 프로덕션」(코디 몫).
- 2027-04 전: iOS 배포 대상 15.0 · Xcode 27(90068 · 90725) · KGP 플러그인 3개 갱신.
