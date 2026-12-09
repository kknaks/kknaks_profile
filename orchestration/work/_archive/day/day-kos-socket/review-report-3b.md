# 리뷰 리포트 — day-kos-socket / code 3b 재검수 (2026-12-08)

대상: 커밋 `cce5e868`(부모 `bca8fdd1`). `git show` · `git diff bca8fdd1 cce5e868`으로만 읽었다. 워크트리 파일은 열지 않았고, 브리프대로 시험은 돌리지 않았다.
기준: `review-report-3.md`(F1 · F2 · W1~W8), `backend-instructions-11.md`, `be-report-2.md` 「추가 지시 11」, SPEC-000 ⑭ · ⑮.

## 판정: **WARN**

F1 · F2는 고쳐졌다. 지시받은 WARN(W1 · W2 · W3 · W5 · W7 · W8)도 모두 손을 댔다. 새 FAIL은 없다.
다만 고치면서 새 틈이 셋 생겼다(N1 · N2 · N3). 모두 좁은 경우에만 드러나고, 지연이나 재시도로 끝나거나 다음 회차가 맞춘다. 그래서 WARN이다. 빨리 고치려면 N2가 먼저다. 담당자를 덮어쓰는 길이고, F1과 같은 종류다.

---

## 항목별 확인

| # | 항목 | 판정 | 근거(파일:줄 @cce5e868) · 시험 |
|---|---|---|---|
| F1 | 자동 완료 담당자 = 스냅샷 전체 | **고쳐짐**(단 N2) | `services/emr_schedule_hospital.py:79-82`에서 `_snapshot_assignees`(`:98-111`, `Refs.lookup(VISIT)` → `with_card_room` → `kos_assignees`)를 만들고, 방문 단계가 반영한 `applied`로 덮는다. 쿼리 1개이고 잠금은 없다. 지문이 같아 빠진 방문도 이제 KOS 원본으로 판정한다. 시험 `test_board_room_assign_kos_assignee.py::test_안_바뀐_방문도_스냅샷의_KOS_담당자로_판정한다`(infra)는 첫 회차를 반영 대기로 건너뛰고, 둘째 회차는 `apply_schedules`를 `{}`로 바꿔 「안 바뀜」을 흉내 낸다. 둘째 회차에는 완료 하나만 나와야 한다. 회귀를 잡는다 ✓ |
| F2 | 다시 읽기 간격 SPEC ⑮ | **고쳐짐** | `services/outbox_keys.py:257` `REREAD_STEPS = (0.2, 0.4, 0.8)`이고, `stepped_sleep`(`:262-278`)은 0.8 뒤에도 0.8을 쓴다. 합은 상한 6초로 자른다. 확인은 `REREAD_COUNT_GAP=0.75`로 `write_confirm.confirm_sent:443`의 `tries = 6//0.75+1 = 9`를 받는다. 연쇄는 `emr_sync.py:136` `CHAIN_DETAIL_TRIES = 9`이고 `:629` 같은 `stepped_sleep`을 쓴다. 0.2+0.4+0.8×6 = 5.4초로 상한 안이다. 기대값 시험 `test_stage_timings`도 고쳤다 ✓ |
| W1 | 동시 401 두 건 = sign-in 1번 | **효과는 있음**(단 N1) | 원천 파일(`outbox_delivery.py`)을 피해 `emr/kos/client.py:398-411`에 「거절 토큰 없이 force면 5초 안에 401로 새로 받은 토큰을 그대로 쓴다」는 debounce를 넣었다. 리뷰가 권한 「거절 토큰 전달」은 아니다. 시험 `test_kos_shared_token.py` +2. 첫 시험(동시 force 두 번 → sign-in 1번)은 회귀를 잡는다 ✓. 둘째 시험 `test_거절_토큰을_주면_5초_안이어도_새로_받는다`는 이름과 다르다. 앞 호출이 `force=False`라서 `_renewed_at`이 `None`이고, 5초 창이 열리지 않은 상태만 시험한다. 「창 안 + rejected 주어짐」은 확인되지 않았다 |
| W2 | 방문 단계 알림을 commit 바로 뒤로 | **고쳐짐** | `emr_sync.py:394-407`: 지문 기록 → `write_settle.after_commit` → `kos_calls.after_commit` → `_signal` 순서이고, 모두 병원 단계(`:409-416`) **앞**이다. 병원 단계 메시지는 `:423-424`에서 따로 `_signal`한다 ✓. 이 순서를 붙잡는 새 시험은 없다(병원 단계가 실패할 때 푸시가 나가는지 보는 시험이 없음) — 시험 공백 |
| W3 | 손님 반영만 짧게 병원 잠금 | **고쳐짐** | `emr_schedule_hospital.apply_customers_locked:114-133`은 병원 잠금 → 바뀐 방문의 고객 → commit(`emr_sync.py:338-342`) 순서다. 방문 단계는 `customers_ready=True`로 `refs.lookup(CUSTOMER)`만 한다(`sync_schedules.py` diff). 고객 가드와 고객 확인(`write_confirm._shared_factory`의 병원 잠금)이 같은 잠금으로 줄을 선다 ✓. 잠금 순서: 0단계는 병원 → 고객 행이고 방문 잠금을 잡지 않는다. 1단계는 방문만, 2단계는 병원 → 방문이다. 세 transaction이 따로라 고리가 없다. 역순(고객 행 → 병원) 경로는 찾지 못했다 ✓. 전용 시험은 없다(「전체 infra」) — 시험 공백 |
| W5 | 병원 패스 = 방문 없는 행만 | **고쳐짐** | `outbox_keys.send_unbound:145-197`은 `visit_id IS NULL`만 고르고 `passes(visit_id=None)`(`:325-328`)이 그것을 쓴다. 순서 규칙(UNKNOWN → break · SENT → waiting_event · `independent` 예외 · `_send_one` CAS)은 `outbox_delivery.send_pending:216-236`과 같다. `row_of`도 같은 변환이다 ✓. 시험 `test_outbox_keys.py::test_병원_패스는_방문_없는_행만_보낸다`(infra) ✓. 참고: 원천 파일의 규칙을 **복제**했으니, 원천 규칙이 바뀌면 둘이 어긋날 수 있다(아래 참고 R1) |
| W7 | 소켓이 잡았으면 다시 읽기 일찍 끝 | **효과는 있음**(단 N3) | `stepped_sleep(…, done)` + `all_confirmed`(`outbox_keys.py:270-298`, `passes:368-371`). 모두 confirmed면 쉬지 않고 바로 다음 읽기로 가서 CAS no-op로 끝난다. 시험 `test_stage_timings::test_다른_길에서_이미_확인됐으면_쉬지_않고_바로_다음_읽기`(pure) ✓ |
| W8 | 「다시 돌 것」 놓침 | **고쳐짐** | `outbox_keys._visit_key:215-229`: 못 잡으면 `_mark` 뒤 한 번 더 잡아 본다. 쥔 쪽은 잠금을 놓은 **뒤** `_take`한다(`:216-228`). 그래서 어떤 순서로 겹쳐도 한쪽이 이어 돈다. 순서를 전부 따져 봤다: 표시 → 재시도 실패 → 쥔 쪽 take ✓ / 쥔 쪽 take(없음) → 표시 → 재시도 성공 ✓. 시험 `test_outbox_keys_rules.py`(pure)는 재시도를 빼면 실패한다 ✓. 참고: 재시도가 `KEY_PASSES`(3) 예산 하나를 쓴다. 상한 뒤 남은 표시는 10초 주기 발송이 메운다(전부터 있던 상한) |
| W4 · W6 | — | 코디 결정대로 코드 그대로(planner가 SPEC에 반영할 몫). 이번 판정 범위 밖 |

