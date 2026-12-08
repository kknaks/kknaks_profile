# planner r3 — 검수 r2 FAIL 반영

검수 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/review-doc-r2-report.md` 전문을 읽어라. 고칠 것은 R2-F1 · R2-W1 ~ W4 다섯 개 — 리포트의 「고칠 방향」 그대로.

- R2-F1: SPEC-007 고침 5 ② · :230 · SPEC-002 X18 · OQ-117 — 「방 배정」 방은 그 방문이 `room_takers` 와 같은 단계(접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행)일 때만 셈 · 귀가 대기 · 귀가는 안 셈 · 상태는 취소 아님(완료 포함). X18 「지금 동작」에 「방 배정 쪽은 방문 단계 무관」 코드 사실.
- R2-W1: U-17 ④ = 「늘 맨 아래 쌓음 · 칸에 ④ 만 있으면 ① 안 그림」 한 문장.
- R2-W2: 시스템 토큰 분기 기준 = **op 출처**(동기화가 쌓은 자동 완료 op) · 발신 직원 칸은 기록용. SPEC-001 예외 문장과 맞출 것.
- R2-W3: OQ-112 에 ④ 순서.
- R2-W4: SPEC-007 W11 확인 칸 「상태 그대로(READY · 완료면 DONE)」.

다른 데는 건드리지 마라. lint --strict products/day 0. 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/spec-r3-report.md`(항목 → 파일:줄 표). 완료 보고는 원 브리프 §9 두 채널.
