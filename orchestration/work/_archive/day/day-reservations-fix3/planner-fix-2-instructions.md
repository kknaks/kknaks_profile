# planner — SPEC 고침 2(검수 2 WARN · 한 줄 고침)

근거 `review-doc-2-report.md`(같은 폴더). 같은 워크트리 · 같은 범위.

1. **N1** — 000 `:272` 「연결 없는 병원 — 이번 범위」 DAY 만 목록에 한 줄: 「(2026-12-08 개정 ⑬) 예약 상세 [고객 정보 수정] — 고객 차트 「기본 정보」 편집과 같은 갈래(DAY-SPEC-007 고침 19 D5 · Rule 19)」. `:273` 「예약 상세 쓰기 = 503」 괄호에 「[고객 정보 수정] 은 빼고」.
2. 참고 1 — 007 `:54` 「남은 열린 것」을 지금 OQ 로(D80 · D84 닫힘 · D86 더함).
3. 참고 2 — OQ-D86 을 OQ-D79 에 합친다(D86 = 「D79 에 합침」 취소선 · D79 문장에 상세 두 줄 포함). 번호 순서 정리.
4. 참고 3 — Rule 18 에 「(R3 표 — 서버 검사 통과 · 큐 넣는 같은 트랜잭션 · 400 / 409 = 저장 안 함)」 가리킴.

lint `--strict` products/day ERROR 0. `planner-1-report.md` 끝에 「## 고침 2」 표.
끝나면: `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner 고침 2 완료 — <한 줄>" --enter`
