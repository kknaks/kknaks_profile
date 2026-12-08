
# 재개 노트 — day-db-lock-survey (day)

**지금**: <한 줄 — 어디까지 왔고 무엇을 기다리나>
**다음**: <재개하면 바로 할 것 하나>

세팅: `scripts/new-work.sh day day-db-lock-survey` · 설정 SSOT `config/projects/day.json`
코디handle: `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리



## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [~] <진행 중 — 누가 · 무엇을>
- [ ] <다음 할 일>
- [!] <막힌 것 · 사용자 게이트 · 주의>

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| <YYYY-MM-DD> | <무엇을 정했나> | <사용자 지시 · 조사 리포트 · 리뷰 판정> |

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

## 지금 (2026-12-07)

조사 research-1 끝(`research-1-report.md`) → 사용자 결정: 고침 = dev 일반 경로(핫픽스 아님 · 앱 재배포 없음 · 다음 주 dev→stg→prod 에 실음). 범위 A 데드락(키 보충 lock_visits) · B upsert 값 같으면 안 쓰기 · C 고객 유형 · D 처방 확인 시각 병원 단위. F4 · F6 제외.
- 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-db-lock-survey` 브랜치 `kknaksss/day-db-lock-fix`(origin/dev `6536b08f`)
- 발주: researcher term_226d73b3 task_ea908b6f61f3 완료 · backend term_c4c01138 task_61814af13c0c ctx_db3e0a10923d(`day-db-lock-survey-be-brief.md` → `be-1-report.md`)
- 남은 것: #333 회신 댓글(사용자 확인 뒤) · fix 워커 설정(roles/day/fix · day.json) 마감 때 커밋 · 다음 평일 14시 Query Store 재관측 · 스펙 spec-000 데이터 모델 동기(D 가 칸을 바꾸면)
