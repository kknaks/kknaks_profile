# prod-call-1 — DAY 원장 호출(`call-tasks-doctors`) 반영 확인 실패 조사(prod · 2026-12-02)

- 조사: day `researcher` · 2026-12-02 · 읽기 전용(코드 · prod 데이터 · KOS 쓰기 없음)
- 코드: `CENTURION_DAY` `8f13d7ba`(prod 판) · PR #318 = `day-write-transaction` HEAD `cf2eba05`(`git show HEAD:` 로만 읽음 — 워크트리의 미커밋 변경은 안 봄)
- prod 근거: `ssh day-vm` → `day-prod-api-1` 안 asyncpg(SELECT 만) · `docker logs`(worker · api)
- KOS 실물: 데모 지점 · 직원 테스트 계정 로그인 → 조회만 → 로그인 해제(revoke 200). **쓰기는 보내지 않았다**(조건 맞는 예약 없음 · §4)

## 결론 3줄

1. **원인 = 확인 조건이 「호출 뒤 상태 = WAITING」 하나뿐인데, 원장이 KOS 쪽에서 첫 확인(10초 일정 조회) 전에 이미 수락해 버렸다.** 두 건 모두 호출 2xx 뒤 **9초 안**에 KOS 작업의 `doctors` 에 원장이 들어왔다(DAY 수락은 그보다 64 ~ 73초 뒤). 그 뒤로 `status == waiting` 은 끝내 안 맞고(재호출해도 안 돌아옴) → 재전송 2회 → `failed(value not reflected)`. 「여러 sequence 묶음」 자체는 원인이 아니다(같은 묶음 호출 11-20 · 11-25 · dev 93건은 confirmed).
2. **KOS 실제 상태 = 호출은 들어갔다.** 세 번 보낸 것이 전부 KOS 에 닿았다 — 작업의 `doctorCallDateTime` 이 세 번째 보낸 시각(02:01:19.121 · 02:24:09.114)으로 덮여 있다. 즉 「안 들어간 것」이 아니라 **「확인만 틀린 것」 + 재전송 2회가 KOS 호출 시각을 두 번 더 바꿨다**(KOS 가 원장에게 다시 알렸는지는 확인 안 됨). 원장 수락 뒤 상태가 정확히 `READY` 였는지는 직접 관측 못 했다(DAY 는 상태 이력을 남기지 않음) — 추정 근거는 §2-3.
3. **#318 은 일부만 고친다.** 재전송이 없어져 KOS 재호출 부작용은 사라지고, 2xx 직후 1초 간격 다시 읽기라 「9초 안 수락」 경합 창은 줄어든다. **그러나 확인 조건(`status = waiting`)은 그대로라, 첫 다시 읽기(≈ 1초) 전에 KOS 수락이 끝나면 같은 구멍이 남는다** — 그때는 `unknown` → 180초 뒤 `failed(unknown_timeout)`이고, 그동안 그 방문은 「반영 대기」라 DAY 판 쓰기 조작(원장 수락 포함)이 409 가 된다(#318 `board_transactions.py:86 ~ 94 · 402`). 지금보다 나빠질 수 있는 지점이다.

---

## §1. 확인 조건 — `8f13d7ba` 에서 무엇을 보고 「반영됨」인가

| 단계 | 코드(`8f13d7ba`) | 내용 |
|---|---|---|
| 계획 | `backend/day/emr/kos/writes.py:557 ~ 575` | 처음 호출 = `expect {"tasks": {"<seq>": {"status": "waiting"}}}`(sequence 마다 같은 칸). 다시 호출(`recall`)만 `status_in [waiting, ready]` |
| 판정 | `emr/outbox_rules.py` `decide_on_poll` → `expect_met` → `tasks_met` → `_task_met` | **모든 sequence** 의 KOS `tasks[].status`(대문자 → `TaskStatus`, `kos/mapper.py:420 · 466`)가 `waiting` 이어야 맞음. 하나라도 다르면 전체 불일치 |
| 언제 | `emr/outbox_confirmation.py` `confirm` | **10초 일정 조회**(`get-schedules-grouped-by-zone`) 회차에서만. 작업 쓰기에 2xx 직후 다시 읽기 없음(이벤트 연쇄 `confirm_visit_tasks` 는 「방 배정」 만들기 때만) |
| 불일치 | `decide_on_poll` · `outbox_persistence.py:24 · 27` | `MISS_LIMIT = 2` 번 안 맞으면 `attempts+1` · pending(**같은 본문 재전송**) · `MAX_ATTEMPTS = 3` 이면 `failed` · `last_error = "value not reflected"` |
| 예외 | `_superseded` | 같은 방문의 **뒤 DAY 쓰기**(sent · confirmed)가 같은 칸(`task.<seq>.status`)을 바꿨으면 confirmed. KOS 쪽에서 일어난 수락은 DAY 쓰기가 아니라 해당 없음 |

