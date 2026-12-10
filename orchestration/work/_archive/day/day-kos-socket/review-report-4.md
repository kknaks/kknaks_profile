# 리뷰 리포트 — day-kos-socket / code 4 (dev 회귀 수정 · 2026-12-09)

대상: 브랜치 `kknaksss/day-kos-socket-re1`, `git diff origin/dev`(미커밋 9파일 + 새 파일 2개 `emr/sync_changes.py` · `test_schedule_round_signal.py`). 읽기만 했다. 시험 · 스택은 돌리지 않았다.
기준: SPEC-000 개정 ⑯(커밋 508715dd + 미커밋 C 보충), `backend-instructions-13.md`, `be-report-2.md` 「추가 지시 13」, `dev-cases-20261209.md`, `measure-after-5/`.

## 판정: **WARN**

ⓐ · C · D와 교착 수정은 모두 지시 · SPEC대로 들어갔다. 새 시험은 고치기 전 코드에서 실패하는 모양이다. FAIL은 없다.
WARN은 둘이다. **W1**: 소켓 확인의 사본 반영이 확인이 맞기 **전에**, 가드 없이 돈다. 그래서 좁은 창에서 「되돌아감」이 생길 수 있다. **W2**: 원장 호출 · 수락은 마지막 빌드에서 재지 못했다. dev 사례가 가장 많이 난 조작이다.

---

## 1. ⓐ 가드 방문 = 그 회차 사라짐 판정 밖 — **통과**

`emr/sync_schedules.py:210`이 `applied_ids`(가드 뒤 `visits`)를 만든다. 사라짐 판정마다 무엇을 범위로 쓰는지 전수로 확인했다.

| 자리 | 범위 | 판정 |
|---|---|---|
| 요청 시술 `_apply_requested_procedures` → `_soft_delete_missing` | `visits`(반영분). 원래부터 그랬다 | ✓ |
| 방 점유 `sync_schedules.py:~555` `of_these_visits` → `mark_absent` | `applied_ids`(전에는 `visit_ids`, 이번 버그) | ✓ |
| 점유 원장 `_soft_delete_missing(…ids.values())` | 반영분 점유의 id | ✓ |
| 시술 `sync_tasks.py:505` `of_these_visits` → `mark_absent(TASK)` | `applied_ids` | ✓ |
| 담당 연결 `visit_task_staff`(`sync_tasks.py:475-495`) | 반영분 작업 id(`ids`) | ✓ |
| 상담 `sync_tasks.py:580` · 상담 가드 `:539` | `applied_ids` | ✓ |
| 방문 자체 `mark_absent(VISIT)`(`sync_schedules.py:418`) | 잠근 방문 전부 = 「있음」. 가드 방문은 지워지지 않는다 | ✓ |
| 지문 기억 `emr_sync.py:398-399` `done` | 반환 `visits`(반영분)만 → 가드 방문은 기억하지 않는다(SPEC ⑯ ⓐ 「지문에서도 뺀다」) | ✓ |
| 쓰기 큐 확인 `outbox.confirm(visits)` · `write_settle.apply_stages(only=visits)` · 규칙 40 `kos_calls.apply`(반영분 작업에서 모음) | 반영분 | ✓ |
| 병원 단계 `reconcile_absent_visits`(`sync_schedules.py:656-667`) | 스냅샷 전체 + `also_seen`. 가드 방문은 스냅샷에 있다 → 「있음」 | ✓ |
| 규칙 41 `complete_isolated`의 `kos_assigned`(`emr_schedule_hospital.py:81`) | 스냅샷 전체(가드 방문에는 옛 값) → `board_room_assign.py:479-483` 사본 ∩ 스냅샷(3b N2)으로 덮어쓰기는 없다 | ✓ |
| 동행 정리 · 공지 | 방문 자식과 무관 | ✓ |
| 날짜 동기화 · `ext_sync._stage_scoped_schedules` | 같은 `apply_schedules`. 확인 경로는 가드가 꺼져 있다(`hospital_lock=False` → `stale_guard=False`) | ✓ |

