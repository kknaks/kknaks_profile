
# 재개 노트 — day-app-build-re1 (day)

**지금**: ✅ prod 서버 `03262824` 배포 끝(12-03 20:2x · 펜차트 명동점 64) · Android production `7 (0.3.2)` 검토 제출(20:12) · iOS 0.3.2 (7) WAITING_FOR_REVIEW · MANUAL → **iOS 통과 시 수동 출시**(사용자 지시 또는 통과 확인 뒤) → 마감
**다음**: 정식 빌드(iOS · Android) · 심사 제출 → prod 서버 배포(`03262824` · [[project-day-prod-deploy-20261203]]) 뒤 수동 출시. 새 앱은 prod 서버보다 먼저 출시 금지(`/api/writes` 없음)

세팅: `scripts/new-work.sh day day-app-build-re1` · 설정 SSOT `config/projects/day.json`
코디handle: `term_6213a04f-9d8a-432c-ba62-afbae70755eb`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `spec`: `/Users/kknaks/orca/workspaces/mediness-mediness/day-app-build-re1-spec` (branch `kknaksss/day-app-build-re1-spec`, base `origin/main` → PR `main`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [~] <진행 중 — 누가 · 무엇을>
- [ ] <다음 할 일>
- [!] <막힌 것 · 사용자 게이트 · 주의>

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-03 | 앱도 새로: dev 빌드 · prod 빌드 · prod 심사 재제출(#318 앱 15 파일 — writeStatus · /api/writes · 409 · 토스트 · kos-retry 없앰) | 사용자 「dev , prod 빌드 하고 prod 심사도 다시 제출」 |
| 2026-12-03 | dev = iOS TestFlight 만(Play internal 안 함) | 사용자 「dev는 테스트 플라이트」 |
| 2026-12-03 | 앱 빌드 sha = `03262824`(뒤 dev #319 · #320 은 app/ 변경 0) · build-name 0.3.2 | 코디 |
| 2026-12-03 | prod 서버 배포 = 오늘(12-03) 밤 · iOS 는 지금 심사 제출(MANUAL 출시) · Android 는 alpha 만 올리고 production 제출은 prod 서버 배포 직후 | 사용자 「일단 심사 제출 · 밤에 prod」 · 코디(Android 는 통과 즉시 출시 위험) |
| 2026-12-03 | 새 앱 출시는 prod 서버(`03262824`) 배포 뒤(iOS 수동 출시) | 코디 — 옛 prod 서버엔 `/api/writes` 없음 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| <planner> | `<term_…>` | `<task_…>` | `<ctx_…>` | `<…-spec-brief.md>` | <발주 · 진행 · 완료 · 검수중> |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: <링크>
- code PR: <링크>
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `<YYYY-MM-DD>` <무슨 일이 있었나 — 한 줄>

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
