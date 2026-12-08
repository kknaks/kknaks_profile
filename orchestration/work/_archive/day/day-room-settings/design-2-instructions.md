# [designer] 원내 현황 시안 v2 — **DAY 기준판 디자인으로 다시**

너는 day `designer` 워커다. 맥락은 이 파일 + `day-room-board-design-brief.md`(같은 폴더 · §1 기획 · §7 금지 · §9 완료 보고 그대로) + `design-1-report.md`(v1 결과)가 전부다.

## 왜 다시
v1 은 Ceramique 캔버스(옛 디자인)를 복사해 그렸다 — **틀렸다.** 기준은 우리 DAY 디자인이다:
`/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/reference/2026-12-03-day-design/` (main 7af1621e · dev d3a54894 실제 템플릿 · CSS · JS 로 뜬 정적 화면 85장). README 먼저 읽어라.

## 무엇을
- **캔버스는 이번에 쓰지 않는다**(Artifact publish 금지). 기준판처럼 **로컬 정적 HTML 한 장**:
  `orchestration/work/day-room-board/design/hospital-board-v2.html`
- 틀 = `pages/status/reservation-board/reservations.html` 과 **같은 셸**(왼쪽 레일 · 위 현황 탭 · 머리). 헤더 탭 「원내 현황」을 현재로. 에셋은 `../../../reference/2026-12-03-day-design/assets/` 상대경로로 그대로 링크(`medikit.css` · `day.css` · Pretendard). **복사 · 수정 금지.**
- 가운데 = `design/floorplan-ref.png` 평면도(배치 · 방 이름 · 복도 2줄 그대로). 방 칸 내용은 v1 과 같은 계약(brief §3 2 ~ 6 — 고객 · 내원 상태 · 단계 경과 · 직원 · 오래 기다린 고객 수).
- **모양은 기준판 부품 · 클래스만**: 내원 상태 배지는 예약 현황 / 시술 현황 화면이 쓰는 상태 배지 클래스 · 색 그대로(시술 현황 `pages/status/procedure-board/` 카드도 참고). 새 색 · 새 토큰 0. 꼭 필요한 레이아웃용 새 클래스는 `<style>` 한 블록에 모으고 전부 리포트에.
- 오른쪽 사이드 = 예약 현황 오른쪽 패널과 같은 폭 · 같은 껍데기의 **빈 패널**(내용 없음).
- 이름은 가짜 한국어만. 상태 이름은 기획 값 그대로.

## 방 이름 — 참고
기준판 `data/natural/room.json` 의 dev 방 이름(KOS)은 `A-룸1~9 · B-룸11~16 · A/B-트윈 · A-시술실1~3 · A-회복실1~3 · A-레이저실` 로 평면도 이름(관리실 01 ~ 16 · 2인관리실 · 수면시술실 …)과 다르다. **이번 판은 평면도 이름 그대로** 그리고, 둘의 대응 표(맞는 것 · 안 맞는 것)를 리포트 질문에 올려라. 추측으로 바꾸지 마라.

## allowed_paths
- `orchestration/work/day-room-board/design/hospital-board-v2.html` · `design/room-v2-*.png`
- `orchestration/work/day-room-board/design-2-report.md`
- v1 파일 · `reference/` · 캔버스 · 그 밖 전부 수정 금지. 커밋 · push 금지.

## 검증
headless Chrome 로 1440 스크린샷(`room-v2-1440.png`) · **예약 현황 `_check/reservations.png` 와 나란히 봐서 셸 · 글꼴 · 색이 같은지** 확인 · 새 색 0 · JS 오류 0 · git status 에 allowed_paths 만.

리포트: ① 파일 · 스크린샷 ② 기준판에서 가져온 부품 · 클래스 목록 ③ 새 클래스 ④ 지은 문구 ⑤ 방 이름 대응 표 · 질문.

완료 보고는 brief §9 그대로(subject 「designer 완료: 원내 현황 시안 v2(DAY 기준판)」).