남는 것(전부터 있던 것 · 막지 않음): `refs.link(VISIT, …)`(`:187`)이 가드 **전에** 가드 방문의 `external_ref`(`external_updated_at` · 있음 표시)도 고친다. 이 표는 판 표가 아니고, 다음 회차가 같은 값을 쓴다.

## 2. C 소켓 확인 = 사본도 — **통과(단 W1)**

`services/schedule_signal_confirm.py:93-140`을 SPEC 요구와 하나씩 대조했다.
- KOS 상세 한 번 다시 읽기: `adapter.fetch_ext_visit`, transaction 밖(`:108-113`) ✓.
- 다시 읽기 확인과 같은 반영: `ext_sync.stage_visit_snapshot`은 `save_visit_snapshot`과 같은 `_stage_scoped_schedules`를 쓴다(`ext_sync.py:395-453 · 612-627`). 차이는 commit이 없다는 것과 `customers_ready=True` 둘뿐이다. 흐름 로그(`VISITFLOWLOG.write`)와 원장 호출 `kos_calls.apply`가 들어 있고 `reconcile_absent=False`다 ✓.
- 확인과 같은 commit(`:120-138`)이고, `kos_calls.after_commit`은 commit 뒤에 부른다 ✓.
- payload는 확인 판정에만 쓴다(`outbox.confirm(…{visit_id: received})`). 사본 원천은 다시 읽은 값이다. B7 빈 중첩 키로 덮지 않는다 — 시험 `test_소켓_payload_에_비어_오는_칸은_사본을_비우지_않는다`가 상담 원장으로 확인한다 ✓.
- 고객 행: 쓰지 않고 찾기만 한다. 모르는 고객이면 개수가 안 맞아 `rollback` + `EmrError` → 확인만 한다(`ext_sync.py:440-442`, `:124-127`) ✓.
- 옛 스냅샷 가드: 일정 회차 쪽 가드는 그대로다. 소켓 확인의 `confirmed_at`은 회차 스냅샷 시작보다 뒤라 그 회차는 그 방문을 뺀다 ✓.
- 흐름 로그 시험: `test_접수_소켓_확인은_같은_commit_에서_사본_흐름과_흐름_기록도_바꾼다`. 다시 읽기 경로와 결과가 같은지도 본다 ✓.

