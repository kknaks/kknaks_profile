# code 고침 7 — backend 리포트 (qa-1 로컬 웹 실물 결함 B1 · B2 · O1)

근거 `qa-1-report.md` · 서버 로그 `/private/tmp/day-qa1/api.log`. 커밋 · push 해 PR #318 에 얹음(머지 안 함).

## B1 [귀가 처리] 500 `MissingGreenlet`

- 원인: `reservation_care_writes.discharge` 가 `settle_queued`(commit · 확인 전 쓰기는 savepoint 되돌림 →
  `visit` 만료) **뒤에** `counselor_of(session, visit)` 로 `visit.id` · `visit.consultation_info_counselor_id` 를
  다시 읽음 → async 지연 읽기.
- 고침: `backend/day/services/reservation_care_writes.py` `discharge` — 상담사를 정착 **전에** 읽는다.
- 같은 꼴 전수(grep: `settle_queued(` · `commit_and_kick(` · `_finish(` · `write_results.wait(` 뒤 ORM 속성 읽기):
  - `backend/day/services/reservation_request_actions.py` — `commit_and_kick` 뒤 `thread.id` · `event.id` → 앞에서
    꺼낸 값.
  - `backend/day/services/board_calls.py` 두 곳 — `_finish` 뒤 `row.id`(알림) → 앞에서 꺼낸 `call_id`.
  - 그 밖(사진 `logged_id` · 여권 `event.id` 미리 정함 · `settle_queued` 안 값 미리 읽기)은 앞 고침에서 이미 그 꼴.
- 회귀: `backend/tests/day/board/test_qa1_fixes.py::test_B1_상담_있는_방문_귀가는_500_없이_상담사를_돌려준다[pending/confirmed]`
  — 고치기 전 코드에서 둘 다 `MissingGreenlet` 로 실패 확인 · 고친 뒤 통과(상담사 이름 · writeStatus).

## B2 「방 배정」 이름

- 고침: `backend/day/services/crm_connections.py` `room_assign_title(session, hospital, etc_task_id)` — 연결 설정의
  기타 작업 id 와 같은 KOS id 의 `etc_task_type.title`(마스터 동기화 · `external_ref` `etc_task_type`) 먼저 ·
  없으면 그 병원 과거 「방 배정」 `visit_task` 이름. 예약 상세 [상담 대기] · [시술만 진행](`reservation_care_writes._room_assign`)
  과 현황판 점유 이동(`board_rooms` — 옛 `_room_assign_title` 없앰) 둘 다 이 함수.
- 회귀: `test_qa1_fixes.py::test_B2_방배정_이름은_과거_작업_없이도_etc_task_type_에서`(원천 없음 = None · etc 행 = 그
  이름 · 다른 id = 쓰지 않음).

## O1 2xx 뒤 6초 다시 읽기 불일치 — **KOS 지연 아님 · 대조 칸 맞음**

데모(직원 테스트 계정 local · 테스트 고객 · 제품 `outbox_rules.expect_met` 그대로 · 0.5초 간격 20초까지 ·
`/private/tmp/day-write-tx-be/demo_o1.py`):

| 쓰기 | 다시 읽기(`get-schedule-detail`) 맞은 때 | 비고 |
|---|---|---|
| `change-consultation-counselors`(첫 상담 상담사 바꾸기) | **0.0초 · 1회째** | 상담사 원래대로 되돌림 |
| `reserve`(새 예약) | **0.6초 · 2회째**(첫 읽기 404 — 새 일정은 2xx 직후 잠깐 안 보임 · 코드가 이미 계속 읽음) | 끝나면 취소 보냄 |
| `create-consultation`(상담 없는 예약 상담사 지정) | **0.0초 · 1회째** | 위 새 예약에서 · 예약 취소로 정리 |
| `change-tasks-room` | 못 함 — 테스트 예약에 작업이 없다(작업을 새로 만드는 쓰기는 이번 범위 밖) | 대조 칸 = `tasks[seq].room` ↔ 상세 작업 `roomId`(같은 매퍼 · 일정 조회가 같은 칸으로 confirmed 함) |

- 판정: 대조 칸(`reservation.consultation` = 상담 id + 상담사 · `reserve` = 시작 · 끝 · 그룹 · 구역 · 의사 ·
  `tasks.room`)은 KOS 응답과 **바로 맞는다**. QA 의 「6초 안 불일치 → 다음 동기화가 confirmed」는 KOS 반영 지연이
  아니라 **DAY 쪽 대기**로 보인다 — 요청이 kick 한 쓰기 회차가 병원 잠금을 쥔 일정 동기화(10초 주기)를 기다리거나
  (W12 dirty 표시 뒤 이어 돎) 회차 안 다른 행 뒤에 줄을 서 6초 창을 넘긴 경우. QA 로컬 DB 는 이미 내려가 큐 행
  시각으로 직접 확인하지는 못했다(미결 1).
- 코드 변경 없음(대조 칸이 틀리지 않음).

## 검증

- **`scripts/check.sh` 전체 통과**: ruff · format · mypy(848 · 0) · contracts · Taut · frontend · 테스트
  **3626 통과 · 0 실패**(증거 `.local/checks/20261202-101600-34214`).
- 커밋 `94adccfd` — `fix(day): 귀가 처리 500 · 방 배정 이름 원천 (qa-1 B1 · B2)` · 파일 6 · 끝 `Co-Authored-By` 줄 →
  push · **PR #318 head = `94adccfd`**(머지 안 함).
- 데모 로그인 해제: 이 표시(local) 직원 로그인 1개씩 두 번 해제.

## 계약 준수

응답 · 오류 코드 그대로. B2 는 400 `room assign task is not configured` 가 이름을 구할 수 있는 병원에서 더 나지 않음.

## 미결 · 주의점

1. O1 — DAY 쪽 대기의 실제 몫(쓰기 회차가 일정 동기화 잠금을 얼마나 기다렸나)은 QA 환경에서 worker 로그 · 큐 행
   시각을 남겨 다시 볼 것(이번엔 QA 로컬이 내려가 못 봄). 줄이려면 6초 창 동안 쓰기 회차를 일정 동기화보다 먼저
   돌리는 등 회차 순서 결정이 필요(동작 변경 · 코디 판단).
2. `change-tasks-room` 실물 재현 못 함(테스트 예약에 작업 없음).
