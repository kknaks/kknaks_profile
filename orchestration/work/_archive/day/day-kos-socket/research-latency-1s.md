# research — 버튼 → 화면 반영 1초 안 (추가 지시 5 · 조사 · 설계안만)

기준: 워크트리 `day-kos-socket`(`bca8fdd1` + 추가 지시 3 · 4 미커밋) · 로컬 DEMO 실물 스택 로그(`.run/worker.log` · `api.log` · `listener.log`) + DB 읽기(`day_dev.external_outbox` · `event_log` · READ ONLY transaction). **코드 변경 없음 · 스택 프로세스 손대지 않음.**

## 0. 한 줄 결론

1초를 넘기는 주원인은 KOS 가 아니라 **DAY 안의 잠금 직렬화**다. 소켓 신호로 일정 전체 회차(`run_schedules`)가 바쁜 시간에 **쉬지 않고 이어 돌고**(회차당 2 ~ 4.5초), 그 회차 transaction 이 끝날 때까지 **병원 잠금(`day:ext-write`) + 그날 모든 방문 잠금(`outbox:visit:*` · `board:*`)**을 쥔다. 쓰기 확인(다시 읽기 반영) · 보낸 뒤 상태 전이 · 화면 조작 transaction 이 모두 그 뒤에 줄을 선다. 여기에 **쓰기 큐 회차가 병원 단위 하나**라 다른 환자 쓰기가 앞 환자 확인(최대 6초)을 기다린다.
→ 최소 묶음 = **(A) 회차가 잡는 잠금을 「바뀐 방문만 · 짧게」로 줄이기 + (B) 쓰기 확인 경로를 회차 잠금에서 떼기(소켓 payload 또는 1건 다시 읽기, 방문 잠금만) + (C) 쓰기 큐 발송을 방문(순서 키) 단위 병렬로**. (C) 만으로는 안 되고 (A) · (B) 가 먼저다.

## 1. 실측 구간 쪼개기

### 1-1. 접수 1건(09:32:51 · visit 995a983f · op `recept`)

| 시각(UTC) | 사건 | 근거 |
|---|---|---|
| 51.456 | op 생성(event_log 와 같은 시각) · POST 안 commit | `external_outbox.created_at` |
| 51.912 | API `outbox_kick` 발행 | api `task.published` |
| 51.920 · 52.044 | worker `send_outbox_hospital` 실행 → **52.045 · 52.047 `skipped: previous run still holds the lock`**(outbox 잠금 — 앞 회차가 쥠) | worker.log |
| ~52.0 ~ 52.3 | 앞 outbox 회차가 recept 를 보냄(KOS POST) · 다시 읽기 | 54.546 `emr outbox done {'sent': 1}` 이 이 회차의 끝 |
| 52.158 | **소켓 `updated` 도착 → 리스너 즉시 발행**(KOS 가 쓰기를 받은 뒤 ≤ 수백 ms) | listener `task.published` |
| 52.320 | outbox 행 `confirmed`(`updated_at` = 그 transaction 의 `now`) | DB |
| 52.158 ~ 53.782 | 일정 회차 1개가 돌고 있음 — 그 사이 신호 회차 6번 `skipped`(정상 · 「한 번 더」) | worker.log |
| **53.782** | 일정 회차 `done`(commit) | worker.log |
| **54.015** | POST `/reception` 200 | api access |

- `updated_at`(52.320)과 응답(54.015) 사이 1.7초 = **확인 transaction 의 commit 이 일정 회차 commit(53.78) 뒤로 밀림**. API 는 `write_results.wait`(`services/write_results.py:66-99`)가 0.25초마다 `external_outbox.status` 를 읽을 뿐이므로, commit 이 보여야 끝난다.
- 확인 경로가 회차를 기다리는 코드: `write_confirm._read_visit` → `ext_sync.save_visit_snapshot`(`services/ext_sync.py:570-577`) → `_save_scoped_schedules` 첫 줄 `lock_hospital`(`ext_sync.py:382`) = `pg_advisory_xact_lock("day:ext-write:<병원>")`(`emr/sync_partner_guards.py:17-20`). 같은 잠금을 일정 회차가 `apply_schedules` 첫 줄(`emr/sync_schedules.py:97`)에서 잡고 **commit 까지** 쥔다(`services/emr_sync.py` `run_schedules` body — apply · kos_calls · 공지 · 동행 · `outbox.confirm` · 방 배정 연쇄 · `complete_isolated` · `write_settle` · `announce` 뒤 commit).
- 즉 「API 가 회차를 기다리는 곳」(코디 방향 3)은 **API 코드 안에 직접 await 가 있는 것이 아니라**, API 가 기다리는 확인 commit 이 회차 transaction 의 PG 잠금 뒤에 줄 선 것이다.