### W1. 사본 반영이 「확인이 맞았는지」와 상관없이, 옛 값 가드 없이 commit된다 → 좁은 창에서 되돌아감
- 위치: `schedule_signal_confirm.py:104-131`. 열린 쓰기가 있고 `stale`만 아니면 KOS를 읽고 사본을 싣는다. **그 뒤에** `outbox.confirm`이 payload로 맞는지 본다. 맞지 않아도(`confirmed=0`) 사본은 commit된다. 이 반영은 `apply_schedules(hospital_lock=False)`라 옛 스냅샷 가드가 꺼져 있다(`sync_schedules.py:197`).
- SPEC-000 ⑯ C(미커밋 보충)는 「소켓 이벤트로 쓰기가 **확인되면** 그 방문을 1번 다시 읽어」라고 쓴다. 지금 코드는 확인 전에 읽는다.
- 길: 옛 이벤트 가드는 「이벤트 수정 시각 ≥ 가장 이른 **보낸** 시각」만 본다. 보낸 뒤, KOS가 그 쓰기를 반영하기 전에 다른 이유로 온 `updated` 이벤트(같은 방문의 다른 변경, 중복 이벤트)는 통과한다. 이때 소켓 쪽 KOS 읽기 R은 쓰기 **전** 값일 수 있다. 그사이 다시 읽기 확인이 쓰기 **뒤** 값(R2)으로 사본을 저장하고 `confirmed`로 commit한다. 소켓 transaction이 그 뒤에 commit하면 사본이 R(옛 값)으로 돌아간다. 확인은 이미 끝났으니 no-op다. 다음 일정 회차(D 덕분에 신호가 나감)가 맞추기까지 약 1초 동안 화면이 옛 상태로 보인다. 측정 판정으로 치면 「되돌아감」이다.
- 영향: 창이 좁다. 같은 방문에 이벤트가 두 번 이상 오고, 소켓 경로가 다시 읽기 경로보다 늦게 commit해야 한다. 데이터는 다음 회차가 맞춘다. 그 밖에 확인 안 되는 이벤트마다 KOS 상세 읽기가 한 번씩 늘어난다(쓰기당 `updated` 2건이 보통이라 최대 2배).
- 고칠 것(하나만 고르면 된다):
  ⓐ 다시 읽기 **시작 시각**을 `snapshot_started_at`으로 두고, `stage_visit_snapshot`에 가드를 켠다(`guard_confirmed=True`). 읽기 뒤 다른 길이 확인한 방문이면 사본을 쓰지 않는다. 자기 확인은 같은 transaction 뒤쪽이라 걸리지 않는다.
  ⓑ 읽기 전에 payload로 기대 조건이 맞는지 먼저 본다(DB 쓰기 없이 순수 판정). 맞을 때만 읽고 싣는다. SPEC 문구 그대로이고 KOS 읽기도 준다.
  시험: 쓰기 전 값을 돌려주는 상세 읽기로 소켓 확인을 시작해 두고, 다시 읽기 경로가 쓰기 뒤 값으로 commit한 다음 소켓을 이어 간다. 사본이 쓰기 뒤 값 그대로인지 본다.

## 3. 교착 — **새 경로는 통과**(전부터 있던 같은 꼴 하나는 참고 R1)

잠금 순서를 전수로 따졌다. PG advisory는 `lock_hospital` · `lock_visits`(`board:` · `outbox:visit:`)다. 행 잠금은 `external_ref`의 `ON CONFLICT DO UPDATE`다(WHERE가 거짓이어도 행을 잠근다). Redis 잠금은 `try_lock`이라 기다리지 않으므로 고리에 들지 않는다.

| 경로 | 순서 |
|---|---|
| 일정 회차 0단계 | 병원 → 고객 행 |
| 일정 회차 1단계 | 방문 `external_ref` 행 → 방문 잠금 → 자식 `external_ref` 행 → 큐 행 |
| 일정 회차 2단계 | 병원 → (후보 방문 잠금) |
| **소켓 확인(새)** | 방문 `external_ref` 행 → 방문 잠금(사본 반영 안) → 자식 연결 → (방문 잠금 재진입 · advisory xact라 쌓이기만 함) → 큐 행 |
| 다시 읽기 확인 CALL | `save_visit_snapshot`(연결 → 방문, 자기 commit) → `_settle_in`(방문 → 큐 행) |

