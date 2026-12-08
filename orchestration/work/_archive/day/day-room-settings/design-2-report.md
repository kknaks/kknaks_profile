# day-room-board 시안 결과 보고 — 원내 현황 v2(DAY 기준판 셸 · 평면도만)

## 상태: done

범위는 코디 정정(`design-2b-instructions.md`)대로 **평면도만**이다. 방 이름만 있는 빈 방, 머리는 「원내 현황」 제목만, 오른쪽은 빈 패널이다. 고객 · 내원 상태 · 단계 경과 · 직원 · 범례 · 오래 기다린 고객 수 · 가짜 데이터는 넣지 않았다. 캔버스는 쓰지 않았다(Artifact publish 0).

## ① 파일 · 스크린샷

| 파일 | 내용 |
|---|---|
| `orchestration/work/day-room-board/design/hospital-board-v2.html` | 로컬 정적 HTML 한 장 |
| `orchestration/work/day-room-board/design/room-v2-1440.png` | 1440×900. 예약 현황 `_check/reservations.png` 과 같은 창 크기 |
| `orchestration/work/day-room-board/design/room-v2-1440-full.png` | 1440×1000. 평면도 맨 아랫줄까지 다 보인다 |

![room-v2-1440](design/room-v2-1440.png)

- 에셋 링크: `../../../../reference/2026-12-03-day-design/assets/`(medikit.css · day.css · htmx · htmx-ext-sse · medikit.js · day.js · static-dialogs.js). 복사 · 수정은 하지 않았다. Pretendard 는 day.css 가 부른다.
  - ⚠ 지시서에 적힌 `../../../reference/…` 는 `design/` 폴더에서 한 단계 모자라다. `design → day-room-board → work → orchestration → 루트` 라서 `../` 가 네 번 필요하고, 그렇게 고쳐 링크했다.
- 셸은 `pages/status/reservation-board/reservations.html` 의 1~36줄(레일 · 머리 · 현황 탭)을 그대로 가져왔다. 바꾼 곳은 다음뿐이다.
  - 경로
  - `<title>원내 현황 · DAY</title>`
  - 헤더 탭: 「예약 현황」은 링크로 두고, 「원내 현황」에 `aria-current="page"`
  - 레일 · 탭 링크는 기준판 화면으로 이어 두었다

## ② 기준판에서 가져온 부품 · 클래스

| 자리 | 클래스 | 출처 |
|---|---|---|
| 앱 틀 · 레일 | `day-app` · `day-rail` · `day-rail__item` · `day-ic` · `ms-progress` | 예약 현황 셸 그대로 |
| 머리 | `day-main` · `day-header` · `day-hospital` · `day-tabs` · `day-tab` · `day-header__tools` · `day-header__who` · `day-opt__job` · `ms-btn ms-btn--gray ms-btn--ss` | 예약 현황 셸 그대로 |
| 쪽 머리 | `day-page` · `day-page-head`(「원내 현황」 제목만) | 예약 · 시술 현황 |
| 본문 틀 | `day-content`(위 테두리) · `day-board`(회색 판 바탕 `--day-surface-board` · 스크롤) | 시술 현황 |
| 방 칸 | `day-card day-card--inbox`(흰 카드 · 테두리 · 그림자) · `day-card__head`(옅은 회색 머리) · `day-card__title`(방 이름 12px 500) | 시술 현황 인박스 · 방 카드 머리 |
| 오른쪽 사이드 | `aside.day-res-side`(폭 `--day-res-side-w` 280 · 왼쪽 테두리 · 흰 바탕). 내용은 없다 | 예약 현황 오른쪽 패널 껍데기 |
| 그 밖 | `#modal-root` · `day-toasts` | 예약 현황 셸 꼬리 |

## ③ 새 클래스(`<style>` 한 블록 · 레이아웃만)

| 클래스 | 하는 일 | 색 |
|---|---|---|
| `.hb-plan` | 8열 그리드. 줄 높이는 방 120px · 복도 32px이고, gap 8 · padding 10 은 `day-board__grid` 값과 같다 | 없음 |
| `.hb-room` | 방 칸 최소 높이 120px | 없음 |
| `.hb-corridor` | 복도 줄. 가로 전체 · 위아래 점선 · 가운데 「복도」 · 12px | 기존 토큰 `--ms-gray-400`(점선) · `--day-text-tertiary`(글자) |

방 위치는 칸마다 인라인 `grid-column` / `grid-row` 로 정했다. 새 색 · 새 토큰은 0이다(`<style>` 안에 `#hex` · `rgb` 없음).

## ④ 지은 문구

| 문구 | 자리 | 근거 |
|---|---|---|
| 「원내 현황」 | 쪽 머리 제목 | 기준판 헤더 탭 이름 그대로(지은 것 아님) |
| 「복도」 | 복도 줄 | `floorplan-ref.png` 그대로(지은 것 아님) |
| `aria-label="원내 현황 사이드"` | 빈 aside(화면에 안 보임) | **지음.** 사이드 내용이 정해지면 바꾼다 |