### 1-2. 두 환자 번갈아(09:33:16 ~ 28)

| op(seq · 순서 키) | 생성 | confirmed | 걸림 | 조작 응답 |
|---|---|---|---|---|
| 2a5f 6 doctors · 7 assignees | 16.687 | 18.331 | 1.6s | |
| 2a5f 8 flow-step | 16.687 | 22.171 | 5.5s | POST quick-start 2a5f **22.575(5.9s)** |
| 1960 14 doctors · 15 assignees | 18.107 | 24.425 | 6.3s | |
| 1960 16 flow-step | 18.107 | 26.301 | 8.2s | POST quick-start 1960 **25.427(7.3s · 6초 상한 → handoff)** |

worker 쪽(같은 구간):
- outbox 회차 하나 = 17.416 실행 → **27.512 `done {'sent': 6, 'confirmed_now': 4}`(~10s)** — 그 사이 kick 4번 모두 `skipped`(18.715 · 18.725 · 22.080 · 22.103).
- 일정 회차가 쉬지 않음: done 16.688 → 21.695 → 25.891 → 29.357(각 4 ~ 5s 간격 · 사이사이 신호 회차 `skipped` + `again`). 리스너 요약(09:33:24) `events=updated:35 published=signal:12,trailing:9 bundled=23` — 1분에 회차 발행 21번.
- 해석(코드 근거):
  1. `send_pending`(`emr/outbox_delivery.py:178-238`)은 병원의 모든 순서 키를 **한 루프로 차례로** · 같은 키는 앞 조작이 확인되기 전 뒤 조작을 보내지 않는다(`:229-230`). 회차는 `SEND_PASSES=4` 번 「보내기 → `confirm_sent`(1초 간격 · 6초 상한 · `services/write_confirm.py:428-462`)」(`services/emr_sync.py` `run_outbox` 루프). → 1960 의 op(18.107 생성)는 2a5f 패스의 확인(최대 6초)이 끝나야 다음 패스에서 보내진다(**병원 단위 직렬**).
  2. 2a5f op 8 이 6 · 7 보다 4초 늦은 것: 다시 읽기 1회차(18.3)는 6 · 7 만 맞음 → 1초 뒤 다시 읽기가 `save_visit_snapshot` 의 `lock_hospital` 에서 **일정 회차(17.8 ~ 21.695) commit 을 기다림** → 21.7 이후 22.171 confirmed. (KOS 반영 지연인지 · 잠금 대기인지 나누려면 계측 필요 — 아래 1-4.)
  3. 보낸 뒤 상태 전이 · 바로 확인(`_confirm_now` `outbox_delivery.py:273-284`)도 `lock_visits`(`emr/sync_tasks.py:120-138`) → 일정 회차가 **그날 모든 방문**의 `outbox:visit:*` · `board:*` 를 commit 까지 잡고 있어(`emr/sync_schedules.py:167` `lock_visits(session, visit_ids.values())`) 같이 기다린다.

### 1-3. 한 명씩 천천히(0.4 ~ 1.0s)
- 회차가 겹치지 않으면: op 생성 → kick → 보내기(KOS POST) → 바로 다시 읽기(get-schedule-detail) → confirmed commit → API 다음 폴(≤0.25s). 예: 09:33:09.164 → 09:33:09.824(0.66s) · 09:33:00.802 → 01.547(0.75s).
- 이미 1초 안 — **목표는 「바쁠 때도 이 경로가 줄 서지 않게」**다.

