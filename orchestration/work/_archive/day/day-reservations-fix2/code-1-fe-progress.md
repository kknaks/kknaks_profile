# code-1 frontend progress (한 줄씩)

- A 현황판 — day.js(RES_ROW_MIN 30 · resRows grow · resGeom/resLayout 분리 · resGhostSeat Rule 15 ⓑ · 미리보기 열 폭/행 lines 다시 셈 · resGhostOff 서버 값 복원) · app.css `--day-res-slot` 70 · reservations_parts.html ROW 30 — 테스트 미실행(마지막에 한 번)
- D /q — day.js(view 키로 쪽 넘길 때만 scrollTo · dialOptions 고르기 칸 · 처음 값 목록 안만 · 번호 있으면 국가번호 필수(basicOk) · 보낼 때 숫자만 · 메신저 제목 전체 비교 아이디 칸 → subText · 쪽 제목 >> 앞 · 「없음」 배타) — 테스트 마지막에
- C 상세 — reservations_detail.html(이전 방문 접수 시각 · 원장 전부 · 미진행 배지 · 수납 0 숨김 · 귀가 사유 · round{used,total,current} · 「오늘」 ✓ 늘 누름 · 표 아래 [시술만 진행] · 바닥 줄 체크 없앰 · outline ss) · reservations_display.html(outline ss · health 뱃지 cc-risk) · customer_chart/info.html risks list[str] · app.css(ss2 · health 규칙 지움 · pvc-at · is-skipped · 회차 색) · day.js(resOrderShow 회차 파랑 · resOnlyBox · resOnlySet 체크 안 잠금 · resRestore 순서)
- B 쓰기 — reservations_detail.html(pending 단계 = 머리 다음 단계 · 단계 버튼 자리 「보내는 중…」 꺼짐) · day.js(단계 큐 응답 뒤 상세 다시 받기 · 등록 창 aria-disabled + 「{빠진 칸} 남음」 + 깜빡임 · htmx:confirm 막기 · 국가번호 → 국적(빈 때 · 나라 하나 번호만) · 토스트 같은 글자 하나) · reservations_book.html(data-day-res-dial-nation) · app.css(bk 깜빡임)
