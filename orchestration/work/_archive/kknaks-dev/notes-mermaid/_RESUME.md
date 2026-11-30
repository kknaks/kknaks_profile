
# 재개 노트 — notes-mermaid (kknaks-dev)

**지금**: frontend 완료(notes-explorer.tsx +11 −20 · tsc 0) → reviewer_code 검수 중
**다음**: worker_done → 코디 tsc 재현 → reviewer_code 발주 → PR(코드) + PR(문서: WORK-026·work/) → Vercel 확인 → archive

세팅: `scripts/new-work.sh kknaks-dev notes-mermaid` · 설정 SSOT `config/projects/kknaks-dev.json`
코디handle: `term_3723c40f-04fa-4093-94c0-058fe5b74641`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `app`: `/Users/kknaks/orca/workspaces/kknaks_profile/notes-mermaid` (branch `kknaksss/notes-mermaid`, base `origin/main` → PR `main`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [~] reviewer_code 검수
- [ ] reviewer_code 검수 · PR · 운영 화면 확인(`/notes/2026-11-30-fetch-http-client` 그림 7장)
- [!] 배포 범위: 프론트만(Vercel 자동). 백엔드 무변경

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-11-30 | 범위는 글(/notes)만. contents·project 상세는 Open Issue | 사용자 선택 |
| 2026-11-30 | SPEC 정리 없이 WORK-026 한 장 + 워커로 진행 | 사용자 선택(SPEC-015 가 리뉴얼 전 상태) |
| 2026-11-30 | 새 렌더러 없이 기존 DocBody 재사용 | 코디 판단 — career·chat 이 이미 같은 경로 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| frontend | `term_9a8a671d-27b0-45f0-8ed1-ea98a050d6bc` | `task_c03d74c5bb80` | `ctx_cf8080d09226` | `notes-mermaid-fe-brief.md` | 완료(tsc 0 코디 재현) — FAIL 대비 유지 |
| reviewer_code | `term_a051e032-d0e7-45eb-9a66-e4d8ed6f43e8` | `task_5902d08240c9` | `ctx_74535413a5a9` | `notes-mermaid-review-code-brief.md` | 검수중 |

run: `run_8d8a6ac628f0`

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- 문서 PR: (예정)
- code PR: (예정)
- 리포트: `fe-report.md` · `review-code-report.md`(예정)

## 5. 이력 (최신이 위)

- `2026-11-30` #165 공부 자료 공개(note id 149) 뒤 /notes 에서 Mermaid 가 코드로 나오는 것 발견 → WORK-026 · frontend 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
