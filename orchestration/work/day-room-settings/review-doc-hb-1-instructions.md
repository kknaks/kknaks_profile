# reviewer_doc — 원내 현황 스펙(DAY-SPEC-011 + 000 ⑩ · 002 ㊳ · 006 ⑲ · 007 고침 14) 검수

워크트리 그대로(`/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec` · 커밋 `7c11fa0e` · PR #980) · 읽기만.
기준: 결정 `_RESUME.md` §2 2026-12-07 ~ 12-08 원내 현황 행 전부 · 조사 `survey-board-impl-report.md` · 시안 `design/hospital-board-v2.html`(+ hb-journey.js · board-data.js) · 지시 `spec-hb-1-instructions.md`(같은 폴더) · planner 보고 `spec-hb-1-report.md`.
볼 것: ① 결정 대조 표(있음 · 어긋남 · 빠짐) ② 바뀐 사실이 옛 뜻으로 남은 문장 전수 grep(예약 현황 원내 현황 탭 · 관리실 목록 · 방 옮기기 · 금액 단계 · 수납 완료 배지 · 직원 상태 · 출근/스케줄) ③ 코드로 구현 가능한가(CENTURION_DAY `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings` 읽기) — 특히 `flow_step_at` · `attached` 규칙 원천 · staff_away 쓰기 경로 · board_events · 방 고르기 팝오버 구역 탭 ④ OQ-HB-1 ~ 14 가 결정으로 이미 닫힌 걸 열어 뒀는지 · 결정 없는 정책을 단정했는지 ⑤ 화면 글자 = 시안 글자(지은 문구 0).
리포트 `review-doc-hb-1-report.md`(같은 폴더) · 판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 고칠 문장. 보고는 처음 브리프 §9 두 명령(subject 「reviewer_doc 완료: SPEC-011 검수 <판정>」).
