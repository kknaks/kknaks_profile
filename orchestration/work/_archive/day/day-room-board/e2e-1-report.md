# e2e-1 결과 — 로컬 스택 11240 + KOS DEMO 실물(#289 A9 · OQ-110)

스택 `http://127.0.0.1:11240`(코디 기동 · `seed-demo --kos-demo` · `seed_demo_board.py --count 4` 11:30 칸 접미어 e883) · 2026-11-26 11:02 ~ 11:13 KST. 스택 · 코드 · DB 쓰기 0(DB = SELECT 만 · 관리실 목록은 그 조회 함수를 읽기 전용 transaction 으로). KOS 호출 = 시험 계정 · 브라우저 헤더 · HAR 모양만 · 끝에 로그아웃 + `revoke-active-sign-in`(내 것 2건). 쓴 방문 = 코디 시드 4건(박선호 · 서서연 · 정재원 · 신하윤)만 — 홍길* · 이건학 · TW34 무변경.

## 결과 표

| # | 시험 | 결과 | 수치 · 근거 | 비고 |
|---|---|---|---|---|
| 1 | 시술 대기 진입 → 자동 완료 | **X(버그 B1)** | 시드 4건(시술 대기)에 회차마다 1건씩 자동 완료 op 쌓임(02:02:51 ~ 03:21 · sender = 시스템 계정 · event `room_assign.auto_complete` 5행 · actor = 시스템 계정 5/5) → KOS **400 InvalidRequestException `{complete: NotAvailable}`** · 재전송 3번 뒤 failed 4/4 | 판정 · 자리 · 쌓기 · 사본 · 토큰 분기는 맞음 · KOS 가 담당자 없는 기타 작업 완료를 거절. fix-4 뒤 다시(아래 「다시 할 때」) |
| 2 | DAY 경로(시작 취소 → 시술 대기) | O(건너뜀 확인) | 신하윤 바로 시작 → `PROCEDURE` · 시작 취소 → `PROCEDURE_WAITING` · 다음 회차 자동 완료 **0건** | 그 「방 배정」 sequence 에 오늘 failed 가 있어 규칙 41 ③ 대로 건너뜀(정상). 새로 쌓는 쪽은 fix-4 뒤 새 sequence 로 |
| 3 | [귀가 대기] | **X(B1)** → 이미 완료면 O | ① 남은 「방 배정」 있음: `change-tasks-complete complete:true`(누른 직원 토큰) → 400 ×3 failed → 뒤 `change-flow-step PROCEDURE_DONE` **blocked failed** → KOS 시술 진행 그대로 · DAY 다음 회차에 `procedure` 로 되돌아감 ② 「방 배정」을 미리 완료(담당자 → 완료)해 둔 뒤 [귀가 대기]: 첫 op 없음 · `PROCEDURE_DONE` 하나 confirmed · KOS `PROCEDURE_DONE` | ① 이 현장 영향 큼 — 「방 배정」이 열린 방문은 [귀가 대기]가 KOS 에 안 감(앞 판 CANCEL 은 됐음) |
| 4 | 점유 이동 → 자동 완료 순서 | O(순서) · X(B1 완료) | 박선호 「방 배정」 없는 점유 이동: `add-flow-tasks`(02:08:02) → 연쇄 ① `change-tasks-room [7]` · ② `[2..6]` confirmed 02:08:04(같은 쓰기 큐 회차 연쇄) → 자동 완료 `[7]` **다음 일정 회차 02:08:11** 에 쌓임(연쇄와 같은 회차 아님) → 400 ×3 failed | 규칙 41 ② · W1 순서 그대로 |
| 5 | 복귀하기(완료된 「방 배정」) | O | 박선호(「방 배정」 seq1 DONE · 점유) → `complete:false` → `cancel-flow-tasks DELETE` → `change-tasks-room [2..6]` 셋 다 confirmed · KOS 조회에서 seq1 사라짐 | OQ-110 ⓓ |
| 6 | 방 옮기기 목록 「배정됨」 | O | A-룸1(이건학 · 상담 대기) · A-룸3(서서연 · 상담 진행 — 내가 KOS `change-flow-step CONSULTATION`) `takenBy` 1 · 귀가 대기 신하윤의 점유 방 A-룸5 안 셈 · 그 방문 카드 방 A-시술실1 셈 | X6 · X7 · OQ-111 |
| 7 | roomView | O | `GET /api/board?sort=room` 칸 41 = ① 빈 방 35 · ② pre 2(상담 대기 · 상담 진행 · since 있음) · ③ card 2 · ④ hold 2(toRoom.title 있음) · 스트림 `?sort=room` 첫 `board` 의 roomView == GET · `sort` 없음 = GET · 스트림 둘 다 키 없음 · cards 같은 방문 | 아래 「스크린샷용 상태」 |
| 8 | 예약 상세 관리실 「사용 중」 | O | 시술 중(정재원 시술 대기 · 신하윤 시술 진행)의 **완료된** 「방 배정」 방 A-룸4 · A-룸5 = 사용 중 → 신하윤 [귀가 대기] 뒤 A-룸5 = **비어 있음**(그 방문 카드 방 A-시술실1 은 사용 중) | X18 · 고침 5 ② |
| 9 | 실패 토스트 없음(F2) | 생략(근거 = 시험) | 실제 자동 완료 failed 5건이 났으나 SSE 구독은 안 함 — `test_자동_완료가_failed_되어도_실패_토스트는_없다` · `…막힌_직원_조작은_그_조작의_토스트_하나` · `…메시지마다_eventId_가_다르다` | B1 로 [귀가 대기] 실패는 직원 토스트 1번 나야 정상(그 조작) |
| 10 | 배포 직후 모양(OQ-116) | 측정 | 빈 DB 첫 회차: 오늘 방문 7건 모두 작업 0 → 자동 완료 **0건**. 시드 4건(시술 대기 · 「방 배정」 열림)은 시드가 하나씩 만든 대로 **회차마다 1건씩 4건**(02:02:51 · 03:01 · 03:11 · 03:21 — 방문당 1 op) | prod 첫 배포 = 그 시각 오늘 시술 대기 이후 · 「방 배정」 열린 방문 수만큼 op(방문당 1 · 첫 회차에 한꺼번에). B1 고친 뒤엔 방문당 2 op(담당자 + 완료) |

