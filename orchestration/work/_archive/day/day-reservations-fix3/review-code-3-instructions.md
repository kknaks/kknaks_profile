# [reviewer] code 검수 3 — 고침 3(추가 수정 E1 ~ E5 · [예약 변경] 세 칸 · SNS · 통역 = 방문 칸)

먼저 브리프 전체를 읽어라(SSOT · 대조 기준 · 검증 — 그대로 적용):
`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/day-reservations-fix3-review-brief.md`
단 §9 보고는 이 파일 맨 아래. 너는 앞 맥락이 없다.

## 이번 범위

- 정본: Delivery **v2** `gh issue view 340|341|342 --repo MediSolveAIDev/CENTURION_DAY` · 계약 이름 표 v2 `delivery-2-report.md` · 지시서 `code-fix-3-instructions.md` · SPEC head `f7cc09ce`(007 고침 19 보충 2 · 3 등) · 시안 `design/E1-after.html` · `E2-after.html` · 결정 `_RESUME.md` §2 「추가 수정」 행
- 워커 리포트 `code-1-be-report.md` · `code-1-fe-report.md` · `code-1-app-report.md` 「고침 3」(backend KOS DEMO 실물 ①~④)
- 특히:
  1. 통역 고객 → 방문 이동이 **전수**로 끝났는지 — 남은 `customer.interpreter_language*` · `customer.interpreterLanguage` · 「국적/통역」 · RB-11 고객 값 채움 · W4 고객 통역 저장 · 008 복사 대상(grep 0 · 웹 · 앱 · 시험 · verify-day-web).
  2. migration 0045 upgrade · downgrade(방문 칸 · 고객 칸 없음 · 시드 · head 0044 다음).
  3. [예약 변경] 세 칸 — **옮기기 = 키 없음 = 그대로**(지우지 않음 시험) · 빈 값 = 비움 · DAY 칸 바로 저장 + 400/409 = 안 함 · KOS 칸만 W4 · `failed` 반쪽 상태 케이스.
  4. SNS — form `sns_type` · `sns_id` · 계정만 + 종류 빈 = 400 · 계정 비면 `snsInfo` 뺌 · 「바뀐 칸만」(안 바꾼 SNS 를 KOS 에 안 씀 — F1 회귀 금지).
  5. 웹 `detail.questionnaire.input_at` ↔ 앱 `questionnaire.inputAt` 같은 원천 · 진행 줄에서 「입력 중」 뺌.
  6. E1 동행 국적 한글 · E2 「유입 경로」 전수.
  7. 검수 1 · 2 에서 닫은 F1 ~ F3 · W · N 회귀 없음.
- 실행: 바꾼 · 새 시험 1회(격리 DB) · architecture 1회 · `flutter analyze` 1회.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/review-code-3-report.md` — 판정 · 지적(파일:줄 + 근거 + 고칠 층) · 「직원이 실물에서 만날 자리」. read-only.

## 완료 보고 (둘 다)

```bash
orca orchestration send --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "reviewer code 검수 3: <판정>" --body "<요약>"
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] reviewer code 검수 3 완료 — <판정 한 줄>. 상세는 인박스." --enter
```
