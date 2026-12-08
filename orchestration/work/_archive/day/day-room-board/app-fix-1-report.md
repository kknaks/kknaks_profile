# day-room-board mobile fix-1 결과 보고 (코드 검수 r1 반영)

## 상태: done (A4 iPad 시뮬레이터 실물만 pending — 코디 몫 · 원 브리프 그대로)

원천: `review-code-r1-report.md` · `fix-1-decisions.md` · 원 브리프 제약 그대로(`app/` 만 · 커밋 · push · PR 없음).

## 수행

| ID | 고친 것 | 자리 |
|---|---|---|
| L15 | 「방별 순 → 시술대기 순」 직후 새 연결의 첫 `board` 전엔 **돌기**(`wait-loading`) — 방 순서로 받은 `cards[]` 를 시술대기 목록으로 잠깐 그리지 않음. 칩 줄은 보임 · 끊김 줄 없음(그대로). 컨트롤러 `sortSettled`(= 지금 스냅샷이 지금 정렬의 연결에서 옴)를 두 탭이 같이 씀 — 「방별 순」 돌기와 같은 판정 | `app/lib/state/board_controller.dart`(`sortSettled` · `roomView` 가 이것을 씀) · `app/lib/ui/board_screen.dart`(`_nowTab` Expanded) |
| L16 | ④ `toRoom.title` 이 null · 빈 글자면 **그 ④ 줄을 버림**(「 시술 중에서 …」 앞 공백 글자 없음 · L10 결정). 칸 머리 `room.title` null = 빈 글자(기존 `RoomRef.parse` 그대로). 줄이 다 빠진 칸은 빈 방이 아니므로 「방이 비었어요」 없이 방 이름만(기존 규칙) | `app/lib/model/board.dart` `RoomItem.parse` `hold` |
| L14 | ④ 여러 줄 간격 = 이미 **4px**(`app/lib/ui/board_rooms.dart:209`) — 변경 없음 · 시험으로 고정(4px 측정) | — |
| W7 · W8 | 코드 변경 없음(SPEC 쪽 — planner) | — |

## 시험 (`app/test/ui/room_view_test.dart` — 13 → 15개)

- 고침: 「시술대기 순으로 돌아오면」 — 돌아온 직후 `wait-loading` 있음 · `card-list` 없음 · 칩 보임 · 끊김 줄 없음 → 새 board 뒤 돌기 사라짐 · 고른 칩 그대로 · 카드 순서 = 새 연결 순서(v2 → v1)
- 새: 모델 — `toRoom.title` null · `''` 인 hold 버림 · 칸 머리 null = `''`
- 새: 화면 — 이름 없는 ④ 줄 안 그림 · 앞 공백 글자 없음 · 줄이 다 빠진 칸 = 방 이름만 · 「방이 비었어요」 없음
- 더함: ④ 두 줄 사이 4px 측정(L14)

## 검증 (`cd app` · fvm Flutter 3.44.8)

| 명령 | 결과 |
|---|---|
| `fvm flutter analyze` | **No issues found** |
| `fvm flutter test` | **+430 ~81 -1** — room_view 15개 통과 · 회귀 없음. 실패 1 = 기존 무관 `board_messages_contract_test`(base `de0d0dab` 부터 · 결정표대로 범위 밖) · skip 81 = capture 시험 |
| `fvm flutter build ios --no-codesign` | **✓ Built build/ios/iphoneos/Runner.app (20.8MB)** |
| iPad 시뮬레이터(A4) | pending — 코디 |

## 계약 대조

- §3 `roomView` 이름 · 모양 · 순서 그대로 · 앱 재정렬 · 계산 없음 · 새 글자 없음.
- L10 · L16 결정(「이름 없으면 웹 · 앱 둘 다 그 ④ 줄 안 그림 · 칸 머리 null 은 빈 글자」) — 앱 같음. 웹 쪽(지금 `board_parts.html:192` 은 `h.toRoom.title ~ " 시술 …"` 그대로)은 frontend fix 몫 — 코디가 둘이 같은지 확인.

## 코디가 확인할 것

1. 웹 ④ 이름 없음 처리 · 줄 간격 4px(L14 — 웹을 맞춤)가 frontend fix 에서 같게 됐는지.
2. A4 실물 스크린샷 — 특히 「방별 순 → 시술대기 순」 전환 때 돌기가 짧게 보이는지(S7).