여러 sequence 묶음에서 어긋나나:
- 일부만 · 순서 · 다른 칸 — 확인 안 됨이 아니라 **해당 없음**: 두 실패 건은 원장이 모든 sequence 에 한꺼번에 들어왔다(§2-2 표). 칸도 맞다(일정 조회 응답 `tasks[]` 에 `status` · `doctors` · `calledDoctors` · `doctorCallDateTime` 이 다 온다 — `kos/mapper.py:448 ~ 500` · API.md 일정 조회 스키마).
- 다만 조건이 「전 sequence 동시에 waiting」이라 묶음이 클수록 부분 수락 · 부분 변경에 약하다(관측 사례 없음).

## §2. prod 근거

### 2-1. 두 outbox 행

| 항목 | 6fe9b101(c75e7890) | 11a44c00(dee34280) |
|---|---|---|
| 본문 | `sequences [2,3]` | `sequences [2,3,4,5,7,8]` |
| expect | 각 seq `status = waiting` | 같음 |
| 적재 | 02:00:30.500Z(event `018acd86` · 같은 event 에 change-tasks-assignees seq 3 → confirmed 02:00:39) | 02:23:20.195Z(event `31acd570` · change-tasks-assignees seq 3 → confirmed 02:23:29) |
| 보낸 시각(worker `sent`) | 02:00:30.98 · 02:00:59.19 · 02:01:19.21 | 02:23:20.71 · 02:23:49.17 · 02:24:09.19 |
| 조회 판정 | :39 waiting · :49 resend · :59 waiting · 01:09 resend · 01:19 waiting · 01:29 **failed** | 23:30 waiting · 23:39 resend · 23:49 waiting · 23:59 resend · 24:09 waiting · 24:19 **failed** |
| 최종 | failed · attempts 3 · 02:01:29.12 | failed · attempts 3 · 02:24:19.13 |
| `outbox.failed` event payload | `blockedOpIds []` · `blocked_outbox_ids []`(뒤 쓰기 안 막음) | 같음 |
| 호출 kind | `all`(전체 호출 · call f3bf1bd7) | `all`(call 4da96daf) |

### 2-2. 호출 뒤 KOS `doctors` 가 언제 채워졌나(`visit_task_staff` role `doctor` = KOS `tasks[].doctors`)

| 방문 | 호출 2xx | KOS `doctors` 에 원장 등장(DAY 행 생성 = 그 조회 회차) | DAY 수락(call.accept) | DAY 수락 op(change-tasks-doctors) |
|---|---|---|---|---|
| c75e7890 | 02:00:30.98 | **02:00:39.17** 박재오 → seq 2 · 3 둘 다 / 02:01:09 전원빈 추가 → 02:01:29 빠짐 | 02:01:43.79(박재오) | confirmed 02:01:49 |
| dee34280 | 02:23:20.71 | **02:23:29.17** 전원빈 → seq 2 · 3 · 4 · 5 · 7 · 8 전부 | 02:24:42.02(전원빈) | confirmed 02:24:49 |

- 그 사이 DAY 의 `external_outbox` 에 이 방문 쓰기는 호출 하나뿐(change-tasks-doctors 없음) → **원장 지정은 DAY 밖(KOS)에서 일어났다.** 누가 · 어느 화면에서 했는지는 확인 안 됨(KOS 감사 기록 접근 없음).
- 예약 자원 원장(`visit_occupied_resource_doctor`)은 두 방문 모두 비어 있다 → 예약 담당의 자동 복사로 보기 어렵다.
- `visit_task.doctor_called_at` = 02:01:19.121 · 02:24:09.114(KOS `doctorCallDateTime`) = **세 번째 보낸 시각**. `doctor_assigned_at` = 02:01:44.009 · 02:24:42.213 = DAY 수락 op 시각(KOS 쪽 첫 지정 시각은 덮여서 안 남음).