---

## WARN(새로 생긴 것)

### N1. W1 debounce — 5초 창 안에서는 「진짜 거절된 토큰」을 재사용하고, 공유 토큰(Redis)도 보지 않는다
- 위치: `emr/kos/client.py:398-405`. `rejected is None and just`면 캐시 토큰 `current`를 그대로 돌려주고 `_shared`(Redis 공유 토큰)를 읽지 않는다. 쓰기 경로 `outbox_delivery._deliver:113-117`은 `fresh == token`이면 `StaffTokenRejected("system token rejected")`를 올린다. 그러면 `_send_one:437-448`이 「system token rejected twice」로 `_send_failed` 처리한다(attempts+1 · 재시도 · 상한 뒤 failed).
- 길: 이 클라이언트가 401로 T1을 받은 지(`_renewed_at`) 5초 안에 **T1 자체가** 401을 받는 경우다. 예를 들어 다른 프로세스가 새로 받으면서 T1이 밀려났고 Redis에는 이미 T2가 있다. 이때 쓰기 force는 T1을 돌려주고, 그 쓰기는 실패로 센다. 고치기 전에는 `force` → `_shared(gone=T1)`로 T2를 찾거나 새로 받아 성공했다.
- 영향: 시스템 계정 토큰이 겹쳐 바뀌는 드문 순간에, 원래 성공할 쓰기가 재시도로 밀리거나 화면에 실패로 보인다. 데이터는 틀어지지 않는다.
- `_renewed_at = now`(`:411`)는 `_shared` 대기(최대 20초) **전** 시각이다. 그래서 창은 짧아지는 쪽이다(안전한 쪽).
- 고칠 것(원천 파일을 건드리지 않고): `KosAdapter.send`가 401을 올릴 때 쓴 토큰을 어댑터에 적어 둔다(`last_rejected`). `system_write_token(force)`는 그것을 `internal_token(force, rejected=…)`로 넘기고 debounce를 지운다. 리뷰 3이 권한 방식을 `kos/__init__.py` 안에서 하는 것이다. 시험: 5초 창 안에서 T1이 거절되면 T2(공유)나 새 토큰을 쓰는지 본다.

