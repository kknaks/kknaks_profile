# backend 추가 지시 11 — 코드 검수 3 반영 (`review-report-3.md` · FAIL 2 · WARN 8)

워크트리 그대로(커밋 금지). 로컬 실물 스택은 건드리지 마라. 리포트의 파일:줄 · 고칠 것 그대로 따른다.

## 필수
- **F1** 병원 단계 자동 완료(규칙 41)의 `kos_assigned` 를 **스냅샷 전체**(`schedules.visits`)로 — `Refs.lookup(VISIT)` → `with_card_room` → `kos_assignees`. 시험: 같은 스냅샷 두 번(첫 회차 반영 대기로 건너뜀 → 둘째 회차 담당자 쓰기 없음 · 완료만) · infra.
- **F2** 코드를 SPEC ⑮ 에 맞춘다: `REREAD_STEPS = (0.2, 0.4, 0.8)`(0.8 이후 0.8 · 6초 상한) — 확인과 연쇄 둘 다. `test_stage_timings` 기대값 고침.
- **W1** 401 받은 토큰을 `system_write_token(force=…, rejected=token)` → `internal_token(force, rejected)` 까지 넘겨 같은 순간 401 두 건이 sign-in 두 번 하지 않게. 시험.
- **W2** `write_settle.after_commit` · `kos_calls.after_commit` · `_signal` 을 방문 단계 commit 바로 뒤로(병원 단계 실패와 무관하게).
- **W3** ⓐ 방문 단계의 손님 반영만 짧게 병원 잠금 아래로(손님 가드와 손님 확인이 같은 잠금으로 줄 서게).
- **W5** `send_pending` 에 「`visit_id IS NULL` 만」 선택지 · 병원 패스가 그것을 쓴다.
- **W7** 확인 다시 읽기 간격마다 `confirmed_elsewhere` 로 이미 확인된 행을 걸러 일찍 끝냄(소켓이 잡았으면 키를 바로 놓음).
- **W8** 「다시 돌 것」 표시 놓침 — 못 잡은 쪽이 표시 뒤 잠금을 한 번 더 시도.

## 하지 않음(코디 결정)
- W4 · W6 은 SPEC 에 남는 위험 · 예외로 적는다(planner 몫) — 코드 그대로.

검증: 고친 · 새 시험 + 전체 `./scripts/test.sh` 1회(infra 포함). `be-report-2.md` 「추가 지시 11」 절 · [worker_done].
