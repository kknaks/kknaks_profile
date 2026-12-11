# [fix] 2 — `get-visitors` 목록 응답에 `memo` 칸이 실리나 (review-2 WARN-3 · 배포 전 확인)

fix-1 과 같은 방식(테스트 계정 · 읽기 조회만 · 브라우저 UA · KOS 데모 지점 · 값 출력 금지 — 칸 이름 · 길이 · 일치 여부만).

1. DAY 1시간 회차와 같은 조회(`visitor/v2/queries/get-visitors` · 최근 방문 순 · 첫 장)를 1번 — 항목마다 `memo` 키가 **있나**(없음/빈 값/값 있음 셈).
2. 차트 744(JANG CHAN) 가 그 장에 나오면 `memo` 길이 = `get-visitor` 단건의 `memo` 길이와 같나. 안 나오면 「안 나옴」.
3. 끝나면 KOS 테스트 계정 로그아웃.

리포트 `fix-2-report.md`(짧게) 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] fix 2 완료 — memo 칸 <있음/없음>" --enter`
