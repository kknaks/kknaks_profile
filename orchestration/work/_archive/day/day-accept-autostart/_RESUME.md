
# 재개 노트 — day-accept-autostart (day)

**지금**: prod 8f13d7ba 배포 끝(12-01 20:56 KST · fcm True) · iOS 0.3.1 · Android 6 심사 중
**다음**: 사용자 「prod」 → push 8f13d7ba:prod(메모리 project_day_prod_deploy_20261201_night) → FCM 켜짐 확인 → iOS 통과 시 사용자가 수동 출시 → 스펙 SPEC-002 · SPEC-001 개정 → 마감

세팅: `scripts/new-work.sh day day-accept-autostart` · 설정 SSOT `config/projects/day.json`
코디handle: `term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart` (branch `kknaksss/day-accept-autostart`, base `origin/dev` → PR `dev`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] be-1 수락 = 바로 시작(1745 passed) · be-2 간호관리 담당자 순서(1231 passed)
- [x] reviewer WARN(FAIL 0) → be-fix-1 W1~W5 보완 · PR #313 열림(머지 = dev 배포 · 사용자 지시 대기)
- [!] 잠금 화면 [수락] = 바로 시작 괜찮은지 · 수락 문구(토스트 · 잠금 화면) — 사용자 결정 대기
- [!] 앱 수락 토스트 「{방} 수락」 문구 — 사용자 결정 대기(코디가 짓지 않음)
- [ ] reviewer 검수 → PR dev → dev 배포
- [x] 스펙 개정 mediness #975 머지(ae8effbc · SPEC-002 ㉞ · 사용자 「문서 합쳐도」)
- [x] QA dev 실물 S1~S4 PASS · S5 원장만 · S6(KOS 수락) 미확인 — 사용자 결정 대기 · S7 미확인(dev 원장 기기 없음)
- [ ] 앱 수정 · 최신 빌드(사용자 — 내용 미정)
- [!] prod 는 사용자 지시 때만 · prod 로 #311 · #312(93 파일 · 방 배정 · KOS client 포함)가 같이 나감

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-01 | 원장 호출(묶음) 수락 = 그 호출에서 받은 시술 전부 바로 시작 · KOS 수락 · DAY 수락 둘 다 | 사용자 |
| 2026-12-01 | 코드 먼저 · 스펙 뒤 | 사용자 「코드 수정 먼저 하고 스펙 업데이트」 |
| 2026-12-01 | dev 최신 위에 핫픽스 → dev → prod(A안) · force push 안 함 | 사용자 · 앱 최신 빌드와 짝 |
| 2026-12-01 | 이 세션(day-agency-request 코디)에서 진행 | 사용자 |
| 2026-12-01 | KOS 수락 경로 flow_step = 시스템 토큰(task.auto_start) · actor = 수락한 의사 | 코디 · 사용자 「수락한 의사가 시작」 |
| 2026-12-01 | 간호관리 담당자 순서: 관리팀 로그인 = 관리→간호→그 외 · 기본 = 간호→관리→그 외 | 사용자 |
| 2026-12-01 | PR 은 올리되 머지(= dev 배포) 안 함 · 배포는 사용자 지시 | 사용자 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| backend | `term_b04be6c0-3344-4a82-9a15-32d91ec16f52` | `task_f4de264b6664` | `ctx_8e853ee0fdc4` | be-brief + be-2-instructions | 완료 · run `run_6874fe8d8f99` |
| mobile | `term_752ed421-750f-4557-acea-a930b853389a` | `task_bf606867d0e2` | `ctx_073b3985f74b` | app-brief | 완료(mobile-build-report.md) |
| planner | (worker-start) | `task_3a088006279a` | `ctx_77e8880b7fa7` | spec-brief(mediness day-accept-autostart-spec) | 진행 |
| qa | (worker-start) | `task_0ec69491c465` | `ctx_332d8130267d` | qa-brief(dev 헤드리스) | 진행 |
| reviewer | `term_406113b5-05e4-4f60-a374-a1cec4ccfb46` | `task_e8866e7e67c5` | `ctx_3eb3349938a2` | review-brief | WARN · release |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: https://github.com/MediSolveAIDev/mediness/pull/975 → main 스쿼시 `ae8effbc`(SPEC-002 ㉞ — main #974 가 ㉝ 선점 · 001 ⑰ · 003 ㉔ · 005 12-01)
- code PR: https://github.com/MediSolveAIDev/CENTURION_DAY/pull/313 → dev 스쿼시 `8f13d7ba`(608a6dc5 · c66d6573 · 4a9db72a)
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-01` qa-1 FAIL 0 · review-doc-1 FAIL 1(귀가 대기 DAY 수락 = 409) → spec-fix-1 → mediness #975 draft

- `2026-12-01` 스펙 개정 planner · dev 실물 qa 발주(사용자 「스펙 발주 · qa 헤드리스로 자동 시작 확인」) · reviewer_doc 은 planner 뒤

- `2026-12-01` 0.1.0 은 테스트 제출이었고 사용자가 출시(READY_FOR_SALE). 0.3.1 이 본 배포. iOS 제출(asc_submit_031.py · whatsNew = Play 출시 노트와 같은 글) · Android alpha → production 승격(commit ok) · prod KV day-prod-fcm-service-account(VM 터널 REST 200 · VM 읽기 확인)

- `2026-12-01` prod 48f224c3 배포 끝(10:50) 직후 핫픽스 요청 · new-work.sh · backend 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
