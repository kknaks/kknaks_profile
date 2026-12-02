# [planner] spec-sync 1 — Code PR #318 이 계약에 더한 것 · 범위 확정을 SPEC(#977)에

같은 spec 워크트리(`/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` · branch `kknaksss/day-write-transaction-spec` · PR mediness#977). 코드 정본 = CENTURION_DAY PR #318 `1561f183`(`git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction show 1561f183:<path>` · 읽기만). 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/` 의 `_RESUME.md` §2(12-02 행들) · `code-fix-4-be-report.md` · `code-fix-5-be-report.md` · `redteam-2-report.md`.

넣을 것(코드가 이미 그렇게 됨 — 코드를 그대로 적는다 · 새 정책 짓지 말 것):
1. **앱 쓰기 상태 조회** — `GET /api/writes/{writeId}`(직원 세션 · ext 와 같은 네 값) · 앱 쓰기 응답 `writeId`(여권 스캔 · 사진 · 차트 · 판 조작 — 코드 목록) · 여권 반영 대기 = `identity` · `photo` null · 앱 1초 조회 · 180초 상한 → SPEC-003 · 000 §2.2.5.
2. **P3 `Idempotency-Key`**(선택 헤더 · 같은 키 = 같은 결과 · 동시 = 한 벌) → 009 · 008 OpenAPI 표.
3. **§2.2.0 범위** — KOS 연결 없는 병원 = DAY 만은 현황판 · 사진 · 공지 · 여권 · 메모 · 펜차트. **예약 상세 쓰기 15개 · 데스크 수납은 503 `kos_unavailable` 유지 — 다음 작업 「DAY 원장 쓰기」**(사용자 12-01 · A6 · W13 · W4). 모순 줄 고침.
4. **빈 상담 메모** = KOS 가 비움(데모 확인) — OQ-W-9 닫음. **NUL 글자 = 400** · 이상한 입력 규칙(코드대로).
5. **남김 기록** — W5 · W6 · W7(개인정보 고치기 · 새 고객 · 여권 사진 등록 본문 ≠ KOS 명세 · 이번 변경 전부터의 꼴 · dev 확인 필요) · W8(`get-consultation` 명세엔 없음 · 데모 확인됨) → OQ 로.
6. `log.md` 한 줄(Code PR #318).

lint --strict products/day ERROR 0 → **커밋 · push 해서 #977 에 얹어라**(머지 금지). 보고 `work/day-write-transaction/planner-spec-sync-1-report.md`. 완료 보고 두 채널(subject 「planner 완료: spec-sync 1」).
