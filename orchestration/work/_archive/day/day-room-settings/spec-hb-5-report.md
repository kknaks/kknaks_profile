# spec-hb-5 결과 보고 — 설정 도면 (화면에 맞춤 → 캔버스 줌 · 팬) · #335 v6

## 상태: done — 승인 receipt 만 남음 (코디)

## 스펙 (PR mediness#980 · 머지 안 함 · lint --strict products/day ERROR 0)
- `5a64df3c` 010 개정 ③ 보충 「화면에 맞춤」 (지시 1) — **사용자 정정 (최우선) 으로 취소**
- `39ac38ea` 010 개정 ④ — **설정 도면 = 캔버스 + 줌 · 팬** (S10e):
  - 무한 배경 캔버스 위에 구역 패널 하나를 둔다.
  - 줌 = 휠 · ctrl/⌘ + 휠 · 핀치 · 구석 [−] [+] [맞춤] · 팬 = 빈 캔버스 끌기 · 스페이스 + 끌기
  - 줌아웃 = 네 가장자리 손잡이로 칸 수 (S10d) · 줌인 = 방 끌기 · 크기 · 칸 글자 (배율별 단계)
  - 처음 = [맞춤] · 배율 · 위치는 저장 안 함
  - 「비활성 방」 패널 · 사이드 = 캔버스 밖 고정
  - 원내 현황 도면은 그대로다.
  - ③ 보충 줄 · S10e (화면에 맞춤) 행은 취소선 · OQ-RS-25 상한 30 × 30 은 유지 (근거 문구만 고침)
  - OQ-RS-26 (줌 단추 글자 = 기준판 · 없으면 아이콘 · 오른쪽 아래) · OQ-RS-27 (25 ~ 200% · 휠 10% · 칸 글자 = 들어가는 줄까지 이름 → 타입 → 정원)
- 원내 현황 도면 수치: 지시는 「칸 폭 128 ~ 240 · 줄 80 ~ 180」 이지만 011 에는 「하한 128 · 방 줄 180 · 빈 줄 16」 (시안) 만 있다. 011 은 건드리지 않았다. 다른 값이 맞으면 알려 달라.

## Delivery #335
| 판 | 무엇 | plan_digest | 쓰지 말 것 |
|---|---|---|---|
| v4 | 비활성 방 · 가장자리 끌기 · 화면에 맞춤 | sha256:038158cf… | ✗ (정정 전) |
| v5 | 화면에 맞춤 → 캔버스 줌 · 팬 | sha256:5b34c931… | ✗ (WP-9 제목 글자 「화면에 맞춤」 남음) |
| **v6 (최종)** | v5 + WP-9 제목 바로잡음 | **sha256:c203008f3b9a416ac3930d505f1cc8618977c0ca101b02e8eba58f7d06f27a20** | — |

- 계약 원천 = #980 `39ac38ea` · baseline origin/main `b87a2e6a` (pending) · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- WP-9 = 비활성 방 (grid_x NULL · assignable_room = 놓임 · 패널 · 토글) + 가장자리 끌기 + 캔버스 줌 · 팬 + 구역 상한 30 × 30 · migration 없음 (board_hidden · 0043 빠짐) · A13 같게 · WP-10 · WP-0 ~ 8 그대로
- review_surface 에 「배포 직후 모든 방 비활성 → 명동점 마감 뒤 배포 · 방 배치」를 적었다.
- json: `delivery/room-settings-{request,plan,apply}-v4/v5/v6.json`
- **다음:** 코디가 `delivery/plan-approval-receipt-v6.json` (위 v6 digest) 을 쓰면 planner 가 `--apply --plan-approval-receipt` 를 실행한다.