- 소켓 확인은 첫 잠금이 회차와 같은 `external_ref` 방문 행이다. 그 전에 쥔 것이 없다. 그래서 회차가 연결 행을 쥐고 방문 잠금을 기다리는 동안 소켓 확인은 연결 행에서 기다리기만 한다. 고리가 없다 ✓.
- `stage_visit_snapshot`이 `EmrError`로 `rollback`하면 쥔 잠금을 모두 놓는다. 그 뒤 `lock_visits`를 새로 잡으므로 순서가 맞다 ✓.
- 재현 시험 `test_소켓_확인과_일정_회차가_겹쳐도_교착하지_않는다`: 회차 transaction이 연결 행을 고친 채 방문 잠금 직전에 서 있고, 소켓 확인을 동시에 돌린다. 옛 순서(방문 잠금 먼저 → 사본)로 되돌리면 소켓이 advisory를 쥐고 연결 행을 기다리고, 회차가 advisory를 기다려 PG가 `DeadlockDetectedError`를 낸다. 시험이 실패하는 구조가 맞다 ✓.
- **R1(전부터 있음 · 이번 diff 밖)**: 종류별 확인의 공유 transaction(`write_confirm._shared_factory:275-292`)은 병원 → **방문 잠금 먼저** 잡는다. 그 안의 `memo_writes.check_consultation_memo:219-221`이 `save_visit_snapshot`을 부르면 → `external_ref` 방문 행을 잡는다. 이번에 고친 교착과 같은 꼴(방문 잠금 → 연결 행 ↔ 연결 행 → 방문 잠금)이다. 상담 메모 확인과 그 방문의 회차가 겹칠 때만 나고, PG가 한쪽을 끊으면 재시도로 끝난다. 후속으로 같은 방식(사본 저장을 잠금 앞으로, 또는 연결 행부터)으로 맞추기를 권한다.

## 4. D 실제로 바꾼 행이면 신호 — **통과**

