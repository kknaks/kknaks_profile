# backend 추가 지시 2 — 코드 검수 WARN 반영 (2026-12-08)

근거: `review-report-2.md`(WARN · FAIL 0). 워크트리 그대로(커밋 · push 금지). 각 항목은 리포트의 파일:줄을 먼저 읽고 고친다.

1. **W1(필수)** 1초 창 경계 — `_fire` 가 발행을 await 하는 동안 창이 열려 있어 그때 온 이벤트가 bundled 로 버려짐(최대 60초 늦음). **발행 전에 창을 닫는다**(발행 중 온 이벤트는 새 창을 연다). 그 경계를 잡는 시험 1개.
2. **W7(필수)** 「붙어 있음」 10초 갱신 시험 — 갱신을 지우면 실패하는 시험 1개(리뷰어 돌연변이가 살아남음).
3. **W3(필수)** 발행 실패(브로커 · Redis 등) 시 그 병원 「붙어 있음」 표시를 **지운다** → 안전망 10초로 떨어짐(놓치지 않는 쪽). 재시도 루프는 만들지 않는다. 시험 1개.
4. **W5(필수)** caplog 시험 — 끊김 · 토큰 실패 · 대기 고객 넣기 실패 로그 줄에 visitorId · 토큰 · payload 값이 없음.
5. **W6(필수)** `docs/development/deployment.md` 의 Key Vault 비밀 표(`day-<env>-kos-schedule-socket-base` · 선택 · 비면 연결 안 함) · 메모리 표(`DAY_MEM_LISTENER` dev 192m · prod 384m · 합계) 와 루트 `AGENTS.md` runtime 줄(listener)을 갱신한다 — **이 두 파일은 이번에 allowed_paths 에 더한다.**
6. W4 · W2 — 코드 변경 없음. `be-report-2.md` 「후속」 에 그대로 기록.

검증: 고친·새 시험 + `./scripts/test.sh --pure backend/tests/day/emr backend/tests/deploy backend/tests/architecture` 1회 · ruff/format/mypy(만진 파일). ⚠ 디스크가 거의 꽉 참(2.8GB) — Docker 가 필요한 infra 시험은 돌리지 마라.
`be-report-2.md` 에 「추가 지시 2」 절을 더하고 [worker_done] terminal send 로 알려라(새 orchestration send 가 막히면 terminal send 만).
