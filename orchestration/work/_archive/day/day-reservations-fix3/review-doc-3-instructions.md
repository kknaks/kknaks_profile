# [reviewer_doc] fix3 SPEC 검수 3 — 고침 3(추가 수정 E1 ~ E5) 검수

먼저 브리프 전체를 읽어라(역할 · SSOT · 대조 기준 · 검증 — 그대로 적용):
`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/day-reservations-fix3-review-doc-brief.md`
단 §9 보고는 이 파일 맨 아래. 너는 앞 맥락이 없다.

## 이번 범위

- 검수 대상: draft PR #981 의 커밋 `9f2bd581`(고침 3) — `git -C /Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec show 9f2bd581`
- 정본: `_RESUME.md` §2 「추가 수정(기획 피드백 E1 ~ E5)」 · 「남은 것 그대로」 행 · 지시서 `planner-fix-3-instructions.md` · 승인 시안 `design/fix3-review.html` 「추가 수정」 탭 · `design/E1-after.html` · `E2-after.html`
- planner 리포트 `planner-1-report.md` 「## 고침 3」 — **planner 기본값 1 ~ 6**: 코디는 받아들일 생각이다(1 · 2 · 3 · 5 그대로 · 4 앱도 SNS 줄 · 6 실물 확인). 결정 · 근거와 어긋나는 게 있으면 지적.
- 특히: 통역이 고객 → 방문 칸으로 옮겨지며 **남은 옛 문장**(고객 FK · D5 통역 · W4 · 008 복사 · 앱 JSON · 매핑 표 · 케이스 매트릭스) 전수 grep · SNS KOS 키 · DAY 칸이 코드(`ec663a8b` 또는 `d855df18`)와 맞는지 · [예약 변경] 세 칸의 쓰기 흐름 · E4 「입력 중」 자리.
- lint `--strict` products/day ERROR 0 직접.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/review-doc-3-report.md` — 판정 · 지적(파일:줄 + 근거). read-only.

## 완료 보고 (둘 다)

```bash
orca orchestration send --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "reviewer_doc 검수 3: <판정>" --body "<요약>"
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] reviewer_doc 검수 3 완료 — <판정 한 줄>. 상세는 인박스." --enter
```
