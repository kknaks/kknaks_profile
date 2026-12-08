# close-1 결과 보고 — day-room-settings + day-staff-schedule 회고 · 개념

## 상태: done (커밋 · push 없음 — 코디 몫)

## 만든 파일

| 파일 | 무엇 |
|---|---|
| `para/projects/company/day/log/2026-12-08-day-room-settings.md` | 회고 원장. §2 8항목(비활성 방 · CAD 캔버스 · 관리실 되돌림 · 쓰기 큐 B2 · 사이드만 교체 W1 ~ W3 · 카드 3벌 표면 × 상태 · 팝오버 위로 열림 · reload + SSE 멈춤) · §3 개념 뒤집힘 · 워커 멈춤(be-hb-3) · Delivery v2 승인 질문 · KOS 5대 한도 · §7 열린 것 전수 |
| `para/projects/company/day/log/2026-12-08-day-staff-schedule.md` | 회고 원장(짧게). 결과 = 시안 v1 · 미구현 · §7 = 기획과 부딪치는 4곳 + HANDOFF 열린 것 전부(실명 없음) |
| `orchestration/work/day-room-settings/SUMMARY.md` | 회고 원장 포인터(day-room-hold-stg 꼴) |
| `orchestration/work/day-staff-schedule/SUMMARY.md` | 회고 원장 포인터 |
| `para/areas/concept/design/surface-state-matrix.md` | 새 개념 — 표면 × 상태 표(고객 카드 3곳) |
| `para/areas/concept/design/zoomable-canvas-editor.md` | 새 개념 — 화면 맞춤 → 줌 · 팬 캔버스 |

## 고친 파일(개념 보강 · `up:` + 본문 절 + 출처 `[[2026-12-08-day-room-settings]]`)

| 개념 | 더한 것 |
|---|---|
| `db/derived-predicate` | 「숨김 칸 대신 안 놓임」 — board_hidden → `grid_x` NULL · `assignable_room()` 한 식 · 배포 직후 전부 비활성 대가. 출처 절 새로 만듦(기존 출처 task-improve 도 링크로) |
| `back/external-write-queue` | 「확인됐는데 1분 뒤 되돌아감 — 동기화가 다시 계산하는 재료까지 옮긴다」 · 섞인 저장 · create 2xx + reorder 실패 = confirmed |
| `front/server-rendered-fragments` | 「일부만 다시 그리면 생기는 구멍」 — 링크 탭 굳힘(W3) · 거름 판 카드 남음(W1) · 글자 ≠ 포커스(W2 · 다름 1) |
| `cs/server-sent-events` | 「개발 서버 reload 와 열린 SSE」 — 멈춤 · 운영 규칙 |
| `front/viewport-aware-overlay` | 경계와 오해에 「위로 열면 기준이 아래 끝」 — 붙임 · 처음 스크롤 · 다시 붙임 |
| `para/areas/area.md` §3.4 | 548 surface-state-matrix · 549 zoomable-canvas-editor 등재 · external-write-queue · derived-predicate 행 내용 한 구절씩 |

회고 §2 각 항목에 위 개념 `[[ ]]` 역링크를 달았다.

## 코디 확인 부탁

- 회고 맨 끝 `work-links` 블록은 넣지 않았다(아카이브 · `sync-work-links.py` 가 만듦).
- day-staff-schedule 은 개념 새로 만들지 않음(시안 단계 · 키보드 상태표는 시안 리포트로 충분하다고 봄).
- 워커 멈춤 = be-hb-3(board_hidden · 보고 파일 없음)으로 적었다. 다른 워커 멈춤을 뜻하셨다면 §3 한 줄 고쳐 주세요.
- `orchestration/work/day-staff-schedule/plan-design-compare.md` 는 원래 미추적 — 손대지 않음.
