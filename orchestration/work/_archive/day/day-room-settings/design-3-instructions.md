# [designer] 설정 「구역 · 방」 도면 시안 v1

너는 day `designer` 워커다. 맥락 = 이 파일 + 같은 폴더 `day-room-board-design-brief.md` §7(금지) · §9(완료 보고 — subject 「designer 완료: 설정 구역 · 방 도면 시안 v1」) + `_RESUME.md` §2 결정 표 + `survey-room-db-report.md`(방 · 구역 DB 조사).

## 기준 — 우리 DAY 디자인
`/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/reference/2026-12-03-day-design/` — README 먼저.
- **출발 화면 = 설정 시안 re1 `pages/settings/settings-rooms.html`**(+ `-edit` · `-zone` · `-kos` · 같은 폴더 README · `_check/settings/settings-rooms*.png`). 셸 · 설정 탭 · 머리 · 버튼 · 모달은 이것 그대로.
- 에셋은 기준판 `assets/` 를 상대경로로 링크(복사 · 수정 금지). 새 색 · 새 토큰 0. 레이아웃용 새 클래스만 `<style>` 한 블록 + 리포트에 목록.
- 원내 현황 v2(`design/hospital-board-v2.html`)의 판 · 방 칸 모양을 참고해 같은 부품으로 — 나중에 원내 현황이 이 도면을 그대로 보여 준다.

## 결정(사용자 2026-12-07)
- DB(zone · room)가 정본. 방 정보 = 이름 · 순서 · **도면 위 위치 · 크기**(room 에 칸 추가 — 이번엔 화면만).
- **구역(층) 추가 → 빈 도면** 하나. **방 추가 → 기본 크기 방**이 도면에 들어간다. 자리 옮기기 · 크기 바꾸기.
- **복도는 따로 없다** — 방 사이를 띄우면 그게 복도.
- 고친 이름 · 순서 · 구역 · 추가 · 삭제는 KOS 에도 쓴다(화면엔 영향 없음 — 문구 만들지 마라).

## 코디 기본값(리포트에서 바꿀 근거 있으면 질문으로)
- 도면 = 구역마다 격자. 열 수는 구역마다(기본 8). 행은 놓은 만큼.
- 크기 = 가로 · 세로 **칸 수 정수**. 기본 1×1. 트윈(2인)은 2×1 예시로.
- 한 칸 높이 = 나중에 원내 현황에서 고객 한 줄 + 상태 배지 한 줄 + 직원 두 줄이 들어갈 만큼.
- 방 순서 = 숫자 칸 따로(위치로 자동 매기지 않음) · **구역 안 순서**.
- 구역 = 도면 하나. 「미사용」도 그냥 구역 하나(자기 도면) — 이름으로 특별 취급하지 않는다(KOS 가 덮는 이름).
- 도면 칸 = room 만. 데스크 · 접수대기실 같은 방 아닌 칸은 **이번에 그리지 않는다.**

## 장면 — 전부 한 파일에서 열려야 한다(시연 막대 · 상태 전환)
| # | 장면 |
|---|---|
| S1 | 4층 도면에 방 28개 배치(이름 = 기준판 `data/natural/room.json` 4층 이름 · 배치는 `design/floorplan-ref.png` 처럼 · 트윈은 2×1) |
| S2 | 「미사용」 구역 — 방 13개가 **아직 도면에 안 놓인** 상태(놓지 않은 방이 어디에 어떻게 보이는지 네가 그리고 리포트에) |
| S3 | 구역 추가 직후 — 빈 도면 |
| S4 | 방 추가 — 기본 크기 방이 빈 칸에 들어감 · 선택됨 |
| S5 | 방 선택 → 수정(re1 방 수정 모달의 이름 · 순서 · 구역 + 크기 가로 · 세로) · 삭제 |
| S6 | 방 옮기기(끌기) · 크기 바꾸기 — 정적이면 전 · 후 두 장면으로 |
| S7 | 겹치는 자리에 놓으려 할 때 — 막힘 표시 |

## allowed_paths
- `orchestration/work/day-room-board/design/settings-rooms-v1.html` · `design/settings-rooms-v1-*.png` · `orchestration/work/day-room-board/design-3-report.md`
- 그 밖 수정 금지 · 커밋 · push 금지.

## 검증 · 리포트
headless Chrome 1440 로 장면별 스크린샷 · re1 `_check/settings/settings-rooms.png` 과 셸 · 글꼴 · 색 같음 · 새 색 0 · JS 오류 0 · git status 에 allowed_paths 만.
리포트: ① 장면 표(여는 법 · 스크린샷) ② 기준판에서 가져온 부품 · 클래스 ③ 새 클래스 ④ 지은 문구 표 ⑤ 기본값으로 그린 곳 · 질문.
