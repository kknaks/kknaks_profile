# day-room-board mobile 구현 r1 결과 보고 (#291 — 앱 정렬 탭 · 방별 순 방 칸)

## 상태: done (A4 iPad 시뮬레이터 실물만 pending — 코디 몫)

base `origin/dev` `de0d0dab` · 브랜치 `kknaksss/day-room-board` · 커밋 · push · PR 없음(워크트리 변경만). `app/` 밖은 건드리지 않음
(같은 워크트리의 `backend/` 변경은 backend 워커 것).

## 수행 — 파일 · 화면

| 파일 | 바뀐 것 |
|---|---|
| `app/lib/model/board.dart` | `roomView` 파싱 — `RoomCell{room, items, empty}` · `sealed RoomItem` = `RoomCardItem(visitId)` · `RoomPreItem(customer, paymentRequired, stageKey, stageLabel, since?)` · `RoomHoldItem(toRoom)`. `BoardSnapshot.roomView` = 칸이 없으면 **null**(sort 없는 판 · 옛 서버 그대로). 관대한 읽기: 모르는 `kind` · visitId 없음 · `stage.key/label` 없음 · `toRoom` 없음 · `room` 없는 칸 · `items` 가 배열 아님 → 버림. `empty` = 서버가 **빈 배열**을 줬을 때만(줄을 버려 비게 된 칸은 「방이 비었어요」 아님) |
| `app/lib/data/board_stream.dart` | `sort` 쿼리(`?sort=room`) · `setSort()` = 같으면 무시 · 돌고 있으면 지금 연결 끊고 바로 새 쿼리로 다시 붙음(백오프 0) · 뒤로 가 있으면 `resume` 때 새 쿼리. 고른 탭 전환이라 **끊김 줄을 띄우지 않음**(live 이던 연결의 첫 시도는 상태 안 바꿈 — 실패하면 기존 U-12 대로 reconnecting). 새 연결 첫 `board` 는 늘 받음(기존 A-9 그대로) |
| `app/lib/state/board_controller.dart` | `enum BoardSort { wait(null), room('room') }` · `sort`(처음 = wait · 저장 안 함 — 세션마다 새 컨트롤러) · `setSort()` · `roomView` getter = 「방별 순」 **연결에서 받은** 스냅샷일 때만(전환 직후 첫 `board` 전엔 null → 돌기 · 지난 정렬 값으로 칸을 짓지 않음) · `sort=room` 연결인데 `roomView` 가 없으면(옛 서버) 빈 목록 |
| `app/lib/ui/board_rooms.dart` (새) | 방 칸 — 폰 = 위아래(`room-list`) · 아이패드 = 판 카드 격자와 같은 최소 폭 270 × 글자 배율 격자(`room-grid`). 칸 안은 서버 items 순서 그대로 쌓음. ① 빈 방 = 방 이름 + `empty-inbox` 아이콘(웹 SVG path 그대로 CustomPainter · 32 · `--ms-gray-500`) + 「방이 비었어요」(14/600 `--day-text-secondary` · 웹 `.day-empty--compact` 최소 160 · 위아래 24) · ② = 판 카드 1 ~ 3줄(같은 위젯 `CardHeadLines`) + `● {stage.label} · {경과}` · 누름 없음 · ③ = `RoomCard` 그대로(누르면 룸 상세) · ④ = 방 이름 + ① 과 같은 빈 상태 자리에 「{toRoom.title} 시술 중에서 이동 진행중입니다」만(아이콘 · 점 없음 · 이어진 ④ 는 한 상자에 잡은 카드마다 한 줄 · OQ-118) |
| `app/lib/ui/board_screen.dart` | 정렬 탭 `SortTabs`(웹 `.day-seg` 값: 164 × 28 · 바탕 `--ms-gray-200` · 고른 칸 흰 바탕 + `--day-shadow-seg` · 12px 400/500 · `--day-text-disabled`/`--day-text-primary`) — 칩 줄 위 한 줄 · 오른쪽 끝(웹 page_head 오른쪽 끝과 같게). 「방별 순」이면 칩 줄 숨김(OQ-A63) · 「시술대기 순」으로 돌아오면 고른 칩 그대로(화면 상태 `_chip` 유지). 판 카드 1 ~ 3줄을 `CardHeadLines` 로 뽑아 `RoomCard` · ② 가 같이 씀(점유 띠는 `afterRoom` 자리 — 화면 · 키 그대로) |
| `app/lib/ui/theme.dart` | `Day.reception`(= `--day-st-reception` = `--ms-primary`) · `Day.consultWait #6C34CB` · `Day.consult #DE4694` · `Day.segShadow`(rgba 0,0,0,.1) — 웹 값 그대로(OQ-A65). 기존 `Day.anes` 는 같은 값 `consultWait` 를 가리키게 |
| `app/lib/core/copy.dart` | `sortWaitLabel` 「시술대기 순」 · `sortRoomLabel` 「방별 순」 · `emptyRoomLabel` 「방이 비었어요」 · `holdRoomLine(t)` 「{t} 시술 중에서 이동 진행중입니다」 — 그 밖 새 글자 없음 |
| `app/test/ui/room_view_test.dart` (새) | 13개 — 아래 |