### 1-4. 일정 회차 길이
- 로그로 회차 시작 → done 을 짝지은 근사: **조용할 때 중간값 0.60s · p90 0.81s(242회) · 바쁠 때 중간값 2.17s · 최대 3.5s**(+ 같은 시각 회차 간격 4 ~ 5s).
- 바쁠 때 길어지는 원인 후보(계측 없음 — 확정 못 함): ① 같은 worker 프로세스 한 event loop 에서 outbox 회차 · 매출 · 문진 · 지난 구매 · 신호 회차(건너뜀)들이 겹침(`--workers 1` · `.run/worker.json`) — `apply_schedules` 의 매핑 · 비교가 CPU 를 쥐는 동안 다른 태스크의 KOS 응답 처리도 밀림 ② DB 풀 5 + 5(`common/config.py:86-87`)를 동시 태스크가 나눠 씀 ③ 회차 안 잠금 대기(화면 조작 transaction 이 방문 잠금을 쥔 순간).

### 1-5. 계측 필요(지금 로그로 못 쪼갬) — 어디에 무엇을
| 구간 | 지금 | 찍을 곳 · 값 |
|---|---|---|
| KOS POST 시간(쓰기 1건) | httpx 로그 WARNING 위만(`emr/kos/client.py:49`) | `outbox_delivery._send_one` 에서 보내기 전후 ms + 상태 · kind(값 없음) |
| 다시 읽기 1회 = KOS GET · 잠금 대기 · 반영 | 없음 | `write_confirm._read_visit` — `fetch_ext_visit` ms / `lock_hospital` 대기 ms / `_save_scoped_schedules` ms |
| 일정 회차 단계 | done 줄 하나 | `run_schedules` — 시작 줄 + `fetch_schedules` ms · 잠금(`lock_hospital` · `lock_visits`) 대기 ms · apply ms · confirm ~ commit ms · 잠근 방문 수 |
| outbox 회차 | done 줄 하나 | 시작 줄 + 패스마다 보낸 수 · `confirm_sent` ms · 읽기 수 |
| event loop 막힘 | 없음 | worker 에 loop lag 표본(1초마다 `asyncio.sleep(0)` 지연 · 100ms 넘으면 로그) |
| DB 풀 대기 | 없음 | SQLAlchemy `pool` checkout 대기 ms(이벤트 훅) |
| 소켓 도착 vs KOS 2xx | 리스너는 요약만 | 리스너에 이벤트 도착 시각(병원 · 종류만) DEBUG · outbox 2xx 시각과 맞춤 |

## 2. 방향별 검증

### 방향 1 — 소켓 payload 로 그 방문의 쓰기를 즉시 확인 → **맞음(조건부) · 가장 큰 효과는 「회차 잠금을 안 기다림」**