### N2. F1 스냅샷 판정이 **옛 스냅샷 가드에 걸린 방문**에도 적용된다 — DAY가 방금 넣은 담당자를 시스템 계정으로 덮을 수 있다
- 위치: `emr_schedule_hospital.py:79-82`. 가드에 걸린 방문(`sync_schedules.apply_schedules`의 `confirmed_since` → `visits`에서 뺌)은 `applied`에 없다. 그래서 `_snapshot_assignees`, 즉 **확인보다 오래된** 스냅샷 값으로 판정한다. 방문 단계 commit과 병원 단계 사이에 확인된 쓰기도 같다. 그다음 `board_room_assign.py:479-480`이 `vid in kos_assigned`라서 DAY 사본(`unassigned`)을 보지 않는다.
- 길: 스냅샷을 읽기 시작한 뒤, 그 방문의 「방 배정」에 DAY 직원 담당자를 넣는 쓰기가 확인되면(사본에는 담당자가 있음) 옛 스냅샷에는 담당자가 없다. 같은 회차 병원 단계에서 자동 완료 대상이 되면, `completion_intents`가 시스템 계정 담당자 쓰기를 쌓아 방금 넣은 직원을 덮는다. 스냅샷에 없던 새 sequence도 같다. 고치기 전(DAY 사본으로 판정)에는 맞았던 경우다.
- 영향: 창이 회차 하나(약 1초) 안이고, 자동 완료 조건(시술 대기 이후 · 카드 방 열린 「방 배정」)과 겹쳐야 한다. F1과 같은 종류(담당자 덮어쓰기)이고 빈도는 더 낮다.
- 고칠 것(하나): 「담당자 없음」을 **KOS 스냅샷과 DAY 사본 둘 다 없을 때**로 한다. 즉 `bare = {스냅샷에 담당자 없는 seq} ∩ unassigned(session, targets)`다. 또는 가드에 걸린 방문(`confirmed_since`)을 스냅샷 판정에서 빼고 DAY 사본으로 돌린다. 앞의 것이 두 경우(가드 · 단계 사이 확인)를 다 닫는다. 시험: 스냅샷에는 담당자가 없고 사본에는 있는 방문 → 담당자 쓰기 없음.

### N3. W7 — 다른 길에서 확인된 뒤 읽기가 맞지 않거나 실패하면, 남은 읽기가 쉬지 않고 연달아 돈다
- 위치: `outbox_keys.stepped_sleep:270-276`. `done()`이 참이면 **매번** 쉬지 않는다. `write_confirm._read_rounds:388-424`는 읽기가 EmrError · timeout · 기대 불일치면 행을 `left`에 둔다. 그러면 최대 8번 읽기를 간격 없이 KOS에 보낸다.
- 길: 소켓이 확인한 직후 KOS 상세 읽기가 5xx · 시간 초과를 내거나, KOS 값이 그새 다시 바뀌어 기대와 다르면 몇 초 안에 KOS 읽기가 몰린다. 횟수 상한(9)이 있어 끝은 난다.
- 고칠 것: `done()`을 한 번만 쓰게 하거나(한 번 참이면 이후로는 보통 간격), 참이면 남은 시도를 끝내게 한다. 끝내려면 원천 파일 밖에서 `sleep`이 예외로 빠져나오고 `passes`가 그것을 받는 식이 필요하다. 시험: `done`이 계속 참이고 읽기가 실패할 때 쉬는 시간의 합이 0이 아님을 본다.

### N4. 시험 공백(회귀를 코드 읽기로만 확인)
- W2(병원 단계가 실패해도 commit 뒤 알림 · 푸시가 나감)와 W3(고객 가드 ↔ 고객 확인 줄서기)를 붙잡는 전용 시험이 없다. 지금 순서를 되돌려도 기존 시험이 잡는다는 근거가 보고서에 없다.
- W1 둘째 시험은 이름과 하는 일이 다르다(위 표).

---

## 직원이 실물에서 만날 자리
1. (N2) 직원이 시술실 「방 배정」 담당자를 넣은 직후 환자가 시술 대기로 넘어가면, 드물게 KOS 담당자가 시스템 계정으로 바뀌어 있다.
2. (N1) 시스템 계정 토큰이 바뀌는 순간 몇 초 동안, 버튼을 눌러도 「실패」가 보였다가 다음 발송에 반영될 수 있다.
3. (N3) 소켓이 이미 확인한 뒤 KOS가 잠깐 불안정하면, 한 방문의 확인 읽기가 몇 초 안에 8번 몰린다. 화면 영향은 없고 KOS 부하만 는다.
4. F2가 고쳐져 소켓이 끊긴 병원도 다시 읽기 간격이 0.8초를 넘지 않는다. 버튼 응답은 최악이 약 1초 줄었다.

## 참고
- R1. `outbox_keys.send_unbound`는 `outbox_delivery.send_pending`의 순서 규칙을 복제했고, 원천의 private `_send_one`을 import한다. 원천(정형 검증) 규칙이 바뀌면 이쪽도 같이 고쳐야 한다. 두 함수를 같은 대표 사례로 돌리는 계약 시험을 하나 두기를 권한다.
- R2. 리뷰 3의 R1~R4(KOS 시계 비교 · POST 전 sent · 상세/목록 매핑 · 핵심 시험 infra 편중)는 그대로다.
