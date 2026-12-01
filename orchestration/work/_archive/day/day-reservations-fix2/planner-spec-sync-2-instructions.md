# [planner · 마감 1-2] 검수 4 WARN 고침 (#974)

같은 워크트리 · 같은 브랜치. 근거 = 같은 폴더 `review-doc-4-report.md` V1 · V2.

- **V1**: 뒤집은 두 규칙의 옛 문장 6곳(리포트 V1 줄 목록 그대로 — 007:130 · 007:1092 · 006:126 · 006:319 · 006:373 · 그 밖 리포트에 적힌 곳)에 취소선 + 「→ spec-sync 1 (2루프 L2 / L3)」. 고친 뒤 products/day 전체 grep 으로 취소선 밖 잔여 0 확인.
- **V2**: 007:890 ~ :894 `" + E + "` → `` @`eeca5301` ``. products/day 전체 `" + E + "` grep 0.
- 참고의 「R47 두 뜻」은 이번에 건드리지 마라.
- lint `--strict` products/day ERROR 0 · **커밋 · push**(#974 · 머지는 코디).

보고 `planner-spec-sync-2-report.md`(고친 줄 · grep 0 증거 · sha) · 완료 보고 두 명령(subject 「planner 완료: spec-sync 2」 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
