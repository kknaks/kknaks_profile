# [frontend] code 고침 1 — 검수 1 FAIL 1 · WARN 4

같은 터미널이면 앞 맥락 그대로. 근거 = `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-code-1-report.md`(각 항목 자리 · 원인 · 고칠 방향). 워크트리 그대로(`/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1`). 커밋 금지.

## 고칠 것 (코디 결정)

- **F1** 부분 교체(`hbAdopt` · `rsAdopt`)로 끼운 요소에 통째 교체와 같은 초기화 — 공용 「끼움」 갈고리 하나(공용 `init(el)` 또는 최소 `elapsed.register(el)`)를 두고 hb · rs 둘 다 쓴다. n분이 1분 뒤 흐르는지 시험.
- **W1** node 행동 시험 추가(`scripts/frontend/tests/` — **이번에 허용 경로로 연다**): 같은 판 신호 = 요청 취소 · 한 방만 다름 = 그 칸만 replaceWith · n분만 다름 = 교체 0 · 모양 다름 = 통째 · B4 같은 구역 방 누르기 = plan 노드 그대로(`===`) · 사이드 스크롤 유지 · F1 n분 흐름.
- **W2** 콤보 항목 한 줄은 **떠 있는 목록만**: 제자리 목록(`.cc-filter-box` 등 `position: static`)은 예전처럼 꺾임 허용(nowrap 빼기). 떠 있는 목록이 최대 폭(`innerWidth − 24`)에 닿으면 가로 스크롤 대신 말줄임(`min-width:0; overflow:hidden; text-overflow:ellipsis` · `title` 로 전체 글자). 
- **W3** 같은 「끼움」 갈고리에서 끼운 조각의 `[autofocus]` 에 `focus()`.
- **W4** `rsPartial` 전역 깃발 → 요청에 싣기(예 `X-Day-Rs-Partial` 헤더를 `requestConfig.headers` 로 판정). 저장 · 방 누르기 겹침 시험.

## 검증
바꾼 · 새 시험만 1회(`uv run pytest -q <파일>` · `npm --prefix scripts/frontend run check` 또는 node 시험 해당분) · ruff. 로컬 스택 금지.

## 보고
`code-fix-1-fe-report.md`(같은 폴더) — 항목별 바꾼 곳 · 시험 수치. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "frontend 완료: code 고침 1" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] frontend 고침 1 완료 — <한 줄>" --enter`
