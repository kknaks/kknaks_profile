# [planner] 2차 — 문서 검수 WARN 7 고침(개정 ㊱)

너는 앞 태스크에서 개정 ㊱ 을 쓴 planner 다. 같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec`, 같은 규칙(allowed_paths `products/day/` · 커밋 · push 금지).

검수 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-doc-1-report.md` — W1 ~ W7 의 「고칠 문장」을 그대로 따라라. 코디 판단:

- **W1** 고침(ⓑ · :57 ② 에 「시술 대기 · 시술 진행 방문의」). **OQ-123 은 닫는다**(기본값 = 귀가 대기 방문의 남은 「방 배정」은 ① 그대로 완료 — 결정 「귀가 대기 = 방 풀림」에서 따라 나옴 · 코디 2026-12-05).
- **W2** 고침(「지금 기준 그대로(카드 방 + 규칙 28 점유 방) — ⑦ 은 더해지는 것 없음」).
- **W3 = 「같이 뺀다」로 정함**(코디 2026-12-05 — 결정 「귀가 대기 방문은 DAY 에서도 방 점유로 안 센다」의 뜻). OQ-124 닫고 spec-007 :290 · :78 「접수 ~ 귀가 대기」 → 「접수 ~ 시술 진행」 + spec-007 개정 줄 하나 · X33 고침.
- **W4** 고침 — migrate-prod 의 dev 조건은 **아직 사용자 답 대기**. 그림 :114 · :289 를 단정 없이(「미결」 가리킴). 미결 표에 코디 추천을 함께 적어라: 「migration 있는 변경은 핫픽스 길 금지(dev → stg 로만) · migrate-prod dev 조건 유지 · migration 없는 핫픽스는 migrate-prod 불필요」(기본값 표시 · 사용자 확인 대기).
- **W5 · W6 · W7** 고침(문장 제안대로).
- 「직원이 실물에서 만날 자리」 1: X29 에 [귀가 대기] 409 `conflict` · 방 이동 409 `room_held` 이름으로 적기. 6: 규칙 35 에 X31 가리킴 한 줄. 참고의 `log.md` 머리 날짜 2026-12-05.
- 참고의 기존 부채(규칙 41 ⑤ 「완료 포함」 · :361 · :1385 OQ-111 취소선)는 규칙 35 를 건드리는 김에 취소선만 — 뜻 바꾸지 마라.

검증: `python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0 · WARN 0. 고친 곳 표(W → 파일:줄)로 보고.

완료 보고는 dispatch preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
