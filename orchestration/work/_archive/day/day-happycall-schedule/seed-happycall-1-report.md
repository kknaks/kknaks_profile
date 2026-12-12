# seed-happycall-1 보고 — KOS 데모 지점 오늘(12-12) 귀가 10명 · 필러 해피콜 줄 10개

## 결과 요약
- KOS DEMO 지점에 10명을 만들었다. 12-12 20:00 KST 칸에 예약을 넣고, 접수 → 방 배정 → 시술 2개(필러 1 + 필러 아닌 시술 1) → 시술 완료 → 귀가 대기 → 귀가(`COMPLETED`)까지 진행했다.
  - 예약 메모 접미어는 `2a81-01` ~ `2a81-10`이다.
- dev DAY(SELECT만 실행):
  - 10개 방문이 모두 `completed`다. 귀가 시각은 19:41:34 ~ 19:41:44 KST로, 「필러 해피콜」 적용 시작인 19:28:23 보다 뒤다.
  - 방문마다 시술 작업 2개가 `done`이고 둘 다 진료항목과 이어져 있다. 그중 1개가 「필러 해피콜」 대상 진료항목이다.
  - `happycall_line`이 방문마다 1줄, 모두 10줄 생겼고 due는 모두 **2026-12-13**이다.
- 「필러 해피콜」: KOS 데모 지점 · 사용 중 · 진료항목 22 · 주기 1일.

## 10명
필러는 모두 「얼굴필러 셀레스텔라 1cc」다. KOS DEMO의 수납 가능한 단일 옵션 7개 중 필러 코드에 맞는 것이 이 1개뿐이다. 나머지 6개가 필러 아닌 시술이다.

| # | 예약 id 끝 4 | 시술 2개 | KOS 단계 | DAY 단계 | 해피콜 줄 due |
|---|---|---|---|---|---|
| 1 | 283d | 얼굴필러 셀레스텔라 1cc / 바디보톡스 하이톡스 100unit | COMPLETED | completed | 2026-12-13 |
| 2 | adc7 | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 하이톡스 | COMPLETED | completed | 2026-12-13 |
| 3 | 82f6 | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 제오민 | COMPLETED | completed | 2026-12-13 |
| 4 | 8f12 | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 제오민 | COMPLETED | completed | 2026-12-13 |
| 5 | 9723 | 얼굴필러 셀레스텔라 1cc / 바디보톡스 하이톡스 100unit | COMPLETED | completed | 2026-12-13 |
| 6 | 83b6 | 얼굴필러 셀레스텔라 1cc / 블랙필 | COMPLETED | completed | 2026-12-13 |
| 7 | 6425 | 얼굴필러 셀레스텔라 1cc / 바디보톡스 하이톡스 100unit | COMPLETED | completed | 2026-12-13 |
| 8 | ef75 | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 하이톡스 | COMPLETED | completed | 2026-12-13 |
| 9 | 9a17 | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 제오민 | COMPLETED | completed | 2026-12-13 |
| 10 | ac7a | 얼굴필러 셀레스텔라 1cc / 자갈턱 주름보톡스 제오민 | COMPLETED | completed | 2026-12-13 |

이름, 상담 양식 오더 메모, 「방 배정」 기타 작업은 기존 시드 그대로다.

## 진행 경과(실패 1번 포함)
1. `--dry-run`: 데모 가드를 통과했다. rooms 34 · options 7 · 필러 1 · 필러 아닌 옵션 6.
2. 실제 실행 1차(접미어 2a81): 10명 모두 시술 대기까지 갔다. 그 뒤 시작(`PROCEDURE`) 다음의 `change-tasks-complete`가 **400 `complete:NotAvailable`**로 10명 모두 실패했다.
   - 원인: 원장이 없는 시술 작업은 KOS가 완료를 거부한다. HAR `시스템배정.har` · `시술사용후환불.har` · `차트작성3.har`도 `change-tasks-doctors` 다음에 완료한다.
   - 한 번에 넘긴 순번에 「방 배정」 작업도 들어 있었다. 이 작업은 DAY dev가 먼저 자동 완료해 둔 상태였다(조회 시 `DONE`).
3. 고친 뒤에는 새 10명을 만들지 않았다. 같은 10개 방문을 이어서 끝냈다(scratch 실행기가 저장소 코드 `Seeder.masters` · `complete_tasks` · `discharge`를 그대로 부름).
   - 순서: 담당자(시스템 계정) → 원장 지정 → 시술 완료 → 귀가 대기 → 60초 대기 → 귀가.
   - 10명 모두 KOS 상세에서 `COMPLETED` · 시술 작업 2개 `DONE`을 확인했다.
4. 그래서 KOS에 남는 데이터는 이 10개 방문뿐이다. 중간에 멈춘 방문은 없다.

