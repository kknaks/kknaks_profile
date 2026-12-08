# backend — 비활성 방 · 가장자리 끌기(서버) · board_hidden 걷어 내기(#335 v6)

스펙 PR #980 `39ac38ea`(spec-010 개정 ② 이후 · 011 · 000 ⑫ · 002 · 007 고침 17 · 008) · 지시 `spec-hb-4-instructions.md` · `spec-hb-5-instructions.md`(같은 폴더).
1. **앞서 멈춘 board_hidden 작업 전부 걷어 내기**(migration 0043 · 칸 · 조건 — 미커밋이면 되돌림).
2. 비활성 = `grid_x` NULL: `assignable_room()` = 혼합/타입 없음 ∧ **도면에 놓임** · 원내 현황 · 방별 순 · ext /rooms 같은 조건 · 비활성 방에 앉은 방문 = 고객 탭만.
3. 설정 쓰기: 방 비활성(grid 비움 · 토글/끌어 놓기 둘 다 같은 쓰기) · 활성(놓기 = 지금 place) · **구역 가장자리 끌기**(오른쪽 · 아래 = 칸 수 · 왼쪽 · 위 = 칸 수 + 방 좌표 전부 한 칸 이동 · 한 transaction · 방 걸리면 400 · 상한 30 × 30).
4. frontend 계약 리포트에. 관련 시험 · ruff · mypy. 스택 건드리지 마라 · 커밋 금지. 보고 `be-hb-4-report.md` · 처음 브리프 §9 두 명령(subject 「backend 완료: 비활성 방 서버」).
