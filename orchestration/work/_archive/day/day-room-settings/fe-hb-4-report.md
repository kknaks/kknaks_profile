# day-room-board v6 frontend — 설정 「시술실 관리」 CAD 캔버스 · 비활성 방 패널 · 가장자리 끌기 · 비활성 스위치 결과 보고

- 시안(통과) `settings-rooms-v4.html` #S13 ~ #S16b + `design-56-report.md`(보정 1 · 2) · backend 계약 `be-hb-4-report.md` §3 · 스펙 PR #980 `39ac38ea`
- 스택(11240) 안 건드림 · backend 파일 안 고침 · 커밋 없음

## 상태: done

## 수행 — 파일
| 파일 | 무엇 |
|---|---|
| `templates/partials/room_settings_board.html` | 「도면에 놓지 않은 방」 줄 → **「비활성 방」 패널**(늘 보임 · `day-res-req__title` + 개수 · 칩 = `ms-chip` · 누르면 그 방 상세) + **캔버스**(`day-rs-canvas` > `day-rs-world` > 구역 패널 `day-rs-zonep`(가장자리 손잡이 4) > 모눈) + 구석 [−][+][맞춤](아이콘 단추 · aria-label 축소 · 확대 · 맞춤) |
| `templates/partials/room_settings_side.html` | 방 상세 「고객 정원 · 크기」 아래 **「비활성」 한 줄 + 스위치**(`button.day-switch role=switch aria-checked` + 숨은 칸 `inactive`) — 있는 방만(새 방 없음) |
| `templates/partials/room_settings_dialogs.html` | 끌기 쓰기 form 2 더함: `deactivate`(POST `/settings/rooms/deactivate`) · `edge`(POST `/settings/rooms/zones/{id}/edge`) |
| `templates/icons.html` | `zoom-out` · `zoom-in` · `zoom-fit`(시안 path 그대로) |
| `routers/room_settings.py` | `POST /deactivate`(→ `deactivate_room`) · `POST /zones/{zone_id}/edge`(edge ∈ 4 · delta → `resize_zone_edge`) · 방 상세 저장에 `inactive=`(칸 없으면 None = 그대로) — 계약 §3 그대로 |
| `static/day.js` 시술실 관리 IIFE | 캔버스: 월드 칸 120 × 84 · `translate · scale` · **휠 / 핀치 = 커서 기준 줌 25 ~ 200%** · [−][+](×1.25 / 0.8) · [맞춤] · **빈 곳 · 빈 칸 · 스페이스 + 끌기 = 팬** · 처음 = 맞춤 · 같은 구역을 다시 받아도(저장 뒤 조각) 보는 자리 유지 · 구역이 바뀌면 맞춤 · **배율 단계**(칸 화면 높이 56 미만 = 이름만). 끌기: 칸 계산 배율 반영 · **가장자리 끌기** 한 칸씩 · 왼쪽 · 위는 방 좌표 같이(화면에서 제자리) · 줄이는 쪽 방 걸림 = 패널 · 방 빨간 테 · 놓아도 그대로 · 상한 30 · 놓는 순간 저장 · **도면 방 → 패널 = 비활성**(패널 강조) · 칩 → 도면 = 활성(지금 place) · **커서 고스트**(body 고정 · 칸 모양 · 패널 위면 칩) · 놓기 · Esc 지움 · 스위치 누르면 [저장] 켜짐. 모든 도면 끌기 저장 = 상세 초안이 있으면 버리기 확인(W1 규칙 그대로) |
| `styles/app.css` → `day.css` | 시안 `rb-*`(canvas · world · zonep · edge · zoom · inactive · lod · ghost · switch-row) → `day-rs-*` · **`day-switch`**(레포 공용 부품 이름 · 기존 토큰만 — 36 × 20 · primary / gray-300 · 150ms · focus-visible) · 옛 `day-rs-tray` 지움 |
| 시험 | `test_room_settings_screen.py`(패널 · 캔버스 마크업 · 스위치 · 새 경로 2 · `inactive` 전달 · 잘못된 edge 400) · `room-settings.test.mjs`(칸 계산 배율 · 가장자리 규칙 늘림 / 막힘 / 1 ~ 30 · 맞춤 · 커서 줌 · 25 ~ 200%) · 문구 근거(비활성 방 · 축소 · 확대 · 맞춤) |

board_hidden: 화면 코드에 없음(0건). 원내 현황 도면 그대로(줌 없음).

## 검증
| 명령 | 결과 |
|---|---|
| pytest `-m "not infra"` web + architecture | **754 passed** |
| node `tests/*.test.mjs` | **199 pass** |
| eslint · stylelint · prettier --check · `build.mjs --check` · `check_structure` · taut | 통과 · Taut diagnostics 0 |
| 실제 마우스 · 휠(헤드리스 · 가짜 데이터 렌더 · 서버 없음) | 맞춤 84% → 휠 6번 25%(이름만) → [맞춤] 복귀 · 빈 곳 끌기 팬 · 오른쪽 가장자리 +2 = 미리보기 10열 · 새 빈 칸 18 · 저장 값 `edge right +2` · 왼쪽 줄이기 = 막힘(패널 · 1열 방 빨간 테) · 놓으면 8열 그대로 · 방 → 패널 = 패널 `is-drop` · 고스트 칸 → 칩 · 저장 값 `deactivate` · 놓은 뒤 고스트 사라짐 · 스위치 = 켜짐 · `inactive=1` · [저장] 켜짐 · 페이지 오류 0. 캡처 `qa-shots/fe-hb4-{fit,edge,edge-bad,panel,switch}.png` |

**pending**: 실 DB · 실서버(11240) 확인 = QA(라우터 · 템플릿 변경이라 재시작 필요).

## 시안과 다른 곳
| 곳 | 한 것 | 이유 |
|---|---|---|
| 스위치 이름 | `rb-switch` → `day-switch`(공용) | 지시(레포 부품 · day- 접두) |
| 새 방(저장 전) 상세 | 「비활성」 줄 없음 | 새 방은 서버에 없음 · `create_room` 에 비활성 인자 없음 |
| 가장자리 · 방 → 패널 저장 | 상세에 저장 안 한 값이 있으면 버리기 확인 뒤 | 앞 판 W1 규칙(도면 끌기 저장 모두 같음) |
| 보는 자리 | 저장 뒤 조각을 다시 받아도 유지(같은 구역) · 왼쪽 / 위 늘림 뒤엔 방이 화면에서 제자리가 되게 밀어 둠 | 시안 동작을 서버 다시 그리기와 맞춤 |
