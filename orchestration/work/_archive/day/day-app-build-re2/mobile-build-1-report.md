# DAY Dev 0.3.3 (7) iOS TestFlight 빌드 · 업로드 결과 보고 — fix3(#345 · #346) 앱 반영

## 상태: done — TestFlight `0.3.3 (7)` VALID · 내부 `IN_BETA_TESTING` 자동 · Android · 정식 앱 손대지 않음

- 빌드 커밋: `git fetch origin && git checkout --detach c7fbba19`(= origin/dev · #346). 지난 빌드(03262824) 대비 `app/` 변경 12파일(lib 8: reservation_copy · model/chart · model/reservation · chart_sheet · display_flows · format · reservation_detail · reservation_table / test 4). 소스 수정 0 · 커밋 · push · PR 0.
- iOS DAY Dev 만. Android(dev · 정식) · 정식 앱(`day.medisolveai`) 빌드 · 업로드 · 심사 제출 · 테스터 그룹 변경 0. 사용자 기기 · 시뮬레이터 · 로컬 스택 · 실행 중 프로세스 · 포트 무접촉.
- Key ID · Issuer ID · Team ID · 키 내용 · 토큰은 적지 않았다(셸 변수로만 · altool 출력은 가려서 저장).

## 빌드 번호 확정(ASC read-only 조회 · DAY Dev)
기존 최대 = 0.3.2 (6) → **7** 사용.

## iOS — DAY Dev `day.medisolveai.dev` 0.3.3 (7)

절차 = 지난 업로드와 같음. 임시 파일 · 로그는 `app/build/tf7/`(무시 폴더 · 풀어 본 IPA 는 지움).

| 단계 | 결과 |
|---|---|
| config(`fvm flutter build ios --release --config-only --build-name=0.3.3 --build-number=7 --target=lib/main.dart` + `DAY_LOGIN_ENTRY` · `DAY_ALLOWED_ORIGINS` = `https://day-dev.medisolveai.com` · `DAY_APNS_ENV=production`) | OK |
| archive(`DAY_BUNDLE_ID=day.medisolveai.dev` · `DAY_DISPLAY_NAME=DAY Dev` · `CODE_SIGNING_ALLOWED=NO`) | **ARCHIVE SUCCEEDED** · 경고만(아래) |
| 앱만 `Runner.entitlements` ad-hoc 서명 | OK |
| export(app-store-connect · 자동 · `-allowProvisioningUpdates` · DAY API 키) | **EXPORT SUCCEEDED** · IPA 22,631,393 bytes |
| `altool --validate-app` | **VERIFY SUCCEEDED** · 오류 0 · 경고 2(90068 · 90725 — 지난번과 같음) |
| `altool --upload-app` | **UPLOAD SUCCEEDED** · 22,631,393 bytes · 09:32 KST |
| ASC 처리(약 57초 간격 조회) | 09:34:15 **VALID** · 내부 **IN_BETA_TESTING** |

### archive 경고(막지 않음 · 지난번과 같은 4개)
- `appintentsmetadataprocessor … Metadata extraction skipped. No AppIntents.framework dependency found.`
- `video_player_avfoundation-2.12.1 … FVPAVFactory.h:38:4: 'AVKeyValueStatus' is deprecated`
- `flutter_tts-4.2.5 … SwiftFlutterTtsPlugin.swift:10:7: stored property 'synthesizer' … non-Sendable type 'AVSpeechSynthesizer'`
- `flutter_tts-4.2.5 … AudioCategoryOptions.swift:25:15: 'allowBluetooth' was deprecated`
- config: `flutter_pcm_sound, flutter_tts` SPM 미지원 안내

### validate · upload 경고
- **90068** 배포 대상 iOS 13.0 → 2027-04 부터 15.0 이상
- **90725** iOS 26.2 SDK → 2027-04 부터 iOS 27 SDK(Xcode 27) 이상

### IPA 확인
| 항목 | 값 | 결과 |
|---|---|---|
| `CFBundleIdentifier` · `CFBundleDisplayName` | `day.medisolveai.dev` · `DAY Dev` | OK |
| `CFBundleShortVersionString` · `CFBundleVersion` | `0.3.3` · `7` | OK |
| `ITSAppUsesNonExemptEncryption` | `false` | OK |
| `NSCameraUsageDescription` | 「채팅으로 보낼 사진과 차트에 올릴 시술 전후 사진을 찍고, 고객 여권의 정보면을 읽기 위해 카메라를 사용합니다. 찍은 사진은 사진첩에 저장하지 않습니다.」 | OK |
| 아이콘 | `AppIcon60x60@2x.png` · `AppIcon76x76@2x~ipad.png` · `Assets.car` | OK |
| entitlements | `aps-environment = production` · `beta-reports-active = true` · `get-task-allow = false` · application-identifier · team-identifier | OK |
| 서명 | `Apple Distribution: Medisolve AI Co., Ltd. (<가림>)` · `codesign --verify --deep --strict` 통과 · Frameworks(App · Flutter · flutter_pcm_sound) | OK |
| 프로파일 | `iOS Team Store Provisioning Profile: day.medisolveai.dev` | OK |
| 서버 주소(`App.framework`) | `https://day-dev.medisolveai.com` 만 + `https://day.medisolveai.com/privacy`(개인정보 처리방침 고정 링크) · 그 밖 api.flutter.dev · docs.flutter.dev · pub.dev · github.com | OK |
| MinimumOSVersion | 13.0 | (90068 원인) |

### ASC 빌드 상태(DAY Dev)
| 버전 (빌드) | processingState | usesNonExemptEncryption | 내부 | 외부 |
|---|---|---|---|---|
| **0.3.3 (7)** | **VALID** | false | **IN_BETA_TESTING**(자동) | READY_FOR_BETA_SUBMISSION(제출 안 함) |
| 0.3.2 (6) | VALID | false | IN_BETA_TESTING | 〃 |

- 새 서명 자산: 프로비저닝 프로파일 폴더 새 파일 0 · 기존 클라우드 배포 인증서 · App Store 프로파일 재사용.

## 정리 · git
- 워크트리를 `kknaksss/day-app-build-re2` 로 되돌림:
```
On branch kknaksss/day-app-build-re2
nothing to commit, working tree clean
```

## 다음
- 실기기 확인: TestFlight DAY Dev 0.3.3 (7) — 예약 변경 · 예약 상세 · 고객 정보 수정 · 현황판(fix3).
- 다음 DAY Dev iOS 빌드 번호 8 이상.
- 2027-04 전: iOS 배포 대상 15.0 · Xcode 27(90068 · 90725).