### 2-3. 「상태가 waiting 이 아니었다」의 근거(직접 관측 아님)

- 조회 판정이 6회 연속 불일치 — `expect` 칸은 `status` 하나뿐이다.
- KOS UI 의 흐름(HAR `의사호출_2.har` · `시술진행.har`): `call-tasks-doctors` → 3 ~ 5초 뒤 `change-tasks-doctors`(수락). DAY 의 수락 op 확인 조건도 `status = ready` 이고 바로 confirmed 됐다 → **`doctors` 가 채워지면 KOS 상태는 `READY`** 로 보는 것이 맞다.
- 세 번째 재호출 10초 뒤 조회(02:01:29 · 02:24:19)도 불일치 → **원장이 있는 작업에 `call-tasks-doctors` 를 다시 보내도 WAITING 으로 안 돌아온다.** (`writes.py:558` 주석의 「READY 를 유지하는지 데모 실물로 아직 못 봤다」에 대한 prod 관측 1건.)
- DAY 는 작업 상태 이력을 저장하지 않아 그 순간 값(READY 인지 다른 값인지)은 **확인 안 됨**.

### 2-4. 같은 날 · 이전 비교(prod `call-tasks-doctors` 전체 12건)

| 적재(UTC) | seqs | kind | 확인까지 | attempts | 호출 뒤 KOS 원장 등장 | 결과 |
|---|---|---|---|---|---|---|
| 11-20 02:57 | [4,5] | one | 1.4s | 0 | — | confirmed |
| 11-20 03:27 | [2,3,6] | one | 3.9s | 0 | +34s | confirmed |
| 11-20 08:52 | [2,3,4,5] | all | 1.6s | 0 | +12s | confirmed |
| 11-25 02:12 | [2] | one | 1.9s | 0 | +22s | confirmed |
| **11-25 05:43** | [3] | all | **58.9s** | **2** | **+9s**(전원빈) · 박재오 · 김도영 붙었다 빠짐 | confirmed(아슬) |
| 11-25 05:47 | [2,3] | all | 0.7s | 0 | +11s | confirmed |
| 11-25 08:02 | [2] | all | 6.8s | 0 | +27s | confirmed |
| **12-02 02:00** | [2,3] | all | — | 3 | **+9s** | **failed** |
| **12-02 02:23** | [2,3,4,5,7,8] | all | — | 3 | **+9s** | **failed** |
| 12-02 02:24:59 | [6] | one | 9.6s | 0 | +40s | confirmed |
| 12-02 02:25:05 | [6] | one(recall) | 3.7s | 0 | 〃 | confirmed |
| 12-02 02:25:12 | [6] | one | 6.3s | 0 | 〃 | confirmed |
| **12-02 02:25:30** | [6] | one | **59.1s** | **2** | **+9s** → 02:25:59 빠짐 → 3번째 보냄 뒤 confirmed | confirmed(아슬) |

**가르는 것은 「묶음 크기」가 아니라 「KOS 원장 등장이 첫 조회보다 먼저냐」다.** 첫 조회 전에 원장이 들어온 4건이 전부 실패 · 아슬(재전송 2회)이고, 나머지 9건은 원장 등장이 첫 조회 뒤라 전부 바로 confirmed. 아슬 2건은 원장이 KOS 에서 다시 빠진 뒤 재호출이 WAITING 을 만들어 살아났다.

### 2-5. 경합(3) 여부

- DAY 쪽 경합 없음: 실패 두 건 모두 같은 방문에 그 사이 다른 DAY 쓰기 없음(앞 change-tasks-assignees 는 첫 조회에서 confirmed). `room_assign.auto_complete` 는 01:39 · 01:59 로 20분 이상 앞.
- dee34280 의 호출 4xx 1 · 호출 4 · cancel-call 3(02:24:59 ~ 02:25:36)은 **실패 확정(02:24:19) 뒤**라 원인이 아니다. 그 4건은 모두 seq 6(묶음 밖)이다.
- **KOS 쪽 사람 조작과의 경합이 원인**이다(§2-2). `8f13d7ba` 의 KOS 수락 감지(`services/kos_calls.py:316 ~ 320`)는 DAY 호출 op 이 `pending · sent` 인 동안(`call_op_in_flight` · `policies/kos_calls.py`) 건너뛰어 이 KOS 수락을 DAY 에 「수락」으로 못 옮겼다 — event_log 에 `task.auto_start` · KOS 발 `call.accept` 없음. 원장이 DAY 에서 다시 수락해서야 반영됐다.

