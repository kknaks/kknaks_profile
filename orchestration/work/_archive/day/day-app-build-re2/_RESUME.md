
# 재개 노트 — day-app-build-re2 (day)

**지금**: DAY Dev iOS 0.3.3 (7) TestFlight VALID · 내부 테스트 자동(12-09 09:34) — 사용자 실기기 확인 대기
**다음**: 사용자 실기기 확인 → 마감(정식 · Android · 심사는 다음 prod 배포 때 별도)

세팅: `scripts/new-work.sh day day-app-build-re2` · 설정 SSOT `config/projects/day.json`
코디handle: `term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-app-build-re2` (branch `kknaksss/day-app-build-re2`, base `origin/dev` → PR `dev`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [~] <진행 중 — 누가 · 무엇을>
- [ ] <다음 할 일>
- [!] <막힌 것 · 사용자 게이트 · 주의>

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-09 | DAY Dev 판만 iOS TestFlight · 정식 · Android · 심사는 다음 prod 배포 때 서버와 짝 | 사용자 |
| 2026-12-09 | 빌드 커밋 `c7fbba19`(origin/dev · #346) · 0.3.3 | 코디 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| mobile | `term_464d27b4-4b7a-4cc9-aa4a-3746c4da54eb` | `task_6528192666e1` | `ctx_d928364e92ca` | `day-app-build-re2-app-brief.md` | 완료 |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: <링크>
- code PR: <링크>
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-09` mobile 완료 · DAY Dev 0.3.3 (7) VALID · IN_BETA_TESTING · 리포트 mobile-build-1-report.md
- `2026-12-09` 착수 · mobile 발주(DAY Dev iOS TestFlight)

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