## OQ-110 실측

| | 무엇 | 결과 |
|---|---|---|
| ⓐ | 「방 배정」(기타 작업)에 `change-tasks-complete complete:true` | **담당자 없으면 거절** — 400 `InvalidRequestException` `errorProperties: [{key: "complete", reason: "NotAvailable"}]`(시스템 토큰 · 직원 토큰 같음). `change-tasks-assignees`(시스템 계정 `6af3…`) 먼저 → **200 · DONE**(박선호 · 정재원 · 신하윤 세 번 확인). KOS 웹 HAR(`app.kos-solution.com2.har`)도 늘 assignees → complete 순서. 시술 작업(집도의 있음)은 담당자 없이 [종료] 완료 됨(신하윤 4건 confirmed) |
| ⓑ | 완료 때 방 · `roomAssignedDateTimeUtc` | **바뀌지 않음**(박선호 seq1: A-룸2 · 02:02:41 그대로 · `completedDateTimeUtc` 만 생김) → X9 카드 방 흔들림 없음 |
| ⓒ | 완료된 「방 배정」에 `change-tasks-room`(「이동」) | **받음** — 박선호 seq1(DONE) 포함 `[1..6]` → A-룸6 confirmed · DONE 유지 · `roomAssignedDateTimeUtc` 새로 찍힘(02:06:39). 같이 옮긴 시술 작업이 KOS 에서 NOT_STARTED → READY 로 바뀜(KOS 동작 · DAY 영향 없음 — 참고) |
| ⓓ | 완료된 「방 배정」 복귀 `complete:false` → `DELETE` | **받음** — 셋 다 confirmed · 조회에서 사라짐 |
| ⓔ | 시스템 계정 토큰 쓰기 | **토큰은 받음**(401 아님 · 400 은 요청 내용 — 직원 토큰도 같은 400). 시스템 토큰으로 「성공한」 쓰기는 B1 때문에 아직 못 봄 → fix-4 뒤 시험 1 로 닫음. `outbox system token rejected twice` 로그 0 |

