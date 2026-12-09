# 리뷰 리포트 — day-kos-socket / code 3c 재재검수 (2026-12-08)

대상: 커밋 `64c2f0b9`(부모 `a06b9143`). `git diff a06b9143 64c2f0b9`와 `git show 64c2f0b9:<path>`로만 읽었다. 워크트리 파일은 열지 않았고, 시험도 돌리지 않았다. check.sh 전체 통과(4155 passed)는 코디가 확인한 값을 그대로 옮긴다.
기준: `review-report-3b.md`의 N1~N4와 R1, `backend-instructions-12.md`.

## 판정: **PASS**

N1 · N2 · N3 · N4와 R1을 모두 지시대로 고쳤다. 새로 추가한 시험은 각각 고치기 전 코드에서 실패한다(코드 읽기로 확인). 새로 생긴 FAIL이나 WARN은 없다. 참고 둘(아래 R-a · R-b)은 막을 사안이 아니다.

## 항목별

| # | 판정 | 근거(파일:줄 @64c2f0b9) · 시험 |
|---|---|---|
| N2 | **고쳐짐** | `services/board_room_assign.py:479-483`에서 `bare = unassigned(…)`를 먼저 구한다. 스냅샷에 그 방문이 있으면 `&= {스냅샷에 담당자 없는 seq}`로 줄인다. 지시대로 교집합이다. 가드에 걸린 방문, 단계 사이에 확인된 쓰기, 스냅샷에 없는 sequence 모두 DAY 사본에 담당자가 있으면 빠진다. F1은 그대로 막힌다(사본에는 없고 KOS에는 있는 경우 → 교집합에서 빠짐). 시험 `test_board_room_assign_kos_assignee.py::test_스냅샷엔_담당자가_없어도_DAY_사본에_있으면_…`(infra): 스냅샷에는 담당자가 없고 사본에는 nurse가 있는 상황이다. 기대값은 완료 하나다. 고치기 전 코드라면 담당자 쓰기까지 쌓여 `[op]` 분해에서 실패한다 ✓ |
| N1 | **고쳐짐** | `emr/kos/__init__.py:435-441`: `send`는 `_send`를 감싼다. `StaffTokenRejected`이고 토큰이 `client.current_internal_token`과 같으면 `last_rejected`에 적는다. `system_write_token(force)`(`:425-431`)는 그 값을 `internal_token(force, rejected=…)`로 넘긴다. `client.py:399`의 5초 debounce와 `_renewed_at`은 지웠다. 동시 401 두 건은 둘 다 rejected=T1이라 뒤 호출이 T2를 받는다(sign-in 1번). T2 자체가 거절되면 `last_rejected=T2` → 공유 토큰을 보거나 새로 받는다. 원천 `outbox_delivery.py`는 건드리지 않았다 ✓. 시험 `test_kos_client.py::test_쓰기_401_의_토큰을_적어_두고_…`(동시 → 1번, T2 거절 → T3, 직원 토큰은 적지 않음)과 `test_kos_shared_token.py` 두 건 이름 · 내용 정리 ✓ |
| N3 | **고쳐짐** | `services/outbox_keys.py:263-279`: `skipped` 플래그가 있어 `done()`이 참일 때 쉬지 않는 것은 한 번뿐이다. 그 뒤로는 `done()`을 부르지 않고 보통 간격(0.2 → 0.4 → 0.8…)으로 쉰다. 상한 6초도 그대로다. 시험 `test_stage_timings.py::test_다른_길_확인_뒤_읽기가_실패해도_…`(pure): 8번 중 7번 쉬고 `[0.2, 0.4, 0.8…]`인지 본다. 고치기 전 코드라면 `waits == []`라서 실패한다 ✓ |
| N4 · W2 | **시험 추가** | `test_schedule_round_after_commit.py`(infra): `apply_hospital_steps`를 깨뜨려도 순서가 `settle → calls → signal:True → hospital_steps`인지 본다. 알림 · 신호를 병원 단계 뒤로 옮기면 실패한다 ✓ |
| N4 · W3 | **시험 추가** | `test_schedule_customers_lock.py`(infra): 다른 세션이 `lock_hospital`을 쥐고 있으면 `apply_customers_locked`가 0.3초 동안 기다리고, commit 뒤에 반영되는지 본다. 잠금을 빼면 실패한다 ✓. 고객 확인 쪽도 같은 `lock_hospital`(advisory)을 쓴다(`sync_schedules.py:116` · `sync_kos_keys.py:692`) |
| N4 · W1 이름 | **고쳐짐** | 위 N1 시험 참고 |
| R1 | **시험 추가** | `test_outbox_keys.py::test_병원_패스와_병원_전체_보내기는_…`(infra): 같은 사례(대기 둘 · unknown 뒤 대기 · sent 뒤 대기)를 `send_unbound`와 `send_pending`에 똑같이 넣는다. 보낸 순서가 `[a1, a2, c2]`로 같은지, 집계 다섯 칸이 같은지 본다 ✓ |

## 참고(막지 않음)

- **R-a. N1의 좁은 틈.** `last_rejected`는 401을 받은 순간 그 토큰이 `current_internal_token`과 같을 때만 적힌다. 다른 길이 먼저 T2로 바꿔 놓았는데, 그 길이 쓰기 401이 아니었다고 하자(읽기 경로 `client.py:599/616`의 401 재발급이나 만료 전 갱신). 그러면 쓰기의 T1 거절은 적히지 않는다. 이때 `last_rejected`가 `None`이면 force가 `gone=current(T2)`로 한 번 더 받는다. 결과는 고치기 전(W1 이전)과 같은 sign-in 한 번 추가다. 데이터나 쓰기 결과는 틀어지지 않는다. 고치려면 적을 때 토큰을 `current`와 비교하지 말고 「한 번이라도 시스템 계정으로 받았던 토큰」과 비교하면 된다. 급하지 않다.
- **R-b. N2 교집합의 반대 경우.** DAY 사본에는 담당자가 있고 KOS에는 없으면(옛 사본 · 가드 창) 시스템 담당자 쓰기 없이 완료만 쌓인다. KOS가 담당자 없는 완료를 거절하면 그 쓰기는 4xx 실패가 되고, 다음 회차에서 사본이 맞춰진 뒤 다시 판정된다. 덮어쓰기(N2)보다 안전한 쪽이라 지시대로가 맞다. `unassigned` 조회는 이제 대상이 있는 방문마다 늘 한 번 돈다. 같은 루프가 이미 방문마다 `_ext` · `_roomless_tasks`를 부르는 모양이라 부하가 새로 생기는 것은 아니다.
- 리뷰 3의 R1~R4(KOS 시계 비교 · POST 전 sent · 상세/목록 매핑 · 핵심 시험 infra 편중)는 이번 범위 밖이라 그대로 남아 있다.