### 2-6. 로그

- worker(02:00 ~ 02:02Z · 02:23 ~ 02:25Z): 위 판정 순서 그대로 · `outbox failed id=… path=call-tasks-doctors blocked=0` WARNING 2줄. 오류 · 예외 없음.
- api: `POST …/calls` 02:00:30 · 02:23:20(200) · 수락 02:01:43 · 02:24:42. 4xx 는 이 조사 범위 밖(seq 6 쪽).

## §3. KOS 명세(`reference/2026-12-02-kos-har/`)

- `call-tasks-doctors` 요청 `{scheduleId, sequences, doctorIds?}` · 응답 `200 {}`(API.md 1639). 응답에 결과 상태가 없다 → 확인은 다시 읽기뿐.
- 일정 조회 · 상세 조회 `tasks[]` 에 `status` · `doctors` · `calledDoctors` · `doctorCallDateTime` · `doctorAssignedDateTimeUtc` 가 늘 온다(`x-always-present`). HAR 에 찍힌 `status` enum 은 `CANCELED · DONE · NOT_STARTED · READY` 뿐 — **`WAITING` 은 HAR 응답에 한 번도 안 찍혔다**(DAY 쪽 `WAITING` 은 데모 실물 · prod 확인으로 쓰고 있음 — 11-20 ~ 11-25 confirmed 9건).
- HAR 에 호출 직후 조회 응답이 같이 있는 파일이 없어(조회 본문 미저장) 「호출 → WAITING → 수락 → READY」 전이를 HAR 로는 못 본다.

## §4. KOS 실물(데모)

- 테스트 계정으로 로그인(UA 끝 `(local-ref)`) → 오늘 데모 지점 일정 10건 중 「테스트」 고객(`6b0e6ad57d1d849ac16e9f52`) 일정 5건 — 전부 `COMPLETED` 또는 예약 `CANCELED`, 살아 있는 시술 작업 0(취소된 시술 1). **조건(오늘 · 시술 작업 여러 개) 맞는 예약 없음 → 새로 만들지 않음 → 확인 안 됨.**
- 로그인 해제: `get-active-sign-ins` 에서 `(local-ref)` 행 1개 → `revoke-active-sign-in` 200. 다른 행은 건드리지 않음.

## §5. `8f13d7ba` 이전부터인가

