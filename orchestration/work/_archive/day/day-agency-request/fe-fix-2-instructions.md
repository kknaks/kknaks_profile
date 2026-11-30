# [frontend] check.sh 전체 실패 — test_board_feedback 1건

코디가 `scripts/check.sh` 전체를 돌렸더니 `backend/tests/day/web/test_board_feedback.py::test_웹_원장_호출_OS_알림은_공통_틀에서_로그인_뒤만` 실패: `day.js` 의 `const NOTIFY_KIND` ~ `startNotify();` 구간에 `document.hidden` 이 들어왔다(에이전시 코드 · 요청 현황 숨은 탭 재확인이 그 구간 안에 놓인 것으로 보임). 로그: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request/.local/checks/20261128-192407-47216/tests.log` 970 ~ 1000줄.
- 에이전시 코드를 그 구간 **밖**으로 옮겨라(알림 코드 동작 0 변화). 시험을 고치지 마라.
- BE 가 같은 워크트리에서 `test_ext_reads` 429 를 고치는 중 — 서버 코드 건드리지 마라.

검증: `test_board_feedback` · `test_agency_page` · eslint/prettier 1회. 커밋 금지.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] frontend 완료 — check 회귀(test_board_feedback) 고침. 상세는 인박스." --enter
```
