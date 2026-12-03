# [mobile] 정식 DAY 0.3.2 빌드 · 업로드 · iOS 심사 제출(수동 출시) · Android alpha

같은 워크트리 · 같은 터미널. 빌드 sha = **`03262824`**(dev 빌드와 같은 코드). **이번 task 에 한해 정식 앱(`day.medisolveai`) 서명 · 업로드 · iOS 심사 제출 허용**(사용자 12-03 「일단 심사 제출 하라고 · 어차피 바로 적용 안 되잖아」). prod 서버는 오늘 밤 배포 예정 — 그 전에 사용자에게 나가면 안 된다(새 앱은 `/api/writes` 를 부름 · 옛 prod 서버엔 없음).

## 절차 원천(그대로)
- 지난 정식 0.3.1: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-accept-autostart/mobile-build-report.md`(브리프 같은 폴더) — config-only → archive → export → validate → upload → VALID · `asc_version_031.py` 식 버전 레코드 생성 · 빌드 연결 · Android AAB → `play_upload.py` alpha. 정식 define(`DAY_LOGIN_ENTRY=https://day.medisolveai.com` · `DAY_ALLOWED_ORIGINS=https://day.medisolveai.com,https://day-dev.medisolveai.com` · `DAY_REQUIRE_ENVIRONMENT=true` · iOS `DAY_APNS_ENV=production` · `DAY_BUNDLE_ID=day.medisolveai` · `DAY_DISPLAY_NAME=DAY` · Android 정식 값) · `--target=lib/main.dart`.

## 값
- `--build-name 0.3.2` · iOS 빌드 **7** · Android versionCode **7**(둘 다 조회로 다시 확인 · 이미 있으면 다음 번호).
- 새 기능 글(What's New · Play 출시 노트 ko-KR 같은 글): **「0.3.2 — 변경 반영 확인이 빨라지고, 반영 중 · 오류 안내 문구를 개선했습니다.」**

## iOS
1. 빌드 7 업로드 → VALID.
2. App Store 버전 **0.3.2** 레코드 만들기 · **releaseType = MANUAL(수동 출시 — 필수 · 심사 통과해도 자동 출시 안 됨)** · 빌드 0.3.2 (7) 연결 · What's New 위 글 · 스크린샷 · 그 밖 메타는 0.3.1 것 그대로.
3. **심사 제출**(reviewSubmissions). 제출 뒤 상태(`WAITING_FOR_REVIEW`) 와 releaseType MANUAL 을 다시 읽어 리포트에. API 로 막히면 멈추고 사용자 콘솔 체크리스트로(우회 금지).

## Android
- AAB vc7 → `play_upload.py` **alpha 트랙만**(dry-run 먼저). **production 승격 · 프로덕션 제출 금지** — Android 는 심사 통과 즉시 출시될 수 있어 prod 서버 배포 뒤 코디가 따로 한다.

## 금지 · 보고
iOS 출시(Release) 버튼 · Play production · rollout · 테스터 그룹 변경 · prod 서버 · app 소스 수정 금지. 끝나면 `git checkout kknaksss/day-app-build-re1` · google-services.json 지움 · `git status` 깨끗. 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-app-build-re1/mobile-build-2-report.md`(비밀값 · 키 id · issuer 금지). 완료 보고 두 채널(subject 「mobile 완료: 정식 0.3.2」).