경과 = `shortElapsed(since, now)`(웹 `web.py` `short` 와 같은 「n초」 · 「n분」 · 1초마다 `Ticking` · 서버 시각 보정) · `since = null` 이면 「{label}」만(경과 칸 없음).

## 검증 — 명령과 결과 (`cd app` · fvm Flutter 3.44.8)

| 명령 | 결과 |
|---|---|
| `fvm flutter analyze` | **No issues found** (ignore 주석 · baseline 추가 없음) |
| `fvm flutter test` | **+428 ~81 -1** — 새 `room_view_test.dart` 13개 전부 통과 · 기존 시험 회귀 없음. 실패 1 = **무관 · base 에서 이미 깨짐**(아래) · skip 81 = 기존 capture 시험(`DAY_CAPTURE_DIR` 없을 때 skip) |
| `fvm flutter build ios --no-codesign` | **✓ Built build/ios/iphoneos/Runner.app (20.8MB)** — 추적 파일 변경 없음 |
| iPad 시뮬레이터 실물(A4) | **pending — 코디**(브리프: 로컬 스택에 붙여 ① ~ ④ · 쌓임 · 탭 전환 스크린샷). 서버 `roomView`(WP-1)가 아직 만드는 중이라 가짜 JSON 으로만 시험함 |

