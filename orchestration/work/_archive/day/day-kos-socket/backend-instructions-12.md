# backend 추가 지시 12 — 재검수 WARN 반영 (`review-report-3b.md` N1 · N2 · N3 · N4)

⚠ 워크트리가 **rebase 됐다** — HEAD = `a06b9143`(origin/dev `c7fbba19` 위 커밋 2개). 이 위에서 고친다. 커밋 금지. 로컬 스택은 꺼져 있다(코디가 나중에 켠다).
정형 검증 원천(`emr/outbox_delivery.py`)은 그대로 둔다.

1. **N2(우선 · 데이터)** 자동 완료 「담당자 없음」 = **KOS 스냅샷과 DAY 사본 둘 다 없을 때**(`bare = 스냅샷에 담당자 없는 seq ∩ unassigned(session, targets)`). 시험: 스냅샷엔 없고 사본엔 있는 방문 → 담당자 쓰기 없음(infra · 돌연변이 확인).
2. **N1** 리포트 「고칠 것」대로: 어댑터가 401 때 쓴 토큰을 적어 두고(`last_rejected`) `system_write_token(force)` → `internal_token(force, rejected=…)` · 5초 debounce 제거(또는 rejected 가 있으면 debounce 무시). 시험: 5초 창 안에서 T1 거절 → 공유 T2 또는 새 토큰.
3. **N3** `stepped_sleep` 의 `done()` 은 한 번 참이면 이후 보통 간격(또는 남은 시도 끝냄) · 시험: done 이 계속 참이고 읽기가 실패해도 쉬는 시간 합 > 0.
4. **N4** W2(병원 단계 실패해도 commit 뒤 알림 · 푸시) · W3(고객 가드 ↔ 고객 확인 줄서기) 전용 시험 · W1 둘째 시험 이름 바로잡기. R1 권고(send_unbound ↔ send_pending 같은 사례 계약 시험) 하나.

검증: 새 · 고친 시험 + **`./scripts/check.sh` 전체 1회**(CI 와 같은 전체 검사 — 디스크 여유 있음). 결과 수치와 함께 `be-report-2.md` 「추가 지시 12」 · [worker_done].