방 이름 27개는 평면도 그대로다.

## ⑤ 방 이름 대응 표 · 질문

평면도(27개)와 기준판 dev KOS 방(`data/natural/room.json`, 4층 28개 + 「미사용」 구역 13개)을 비교했다.

| 평면도 | 개수 | dev KOS(4층) 후보 | 판단 |
|---|---|---|---|
| 관리실 01 ~ 10 | 10 | A-룸1 ~ 9 (9개) | **안 맞음.** 개수가 다르다(10 대 9) |
| 관리실 11 ~ 16 | 6 | B-룸11 ~ 16 (6개) | **번호는 맞음.** 11~16 이 같다 |
| 2인관리실 01 ~ 03 | 3 | A-트윈 1-1 · 1-2 / B-트윈2-1 · 2-2 / B-트윈3-1 · 3-2 | **모양 다름.** 평면도는 2인 방 하나, KOS 는 트윈 하나를 자리 둘로 나눈다(트윈 1 · 2 · 3 = 3개라 개수는 맞을 수 있음) |
| 수면시술실 01 ~ 03 | 3 | A-시술실1 ~ 3 | 개수는 맞음. 같은 방인지는 모름 |
| 상담실 | 1 | (4층 없음) · 미사용 「상담실1 · 2」 | **안 맞음** |
| 데스크 · 접수대기실 · 인포 1 · 2 | 4 | 없음 | **안 맞음.** KOS 방이 아니다 |
| (평면도에 없음) | — | A-회복실1 ~ 3 · A-레이저실 | **평면도에 자리 없음** |

질문
1. 평면도는 어느 지점 · 어느 층인가? dev KOS 는 「KOS 데모 지점」 4층이라 다른 지점일 수 있다.
2. 기획(설정 559 · 565줄)은 「방 이름 = KOS 방 이름 그대로」다. 평면도 칸에 KOS 방을 하나씩 붙이는 대응은 누가 정하나? 지점 설정 화면에서 정하는지, 시안에서 정하는지.
3. 데스크 · 접수대기실 · 인포처럼 KOS 방이 아닌 칸을 평면도에 둘 것인가? 둔다면 고객이 그 칸에 있다는 건 무엇으로 아나?
4. 회복실 · 레이저실처럼 KOS 에는 있고 평면도에는 없는 방은 어디에 그리나?
5. 평면도 방은 27개다. v1 리포트는 28개라고 적었는데, 이미지를 세면 2 + 6 / 4 + 3 + 5 / 7 = 27 이다.

## 검증

| 항목 | 결과 |
|---|---|
| 배치 · 방 이름 · 복도 2줄 = `floorplan-ref.png` | 같음(27/27 · 복도 2) |
| 셸 · 글꼴 · 색 = 예약 현황 `_check/reservations.png` | 레일 · 머리 · 탭 · 로그아웃 · Pretendard · 오른쪽 패널 폭과 테두리가 같다. 다른 점은 헤더 현재 탭이 원내 현황인 것, 쪽 머리가 제목만인 것 |
| 새 색 | 0 |
| JS 오류 | 0. headless Chrome 콘솔 로그로 확인했고, 일부러 오류를 낸 probe 페이지에서는 같은 방법이 오류를 잡는 것도 확인했다 |
| 범위 정정 반영 | 고객 · 상태 · 직원 · 범례 · 오래 기다린 고객 수 · 가짜 데이터 0 |
| git status | 새 파일은 allowed_paths(`hospital-board-v2.html` · `room-v2-*.png` · 이 리포트)뿐. `orchestration/work/README.md` · `para/projects/company/day/work-index.md` 의 M 은 시작 전부터 있던 코디 변경이고 손대지 않았다. `day-room-board/` 폴더는 원래 미추적이다 |

## 참고 — 다음 판(내용 채울 때) 쓸 기준판 부품

내용 채우기는 이번 범위가 아니다. 조사하면서 찾은 것만 적어 둔다.

- **내원 상태 배지**: `day-res-in-card__st day-res-c--{reception|consultation-waiting|consultation|procedure-waiting|procedure|procedure-done}`. 예약 현황 사이드 「원내 현황」 탭에서 쓰는 이름이 기획 값 6개(접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행 · 귀가 대기)와 같다.
- **기준 분 넘김**: `day-badge day-badge--red day-badge--solid` 「대기 N분째」(시술 현황 인박스), 또는 kv `b.is-due`(빨강).
- **직무 색은 기준판에 없다.** 직원은 `이름 + day-opt__job`(회색 직무 글자)로만 보인다. v1 의 직무 색 점 · 직무 범례는 기준판 기준으로 둘 근거가 없다.
