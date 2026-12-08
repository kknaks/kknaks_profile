# frontend 3차 — QA 화면 관찰 2건

`qa-1-report.md` §3 관찰 4 · 2:
1. 타입 상세(혼합 · 직무 15개)가 회색 상세 영역을 넘쳐 「내원 상태」 칩(귀가 완료 등)이 잘림(`qa-shots/E7-07-mixed-saved-two-rows.png`). 아래 상세 영역이 내용만큼 스크롤되게(예약 현황 오른쪽 패널 아래 회색 영역과 같은 방식 · 기준판 부품 그대로 · 새 문구 없음). 방 상세도 같은 껍데기면 같이.
2. 구역 탭 4개일 때 「QA구역-1207 2」가 두 줄로 꺾임(`qa-shots/E8-00-4F-typed-rooms.png`). 기준판 세그먼트 탭 규칙대로 한 줄 유지(넘치면 말줄임 또는 가로 스크롤 — 기준판에 있는 쪽).
스택(11240) 은 떠 있다 — 건드리지 말고 브라우저로 렌더 확인만(로그인 = `~/.config/day/dev-login.local.json` · 끝나면 DAY 로그아웃). 전후 캡처를 `qa-shots/fe3-*.png` 로. 관련 시험 · stylelint · CSS 빌드만. 리포트 `fe-3-report.md` · 보고는 처음 브리프 §9 두 명령(subject 「frontend 3차 완료: QA 관찰」).
