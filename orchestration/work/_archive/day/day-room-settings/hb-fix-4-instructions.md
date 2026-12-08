# hb-fix-4 — 검수 WARN 3 고침(review-hb-3-report.md W1 ~ W3 · 4번 덤)
같은 워크트리 · 미커밋 위 · 커밋 · 스택 금지 · 관련 시험만.
- **W1**(frontend): 시술 현황 구역 고른 「시술대기 순」에서 다른 구역으로 [이동]하면 카드가 남음 → 조작 뒤 판 다시 받기를 정렬 모드 상관없이(구역 칩이 걸려 있으면 늘) · day.js:1458-1476.
- **W2**(backend → frontend): 고객 카드 포커스 방 = 도면에 그려진 방(`_customer_rooms` 값) · 그 방 없으면(고객 방 · 귀가 대기 · 비활성 방 등) room_id 비움 → 반응 없음. `data-day-hb-focus` 는 원내 현황에서만 붙임(리포트 4).
- **W3**(frontend · router): 사이드만 교체 뒤 room_url · zone_url 이 옛 tab 을 굳힘(routers/hospital_board.py:135·137) → 지금 사이드 탭을 따라가게(클라이언트가 현재 tab 을 붙이거나 링크를 사이드 교체 때 같이 갱신).
backend 몫(W2 값) 끝나면 frontend 에 「준비됨」. 리포트 `hb-fix-4-report-{be,fe}.md` · 보고 처음 브리프 §9(subject 「backend/frontend 완료: hb-fix-4」).
