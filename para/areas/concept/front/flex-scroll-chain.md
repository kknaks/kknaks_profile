---
type: concept
id: flex-scroll-chain
title: flex 스크롤 사슬 (Flex Scroll Chain)
aliases:
  - flex 스크롤 사슬
  - min-height 0
  - 스크롤 안 됨
  - 안쪽 목록 스크롤
  - overflow auto 가 안 먹음
up:
  - 2026-12-12-day-happycall-schedule
tags:
  - 프론트
  - CSS
  - 레이아웃
---

# flex 스크롤 사슬 (Flex Scroll Chain)

**세로 flex 판 안쪽 목록이 스스로 스크롤하려면, 판에서 목록까지 사이에 있는 모든 상자가 「남은 높이를 받되 내용보다 작아질 수 있어야」 한다.** 한 칸이라도 빠지면 그 칸이 내용만큼 늘어나고, 안쪽의 `overflow: auto` 는 넘칠 일이 없어 스크롤이 생기지 않는다.

## 왜 끊기나

flex 아이템의 기본 `min-height` 는 `auto` — 「내용보다 작아지지 않는다」. 그래서

```
패널 (display:flex; flex-direction:column; min-height:0)   ← 높이 고정
  └ 감싸개 <div>                                            ← flex:1 도 min-height:0 도 없음 → 내용만큼 늘어남
      └ 목록 (flex:1; min-height:0; overflow-y:auto)         ← 부모가 안 막으니 넘치지 않음
```

목록 자신에게 `overflow-y: auto` 와 `min-height: 0` 을 줘도 소용이 없다. 높이를 막아 주는 것은 **부모 사슬**이다.

## 이은다

사이의 모든 상자에 같은 세 줄:

```css
display: flex; flex-direction: column;   /* 안쪽에 flex:1 을 넘겨줄 수 있게 */
flex: 1;                                  /* 남은 높이를 받는다 */
min-height: 0;                            /* 내용보다 작아질 수 있다 */
```

## 끼운 감싸개가 잘 끊는다 (DAY 2026-12-12)

예약 현황 오른쪽 「직원 현황」 탭이 직원이 많으면 스크롤되지 않았다. 탭 패널과 목록(`.day-res-in`)의 CSS 는 원내 현황 화면에서 이미 잘 돌던 것이었다. 다른 점은 **JS 가 다른 화면 조각을 끼우려고 둔 빈 `<div data-day-res-staff>`** 하나 — 원내 현황엔 없는 상자라 사슬 규칙이 걸려 있지 않았다. 그 상자에 세 줄을 더하자 끝났다(헤드리스 실측 scrollTop 0 → 400).

- 조각을 다른 화면에서 떼어 와 끼우는 구조(`hx-select` · `innerHTML` 로 남의 조각 넣기)는 **원래 화면에 없던 감싸개**를 하나 만든다. 붙일 때 그 감싸개를 사슬에 넣었는지부터 본다.
- 찾는 법: 개발자 도구에서 목록부터 위로 올라가며 각 상자의 계산된 높이가 패널 높이를 넘는 첫 상자를 찾는다.

## 출처

- CENTURION_DAY#375 · `backend/day/styles/res-board.css` `.day-res-side [data-day-res-staff]`
- 작업 회고 [[2026-12-12-day-happycall-schedule]]
