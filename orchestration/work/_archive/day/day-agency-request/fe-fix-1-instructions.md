# [frontend] 코드 검수 1 고침 — W5 · W6

같은 워크트리 · 미커밋 변경 위. 커밋 · push 금지. BE 워커가 같은 워크트리에서 migration 0033 · `services/agency_auth.py` · 시험을 고치는 중 — 건드리지 마라.
지적 원문: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-code-1-report.md` W5 · W6.

- **W5(코디 결정)** 서버 400 `invalid_request` 등 칸 오류로 못 그리는 실패(400 · 404 · 409 · 429)에 **이미 목록에 있는 AG-F3 머리 글 「보내지 못했어요 — 표시된 칸을 확인해 주세요」**를 띄운다(새 글자 만들지 마라). 칸 강조는 하지 않는다(다음 판). 버튼이 말없이 다시 켜지는 일 = 0.
- **W6** 화면 글자 표 `TEXT` 를 `backend/day/presentation/agency_text.py` 로 옮긴다(라우터는 import 만 · 선례 `presentation/questionnaire_text.py`) · `tests/architecture/test_screen_copy.py` 가 그 표를 읽게. 동작 변화 0. (이번 고침에 한해 `presentation/` · `tests/architecture/` 를 allowed 에 더한다.)

검증: `test_agency_page` · `tests/architecture` 를 1회 · 인라인 0 · 손 CSS 0.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] frontend 완료 — 코드 검수 1 고침(W5 · W6). 상세는 인박스." --enter
```