- 확인 조건 `status="waiting"` · `MISS_LIMIT = 2` · `"value not reflected"` 모두 `91728737`(2026-11-09 · #228 DAY v2 1차)부터 그대로(`git log -S`). #313(`8f13d7ba`)은 KOS 수락 → 바로 시작을 더했을 뿐 호출 확인 규칙은 안 바꿨다.
- prod: 11-25 05:43 에 같은 모양 아슬 1건(attempts 2 · +9s 원장 등장) — **8f13d7ba 이전 판에서도 나던 동작**이다. 실패로 끝난 첫 사례가 12-02.
- dev: `call-tasks-doctors` 93건 전부 confirmed · 실패 0 — dev(데모 테넌트)에서는 KOS 쪽에서 원장이 먼저 수락한 기록이 없다(추정 · 개별 확인 안 함). 「호출 직후 KOS 에서 원장 지정」을 다루는 테스트가 있는지는 찾아보지 않았다(확인 안 됨).

## §6. PR #318(`cf2eba05`)에서는

| 항목 | #318 | 이 실패에 |
|---|---|---|
| 확인 조건 | 그대로 `status = waiting`(`writes.py:569 ~ 585`) | 구멍 유지 |
| 확인 시점 | 2xx 직후 **시스템 계정으로 1초 간격 · 6초 상한** 다시 읽기(`services/write_confirm.py` 머리말 · `confirm_sent`) | 경합 창 축소(≈ 9초 → ≈ 1초). 원장이 1초 안에 KOS 수락하면 여전히 불일치 |
| 불일치 | `decide_unconfirmed` → `unknown` · 회차마다 `settle_unknown` 한 번 더 · **180초** 넘으면 `failed(unknown_timeout)`(`outbox_rules.py` `decide_stale`) | 재전송 없음 → **KOS 재호출 부작용(doctorCallDateTime 덮어쓰기)은 사라짐**. 대신 실패 확정이 60초 → 180초 |
| 그 사이 DAY | 「반영 대기」(`pending · sent · unknown`)가 있으면 같은 방문의 KOS 쓰기 조작 409(`board_transactions.py:86 ~ 94 · 402`) · DAY 쪽 변경은 confirmed 때 반영(`board_transactions.py` `_finish` 머리말) | **원장의 DAY 수락(change-tasks-doctors)이 최대 180초 409 가 될 수 있다** · 호출 자체도 DAY 판에 안 보일 수 있다(호출 행 반영 = confirmed 때) — 이 두 줄은 코드 머리말 · 분기만 읽고 실행해 보지 않았다(확인 안 됨) |
| 구원 경로 | `_superseded`(같은 순서 키의 뒤 쓰기) · `memo_overtaken` · `consultation_overtaken` | 호출에는 「KOS 가 이미 넘어감(READY · doctors 있음)」 구원이 없다 |
| KOS 수락 감지 | `call_op_in_flight` = `pending · sent` 만(`policies/kos_calls.py:76`) | `unknown` 이 되면 KOS 수락 감지가 돈다 — DAY 호출 행이 아직 반영 전이면 어디에 붙는지 확인 안 됨 |

정리: **#318 은 「재전송 → KOS 재호출」 부작용을 없애고 빈도를 줄이지만, 같은 원인(확인 조건이 KOS 의 정상 진행을 실패로 봄)은 남고, 남았을 때의 비용(180초 409)은 커진다.**

## §7. 고칠 방향 후보(결정 안 함)

| # | 후보 | 장점 | 걸리는 것 |
|---|---|---|---|
| A | 처음 호출 확인을 `status_in [waiting, ready]`(다시 호출과 같게)로 | 한 줄 · KOS 수락 경합을 확인으로 흡수 | 호출 전부터 READY 인 작업이면 「호출 안 들어가도 confirmed」 — 2xx 가 유일한 증거가 됨(다시 호출 분기가 이미 받아들인 위험) |
| B | 확인 칸을 상태 대신 **`doctorCallDateTime` 이 보낸 시각 이후로 바뀜**(또는 `calledDoctors` 반영)으로 | 「호출이 KOS 에 닿았다」를 직접 봄 · 수락 여부와 무관 | `NormalizedTaskData` 에 `doctor_called_at` 은 있으나 expect 키 없음 → 새 키 · 시계 차(허용 오차) 필요. 같은 칸을 KOS 수락 감지(`is_echo`)도 쓰고 있음 |
| C | `memo_overtaken` 처럼 「KOS 가 이미 넘어감」 구원 — 호출 확인 중 그 작업이 `ready` + `doctors` 있음 · `done` 이면 confirmed(밀려남) | 의미가 분명(호출 목적 = 원장 붙이기 달성) | 규칙 하나 더 · #318 의 `decide_on_poll` 에 넣을 자리 |
| D | 재전송 끄기만(#318 이 이미 함) | KOS 재호출 부작용 제거 | 실패 표시는 그대로(180초 뒤) |
| E | #318 의 「반영 대기 409」에서 호출 `unknown` 은 수락을 막지 않게 | 원장 수락 막힘 방지 | 409 규칙의 예외 — SPEC-000 §2.2.5 F1 과 충돌 여부 검토 필요 |

## §8. 확인 안 됨

1. 호출 직후 ~ 02:00:39 · 02:23:29 사이 KOS 작업 `status` 의 실제 값(READY 추정 · DAY 이력 없음).
2. KOS 쪽에서 원장을 붙인 주체 · 화면(원장 KOS 앱 수락인지 · 직원 KOS 웹 집도의 지정인지) · 정확한 시각(9초 창 안 어디인지).
3. 재전송 2회로 KOS 가 원장에게 호출 알림을 다시 보냈는지.
4. 데모 실물 재현(조건 맞는 오늘 예약 없음 — 새로 안 만듦).
5. #318 에서 호출이 `unknown` 일 때 DAY 판에 호출 · 수락이 실제로 어떻게 보이는지(실행 안 함 · 코드 머리말 기준).
6. `WAITING` 이 KOS 응답에 나오는 정확한 조건(HAR 에 없음 · prod confirmed 9건으로만 앎).
