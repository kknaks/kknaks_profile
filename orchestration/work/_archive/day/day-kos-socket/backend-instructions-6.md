# backend 추가 지시 6 — WP0 계측 (사용자 2026-12-08 「응 바로 진행해」)

`research-latency-1s.md` §1-5 「계측 필요」 표대로 **단계별 소요 시간 로그**(값 · 토큰 · 고객 정보 없음 — ms · 건수만)를 넣는다. 규칙 변경 없음. SPEC 고침(WP1 ~ 3)은 planner 가 병행 중 — WP1 이후는 SPEC 확정 뒤 별도 지시.

- 대상(리포트 표 그대로 · 빠진 것 있으면 추가): 발송 KOS POST ms · 다시 읽기 단계 ms · 일정 회차 단계별(KOS 읽기 · apply · 잠금 대기 · confirm · commit) · 잠근 방문 수 · 병원 잠금 대기 ms · event loop lag · DB 풀 대기 · 리스너 이벤트 도착→발행 · API write_results.wait 총 대기.
- 로그 레벨은 info 한 줄 요약(회차 · 발송 실행마다) — 바쁜 병원에서 줄 수가 폭증하지 않게 묶는다.
- 시험: 요약 줄에 값 · 토큰 · 고객 정보 없음(caplog) · 기존 시험 통과.
- 커밋 금지. **로컬 실물 스택(.run · 11240 · listener)은 건드리지 마라** — 끝나면 코디가 재시작해 측정한다.
- `be-report-2.md` 「추가 지시 6」 절 · [worker_done] terminal send.
