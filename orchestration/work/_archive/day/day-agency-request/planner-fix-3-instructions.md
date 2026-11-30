# [planner] SPEC-008 개정 ① 고침 3 — 재검수 WARN 4(가벼움)

같은 워크트리 · 미커밋 변경 위. 커밋 · push 금지. 지적 원문: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-2-report.md` W2-1 ~ W2-4.

- W2-1(008:389 U-A2 · :1069 Q31): 카드 순서 = **묶음 안에서 마지막 버전 받은 시각(`receivedAt`) 최신 위**(코디 기본값 표시). 「시안 그대로」 글 고침.
- W2-2(008:304 AG-R7): 「= 예약 요약만(닫힌 OQ-Q29)」로.
- W2-3(log.md:18): 고침 1 행 뒷부분 「칸을 빼기로 함 · 토큰 본문 두 칸 무시」에 「(→ 고침 2 에서 뒤집음)」 표시 · 취소선(지우지 않음).
- W2-4(008:552): 공통 줄을 나눔 — A2 · A5 ~ A7 = 토큰 401 · 분당 500 / A3 · A4 = 키면 키 401 · 분당 10000, 토큰이면 토큰 401 · 분당 500 / A1 = 위 A1 줄.

검증: `python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — SPEC-008 개정 ① 고침 3. 상세는 인박스." --enter
```
