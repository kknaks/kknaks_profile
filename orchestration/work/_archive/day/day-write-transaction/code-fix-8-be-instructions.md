# [backend] code 고침 8 — 쓰기가 일정 동기화를 기다려 6 ~ 10초 늦는 문제(O1 · 원래 [복귀하기] 10초 증상)

같은 워크트리 · 같은 규칙. 고침 7 리포트 O1(`code-fix-7-be-report.md` 28 ~ 64줄): KOS 는 0 ~ 0.6초에 맞는데 qa 실물에서 상담사 변경 2/4 · reserve 1/2 · change-tasks-room 1/4 가 6초를 넘김 → **DAY 쪽 대기**로 보임.

1. **원인 확정(측정)** — 로컬 스택 + KOS 데모(qa-1 방식: 시스템 자리에도 직원 테스트 계정 `~/.config/day/kos-test-account.env` · 공유 시스템 계정 금지 · 끝나면 `(local)` 해제 · 사용자 포트 금지 · 데모 테스트 고객만). 쓰기 요청 → kick → worker 가 그 작업을 잡은 시각 → 병원 · 순서 키 · 방문 잠금 얻은 시각 → KOS 보낸 시각 → 2xx → 다시 읽기 → confirmed 시각을 로그로 남겨 **일정 동기화(10초) · 매출 · 문진 작업과 겹칠 때** 몇 초를 어디서 기다리는지 표로. taskiq worker 동시 실행 수(prefetch · concurrency) · 병원별 Redis 잠금(`emr_sync` 작업별 키) · DB 행 잠금(`lock_visits`) 중 무엇인지 가려라.
2. **고친다** — 목표: **일정 동기화가 도는 중에도 화면 쓰기의 보내기 + 확인이 1 ~ 2초**. 쓰기가 동기화 뒤에 줄 서지 않게(쓰기 회차 우선 · 잠금 키 분리 · worker 동시 실행 · 동기화가 방문 잠금을 짧게 쥐기 등 — 원인에 맞는 가장 작은 것). 잠금 순서 규칙(병원 → 순서 키 → 방문 → 행)과 정형 검증 묶음은 지킨다(바뀌면 같은 절차).
3. 회귀 — 동기화를 일부러 길게 잡은 상태에서 쓰기 확인 시간 상한을 시험하는 테스트(격리 DB · 가짜 KOS) + 측정 표 전후.

`scripts/check.sh` 전체 통과 → 커밋 · push(PR #318 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-8-be-report.md`(측정 표 전후 · 원인 · 고친 곳). 완료 보고 두 채널(subject 「backend 완료: code 고침 8」).