## 버그

**B1 · 높음 — 담당자 없는 「방 배정」 완료를 KOS 가 거절 → 자동 완료 전부 failed · [귀가 대기]가 KOS 에 안 감**
- 원인: `backend/day/services/board_room_assign.py:198`(`CompleteWriteData` 만 계획 · 담당자 쓰기 없음) · `backend/day/services/board_tasks.py:252-257`(`home_intents` — 같음). 앞 판 [귀가 대기]는 `cancel-flow-tasks CANCEL` 이라 담당자가 필요 없었음.
- 결정(코디): 담당자 없는 「방 배정」 = `AssignAssigneeWriteData`(시스템 계정) → `CompleteWriteData` · 이미 담당자 있으면 complete 만 · 자동 완료 · [귀가 대기] 둘 다(선례 `board_calls.py:86` 바로 시작) → fix-4.
- 같이 볼 것: 담당자 여부를 DAY 가 아는지(`visit_task_staff` assignee 행) · 확인 조건(`assignees_contain`)을 첫 op 에 둘지.

## 남긴 KOS 상태(DEMO · 우리 시드 4건만)

| 방문 | KOS 단계 | 「방 배정」 | 그 밖 |
|---|---|---|---|
| 박선호 | 시술 대기 | seq1 지움(복귀) · **seq7 READY · A-룸6**(점유 · 자동 완료 failed) | 시술 2~6 READY · A-룸8 · DAY 판 = 점유 띠 A-룸6 |
| 서서연 | **상담 진행**(내가 되돌림) | seq1 READY · A-룸3 · 담당자 없음 | 자동 완료 seq1 오늘 failed |
| 정재원 | 시술 대기 | seq1 **DONE**(내가 담당자 → 완료) · A-룸4 | 시술 A-룸9(점유 이동) · DAY 판 = 점유 띠 A-룸4 |
| 신하윤 | **귀가 대기** | seq1 DONE(내가 담당자 → 완료) · A-룸5 | 시술 4건 완료(집도의 = 시스템 계정) · 카드 방 A-시술실1 |

내 KOS 로그인 = 해제(2건) · DAY 앱 세션 = 로그아웃.

## 스크린샷용 상태(지금 `?sort=room`)

- ① 빈 방: A-레이저실 · A-룸2 · A-룸5 · A-룸7 등 35칸
- ② pre: **A-룸1**(이건학 · 상담 대기 — 남의 방문 · 우리가 안 건드림) · **A-룸3**(서서연 · 상담 진행)
- ③ card: **A-룸8**(박선호 · 점유 띠 A-룸6) · **A-룸9**(정재원 · 점유 띠 A-룸4)
- ④ hold: **A-룸4**(→ 「A-룸9 시술 중에서 이동 진행중입니다」) · **A-룸6**(→ 「A-룸8 …」)
- 「시술 완료」 탭: 신하윤(귀가 대기)

## 다시 할 때(fix-4 · 스택 재시작 뒤 시험 1 · 3)

- 규칙 41 ③ 「그 sequence 에 오늘 failed 된 자동 완료 → 건너뜀」 때문에 **오늘 failed 가 난 시드 4건의 그 sequence 는 오늘 다시 자동 완료되지 않는다**(서서연 seq1 · 박선호 seq7). 시험 1 은 새 시드(또는 새 「방 배정」 sequence) 가 필요 — 예: 새 시드 1건을 KOS `change-flow-step CONSULTATION_WAITING` → `PROCEDURE_WAITING`.
- 시험 3 도 새 시드(「방 배정」 열린 채 시술 전부 완료) 로.
