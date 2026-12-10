# planner 추가 지시 1 — 실물 확인(A) 결과 (2026-12-08 16:2x)

조사 리포트 `research-socket-report.md` 요약 표 A1~A5 가 채워졌다. 브리프 §4 「열린 것(OQ)」 중 실물 재확인은 **닫힘**으로 SPEC 에 반영한다.

- A1 시스템 계정 Bearer 로 `issue-schedule-socket-token` **200**(JWT 60초)
- A2 연결 101 → `40{"sid"}`. JWT `userId` 는 get-user-account `data.id` 와 다름(사용자 계정 id) — 설계 영향 없음
- A3 180초 유지 · ping 25초 7회 모두 pong
- A4 Origin · UA 검사 **없음**(빼도 연결됨). 토큰 없이 `40` → `44 token is required` · 잘못된 토큰 → `44 invalid token` — 재연결 시 「44 = 토큰 다시 발급」 규칙에 쓸 것
- A5 이미 연결된 소켓은 토큰 만료 뒤에도 **유지**. 만료 토큰으로 새 연결은 `44 invalid token`
- 운영 사실: 시스템 계정 5기기 자리를 `(local)` · `(dev)` · `(prod)` · 사람 브라우저가 함께 쓴다 — 리스너는 공유 토큰(Redis) 재사용이라 자리를 늘리지 않는다(SPEC 에 명시)
- 확인 안 됨: 탐침이 연결한 테넌트가 DEMO 인지(이벤트 0건). 리스너는 `crm_connection.tenant_id` 로 연결하므로 SPEC 결정과 무관 — OQ 로 두지 않는다
