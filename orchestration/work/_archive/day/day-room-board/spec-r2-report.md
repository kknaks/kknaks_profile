# spec-r2 결과 보고 — 검수 r1 FAIL 반영 + 사용자 결정 1 ~ 4

## 상태: done (커밋 · push · PR 안 함 — 워크트리 변경만)

- 워크트리 `mediness-mediness/day-room-board-spec` · **기준 = `origin/main` `3b779870`(#965 · #966 포함)**. 미커밋 변경을 옮긴 방법: r1 diff 저장 → `git reset --keep origin/main` → `git apply --3way`(충돌 3곳 — SPEC-002 머리글 · 규칙 목록 끝 · log 맨 위 — main 것과 내 것을 둘 다 남겨 풀었음). 변경 유실 없음(r1 사본 · patch 는 scratchpad 에 보관).
- 코드 사실 = CENTURION_DAY `day-room-board` `origin/dev` `de0d0dab`(읽기만).

## 변경 파일

| 파일 | 변경 |
|---|---|
| `products/day/20-spec/spec-002-procedure-board.md` | r1 내용을 main 위로 옮기고 번호 다시 매김 + W1 ~ W8 · 결정 1 ~ 4 |
| `products/day/20-spec/spec-003-mobile-app.md` | 참조 번호 · W6 · ④(hold) |
| `products/day/20-spec/spec-001-login-session.md` | **개정 ⑭** — 규칙 4 예외 한 줄(자동 완료 쓰기만 시스템 계정 토큰) · last_updated |
| `products/day/20-spec/spec-007-reservation-detail.md` | **고침 5** — 「방 배정 있음」 · 관리실 목록 「사용 중」 = 취소 아님(완료 포함) · 상담 대기만 · last_updated |
| `products/day/log.md` | r1 두 줄(번호 바뀜) + r2 한 줄 |

## 새 번호 대응표 (옛 → 새 · SPEC-002)

| 옛(r1) | 새(r2) | 비고 |
|---|---|---|
| 개정 ㉚ | **개정 ㉛** | main 개정 ㉚ = KOS 에서 건 호출(그대로) |
| 규칙 40(자동 완료) | **규칙 41** | main 규칙 40 = KOS 에서 건 호출(그대로) |
| 규칙 41(방별 순 칸) | **규칙 42** | |
| OQ-99 토큰 | **OQ-108** | 닫음(결정 1) |
| OQ-100 실패 | OQ-109 | 열림 · 3번 행 보충 |
| OQ-101 실물 | OQ-110 | 열림 · ⓔ 시스템 토큰 쓰기 추가 |
| OQ-102 귀가 대기 점유 | OQ-111 | 열림 |
| OQ-103 한 칸 여럿 | OQ-112 | 열림 · ④ 순서 추가 |
| OQ-104 무엇이 나오나 | OQ-113 | 열림 |
| OQ-105 어긋남 | **OQ-114** | 닫음(결정 2 · 3) |
| OQ-106 경과 표시 | OQ-115 | 열림 |
| OQ-107 늦은 관측 | OQ-116 | 열림 |
| OQ-108 상담 되돌림 | **OQ-117** | 닫음(결정 4) |
| (새) | **OQ-118** | ④ 칸 모양(아이콘 없음 · 글자만 기본값) |
| X1 ~ X16 | X1 ~ X16 그대로 | + **X17 · X18 · X19** 새 행 |
| SPEC-003 ㉑ · U-23 · D-7 · OQ-A63 ~ A66 | 그대로 | |

renumber 는 main 과 다른 줄(내가 넣은 줄)에만 했다 — `git diff origin/main` 에서 main 의 ㉚ · OQ-99 · 규칙 40 줄이 지워지거나 바뀐 것 0 확인.

## OQ ID 중복 확인 (`grep -n "^| OQ-"`)

- 새 ID OQ-108 ~ OQ-118 · OQ-A63 ~ A66 각 1번 — **중복 0**.
- 파일 전체로는 `| OQ-59 ` · `| OQ-62 ` 이 두 번씩 보이나 **origin/main 에 이미 같은 중복이 있다**(열린 표 + 「닫은 것」 표 — 이번 변경과 무관).

## 검수 · 결정 → 들어간 곳

| 항목 | 들어간 곳 |
|---|---|
| F1 번호 충돌 | 위 대응표 · 머리글 ㉛(번호 다시 매김 문장) · SPEC-003 머리글 · U-23 · D-7 · 표 행 · log |
| W1 판정 자리 | 규칙 41 ② — 같은 회차 transaction 에서 `outbox.confirm` · `follow_room_assign` 뒤 commit 직전(코드 순서 `emr_sync.py:262-293` 명시) + **인수 조건 테스트 1건**(연쇄 ①② 를 쌓은 회차엔 자동 완료 안 쌓음) |
| W2 「영영 pending」 정정 | KOS 쓰기 「토큰 없음」 bullet — `outbox_token_wait_seconds`(1800초) 뒤 failed + 그 방문 뒤 pending 쓰기 failed · OQ-108 행 |
| W3 시스템 토큰 경로 | 규칙 41 ④ — `sender_staff_id` = 시스템 계정 직원 → 쓰기 큐가 `staff_token` 대신 Redis 시스템 토큰(SPEC-001 규칙 9 ⓐ) · 401 이면 규칙 9 ⓑ |
| W4 두 번 쓰기 | 규칙 41 ④ 「방문 잠금 안에서 판정 · 쌓기 · 사본 done」 + **X19**(API · 동기화 동시 — 충돌 없음) |
| W5 상담 대기만 | U-17 ② · X8 · X12 · OQ-117 · SPEC-007 고침 5 |
| W6 앱 = 스트림 | SPEC-003 머리글 ㉑ ③ · U-23 실시간 · 스냅샷 표 행 · D-7 · OQ-A64 |
| W7 판 조회 ② 단계 행 | 규칙 42 `since` 문장 |
| W8 신호 = 일정 전체 지문 | U-17 「갱신」(옛 조건문 취소선) · 스냅샷 `roomView` 주석 · D-7 |
| OQ-100 표 3번 행 | OQ-109 「주의」 — 자동 완료 pending · sent 중 누른 [귀가 대기]는 같이 failed |
| 결정 1 토큰 = 시스템 계정 | 규칙 41 ④ · KOS 쓰기 표 자동 완료 행 · 동기화 bullet · OQ-108 닫음 · **SPEC-001 개정 ⑭ 규칙 4 예외** · 실물 = OQ-110 ⓔ |
| 결정 2 상담 대기 · 진행 「배정됨」 | U-15 배정됨 정의(옛 「남은 것 OQ-51」 취소선) · X6 ② · X7 · **X17**(번지는 곳 — `ROOM_TAKEN_STEPS` 는 `room_takers` 하나만 읽음 · 방 옮기기 · 점유 이동 · 복귀 판정 변화 없음) · OQ-51 닫음 · OQ-114 ⓐ 닫음 · §4 달라진 곳 행 |
| 결정 3 점유 방 칸 글자 | U-17 ④(사용자 글자 그대로 · `{옮겨 간 방 이름}` = 지금 카드 방 `room.title` · 아이콘 없음 · 쌓는 순서 ③ → ② → ④) · 「점유 중 카드」 줄(옛 빈 방 기본값 취소선) · 스냅샷 `roomView` `kind:"hold"` · 규칙 42 · 화면 구성 행 · X10 · OQ-114 ⓑ 닫음 · OQ-118(아이콘 유무) · SPEC-003 머리글 ④ · U-23 4. · 스냅샷 표 행 |
| 결정 4 예약 상세 판정 | **SPEC-007 고침 5**(머리글 · W11 행 · 관리실 바꾸기 bullet · 관리실 목록 「사용 중」) · X12 · **X18**(관리실 목록 「사용 중」도 완료를 빼던 어긋남 — 같이 맞춤) · OQ-117 닫음 · §4 달라진 곳 행 |

## 검증

- `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning · `products/day/` 줄 0**(263 은 전부 다른 제품의 기존 warning — 무관).
- 새 표 행 칸 수 확인(충돌 표 6칸 · OQ 표 3칸 · 달라진 곳 4칸 · SPEC-003 D-7 5칸) 맞음.

## 미결 · 주의점

1. **X18(새로 찾음)** — 예약 상세 관리실 목록 「사용 중」(`queries/reservation_treatments.py`)도 「방 배정」 완료를 빼고 있었다 → 자동 완료가 들어가면 점유 방이 예약 상세에서 「비어 있음」이 된다. 결정 4 의 「판과 같게」 범위로 보고 SPEC-007 고침 5 에 같이 넣었다(문서의 「시술 현황 `room_takers` 와 같은 원천」 문장을 지키는 방향). 결정 범위 밖이라 보면 되돌릴 것.
2. 열린 OQ = OQ-109(실패 연쇄) · 110(KOS 실물 ⓐ ~ ⓔ) · 111(귀가 대기 점유) · 112(한 칸 순서) · 113 · 115 · 116 · 118 + SPEC-003 OQ-A63 ~ A66 — 전부 기본값 있음.
3. 코드 쪽 할 일(be 브리프 거리): `ROOM_TAKEN_STEPS` 두 단계 더함 · `writes.py` 맨 위 표 · `home_intents` · 쓰기 큐 시스템 토큰 분기 · `queries/board.py` flow_log 범위 · 예약 상세 `OPEN_TASK` 두 곳 · `roomView`(`card` · `pre` · `hold`) · 스트림 `sort`.
