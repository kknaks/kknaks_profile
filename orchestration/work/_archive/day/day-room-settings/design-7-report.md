# designer 리포트 — 「구역 / 방」 사이드바 = 방 목록 + 방 상세

- 작업: `design-7-instructions.md`(정정판 — 앞의 「여백만」 지시는 이것으로 바뀜) · 2026-12-07
- 고친 파일: `design/settings-rooms-v4.html` **한 파일**(새 버전 파일 안 만듦 — 사용자 지시) · 스크린샷 `settings-rooms-v4-S12a.png`(방 고름 · 값 글자) · `-S12b.png`(룸 타입 값 눌러 고치는 중) · 비교 `settings-rooms-v4-side-compare.png`(왼쪽 = 기준판 예약 현황 패널 · 오른쪽 = 이번 패널, 같은 280 × 819)
- 같은 HTML 이라 사이드바가 보이는 나머지 v4 장면 png(S1 ~ S11e)도 다시 떴다(옛 편집 칸이 찍힌 채로 남지 않게). 파일 이름은 그대로.
- 룸 설정 탭 · 룸 타입 · 도면 · 다른 장면 동작은 손대지 않았다.

## 배치(「구역 / 방」 탭 안)

| 자리 | 마크업 · 클래스(기준판 그대로) | 예약 현황의 같은 자리 |
|---|---|---|
| 위 흰 영역 = 방 목록 | `section.day-res-notice` 안에 기존 방 순서 목록(번호 · 이름 · 손잡이로 끌어서 순서) | 공지(`section.day-res-notice`) |
| 아래 회색 영역 = 방 상세 | `section.day-res-req` > `h3.day-res-req__title`「방 상세」 > `div.day-res-req__list` > `div.day-rq-card` | 예약 요청(`section.day-res-req` · 「예약 요청 7」 · 카드 목록) |
| 상세 줄 | 예약 상세 창의 `day-res-dt__rows` > `day-res-dt__kv`(`__k` 항목 · `__v` 값) — 이름 · 구역 · 룸 타입(+ 규칙 요약 `day-res-dt__off`) · 가로 · 세로 | 예약 상세 「연락처 · 예약 일시 …」 줄 |
| 값 누르기 → 고치기 | 값 = `button.day-res-dt__val`(예약 상세 「의사 지정」 값 버튼과 같은 것 · 마우스 올리면 바탕). 누르면 그 줄만 입력(`day-res-bk__input`) · 고르기(`day-combo`)로 바뀌고 아래 `day-res-dt__foot-s` 에 취소(`ms-btn day-btn--filled-gray ms-btn--s`) · 저장(`ms-btn ms-btn--primary ms-btn--s`) | 예약 상세 「의사 지정」 · 「동행」 바꾸기 |
| 안 골랐을 때 | `day-empty day-empty--compact` > `p.day-empty__title` | — |

- 회색 바탕 · 위 선 · 여백(8 12 16) · 제목 글자(14px · 600)는 전부 `day-res-req` · `day-res-req__title` 값 그대로. 위 / 아래 나눔도 예약 현황처럼 반반(`flex: 1 1 0` 둘) — 비교 그림에서 두 패널의 경계선이 같은 높이(426px)다.
- **손으로 준 여백 걷어 냄**: 앞 판의 방 편집 칸(`#rb-redit` · 「rb-set」 gap 16 · padding 8 16 16 · h2 기본 여백)을 없앴고, 목록(`.rb-order-list`)의 padding 도 뺐다(바깥 `day-res-notice` 값을 쓴다). 새로 더한 여백 값은 0.
- 한 번에 한 줄만 고친다. 다른 값을 누르면 앞 줄은 닫힌다(저장 안 한 값 버림). Enter = 저장 · Esc = 취소.
- 저장 때 막힘: 이름 빈칸 → 이름 칸 빨간 테 / 가로 · 세로가 이웃과 겹치거나 모눈 밖 → 그 칸 빨간 테(저장 안 됨).
- 「방 추가」 → 빈 칸에 방 · 방 상세의 이름 줄이 곧바로 고치는 중(커서). 취소하면 방이 없어진다.

### 검증

| 항목 | 결과 |
|---|---|
| headless Chrome 1440 × 900 · v4 장면 25개 다시 | JS 예외 0 · 외부 요청 0 · 새 색 0 · `style=""` 0 |
| 값 눌러 고치기(CDP 마우스 · 입력) | 안 고름 = 「방을 고르세요」 / A-룸4 누름 → 상세 [이름 A-룸4 · 구역 4층 · 룸 타입 선택 안 됨 · 가로 1칸 · 세로 1칸] / 이름 비우고 저장 → 빨간 테 · 「A-룸4 VIP」 저장 / 룸 타입 → 시술실 저장 → 도면 칸 「시술실 · 정원 1명」 / 가로 3(이웃과 겹침) → 막힘 · 2 → `span 2` / 방 추가 → 이름 칸 커서 · 31개 → 취소 → 30개 · 빈 상태 |
| 목록 끌기 · 도면 끌기 재시험 | 목록 순서(B-룸11 맨 위) · 목록 ↔ 도면 선택 · 겹침 되돌림 · 이동 · 미사용 탭 · 칩 놓기 통과 |
| git status | `orchestration/work/day-room-board/` 미추적 안에서만 바뀜. 새 버전 파일 0 |

## 쓴 클래스

기준판: `day-res-notice` · `day-res-req` · `day-res-req__title` · `day-res-req__list` · `day-rq-card` · `day-res-dt__rows` · `day-res-dt__kv` · `day-res-dt__k` · `day-res-dt__v` · `day-res-dt__val` · `day-res-dt__off` · `day-res-dt__foot-s` · `day-res-bk__input` · `day-combo`(+ `__trigger` · `__list` · `__opt`) · `ms-btn` · `day-btn--filled-gray` · `ms-btn--primary` · `ms-btn--s` · `day-empty` · `day-empty--compact` · `day-empty__title`.
새 클래스: 없음(앞 판의 `.rb-redit` 는 지움 · `.rb-order-list` 에서 padding 만 뺌).

## 지은 문구

| 문구 | 자리 |
|---|---|
| 방 상세 | 아래 영역 제목(사용자 말) |
| 이름 · 구역 · 룸 타입 · 가로 · 세로 | 상세 항목 이름 |
| N칸 | 가로 · 세로 값 |
| 이름 없음 | 이름이 빈 방의 값(흐린 글자) |
| 선택 안 됨 | 룸 타입이 없는 방의 값 |
| 방을 고르세요 | 방을 안 골랐을 때(앞 판 문구 다시 씀) |

## 질문

1. **구역은 글자만**(누를 수 없음) — 방을 다른 구역으로 옮기는 것은 앞 판부터 KOS 쓰기 근거가 없어 안 그렸다. 고칠 수 있게 할지.
2. **위 · 아래 반반** — 예약 현황처럼 나눠 방 목록이 13줄쯤 보이고 나머지는 스크롤. 방 상세는 내용이 짧아 아래가 비어 보인다. 상세 영역을 내용만큼만 줄일지.
3. **가로 · 세로를 한 줄(「1 × 1칸」)로 합칠지** — 지금은 지시대로 두 줄.
4. **상세 카드(`day-rq-card`)를 예약 요청 카드 모양 그대로 썼다** — 카드 없이 회색 바탕 위에 줄만 둘지.
