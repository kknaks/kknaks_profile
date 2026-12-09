# [mobile] DAY Dev iOS TestFlight 빌드 · 업로드 — fix3(#345 · #346) 앱 반영

너는 **day `mobile` 워커**다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/mobile/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-app-build-re2`
빌드 커밋: **`git fetch origin && git checkout --detach c7fbba19`**(= origin/dev · CENTURION_DAY#346). 소스 수정 · 커밋 · push · PR 0.

## 1. 무엇을

사용자 12-09: **DAY Dev 판만 iOS TestFlight 에 올려 써 본다.** 정식 앱(`day.medisolveai`) · Android(dev · 정식 모두) 빌드 · 업로드 · 심사 제출 · 테스터 그룹 변경 **금지**. 정식 · 심사는 다음 prod 배포 때 서버와 짝으로(사용자).

## 2. 절차 원천 — 그대로 따른다

- 지난 DAY Dev 업로드: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-app-build-re1/mobile-build-1-instructions.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-app-build-re1/mobile-build-1-report.md` — iOS config-only(`--target=lib/main.dart`) → 서명 없는 archive → 앱만 entitlements ad-hoc 서명 → export → `altool --validate-app` → `--upload-app` → ASC 처리 VALID 까지(60초 이하 간격 · 최대 20분).
- 자격 `~/.config/day/apple/credentials.local.json` — 값 · 키 id · issuer · team 출력 · 기록 금지.
- dart-define · 빌드 설정 = 지난번과 같은 값(`DAY_LOGIN_ENTRY` · `DAY_ALLOWED_ORIGINS=https://day-dev.medisolveai.com` · `DAY_APNS_ENV=production` · `DAY_BUNDLE_ID=day.medisolveai.dev` · `DAY_DISPLAY_NAME=DAY Dev`).

## 3. 값

- `--build-name 0.3.3` · `--build-number` = DAY Dev ASC builds read-only 조회로 **아직 없는 다음 번호**(지난 0.3.2 (6) → 7 예상 · 조회로 확정).

## 4. 검증 · 보고

- IPA: bundle · 표시 이름 · 버전 · 빌드 · `ITSAppUsesNonExemptEncryption=false` · 카메라 문구 · entitlements(`aps-environment=production`) · `codesign --verify --deep --strict` · `App.framework` 안 서버 주소 = dev 도메인(+ 개인정보 처리방침 고정 링크)만.
- 업로드 결과 · ASC processingState VALID · 내부 테스트 `IN_BETA_TESTING` 자동 붙는지. 외부 제출 하지 마라.
- 사용자 기기 · 시뮬레이터 · 로컬 스택 · 실행 중 프로세스 · 사용자 포트 건드리지 마라.
- 끝나면 워크트리 `git checkout kknaksss/day-app-build-re2` 로 되돌리고 `git status` 깨끗(빌드 산출물은 무시 폴더만).
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-app-build-re2/mobile-build-1-report.md`(지난 리포트 형식).

## 5. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 코디handle 과 preamble 값이 다르면 preamble 쪽으로만 보내라.

끝나면 **아래 두 명령을 모두** 실행한다.

```bash
orca orchestration send \
  --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> \
  --type worker_done \
  --task-id <taskId> --dispatch-id <dispatchId> \
  --subject "mobile 완료: DAY Dev 0.3.3 TestFlight" \
  --body "빌드 번호 / 업로드 · VALID · 내부 테스트 상태 / IPA 확인 / 경고 / 미결"

orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 \
  --text "[worker_done] mobile 완료 — DAY Dev 0.3.3 TestFlight. 상세는 인박스." --enter
```

막히면 30분 이상 헤매지 말고: `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[질문] mobile: <질문>" --enter`
