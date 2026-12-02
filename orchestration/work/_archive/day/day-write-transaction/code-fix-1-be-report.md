# code 고침 1 — backend 리포트 (code-1-be-report 「미결」 닫기 + 데모 실물)

워크트리 `day-write-transaction` · 같은 규칙. 커밋 · push · PR 없음. 앞 판 리포트
`code-1-be-report.md` 의 「미결 · 주의점」 번호를 그대로 쓴다.

## 요약

미결 1 · 3 · 5 · 9 를 닫았고(제품 고침 포함) · 4(A6)는 코디 결정 (a)로 미구현 유지 · KOS 데모 실물은
코디 결정 (d)(직원 테스트 계정 · local)로 돌려 쓰기 종류별 결과 · OQ-W-15 · P8 를 확인했다. 시스템
계정이 필요한 OQ-W-11(시스템 계정 이미지 읽기)과 자동 조작 실물은 기기 제한으로 **pending**.

## 미결별

### 1. 방 배정 연쇄 12건 → 0

- 원인: 연쇄의 잇는 쓰기는 공통 2xx 뒤 다시 읽기(`write_confirm._read_visit` → `fetch_ext_visit` =
  `get-schedule-detail` · SPEC-000 §2.2.6 표 「방 · 담당자 …」 줄)로 확인되는데 테스트 가짜에 그 읽기가
  없었다. 제품 경로는 스펙대로 — 가짜를 맞췄다(약화 없음).
- 가짜: `tests/day/emr/test_room_move_chain_rules.shallow_detail`(그 일정의 작업만 실은 얕은 상세 ·
  `partial_external_ids` 로 방문 사본은 덮지 않음 — 작업 사본은 연쇄 · 동기화 몫) · `BoardKos` ·
  `test_room_move_chain.FakeKos` 에 `fetch_ext_visit` · `test_kos_calls_races.full_detail`(판 방문의
  지금 DAY 값 + 받은 작업 — 확인 다시 읽기가 사본을 저장하며 규칙 40 호출을 만들고 커밋 뒤 알리는 길을
  그대로 시험).
- 새 원칙으로 바꾼 기대(근거 §2.2 · §2.2.3 · §2.2.6): 연쇄 결과 `follow_sent`(잇는 쓰기 확인은 같은 회차
  다시 읽기 한 번) · 잇는 쓰기 확인 전 DAY 작업 방 = KOS 값(새 「방 배정」 방 없음 · 점유 띠는 확인 뒤) ·
  못 찾음 / 상세 실패 = 7회(1초 × 6초) 뒤 `unknown`(옛 `sent` · 10초 조회 대신 마무리) · 앞 쓰기 5xx =
  `unknown`(재전송 없음) 뒤에서 잇는 쓰기 대기(`follow_not_sent`) · 반영 대기 중 [복귀하기] = 409
  (DAY 가 아직 점유 전이면 규칙 `room_not_held`).
- 같이 찾은 결함(테스트): emr 연쇄 테스트 setup 에 방문 외부 id 연결이 없어 다시 읽기 사본이 새 방문으로
  저장되려다 실패(`AttributeError` — 실데이터는 늘 연결됨) → setup 에 연결.

### 3. 시스템 자동 조작도 원칙 ④(DAY 값 = confirmed 때)

- 방 배정 자동 완료(`board_room_assign.complete_room_assigns`): DAY 완료 · 카드 방 update 를 없애고
  조작 기록 `payload.stage`(`write_stage.rows_diff`)로 — 확인되면 `apply_stages` 가 반영 · 실패면 버림.
  반영 대기 동안 다음 회차는 `_reflecting` 으로 건너뜀 · [귀가 대기] 409 `conflict`.
- `kos_calls` 자동 시작(`_start`): **첫 시작**(KOS 고객 단계 쓰기가 따름 · 시스템 계정)만 그 방문
  savepoint(`write_stage.begin`) 안에서 시작 · 쓰기를 쌓고 `move_out` — 시작 · 단계가 확인 때 반영.
  첫 시작이 아니면 KOS 쓰기가 없어 DAY 전용(§2.2.0 — 바로).
- `follow_room_assign`: DAY 작업 방 update 를 없애고 같은 조작(event)의 stage 에 더함
  (`write_stage.add_changes`) — 잇는 쓰기까지 모두 확인되면 함께 반영.
- 결함 방지: `write_stage.move_out` 이 그 방문의 **이미 있던** 반영 대기 행을 savepoint 되돌린 뒤 다시
  넣으려다 PK 충돌할 수 있던 것(자동 시작은 동기화 transaction 안 · 직원 쓰기 대기 중일 수 있음) →
  stage 시작 때 큐 행 id 를 기억해 savepoint 안에서 생긴 행만 옮김.

### 4. A6 연결 없는 병원 예약 상세 — **미구현(코디 결정 (a))**

