# planner 추가 지시 3 — SPEC 리뷰 통과 → Delivery(WORK) 발행 (2026-12-08)

사용자 리뷰(2026-12-08 「응 이제 수정하자 · 우리가 먼저 끝날 거 같아」):

- **DAY-SPEC-012 남은 OQ 기본값 전부 수락** — KS-2 · 4 · 6 · 7 · 9 · 10 · 12 를 「닫음(사용자 2026-12-08 기본값 수락)」으로. KS-3 · KS-5 는 WORK 몫 그대로.
- **spec-000 개정 번호 ⑬ 유지** — 이 PR(mediness#983)이 #981 보다 먼저 머지될 예정. 고치지 않는다.

할 일:

1. 위 OQ 닫음을 spec-012 · 20-spec OQ 줄에 반영(고침 2). lint --strict products/day ERROR 0.
2. 레포 스킬 `.agents/skills/start-delivery/SKILL.md` 를 읽고 그 절차대로 **Delivery(WP) 를 CENTURION_DAY 에 발행**한다. 최초 SPEC 규칙: `spec-baseline:pending` · baseline origin/main `45a2e7e3` · 계약 원천 = mediness#983(미머지). 30-work Spec Coverage 행을 발행된 Delivery 로 갱신.
   - Delivery 범위 = SPEC-012 R1~R10 + 000 ⑬ 전부, 코드 1판(backend 워커 하나 · 리스너 진입점 · compose dev/prod/로컬 · env · vm-deploy 확인 목록 · 안전망 주기 전환 · 대기 고객 집합 · R9 지표 로그 · 테스트).
   - WORK 몫으로 남긴 것(KS-3 붙어 있음 만료 · KS-5 백오프 세부 · 진입점 import 경계 `day.public` vs `python -m` · 헬스 체크 · 「한 번 더」 주체 · 대기 고객 집합에 넣는 쪽/키 이름)은 Delivery 본문에서 **결정해** 적는다 — 근거는 조사 리포트 `research-socket-report.md` B 절의 파일:줄. 결정이 SPEC 결정과 부딪히면 멈추고 [질문].
   - 수락 기준에 실물 확인을 넣는다: 로컬 또는 dev 에서 DEMO 지점 KOS 조작 1건 → DAY 화면 반영 2초 안 · 소켓 끊김 → 안전망 10초 복귀 · 재연결 회차.
3. 커밋 · push 하지 마라(문서 변경은 코디가 커밋). Delivery issue 발행은 스킬이 시키는 대로 해도 된다.

끝나면 [worker_done] terminal send 로 Delivery issue 번호 · 링크와 함께 알려라.