- 근거: 소켓 `updated.schedule` 최상위 키 = 폴링 일정 행과 같은 23개(조사 B7) · `mapper.visit(row)` 로 `NormalizedVisitData` · `outbox.confirm(session, hospital, vendor, {VisitId: NormalizedVisitData}, now)`(`emr/outbox_confirmation.py:43-81` — 입력이 폴링과 같은 타입 · 조사 B9). 접수 실측에서 소켓 도착(52.158)이 다시 읽기 확인(52.320)과 같거나 빠름 — KOS 반영 지연(1초 간격 다시 읽기)을 기다릴 필요가 없어짐.
- 관련 코드(전수): `services/schedule_listener.py`(지금 payload 안 읽음) · `emr/kos/schedule_socket.py` `signal_of`(이름 · visitorId 만) · `emr/kos/mapper.py` `visit`(:539) · `emr/kos/ext_reads.py` `_schedules`(:265-277 — 행 목록 → `NormalizedSchedulesData`) · `emr/outbox_confirmation.py:43-81` · `emr/outbox_rules.py` `decide_on_poll`(:140-164)·`expect_met`(:407-433) · `services/write_settle.py` `apply_stages`(:63-) · `services/board_events.py`(신호).
- **누가 하나**: 리스너는 DB 에 쓰지 않는다(SPEC-012 규칙 6) → 리스너가 payload 를 **worker 태스크(새 이름, 예 `day.emr.confirm_visit_hospital(hospital, schedule_json)`)로 발행** · worker 가 `mapper.visit` → 그 방문의 **열린 쓰기(sent · unknown)가 있을 때만** `outbox.confirm` + `write_settle.apply_stages(only=[visit])` → commit → `board_changed`. 열린 쓰기가 없으면 아무것도 안 함(지금처럼 회차 신호만).
- 잠금: **방문 잠금(`lock_visits([visit])`)만** · `lock_hospital` 안 잡음 — 이것이 핵심(회차 · 다른 방문과 안 엇갈림).
- **바뀌는 규칙**:
  - SPEC-012 R3 「payload 는 반영하지 않는다」 → 「payload 로 그 방문의 쓰기 확인만(사본 반영 · 저장은 하지 않음)」 · §4 「하지 않는 것」 1행 수정 · R9 로그 금지(payload 값)는 그대로.
  - SPEC-000 §2.2.2 · 2.2.3(확인 = 2xx 뒤 다시 읽기 1초 간격 · 6초) → 「다시 읽기 또는 소켓 이벤트 중 먼저 맞는 쪽」.
- **위험**:
  - 옛 스냅샷 덮어쓰기: 지금은 확인(`save_visit_snapshot`)과 회차가 `lock_hospital` 로 직렬이라 「쓰기 전에 읽은 회차가 확인 뒤에 commit」이 없다. 확인이 병원 잠금을 안 잡으면 **쓰기 전에 KOS 를 읽은 회차가 확인 뒤 commit 하며 그 방문 칸을 옛 값으로 덮을 수 있다**(화면이 잠깐 되돌아감 · 다음 회차가 고침). 막기: 회차 반영에서 **「`snapshot_started_at` 뒤 confirmed 된 쓰기가 있는 방문은 그 쓰기가 바꾼 칸을 건너뜀」** — 지금 고객 칸에만 있는 `partner_guards.fields`(`emr/sync_partner_guards.py:23-49` · 고객 프로필 편집만)를 방문 · 작업으로 넓힌다(`pending_guards` 는 열린 쓰기만 봄 — `sync_schedules.py:189`).
  - payload 가 늦게 온 옛 이벤트(중복 재전송 많음 · `version` 늘 0): 확인은 `expect_met`(값 맞음)만 보고 사본에 쓰지 않으므로, 옛 payload 는 「안 맞음」→ 무시. 맞음 판정이 옛 이벤트로 거짓 양성이 되는 경우(같은 값으로 되돌린 조작) — 같은 순서 키의 뒤 쓰기 · `_superseded`(`outbox_rules.py:466`) 규칙 그대로 적용.
  - payload 의 빈 중첩 키(`etceteraWorks` 등 · 조사 B7 · B9) — 방 배정 확인 조건이 그 키를 씀 → **그 kind 는 소켓 확인에서 빼고 다시 읽기로**(안전한 쪽).
  - 이중 확인: 소켓 · 다시 읽기 둘 다 confirm 시도 → 행 전이는 `apply_transition`(`outbox_persistence.py:340`)이 상태 조건부라 한 번만(이미 confirmed 면 no-op).
- 예상: KOS 2xx 뒤 소켓 도착(실측 ≤ ~0.3s 추정 · 계측 필요) + 방문 잠금 transaction(~50 ~ 100ms) + API 폴(≤0.25s) ⇒ **보낸 뒤 ~0.3 ~ 0.6s**.
- 대안(더 작게): payload 를 쓰지 않고 **다시 읽기 확인에서 `lock_hospital` 을 빼고 방문 잠금만** + 위 옛 스냅샷 가드. 효과는 같은 쪽(회차 잠금 안 기다림)이고 R3 은 안 바뀐다. 다만 KOS 반영 지연 시 1초 간격 다시 읽기는 남음. **1단계로 이것 · 2단계로 소켓 확인**을 권함.

