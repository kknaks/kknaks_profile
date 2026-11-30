
# 재개 노트 — phub-consult-handover (procedure-hub)

**지금**: writer 발주(11-30 · `task_843a5719543b` · `ctx_c5d6cfa2ee15` · term_95c84726 · run run_9da6f72011d5) · 결과 대기
**다음**: 받으면 코디 검토(가격 · 키 grep · 경로 실물) → clinic_chat 넘김 문서에서 링크 → 프로필 PR → 마감

사용자 결정(11-30): 인수인계서 = 레포 위치 · 명동점 무엇을 썼나 · 매핑 방법 · 개발자 호출 방법 · 자리 = `para/projects/company/procedure-hub/consult-bot-guide.md`(gold-api-guide 옆)

세팅: `scripts/new-work.sh procedure-hub phub-consult-handover` · 설정 SSOT `config/projects/procedure-hub.json`
코디handle: `term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237`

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