- `emr/sync_changes.py`는 `pg_stat_xact_user_tables`의 ins + upd + del을 판 표 14개만 합한다. 14개 이름이 모두 실제 `__tablename__`과 맞는지 확인했다. 스키마는 `Visit.__table__.schema`다. 조회 전에 autoflush가 돌아 ORM 대기 변경도 센다.
- 같은 값 upsert = 0: `sync_persistence.py:32-46`이 `on_conflict_do_update(where=or_(… is_distinct_from …))`다. 갱신이 안 되면 `n_tup_upd`가 늘지 않는다. `mark_absent`는 `deleted_at IS NULL`만 고친다(`sync_references.py:376-380`). `external_ref`는 판 표에서 뺐다. 같은 값 회차 = 0 ✓(#337).
- 신호: `emr_sync.py:339-393`은 0단계와 1단계 차이를 합한다. `:405`는 `지문 OR wrote>0 OR 큐 변화`다. 병원 단계 `steps.wrote`(`emr_schedule_hospital.py:63 · 97`, `emr_sync.py:423`), KOS 키 보충(`emr_kos_keys.py:157-162`)도 본다 ✓.
- counts 의미: `SyncTable.write` · `mark_absent` 반환과 `counts.add`는 손대지 않았다 ✓.
- 시험: `test_schedule_round_signal.py`는 첫 반영 신호 → 그대로 0 → 지문 같고 되살림만 → 신호 → 그대로 0을 본다. `wrote>0`을 빼면 셋째에서 실패한다 ✓. `test_kos_keys_isolation.py`는 +2다.
- 참고(막지 않음):
  - savepoint를 되돌린 넣기 · 고치기도 xact 통계에는 남는다. 병원 단계 savepoint(공지 · 동행 · 자동 완료)가 판 표를 건드리고 되돌리면 신호가 한 번 더 나갈 수 있다. 화면 새로고침이 한 번 느는 것이라 해는 없다.
  - 판 표 목록 밖에서 회차가 쓰는 표가 있다: `doctor_call_task`(`doctor_call`과 같이 쓰므로 영향 없음), `visit_requested_procedure_composition`(KOS 키 보충). 구성만 바뀐 경우에는 신호가 없다. 예약 상세가 구성을 보여 주면 목록에 넣기를 권한다.
  - 병원 단계 `wrote` 전용 시험은 없다.

## 5. 시험 · 측정

- 회귀를 잡는가: ⓐ `test_가드에_걸린_방문의_시술_점유_상담은_그_회차에_지우지_않는다` — 옛 코드는 `visit_ids` 범위라 두 번째 단언에서 지운다 → 실패 ✓ / C 두 건(사본을 빼면 flow_step · 흐름 로그 실패, payload로 반영하면 상담 원장 실패) ✓ / 교착(위) ✓ / D(위) ✓.
- 측정 `requests.csv`의 마지막 빌드 30건을 다시 셌다: 비었다 생김 0 · 되돌아감 0 · 새로고침 필요 0 · 최대 968ms(점유 이동). 버튼별 중간값도 요약과 같다 ✓. 고치기 전 기준선 8건의 비었다 생김 3 · 새로고침 필요 3은 원장 호출 · 수락 · 복귀 · 예약 등록에서 나왔다. 측정 판정이 회귀를 잡는다 ✓.

### W2. 원장 호출 · 수락은 마지막 빌드 측정이 없다(1600ms 판단)
- `calls(2회)` 4건은 교착 수정 **전** 빌드다. 원장 호출 1건 1600ms는 기준 1.5초를 넘는다. 설명(그 빌드에서는 소켓 확인이 교착으로 실패하고 다시 읽기 0.2 / 0.4 / 0.8로 밀림)은 코드와 맞는다. 교착 뒤 점유 이동 · 복귀가 2~4초에서 1초 안으로 줄어든 것과도 같은 꼴이다. 그래서 「교착 탓」이라는 판단은 그럴듯하다.
- 다만 dev 사례 7건 중 4건이 원장 호출 · 수락이다. 기준선에서 비었다 생김이 난 곳도 이 둘이다. 그런데 마지막 빌드 표본이 0이다. 규칙 40(`kos_calls.apply`)이 새로 소켓 확인 transaction 안에서도 돈다(사본 반영 안). 이 길을 실물로 잰 적이 없다.
- 할 것: dev 배포 뒤 원장 호출 · 수락 각 5회를 같은 판정(0.1초 폴 · SSE)으로 재기. 비었다 생김 0 · 최대 ≤1.5초를 확인한다. 막는 조건이 아니라 배포 뒤 확인 항목으로 둔다.

## 6. check.sh 실패 1건 — **이번 diff와 무관 확인**

- `test_reservation_fix3_detail.py:454 test_고침7_F2_…`. 시험 파일과 `services/displays.py`는 `git diff origin/dev`에 없다. 바뀐 파일 11개 어디에도 문진 · 표시 요청 코드가 없다.
- 원인 주장과 코드가 맞는다: `displays.py:471 · 551`이 `order_by(DisplayRequest.created_at, DisplayRequest.id)`다. 같은 transaction에서 만든 두 행은 `created_at`이 같고, 둘째 키가 무작위 UUID라 반반으로 갈린다. origin/dev에 원래 있는 무작위 실패다. 별도 고침(정렬 순서 칸, 또는 시험에서 행마다 commit)이 필요하다.

---

## 직원이 실물에서 만날 자리
1. (고쳐짐) 시작 · 시작 취소 · 원장 호출 · 수락 · 복귀 직후 카드 시술 목록이 잠깐 비거나, 빈 채로 멈추던 것이 사라진다. 측정 30건에서 0이다.
2. (고쳐짐) 접수 토스트 뒤 예약 상세가 「예약」으로 남던 것. 소켓 확인과 같은 commit에서 사본이 「접수」로 바뀐다.
3. (고쳐짐) 새 예약 등록 뒤 예약 현황에 안 보여 새로고침해야 하던 것. KOS 키 보충 뒤 신호가 나간다.
4. (W1) 한 방문에 직원 둘이 거의 동시에 조작하는 등 이벤트가 겹칠 때, 드물게 방금 바뀐 상태가 1초쯤 옛 상태로 돌아갔다가 다시 맞춰진다.
5. (W2) 원장 호출 · 수락은 이번 빌드로 잰 적이 없다. dev에서 다시 재야 한다. 앞 빌드에서는 한 번 1.6초 걸렸다.
6. (R1) 상담 메모 저장 확인과 일정 회차가 겹치면 드물게 PG 교착으로 한쪽이 실패하고 다음 회차 · 재시도로 넘어간다. 전부터 있던 것이다.
