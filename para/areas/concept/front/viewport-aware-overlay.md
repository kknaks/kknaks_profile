---
type: concept
id: viewport-aware-overlay
title: 뷰포트 기준 오버레이 배치 (Viewport-aware Overlay)
aliases:
  - 팝오버 배치
  - 오버레이 뒤집기
  - flip / clamp
  - 뷰포트 안에서 잘리지 않는 팝오버
  - 위로 열린 팝오버
  - 아래 끝 붙이기
up:
  - 2026-09-12-sc-meeting
  - 2026-09-09-sc-design-system
  - 2026-10-30-internal-chat
  - 2026-12-08-day-room-settings
tags:
  - popover
  - overlay
  - layout
  - viewport
---

# 뷰포트 기준 오버레이 배치

팝오버·드롭다운처럼 트리거에 붙어 뜨는 오버레이는 **뷰포트 전체가 아니라 트리거 기준으로 남은 자리**를 재서 열 방향과 최대 높이를 정해야 한다. 그러지 않으면 트리거가 아래쪽에 있을 때 패널이 화면 밖으로 나가고, 밖으로 나간 부분에 스크롤 트랙과 마지막 항목이 들어가 「스크롤이 안 된다」로 보인다.

## 정의

1. 열릴 때 트리거의 `getBoundingClientRect()` 로 **아래 남은 자리**(`viewportHeight - rect.bottom - 여백`)와 **위 남은 자리**(`rect.top - 여백`)를 잰다.
2. 넓은 쪽으로 연다(flip). 기본은 아래.
3. 패널 `max-height = clamp(하한, 그쪽 남은 자리, 상한)` 을 인라인으로 준다. 본문은 `overflow: auto`, 헤더가 있으면 `position: sticky` 로 고정.
4. `resize` 와 `scroll`(capture) 마다 다시 잰다. 내용이 늦게 도착해 높이가 바뀌면 다시 재야 한다 — 제대로는 `ResizeObserver`.
5. `overscroll-behavior: contain` 으로 휠이 뒤 페이지로 새지 않게 하고, 키보드 스크롤을 위해 패널에 `tabIndex=-1`.

## 사용 예시

```ts
// Popover.tsx — 열릴 때·resize·scroll 마다
const rect = trigger.getBoundingClientRect();
const below = window.innerHeight - rect.bottom - EDGE;   // EDGE = 8
const above = rect.top - EDGE;
const openUp = above > below && below < MIN;             // MIN = 160
const room = openUp ? above : below;
panel.style.maxHeight = `${Math.max(MIN, Math.min(room, MAX))}px`; // MAX = 420
```

`MIN`·`MAX`·`EDGE` 세 상수만 디자인 규칙에 맞춰 바꾼다. 디자인 시스템 v2 `14 — OVERLAY` 는 폭(200–400)만 정하고 높이는 정하지 않아 상한 420 은 구현이 정한 값이다.
- **바텀 시트 · 드로어 높이 = 놓인 칸 기준 + 위 안전 영역 아래**(cc-prototype 앱) — 화면 전체 × 0.92 로 잡고 탭바 위 본문 안에 그려 머리가 상태 표시줄 밑으로 밀렸다(손잡이가 잘려 못 닫음 · 통역 드로어 · 전달 시트 두 번). 공용 도우미 하나로 10곳을 바꾸고 직접 호출 0 을 grep 시험으로 잠금. 셸이 키보드 높이를 본문에 다시 넘겨 입력줄이 한 번 더 뜬 것도 같은 뿌리 · [[2026-10-30-internal-chat]]

## 왜 중요한가

`max-height: 60vh` 처럼 뷰포트만 보는 상한은 트리거가 화면 위쪽에 있을 때만 맞는다. 트리거가 아래로 내려갈수록 패널이 화면 밖으로 밀리는데, 패널 자체는 스크롤이 되므로 개발자 도구로는 정상으로 보인다. 사용자는 「목록 끝이 안 보이고 스크롤도 안 된다」고 보고한다. 실측에서 최대 114px 이 화면 밖에 있었다.

## 경계와 오해

