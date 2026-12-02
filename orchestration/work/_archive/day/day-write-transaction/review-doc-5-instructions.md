# [reviewer_doc] 검수 5 — 고침 4(문장 정리 마지막 + dev 동기화 dbd930fb)

같은 워크트리(read-only). 기준은 처음 브리프 §1 · §2. **코드 기준이 `8f13d7ba` → `dbd930fb` 로 바뀌었다**(코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` = `origin/dev` `dbd930fb` · 읽기만 · `git -C /Users/kknaks/git/CENTURION_DAY diff 8f13d7ba dbd930fb -- backend/day`).

1. 검수 4(`review-doc-4-report.md`) X1 ~ X4 · C2 ~ C6 이 고쳐졌나 — `planner-fix-4-report.md` 줄을 열어 확인. planner 의 8낱말 전수 수치(남은 줄 = 새 원칙 · 예외 · 무관)가 맞는지 직접 grep 으로 표본 확인.
2. **dev 동기화 독립 대조** — planner 가 찾은 새 KOS 호출 7행(N-1 ~ N-7 · 000 새 §2.2.9)을 믿지 말고 `8f13d7ba..dbd930fb` diff 에서 KOS 호출(경로 상수 · `.internal(` · `.open(` · `writer.call` · `send(` · `partner_outbox` · `PartnerOutbox` · `system_write_token` · `SYSTEM_ORIGIN_EVENTS`)을 직접 세어 빠진 것이 없나. 특히 공개(open) 경로가 새로 들어왔는지(planner: N-4 `change-reservation-memo` 공개 → 내부 `update-reservation`) · 시스템 계정 쓰기가 새로 생겼는지(N-1 차티 상담 시작).
3. N-1 ~ N-7 에 원칙 적용이 맞나 — 계정 · 큐 · 2xx 뒤 다시 읽기 · 409 · 검사 순서 · 연결 없는 병원 · ext OpenAPI(수납 · 상담 시작) · `partner_outbox` 없앰 목록.
4. 새로 생긴 어긋남.

PASS 기준 FAIL 0(가벼운 것은 「코드 단계에서 함께」 목록). 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-5-report.md` 1개만. 완료 보고는 처음 브리프 §9 두 채널 그대로.
