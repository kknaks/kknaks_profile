# 고객 카드 3벌 확정 — frontend 결과 보고

## 상태: done (hb-fix-1 미커밋 위 · 스택 안 건드림 · 커밋 없음 · 템플릿 변경 = 11240 재시작 필요)

## 수행
| 카드 | 한 것 |
|---|---|
| ① 방 상세 고객 카드 | 1줄 이름(볼드) \| 국적(회색) · 오른쪽 [수납 필요][상태] n분 / 2줄 영문 성명 / **방 줄 없음** / 구분선 · 상담 · 금액 3줄 — `inhouse_card(..., filtered=false, room_line=false)` |
| ② 방 칸 고객 블록 | hb-fix-1 그대로(바꾸지 않음) |
| ③ 고객 탭 = 예약 현황 원내 현황 카드 | 1줄 이름 \| 국적 · 오른쪽 배지 / 2줄 영문 성명 / 3줄 방(접수 = 예약 일시 / 방 · 국적은 1줄로 가서 뺌) / 구분선 · 상담 · 금액 |

- **① · ③ = 같은 조각 하나**(`partials/reservations_parts.html` `inhouse_card`) — 다른 것은 인자 `room_line` 하나(복사 없음). 이름 옆 회색 글자 = 국적(전: 영문 성명) · 영문 성명은 둘째 줄 `day-res-in-card__full`(시안 `hb-j__full` 값 그대로) · 영문 성명이 이름과 같으면 빼는 규칙은 그대로.
- 파일: `templates/partials/reservations_parts.html` · `partials/hospital_board_detail.html`(`room_line=false`) · `styles/app.css` → `day.css`.

## 검증
| 명령 | 결과 |
|---|---|
| pytest 원내 현황 화면 · 예약 현황 화면 · 원내 현황 카드 · web_rules · screen_copy · role_structure | 66 passed(카드 단언 갱신 — ③ 1줄 국적 · 2줄 영문 · 3줄 방만 / ① 같은 조각 · 방 줄 없음 · 칩 거름 칸 없음 · 상담 줄) |
| 예약 현황 고정본 `fixtures/reservations-{page,fragment}.html` | 재생성 |
| node 전부 | 200 pass(`res-inhouse.test.mjs` 가 이름 글자를 이름 노드만 읽게 — 국적이 이름 옆 span 으로 들어와서) |
| stylelint · prettier · eslint · css build --check | 통과 |
| 렌더(가짜 데이터 · 헤드리스) | `qa-shots/fe-hbfix2-detail-card.png`(①) · `fe-hbfix2-tab-card.png`(③) — 시안 #three 열과 같은 모양 |

## 시안과 다른 곳
- 없음. 예약 일시 글자 꼴(`2026-11-23 (월) 10:00` vs 시안 `2026.12.07 (월) 14:30`)은 서버 `reserved_label` 그대로(이번 범위 밖 · 바꾸지 않음).