- **패널 스크롤 ≠ 패널이 보임** — `overflow: auto` 가 있어도 패널이 뷰포트 밖이면 스크롤 트랙이 밖에 있다. 「스크롤이 안 된다」는 보고는 먼저 패널 위치를 재라.
- **flip 판단 ≠ 「위에 다 들어가는가」** — 패널 높이 전체가 위에 들어가는지로 판단하면 위도 아래도 애매한 자리에서 안 뒤집는다. 「어느 쪽이 더 넓은가」로 판단한다.
- **부모의 `overflow: hidden`** 은 별개 문제다 — 패널이 뷰포트 안에 있어도 부모 패널에 잘린다. 폭이 부모보다 크면 정렬(`right: 0`)이나 폭 축소로 푼다.
- **자리 계산이 맞아도 렌더 위치가 틀리면 잘린다.** 오버레이가 `overflow:hidden` 인 카드·표 안에 absolute 로 그려지면 컨테이너 경계에서 잘린다(sc-meeting DS-18: 드로어 정보 카드 안의 달력·Select). 원인은 앵커 계산이 아니라 렌더 위치 — `document.body` 포털 + `position:fixed` 로 빼고, 열릴 때·resize·중간 스크롤 컨테이너의 scroll(capture) 마다 다시 잰다. 포털이면 바깥 클릭 판정에 패널을 더해야 하고 z-index 층(드로어·모달·팝오버·토스트)을 정해야 한다.
- **한 번 잰 자리는 낡는다 — 자리를 바꾸는 계기를 전부 듣는다** — 길게 누르기 메뉴가 route 로 뜨면 포커스를 가져가 키보드가 닫히고, 아래 기준(`reverse`) 목록이 다시 잡힌다. 누른 순간 잰 rect 에 고정한 복사본 · 메뉴는 공중에 뜬다. 다시 재는 계기는 키보드만이 아니다 — 새 항목 · 삭제 · 수정 · 높이가 바뀌는 장식(읽음 숫자) · 스크롤 · 글자 크기. 하나를 고치면 같은 모양의 버그가 다른 계기로 남는다
- **재사용되는 목록에서는 element 가 아니라 항목 id 로 찾는다** — 지연 생성 목록은 줄 번호로 element 를 다시 쓴다. 붙잡아 둔 element 는 새 항목이 끼면 다른 항목을 그리고 있다. 항목 id → 지금 그 항목을 그리는 element 로 찾아 잰다
- **위로 열면 기준이 아래 끝이다 — 붙임 · 처음 스크롤 · 다시 붙임** — DAY 방 고르기 팝오버(구역 탭 + 사용 가능 → 사용 불가 목록)는 카드가 화면 아래면 위로 열린다. ① 위 끝 기준으로 놓으면 목록이 짧을 때 단추에서 멀리 뜬다 → `bottom` 을 단추 위에 붙인다. ② 목록이 길면 스크롤이 맨 위에서 시작해, 단추 쪽에 있는 구역 탭 · 「사용 가능」이 스크롤 아래로 숨는다 → **처음 스크롤 = 단추 쪽 끝**(위로 열면 맨 아래). ③ 열린 채 탭을 바꿔 목록 길이가 바뀌면 다시 붙인다(다시 그릴 때마다 위치 계산). QA 는 단추와의 간격(px) · 스크롤 위치(262/262)로 쟀다. 같은 팝오버를 쓰는 두 화면에서 「짧아지면 뒤집기 / 위 유지」가 갈린 것은 남았다 · [[2026-12-08-day-room-settings]]

## 함께 보는 개념

- [[design-token]] — 상한·하한·여백 값이 디자인 규칙에서 와야 하는 이유

## fixed 팝오버는 스크롤 영역 안에서 칸을 놓친다

`position: fixed` 팝오버를 열 때 한 번만 칸 아래 자리를 재고 창 크기 바뀔 때만 닫으면, 창이 아니라 **안쪽 영역**이 스크롤될 때 칸은 움직이는데 목록은 제자리에 남는다. 그 영역의 scroll 마다 칸 `getBoundingClientRect()` 로 다시 붙이고, 칸이 영역 밖으로 나가면 가린다. 바깥 누름 닫기도 한 화면 id 에 묶지 말고 문서 단위(캡처 단계 click)로 — 안 그러면 다른 화면에서 [검색] 을 눌러도 달력이 남는다.

## 출처

- [[2026-09-09-sc-design-system]] — 팝오버 「스크롤 안 됨」 보고의 원인이 60vh 상한이었던 것, 수정 규칙과 상수 3개
- 2026-09-12-sc-meeting §2 — ax-workspace `frontend/src/Popover.tsx`(포털+fixed, 커밋 b941846)
- [[2026-10-30-internal-chat]] §2 「바텀 시트 · 드로어 높이」
- [[2026-11-11-fix]] §2 「겹쳐 띄운 것의 자리는 다시 잰다」 — DAY 채팅 길게 누르기: 다시 재는 계기 12종 · 메시지 id 로 말풍선 찾기(`app-3-report.md` · `review-app-3-report.md` W1 · `app-fix3-report.md`)
- [[2026-12-08-day-room-settings]] §2 — 방 고르기 팝오버 위로 열림: 아래 끝 붙임 · 처음 스크롤 맨 아래 · 탭 바꿀 때 다시 붙임(`qa-hb-3-report.md` 13 · §4 · §6 · `hb-fix-5-instructions.md`)
- [[2026-12-10-day-chatting]] §2 — DAY 고객 관리(해피콜) 시안: dev `day-pop` 드롭다운 · 고객 달력(`#cc-list-filters` 에만 닫기) → 시안 `happycall.js` `follow()` · 문서 click 닫기
