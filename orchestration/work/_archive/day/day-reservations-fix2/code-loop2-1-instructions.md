# [code 2루프 1] L2 우클릭 동행 하위 메뉴 · L3 원내 현황 카드 → 표 카드로 이동

같은 터미널이면 앞 맥락 그대로. 새 터미널이면 `code-1-instructions.md` 부터(같은 폴더). 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` = **`origin/dev` `712eecd2`(#311 머지 뒤)** 로 다시 맞춤 — 그 위에서. 커밋 · push 금지. 사용자 결정 = 같은 폴더 `loop2-feedback.md` L2 · L3 행(다시 열지 마라).

## L2 — 우클릭 [동행 추가] → 하위 메뉴(한 단계 더) 체크박스 목록
- 후보 = 지금 모달 「동행」 줄과 **같은 원천 · 같은 규칙**(`services/reservation_detail.py` `_companions` — 같은 그룹 ∧ 같은 시작 시각 ∧ 안 닫힌 카드 · 지금 묶인 사람 체크됨). 저장 = 모달과 **같은 API**(`PUT /reservations/companions/group` · 묶음 통째).
- **backend**: 하위 메뉴가 받을 후보 조각/JSON 경로가 없으면 하나 둔다(이름 제안 `GET /reservations/visits/{visit_id}/companions` — 같은 `_companions` 재사용 · 권한 = 지금 동행 권한 그대로). 테스트 1.
- **frontend**: 우클릭 메뉴 [동행 추가] 에 하위 메뉴(호버 / 누름으로 열림) · 체크박스 목록 · 저장 버튼 · 빈 목록 — **글자는 모달 「동행」 줄 지금 글자 그대로**(새 글자 금지). 저장 뒤 표 다시 그림(동행 띠). **모달 「동행」 줄은 그대로**.

## L3 — 오른쪽 「원내 현황」 카드 클릭 → 예약 표 그 카드로 이동(R47 「동작 없음」 뒤집음)
- **frontend 만**: 카드 클릭 → 표가 오늘이 아니면 오늘로 바꾼 뒤 → 그 방문 카드로 스크롤(가로 · 세로 · 가운데) + 잠깐 강조(**기존 선택 강조 꼴** · 옮기기 점선 아님) · 상세 모달 안 엶 · 필터로 숨은 카드면 이동 안 함(글자 없음).

## 검증
- 바꾼 테스트만 1회 → **마지막에 `bash scripts/check.sh` 1회 필수**(CI 와 같은 전체 — 11-30 #311 CI 4 실패 교훈). 실패 0 이어야 끝.
- 로컬 스택 · KOS 쓰기 금지(코디가 dev 에서 확인). 공용 KOS 시스템 계정으로 로그인하지 마라.
- 보고 `code-loop2-1-<층>-report.md`(be · fe) · 완료 보고 두 명령(subject 「<층> 완료: 2루프 1」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