예약 상세 쓰기 15개는 DAY 값을 스스로 바꾸지 않고 KOS 쓰기 뒤 동기화로 받는다 — 연결 없는 병원은 지금처럼
503 `kos_unavailable`. **미구현 — DAY 단독 운영 예약 상세는 새 고객 · 중복 검사 · 점유 자원 결정이 필요한
별도 SPEC.** DAY 가 원래 원장인 쓰기(현황판 · 사진 · 공지 · 펜차트 등)의 연결 없는 갈래는 그대로.

### 5. 6초 뒤 실패한 사진 · 여권 · 펜차트 올리기의 저장소 파일 지움

`outbox_files.failed_files` — worker 회차 마무리(`write_confirm.finish_round`)가 `failed` 이고
`body.file_keys` 가 있는 행(사진 · 여권 · 펜차트 = 같은 `images_register`)을 잠가 `confirm.files_dropped`
표시 · 커밋 뒤 `delete_quietly`(6초 안 실패와 같은 함수 · 한 번만 · 그 병원 키만). 회귀:
`test_board_photos.test_6초_뒤_실패로_끝난_올리기는_저장소_파일도_지운다`(unknown → 확인 상한 →
`unknown_timeout` → 파일 없음).

### 9. 「방 배정 이름 없음」 거절 코드

`board_rooms` 두 곳 `BoardConflict(conflict)` → `BoardConflict(invalid_request)`(기존 코드 · 409) —
공용 토스트 「요청이 올바르지 않습니다」가 다시 나온다(`web_errors` 기본 글자 · 새 글자 · 웹 파일 변경
없음). 회귀: `test_board_room_api.test_방배정_이름을_못_구하면_점유_이동은_거절`(앱 409
`invalid_request` · 웹 토스트 글자).

### 6 · 7 · 8 — 그대로(남김)

6 여권 스캔 표시 요청은 6초 안 confirmed 일 때만 done · 7 OQ-Q42 이력 상세 · 새 ext 오류 글(OQ-P6)
= 코드 그대로 · 8 반영 대기 중 KOS 동기화가 먼저 넣은 KOS 이력 행 + 확인 반영 DAY 행(같은 글 두 줄).

## KOS 데모 실물 (데모 지점 · 2026-12-01)

- 계정: **직원 테스트 계정(local 표시)** — 쓰기 = 그 직원 토큰(원래대로) · **2xx 뒤 다시 읽기 = 직원
  토큰으로 대신**(코디 (d) — 데모 시스템 계정이 기기 제한 5 에 걸려 있고 local 로그인 0 → 다른 표시를
  풀지 않음). 끝날 때마다 이 표시로 연 직원 로그인만 해제(3회 실행 · 매번 1개 해제 · 시스템 계정
  로그인은 한 번도 생기지 않음 — 첫 시도가 401).
- 고객: 데모 테스트 고객만 — 「테스트」(`…6e9f52`) 오늘 접수 일정 · 4xx 는 E2E 시험 고객(`…5516cd`)의
  이미 취소된 일정. 공지는 60일 뒤 빈 날짜에 만들고 지움. 바꾼 값은 되돌림(오더 메모 · 예약 메모 · 상담
  메모 · 상담 기록 = 같은 첫 상담 글). 언어는 아래 주의.
- DAY 상태 열 = 같은 확인 조건(`expect_met` · 공지 대상 · 목록의 32 hex)이 맞았는지 → worker 라면
  `confirmed`(DAY 반영은 pytest 가 같은 경로로 시험) · 이 스크립트는 DAY DB 를 쓰지 않는다.
- 스크립트 `/private/tmp/day-write-tx-be/demo_common.py · demo_staff.py · demo_oq15.py ·
  demo_lang.py` · 결과 `demo_rows.json`.

| 동작 | KOS 응답 | 다시 읽기(직원 토큰 · 1초 간격) | DAY 상태 |
|---|---|---|---|
| A call 오더 메모(`change-order-memo`) | 2xx | 맞음(2회째) | confirmed |
| A call 예약 메모(N-4 · `update-reservation` 메모만) | 2xx | 메모 맞음(1회) · 다른 칸 그대로(OQ-W-15 따로 확인) | confirmed |
| A 4xx — 이미 취소된 예약 취소(`cancel-reservation`) | **400 InvalidRequestException** | - | failed(kos_rejected) · DAY 그대로 |
| A notice 만들기 → 지우기(빈 날짜) | 2xx create · 2xx delete | 맞음(1회) · 사라짐(1회) | confirmed · confirmed |
| A 사진 올리기(시술 전 · 태블릿) → 지우기 | 2xx · 2xx | 목록에 32 hex 이름 보임(1회) · 사라짐(1회) | confirmed · confirmed |
| C 펜차트(`AGREEMENT` · 분류 · 장비 없음) 올리기 → 지우기 | 2xx · 2xx | 목록에 보임(분류 없음 · 32 hex 이름 받음) · `delete-visitor-images` 로 사라짐 | confirmed · confirmed |
| A visitor_personal 언어(= B ext 언어 경로) | 2xx | 맞음(1회) | confirmed |
| B ext 상담 메모 → 첫 상담 「상담 메모」(`change-consultation-information`) | 2xx op=change | 맞음(1회) | confirmed |
| A 상담 기록 메모(N-6 · 버전 맞을 때만) | 2xx | 맞음(1회) | confirmed |
| A checkout_tickets(N-2 수납 시술권) | 건너뜀 | - | 수납 · 시술권 실물이 생겨 데모 미실행 |