### 방향 2 — 발송 잠금 병원 → 방문(순서 키) → **맞음 · 단 (A)(B) 없이는 효과가 작다**

- 관련 코드: `services/emr_sync.py` `run_outbox`(쓰기 큐 회차 · `SEND_PASSES=4` · `_run_outbox_passes` · 잠금 키 `day:lock:emr:outbox:<병원>` `lock_key`) · `emr/outbox_delivery.py` `send_pending`(:178-238 · 병원 전체 select 후 키별 루프) · `_send_one`(:287-) · `fail_stale` · `services/write_confirm.py` `confirm_sent`(:428) · `settle_unknown`(:465) · `finish_round`(:493) · `services/outbox_kick.py`(병원 인자) · `tasks/emr.py` `send_outbox_hospital` · `send_outbox`(10초).
- 설계: 회차는 병원 단위로 남기되 **안에서 순서 키마다 작업을 나눠 병렬**(상한 예 4) — 키마다 「보내기 → 그 키 행만 `confirm_sent`」를 독립 루프로. Redis 잠금은 `day:lock:emr:outbox:<병원>:<순서 키>`(키 단위 · 짧게) + 병원 단위는 `fail_stale` · `settle_unknown`(병원 전체 훑기)만. kick 은 병원 그대로(어느 키든 깨움). 「다시 돌 것」 표시도 키 단위.
- 바뀌는 규칙: SPEC-000 §2.2.5(발송은 worker 한 곳 · 병원 회차) → 순서 키 단위 동시 발송(같은 키는 seq 순서 그대로 — §2.2.4 순서 규칙 불변).
- 위험: ① 시스템 계정 토큰 401 갱신 — `renewed` 집합이 회차 단위(`run_outbox`) → 키 작업 사이 공유 필요(이미 `_shared` 가 Redis 잠금으로 막음) ② KOS 동시 요청 수 증가 — 상한 · `KosPacer` 없음(운영 클라이언트) ③ 방 배정 연쇄(`_chain_room_assign`)가 다른 방문 키에 쓰기를 더함(`follow_room_assign`) → 그 키 작업을 깨워야 함(추가 지시 3 `outbox_wake` 로 병원 kick) ④ 같은 방문의 여러 키(고객 키 `customer:` · 공지 `notice:`)가 같은 방문을 잠금 → `lock_visits` 순서 규칙 그대로라 교착 없음.
- 예상: 다른 환자 쓰기가 앞 환자 확인(최대 6초)을 안 기다림 → 1-2 의 1960 는 0.6 ~ 1.0s. **하지만 보낸 뒤 전이 · 확인이 일정 회차 잠금을 기다리면(1-2 ③) 여전히 수 초** → (A)(B) 먼저.

### 방향 3 — API 가 회차를 기다리는 곳 → **API 에 직접 await 는 없음. 기다림은 (B) 확인 commit 이 회차 잠금 뒤에 줄 선 것 + 화면 조작 transaction 자체의 방문 잠금 대기**

- POST 경로: `reservation_write_base.commit_and_kick`(:330-350) = commit → `outbox_kick.send_now`(≤1s 상한 · 보통 ~10ms) → `write_results.wait`(0.25s 폴 · 6초 상한 · `services/write_results.py:66-99`).
- commit **전**에도 기다릴 수 있음: `writable_visit`(:353-) → `lock_visits([visit])` — 일정 회차가 그날 모든 방문을 잠그고 있으면 그 회차 commit 까지 대기(실측에서 op 생성 시각이 POST 도착보다 얼마나 늦었는지는 access 로그가 응답 시각만 있어 **계측 필요** — POST 도착 시각 · `writable_visit` 잠금 대기 ms).
- 폴 0.25s → 0.1s 또는 Redis 「결과 바뀜」 알림(worker 가 confirm commit 뒤 publish · API 는 구독 · 기존 `board_events` pub/sub 재사용)으로 0 ~ 0.25s 를 0 ~ 0.05s 로. 효과 작지만 1초 예산에선 의미 있음.

## 3. 그 밖에 1초를 넘게 만드는 원인

