# 12-08 피드백 묶음(hb-fix-1 · 2 · 3) — 코드 검수 + 실물 QA · dev 머지 전 마지막

대상 = `CENTURION_DAY/day-room-settings` 미커밋 변경 전부(HEAD 6db3e4c8 위) · 스펙 PR #980 `e539eaa7`(spec-011 고침 4 · 006 ⑳ · 002 ㊴ · 007 고침 18).
결정 = 같은 폴더 `hb-fix-1/2/3-instructions.md` · `_RESUME.md` §2 12-08 행 · 시안 `design/customer-card-compare.html`(#three 카드 3벌 · #room-pick) · `design/v59/room-pick.html`.
리포트 = `hb-fix-{1,2,3}-report-{be,fe}.md`.

## reviewer(term_a9853d97) — 코드 검수
스펙 ↔ 코드 · 계층 규약 · 같은 규칙 두 벌 없는지(팝오버 정렬 한 함수 · 카드 한 조각) · 사이드만 교체(hx-select)가 SSE · URL · 선택 유지 깨지 않는지 · 시술 현황 구역 칩 + 부분 순서 저장(merge_order) 안전 · 테스트. 커밋 · 수정 금지. 리포트 `review-hb-3-report.md` · FAIL/WARN/PASS.

## QA(term_52add66e) — 실물(코디 스택 http://127.0.0.1:11240 · KOS 데모 · 재시작 금지 · 필요하면 코디에게)
1 ~ 14 전부 화면으로(캡처 `qa-shots/qa-hb-3-*`): 직원 방 [직무] 이름 · 방 칸 아무 데 눌러 상세 · 전체 호출 안 보임 · 직원 탭 2줄(위치 · 상태) · 근무 중 없음 · 방 칸 블록 순서 · 카드 3벌(방 상세 방 줄 없음 · 고객 탭 = 예약 현황 원내 현황 같은 꼴) · 고객 탭 칩 순서 · 숫자 없음 · 정렬 · 방 누를 때 도면 번쩍임 없음(도면 DOM 유지 확인) · 카드 → 방 포커스(같은 구역 · 다른 구역 · 방 없는 카드 · 풀림) · 시술 현황 구역 칩(거름 · 왼쪽 목록 전체 · 방별 순 · 구역 1개면 없음은 시험/코드로) · 방 고르기 팝오버(아래로 · 위로 열림 붙음 · 정렬 · 관리실 · 이동 · 점유 이동). KOS 실제 쓰기는 이동 1회만 · 되돌려 놓기. 리포트 `qa-hb-3-report.md` · PASS/FAIL 표.

보고 = 처음 브리프 §9 두 명령(subject 「reviewer 완료: hb-3」 / 「QA 완료: hb-3」).
