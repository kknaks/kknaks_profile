# [backend] dev 최신으로 rebase — 충돌 해결 · migration 번호 0047

같은 터미널 · 같은 워크트리. 코디가 C 를 커밋했다: `bb877843`(A · B) · `af540861`(C). origin/dev 가 `4a507d0c` → **`f27c7fe0`** 로 움직였다(#356 직무 권한 표 등 5 커밋 · **migration `20261209_0046_open_initial_role_grants.py` 가 들어옴**).

## 할 것
1. `git fetch origin dev` → `git rebase origin/dev`(두 커밋 그대로 유지 · 스쿼시 · 메시지 변경 금지).
2. 충돌 예상 파일(양쪽 다 바꿈): `services/reservation_customer.py` · `services/reservation_detail.py` · `static/day.js` · `styles/app.css` → `static/day.css`(**app.css 를 합친 뒤 CSS 다시 빌드** · 생성 파일은 손으로 합치지 말 것) · `templates/partials/customer_info_editor.html` · `templates/partials/reservations_detail.html` · `tests/migrations/test_alembic.py`. **dev 쪽 변경을 살리고** 우리 변경(A · B · C)을 그 위에 얹는다. 뜻이 부딪히면 멈추고 `[질문]`.
3. **우리 migration 을 0047 로**: 파일 이름 `20261209_0047_staff_work_day.py` · revision `0047_staff_work_day` · down_revision = dev 의 0046 revision 문자열 · 관련 시험(test_alembic head · migration 시험) 갱신.
4. 검증(1회): 우리가 만든 · 고친 시험 전부 + dev 가 바꾼 충돌 파일의 시험 · `uv run ruff check` · `uv run mypy day` · `npm --prefix scripts/frontend run check` · migration up/down(격리 인프라 시험). 로컬 스택 금지.
5. **push 하지 마라**(코디가 force-with-lease).

보고 `rebase-1-report.md` — 충돌 파일별 처리 · 새 sha 둘 · 시험 수치. 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "backend 완료: rebase 1" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] backend rebase 완료 — <한 줄>" --enter`