**무관 실패**: `test/core/board_messages_contract_test.dart` 「웹 MESSAGES · UNSET_MESSAGES 와 앱 표가 같다」 — 웹 `backend/day/routers/board_messages.py`(HEAD `de0d0dab` 그대로 · 이번 변경 없음)에 차트 글자 `chart_staff_required` · `chart_staff_not_listed` 등이 들어와 있는데(#279 차트 저장) 앱 `actionMessages` 에는 없음 — 이 작업 전부터 깨져 있음(앱 `copy.dart` 는 끝에 줄을 더하기만 함). 고치려면 앱 표에 웹 글자를 옮기거나 시험의 「웹 전용」 제외 목록에 chart_* 를 더하는 결정이 필요 — 범위 밖이라 손대지 않음.

### 새 시험(room_view_test.dart)이 지키는 것

- 모델: card · pre · hold · 빈 items · since null · 서버 순서 / `roomView` 없음 · 모양 틀림 = null · 판은 그대로 / 모르는 kind · 빠진 칸 버림 · 버려서 빈 칸 ≠ 빈 방
- 글자 · 색: 「상담 진행 · 30초」 · 「· 5분」 · since 없음 = 단계 이름만 · 점 색 3개 = 웹 hex · ④ 글자 · 탭 · 빈 방 글자
- 스트림: `setSort('room')` → 지난 연결 닫고 바로 `?sort=room` · 상태 변화 없음(끊김 줄 없음) · 같은 값 무시 · 끊기면 같은 쿼리로 재연결 · 뒤로 간 동안 바꾸면 resume 때 새 쿼리
- 화면: 처음 = 시술대기 순 · 칩 · 카드 목록 · sort 없는 연결 · 탭이 칩 위 / 「방별 순」 = 재연결 · 칩 숨김 · 첫 board 전 돌기 · 끊김 줄 없음 · 칸 순서 = 서버 배열 · ① 이름 · 아이콘 · 글자 · ③ → ② → ④ 쌓임 · ③ 지금 상자 그대로 · ② 1 ~ 3줄 + 단계 줄 · 점 색 · ② 에 조작 · 지금 상자 · 누름 없음 / ② 두 장 순서 · 수납 필요 · 한글 발음 / ④ 만인 칸 = 이름 + 두 줄 · 「방이 비었어요」 · 아이콘 없음 / ③ 누르면 룸 상세 · ② 눌러도 그대로 / 돌아오면 쿼리 없이 재연결(`['', 'sort=room', '']`) · 고른 칩 그대로 / 옛 서버(roomView 없음) 깨지지 않고 비움 / 아이패드 격자

## 계약 대조 — SPEC · 계약 §3 항목별

| 항목 | 같음/다름 |
|---|---|
| 탭 글자 「시술대기 순」 · 「방별 순」 · 처음 = 시술대기 순 · 기억 안 함(U-23) | 같음 |
| 받는 길 = 스트림 `GET /api/board/stream?sort=room` · 탭 바꾸면 다시 연결 · `GET /api/board` 안 씀(U-23 · OQ-A64 · D-7) | 같음 |
| `sort` 없으면 `roomView` 없음 = 지금 판 그대로(A2) | 같음 — 시술대기 순은 `roomView` 를 읽지 않음 · 기존 시험 전부 통과 |
| `roomView` 모양(`room{id,title}` · `items[]` card/pre/hold · `customer` = `cards[].customer` 모양 · `stage{key,label}` · `since` ISO8601/null · `toRoom{id,title}`) | 같음 — 이름 그대로 파싱 |
| 순서 = 서버 배열 · 칸 안 = 서버 순서 · 앱 재정렬 없음 | 같음 |
| ① `items: []` → 「방이 비었어요」 · ④ 만이면 ① 안 그림 | 같음 |
| ② 1 ~ 3줄 그대로 + `● {label} · {경과}` · 버튼 · 오더 메모 · 시술 목록 · 칩 없음 · 누름 없음(U-23 ② · OQ-A63) | 같음 |
| ③ `cards[]` 의 그 카드 그대로 · 룸 상세 | 같음 — `cards[]` 에 없는 visitId 면 그리지 않음(지어내지 않음) |
| ④ 글자만 · 아이콘 · 점 없음 · 카드마다 한 줄(OQ-118) | 같음 |
| 점 색 = 웹 `--day-st-*` 값 · 빈 방 아이콘 = 웹 `empty-inbox` 모양(OQ-A65) | 같음 |
| 새 글자 = 탭 둘 · 「방이 비었어요」 · STAGES 단계 이름(서버 `stage.label`) · ④ 글자뿐(A3) | 같음 — 「조건에 맞는 고객이 없어요」 등은 기존 글자 |

## 이슈 · 코디가 확인할 것

1. **A4 실물(pending)** — 로컬 스택 + iPad 시뮬레이터로 ① · ② · ③ · ④ · 한 칸 쌓임 · 탭 전환 스크린샷. 시험은 가짜 JSON 기준이라 backend 실제 `roomView` 와 이름 · 모양이 같은지 실물에서 한 번 확인 필요.
2. **D-7 「서버 머지 전엔 정렬 탭을 그리지 않음」** — 앱은 서버 판을 따로 묻지 않고 탭을 늘 그린다(배포 순서 = 서버 먼저로 지킴 · OQ-A66). 옛 서버에 붙은 새 앱은 「방별 순」에서 깨지지 않고 빈 화면(새 글자 없음 · 시험으로 고정). 서버 판별이 필요하면 결정 필요.
3. **SPEC 이 정하지 않아 구현값으로 둔 것**(웹 WP-2 화면이 나오면 맞춰 볼 자리): 정렬 탭 가로 위치 = 오른쪽 끝(웹 page_head 오른쪽과 같게) · 폰 칸 사이 16 / 칸 안 쌓기 8 · ② 단계 줄 = 점 8px + 글자 14/600 `--ms-gray-800` · ④ 자리 = ① 과 같은 최소 160 빈 상태 자리 · 모르는 `stage.key` 점 = `--day-text-disabled` 회색(글자는 서버 값 그대로).
4. `pre.customer.isNew` 는 읽지 않음 — 판 카드 3줄도 `isNew` 를 싣지 않음(U-3 · OQ-A27 「1 ~ 3줄 그대로」).
5. 무관 실패 `board_messages_contract_test`(위) — 별도 작업으로 앱 표 · 시험 제외 목록 결정 필요.
6. 새 빌드 · 심사(OQ-A66) · 서명 · TestFlight 는 사용자 몫 — 하지 않음.
