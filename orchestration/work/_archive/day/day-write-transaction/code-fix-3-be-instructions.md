# [backend] code 고침 3 — 코드 검수 2 FAIL N1 ~ N4 · WARN W-a ~ W-k

같은 워크트리 · 같은 규칙. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-code-2-report.md` — **표의 「고칠 방향」 그대로**.

- **N1** 상담 메모 확인 잠금 역순(순서 키 → 방문 → 병원 vs 병원 → 순서 키) — 한 순서로. **교착 가능 경로 전수**: `lock_hospital` · `lock_order_key` · `lock_visits` · 행 `FOR UPDATE` 를 grep 해서 잠금을 둘 이상 잡는 경로를 표로 만들고(파일:줄 · 순서) 전부 같은 순서인지 report 에 남겨라. W-b(수납 `_register`) 도 여기서.
- **N2** `unknown` 이 된 「방 배정」 만들기를 `settle_unknown` 이 확인하면 `follow_room_assign`(다음 호출)을 이어서 — 방 이동 KOS 유실 막기 · 회귀 테스트.
- **N3** `chain_complete` 도 원칙 ④(DAY DONE = confirmed 때 · stage) · `test_reservation_chain_fix10.py:87` 의 「확인 전 DONE」 단언을 새 원칙으로(약화 말고 바뀐 시점을 단언).
- **N4** `test_board_room_api.py` 에서 지운 테스트 4개를 **되살려** 새 원칙에 맞게(지우지 마라) + 「방 배정 이름 없음 = `invalid_request`」 회귀 테스트.
- **W-a ~ W-g** 고칠 방향 그대로(W-a 시간 예산 안에서 받은 만큼 저장 · W-e 단언 바로잡기 · W-f · W-g 파일 삭제 순서).
- **W-h ~ W-k verify-day-chart**: 허락 범위 = `.agents/skills/verify-day-chart/` + `scripts/devtools/verification_*.py`(이번만). staged 안전을 받치는 함수를 binding 에 묶고 `staged_model.sha256` 을 검사가 읽게 · 실행기 커밋(스킬 폴더 안) · hash 증거 · 보고 표기 「모델 + PG 회귀」 · SKILL.md 짧은 절 · W-k 대조군 `NoStaleCommit` 로 끝나게. 약화 금지 · 정상 · 고의 오류 · 실제 DB 증거 다시.

검증: 바꾼 테스트 + 마지막 전체 한 번(실패 0). 보고 `work/day-write-transaction/code-fix-3-be-report.md`. 완료 보고 두 채널(subject 「backend 완료: code 고침 3」).
