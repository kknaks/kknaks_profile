# backend 추가 지시 7 — WP1 → WP2 → WP3 (WP0 끝난 뒤 이어서)

SPEC 확정: mediness `day-kos-socket-spec` 워크트리 `products/day/20-spec/spec-000-data-model.md` **개정 ⑭** · `spec-012-kos-schedule-socket.md` **고침 5**(커밋 4ec57433). 근거 · 코드 자리 = `research-latency-1s.md` §2 · §4.

순서대로, 단계마다 시험 통과 후 다음으로(커밋 금지 · 단계마다 `be-report-2.md` 갱신):

- **WP1** 확인을 회차 잠금에서 떼기 — 쓰기 확인 경로(`write_confirm._read_visit` → `ext_sync.save_visit_snapshot` → `_save_scoped_schedules`)가 `lock_hospital` 대신 방문 잠금만 · 일정 회차 반영에 「스냅샷 시작 뒤 확인된 쓰기가 바꾼 방문 칸은 덮지 않음」 가드. 회귀 시험(infra 필요하면 test.sh — 디스크 여유 확인 후): 회차 읽기 → 쓰기 확인 commit → 회차 commit 순서에서 확인 값이 살아남음.
- **WP2** 일정 회차는 바뀐 방문만 잠금 · 반영(방문 지문 transaction 밖) · 병원 단위 단계만 짧게 병원 잠금.
- **WP3** 쓰기 큐 발송 순서 키 단위 병렬(동시 상한 4) · 키 단위 잠금 · 키 단위 「다시 돌 것」 · F1(같은 방문 앞 쓰기 확인 전 409) 유지.

로컬 실물 스택은 건드리지 마라. 각 단계 끝마다 [진행] terminal send 한 줄(코디가 그 시점에 재측정할 수 있게) — 마지막 WP3 끝에 [worker_done].