1. **(A) 일정 회차가 그날 모든 방문을 commit 까지 잠금**(`sync_schedules.py:167`) + 병원 잠금(`:97`) — 회차가 바뀌지 않은 방문까지 잠근다. 회차 반영은 #333 에서 「값 같으면 안 씀」이 됐지만 잠금은 그대로. **바뀐 방문만 잠그고 반영**(transaction 밖에서 KOS 스냅샷 지문과 지난 지문 비교 — `board_events.changed_since_last` 가 이미 병원 지문을 갖고 있음 · 방문 단위로 넓힘)하면 잠금 범위 · 시간이 바쁠 때도 짧아진다.
2. **소켓 신호 = 전체 회차**(SPEC-012 R3) → 바쁜 1분에 회차 21번 발행 · 회차가 쉬지 않고 이어 돎(DAY 자기 쓰기의 메아리 이벤트도 전체 회차). 방향 1 이 들어가면 **열린 쓰기가 있는 방문의 이벤트는 확인 태스크로 끝내고 전체 회차는 묶음 끝 1번(또는 안전망)으로** 줄일 수 있다(회차 발행 수 감소 = 잠금 점유 감소).
3. **같은 조작의 여러 쓰기가 한 줄**(quick-start = doctors · assignees · flow-step 3건 · 같은 순서 키) — 보내기는 같은 조작이면 이어 보내지만(`outbox_delivery.py:218-237`) 확인은 방문을 한 번 읽어 셋 다 맞아야 끝. KOS 에 3번 POST(각 ~0.2 ~ 0.3s 추정 · 계측 필요) = 0.6 ~ 0.9s 가 이것만으로 듦 → 1초 예산에 빠듯. 같은 조작의 서로 다른 칸 쓰기는 **동시 POST**(순서가 의미 없는 kind 만 — doctors · assignees · memo 등; flow-step 은 마지막)로 줄일 여지. 업체 순서 의존이 있는지 KOS 실물 확인 필요.
4. **같은 방문 다음 버튼은 앞 쓰기 확인 전 409**(SPEC-000 §2.2.5 F1 · `reservation_write_base.writable_visit` `has_open`) — 「연달아」는 앞 쓰기의 확인 시간이 곧 다음 버튼 대기. 위 1 ~ 3 으로 확인을 1초 안에 넣는 것 말고 규칙 변경은 권하지 않음(순서 · 실패 되돌리기 보장).
5. **worker 한 프로세스**(로컬 `--workers 1` · 서버 compose 도 `--workers 1`) — 일정 회차 · 매출 · 문진 · 발송이 한 event loop. 발송 · 확인(짧고 지연 민감)을 **별도 worker(큐 분리 또는 프로세스 하나 더)**로 떼면 회차 CPU 에 안 밀림. 메모리 비용(서버 dev 256m 추가) — 계측(loop lag) 뒤 결정.
6. API 0.25s 폴(위 방향 3).

## 4. 결론 — 최소 변경 묶음 + WP 초안

1초 안 = 「보내기(KOS POST ~0.3s) + 확인(~0.3s) + 화면(≤0.25s)」 경로가 **바쁠 때도 줄 서지 않게** 하는 것.

