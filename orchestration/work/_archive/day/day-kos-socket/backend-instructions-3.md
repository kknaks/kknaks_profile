# backend 추가 지시 3 — 확인 대기 줄이기 (사용자 2026-12-08 「1,2 해서」)

근거: 코디 로컬 실측(DEMO · 쓰기 32건): 확인까지 중간값 1.4초 · 최대 9.4초. 원인 둘.
워크트리 커밋 bca8fdd1 위에서 고친다(커밋 · push 금지 — 코디가 한다).

## ① 묶음 = 즉시 발행 + 뒤따르는 것만 묶기 (SPEC-012 R4 · OQ-KS-2 바뀜)

- 지금: 첫 이벤트에서 1초 창을 열고 **창 끝에** 1번 발행 → 소켓으로 확인되는 쓰기마다 약 1초가 붙는다.
- 바꿈: 창이 닫혀 있을 때 온 이벤트 = **즉시 발행**하고 1초 창을 연다. 창 안에 온 이벤트는 표시만 해 두고 **창 끝에 1번 더** 발행(창 안에 이벤트가 없었으면 발행 안 함). 창 안 발행은 최대 1번(묶음당 최대 2번).
- 추가 지시 2 의 W1(발행 전 창 닫기) · 「한 번 더」(worker) · `bundled` 집계 의미는 유지 — 집계 이름이 안 맞으면 로그 필드 의미를 리포트에 적는다.
- 시험: 첫 이벤트 즉시 발행 · 창 안 여러 이벤트 = 끝에 1번 · 창 안 이벤트 없으면 끝 발행 없음 · 창 끝 뒤 이벤트 = 다시 즉시.

## ② worker 가 만든 KOS 쓰기도 큐에 넣은 직후 발송을 깨운다

- 실측: `board_room_assign` 「room assign auto complete … queued=1」(worker 연쇄 쓰기)이 큐에 넣은 뒤 **10초 주기 `send_outbox` 까지 9.4초** 기다림. API 경로는 `services/outbox_kick.py` 로 즉시 발송(F16)인데 worker 경로는 안 깨움.
- 할 일: **worker(회차 · 연쇄) 안에서 쓰기 큐에 행을 넣는 곳을 전수 grep** 해(예: `board_room_assign.complete_isolated` · `follow_room_assign` · 그 밖 `outbox` 에 넣는 worker 경로) commit 뒤 그 병원 `send_outbox_hospital` 을 바로 발행한다. 겹친 발행은 기존 병원 잠금이 건너뛴다(outbox_kick 과 같은 규칙). 발행 실패는 로그만(10초 주기가 메움).
- 전수 목록(파일:줄 · 깨움 넣음/안 넣음 이유)을 리포트에.
- 시험: 연쇄 쓰기가 큐에 들어가면 발송 태스크가 발행된다(브로커 가짜로).

## ③ 작은 것

- 리스너 SIGTERM/SIGINT 종료 때 「stopped」 한 줄 로그(붙어 있음 지운 병원 수) — 실측에서 종료 로그가 없었다.

검증: 새·고친 시험 + `./scripts/test.sh --pure backend/tests/day/emr backend/tests/day/board backend/tests/deploy backend/tests/architecture` 1회 · ruff/format/mypy(만진 파일). Docker infra 시험은 돌리지 마라.
⚠ 로컬에 코디 실물 스택이 떠 있다(이 워크트리 `.run/` · 포트 11240 · listener/worker/scheduler 프로세스) — **그 프로세스를 끄거나 재시작하지 마라.** 끝나면 코디가 재시작한다.
`be-report-2.md` 에 「추가 지시 3」 절 · [worker_done] terminal send.