### 데모 확인 OQ

- **OQ-W-15** — 확인됨: 안정된 앞 사본(3초 간격 두 번 같음) → `{scheduleId, reservationMemo}` 만 보냄 →
  4초 뒤 시간 · 상태 · 담당자 · 상담사 · 의사 · 유입 · 단계 · 오더 메모 · 점유 자원 **바뀐 칸 0** · 되돌린 뒤도
  0. (첫 실행의 「order 바뀜」은 바로 앞 오더 메모 되돌리기가 아직 안 보이던 때 사본을 떠서 생긴 것 — 따로
  다시 확인으로 걸러냄.)
- **P8** — 확인됨(직원 토큰): `AGREEMENT` 로 32 hex 파일 이름을 받음 · 목록에서 그 이름으로 찾아짐(분류
  없음 — 목록 `equipment` 값은 이 점검에서 따로 보지 않음) · `delete-visitor-images` 로 지워짐.
- **OQ-W-11**(시스템 계정 이미지 읽기 권한) — **pending**: 데모 시스템 계정 기기 제한. 직원 토큰으로는
  코드 · 목록 · 원본 주소 읽기가 됨(사진 올리기 · 지우기 확인에 씀). 코디가 사용자에게 기기 하나 비우기를
  요청 — 오면 `demo_discover.py`(시스템 계정 · local · 끝나면 해제)로 바로.
- 자동 조작(방 배정 자동 완료 · 자동 시작) 실물 — **pending**(같은 이유 · 시스템 계정 토큰).

### 주의 — 데모가 남긴 값

- 「테스트」 고객 언어: 지금 `en`. 실행이 원래 값을 기록하지 않아 원래 `en` 이었는지(→ `ja` 로 바꿨다
  되돌림) 비어 있었는지(→ `en` 으로 바꾸고 빈 값은 되돌리지 않음)를 가를 수 없다. 원래 비어 있었다면 KOS
  화면에서 비워야 한다(DAY 쓰기 큐는 빈 언어를 보내지 않음).
- 오더 메모: 원래 비어 있어 비우기로 되돌림(그 뒤 사본 `order` = 없음).

## 바꾼 파일

- 제품: `day/services/board_rooms.py`(9 · 3 follow) · `board_room_assign.py`(3) · `kos_calls.py`(3) ·
  `write_stage.py`(`add_changes` · 이미 있던 큐 행 제외) · `outbox_files.py`(5) · `write_confirm.py`(5 —
  마무리에서 파일 지움)
- 테스트: `emr/test_room_move_chain_rules.py`(`shallow_detail`) · `emr/test_room_move_chain.py` ·
  `board/test_board_room_chain.py` · `notifications/test_kos_calls_races.py` · `board/test_board_room_api.py` ·
  `board/test_board_room_assign_auto.py` · `board/test_board_kos_assignee.py` ·
  `board/test_board_room_assign_kos_assignee.py` · `board/test_board_room_rule_2.py` ·
  `notifications/test_kos_calls_autostart.py` · `board/test_board_photos.py`(5 회귀)

## 검증

- 전체 한 번(`scripts/test.sh backend/tests` · 격리 PostgreSQL · Redis): **3530 통과 · 0 실패**(9분 28초).
- 바꾼 테스트 파일별(각 1회): 연쇄 묶음(emr 7 · board 4 · races 3) · room_api 3 · room_assign_auto 24 ·
  kos_assignee · room_assign_kos_assignee · room_rule_2 · kos_calls_autostart(notifications 전체 통과) ·
  board_photos 21 — 모두 통과. architecture 400 · verification_formal 15 통과.

- ruff check · ruff format --check 통과(814) · mypy `day` 내 변경 0(바탕의 opencc stub 1건).
- verify-day-chart: 이번 변경은 묶인 함수 · 저장 AST 를 바꾸지 않음(`test_verification_formal` 통과 ·
  hash 갱신 없음).

## 계약 준수

상태 · 오류 코드 이름 그대로(9 는 기존 `invalid_request`) · 공개 KOS 쓰기 경로 없음 · 새 화면 글자 없음 ·
웹 라우터 · 템플릿 변경 없음.

## 미결 · 주의점

1. OQ-W-11 · 자동 조작 실물 — pending(시스템 계정 기기 비우기 대기).
2. A6 — 미구현(별도 SPEC).
3. checkout_tickets(N-2) 실물 미실행(수납 실물).
4. 6 · 7 · 8 그대로.
5. 「테스트」 고객 언어 원래 값 미확인(위 주의).
6. 데모의 다시 읽기는 직원 토큰 — 시스템 계정 읽기 권한(OQ-W-11)은 따로.