## KOS 경로 · 바디 출처(지어낸 것 없음)
| 단계 | 경로 | 바디 | 출처 |
|---|---|---|---|
| 담당자 | `schedule/flow/v1/commands/change-tasks-assignees` | `{scheduleId, sequences, assigneeIds:[시스템 계정]}` | `의사호출_2.har` · writes.py 「호출 2」 |
| 원장 | `schedule/flow/v1/commands/change-tasks-doctors` | `{scheduleId, sequences, doctorIds:[원장]}` | `의사호출_2.har` · `시스템배정.har` |
| 시작 | `schedule/v1/commands/change-flow-step` | `{id, step:"PROCEDURE"}` | `의사호출_2.har` |
| 시술 완료 · 남은 방 배정 완료 | `schedule/flow/v1/commands/change-tasks-complete` | `{scheduleId, sequences, complete:true}` | `시술완료_상태_2.har`(여러 순번) |
| 귀가 대기 | 〃 `change-flow-step` | `step:"PROCEDURE_DONE"` | `시술강제완료.har` |
| 귀가 | 〃 `change-flow-step` | `step:"COMPLETED"` | `귀가.har` |

- 원장 id는 KOS에서 읽어 고른다(코드에 적지 않음): `role/v2/queries/get-roles` · `account/v2/queries/get-accounts`. 원장 직무 태그(2)를 가진 활성 계정 중 id가 가장 앞선 한 명이다. 두 조회는 DAY 기준 정보 회차와 같다.
- 필러 판정은 옵션 `medicalService.configuration.code`가 브리프의 22개 코드 안에 있는지로 한다.

## 바꾼 파일(커밋 안 함)
- `scripts/seed_demo_board.py`: `--happycall` 플래그를 넣었다. 켜면 `--procedures`는 무시한다.
- `backend/day/dtos/demo_board.py`: `happycall: bool = False`.
- `backend/day/emr/kos/demo/board_data.py`:
  - 단계 상수와 `FILLER_CODES`(22개) 추가.
  - 함수 추가: `option_code` · `split_fillers` · `pick_happycall_options` · `open_task_sequences(detail, kind)` · `pick_doctor` · `discharge_missing`.
- `backend/day/emr/kos/demo/kos_board.py`:
  - `Seeder(happycall=)` 추가. 해피콜 모드에서는 옵션을 필러 1 + 필러 아닌 1로 고른다.
  - `masters()`가 원장 id를 읽는다(해피콜 모드일 때만).
  - `Result.titles`, `complete_tasks` · `discharge` 추가.
- `backend/day/emr/kos/demo/board.py`:
  - 해피콜 모드는 사람을 다 만든 뒤 작업 완료 · 귀가 대기를 하고, `DISCHARGE_WAIT_SECONDS`(60초) 뒤 귀가 · 확인한다.
  - dry-run도 필러 · 필러 아닌 옵션 수와 원장 끝 4자리를 출력한다. 둘 중 하나라도 없으면 2를 돌려준다.
- `backend/tests/scripts/test_seed_demo_board_happycall.py`(새 파일, 8개): 고르기 · 순번 · 원장 고르기 · 귀가 확인 · 전체 순서(담당 → 원장 → 완료 → 방 배정 → 귀가) · dry-run · 플래그를 끈 기존 동작.

기존 동작(플래그 없음)은 그대로다. 기존 시드 시험이 모두 통과한다.

## 검사
- 시드 관련 시험을 직렬로 돌려 104개 통과: happycall 8 · scenario 50 · catalog 16 · kos_demo_profile 30.
- architecture 400 통과.
- ruff · format · mypy(바꾼 8개) 통과. Taut 진단 0.
- dev DB: `ssh -f -N day-db` 터널을 열고 `default_transaction_read_only=on`으로 SELECT만 실행했다. 끝난 뒤 터널을 닫았다(내가 연 PID만).

## 남은 것 · 참고
- 대기 60초를 둔 이유: DAY는 일정 회차(10초) 뒤의 별도 구매 회차에서 시술 작업에 진료항목을 잇는다. 귀가가 그보다 먼저 들어오면 해피콜 판정 때 진료항목이 비어 있어 줄이 생기지 않는다. 판정은 처음 귀가할 때 한 번뿐이다(`on_flow`). 이번에는 방문이 귀가 전에 이미 몇 분 있었기 때문에 모두 이어진 상태였다.
- KOS DEMO에서 시드가 쓸 수 있는 필러 옵션이 1개뿐이라 필러가 10명 모두 같다. 다른 필러를 원하면 KOS DEMO 상품 옵션(검색 200개 중 단일 · 진료항목 있는 것)을 늘려야 한다.