| WP | 내용 | 효과 · 위험 | 규칙 |
|---|---|---|---|
| **WP0 계측**(먼저 · 작음) | 1-5 표의 시간 로그(값 없음) — 발송 POST ms · 다시 읽기 단계 ms · 일정 회차 단계 · 잠근 방문 수 · loop lag · 풀 대기 · 리스너 이벤트 도착 | 나머지 WP 의 순서 · 효과 확인. 위험 없음 | 없음 |
| **WP1 확인을 회차 잠금에서 떼기 + 옛 스냅샷 가드** | `save_visit_snapshot` 경로를 `lock_hospital` 없이 방문 잠금만(또는 다시 읽기 확인은 사본 반영 없이 `outbox.confirm` + `apply_stages(only)`만) · 회차 반영에 「snapshot_started_at 뒤 confirmed 쓰기가 바꾼 방문 칸 건너뜀」 가드(`partner_guards.fields` 를 visit · visit_task 로) | 1-1 의 1.7s · 1-2 의 4s 대기 제거 예상. 위험 = 옛 스냅샷 덮기 → 가드 · 회귀 시험(infra: 회차 읽기 → 쓰기 확인 → 회차 commit 순서) | SPEC-000 §2.2.3 확인 반영 범위 · 동기화 가드 |
| **WP2 회차 잠금 줄이기** | 일정 회차가 **바뀐 방문만** `lock_visits` · 반영(방문 지문 비교 transaction 밖) · 병원 잠금 구간 최소화 | 화면 조작 · 발송 전이가 회차를 기다리는 시간 ↓ · 회차 길이 ↓. 위험 = 「안 바뀜」 판정 오류 → 사라짐 · 동행 정리 등 병원 단위 단계는 그대로 병원 잠금 | SPEC-000 §2 동기화 내부(계약 불변) |
| **WP3 발송 순서 키 병렬** | 쓰기 큐 회차 안 순서 키별 동시(상한 4) · 키 단위 잠금 · 키 단위 「다시 돌 것」 | 다른 환자 쓰기가 앞 환자 확인을 안 기다림. 위험 = KOS 동시 요청 · 토큰 갱신 공유 | SPEC-000 §2.2.5 |
| **WP4 소켓 payload 확인**(선택 · WP1 뒤) | 리스너 → `confirm_visit_hospital(hospital, schedule)` 태스크 · 열린 쓰기가 있을 때만 · kind 거름(방 배정 제외) · 그 이벤트는 전체 회차를 묶음 끝 1번으로 | KOS 반영 지연 때 1초 간격 다시 읽기 대신 이벤트(~0.3s). 회차 발행 수 감소. 위험 = 옛 이벤트 · 빈 중첩 키 | SPEC-012 R3 · §4 · SPEC-000 §2.2.3 |
| **WP5 작은 것** | API 결과 폴 0.25 → 0.1s(또는 pub/sub) · 같은 조작 다른 칸 쓰기 동시 POST(KOS 순서 의존 확인 뒤) · 발송 전용 worker(계측 뒤) | 각 0.1 ~ 0.5s | SPEC-000 §2.2.5(폴은 내부) |

권하는 순서: **WP0 → WP1 → WP2 → WP3**(여기까지로 1-1 · 1-2 가 1초 근처 예상 — WP0 수치로 확인) → 부족하면 WP4 · WP5.
「소켓 payload 로 확인」(코디 방향 1)은 맞는 방향이지만, 지금 지연의 대부분은 KOS 가 아니라 DAY 잠금이라 **payload 만 넣고 잠금을 그대로 두면 효과가 작다**(payload 확인도 같은 방문 잠금 · 병원 잠금 뒤에 줄 섬).

## 근거 목록(파일:줄)
- 확인 경로 잠금: `services/write_confirm.py:101-135`(`_read_visit`) · `:375-425`(`_read_rounds` 1초 간격) · `:428-462`(`confirm_sent`) · `:287-288`(`lock_hospital` + `lock_visits`) · `services/ext_sync.py:376-424 · 382 · 570-577`
- 회차 잠금: `emr/sync_schedules.py:97`(`lock_hospital`) · `:167`(`lock_visits` 그날 방문 전부) · `:189`(`pending_guards` 열린 쓰기만) · `emr/sync_tasks.py:120-138` · `emr/sync_partner_guards.py:17-49`
- 발송: `emr/outbox_delivery.py:178-238 · 273-284 · 287-` · `services/emr_sync.py` `run_outbox` · `_run_outbox_passes` · `SEND_PASSES`
- API 대기: `services/reservation_write_base.py:330-350 · 353-370` · `services/write_results.py:66-99` · `common/config.py:162-166`(확인 1s · 6s · 폴 0.25s) · `:86-87`(DB 풀)
- 로그: `.run/worker.log` 09:32:45 ~ 09:33:50 · `.run/api.log` · `.run/listener.log`(요약 09:33:24) · DB `day_dev.external_outbox`(READ ONLY)
