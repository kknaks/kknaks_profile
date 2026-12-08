# [planner] 2차 — review-doc-1 WARN 7 고침

워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-db-lock-spec-spec`(1차 미커밋 변경 위에서 · 커밋 금지). 역할 문서는 1차 브리프 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/day-db-lock-spec-spec-brief.md` 와 같다. 근거 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/review-doc-1-report.md` 「WARN」 W1 ~ W7 — 리뷰가 적은 고칠 방향대로 한다.

1. W1 spec-000:491 「읽기 결과(`read_ok` true · false)」
2. W2 spec-000:795 「일정 응답에 있었지만 구매 · 처방 참조를 뽑지 못한 방문」
3. W3 `products/day/40-architecture/system.md:154` 에 OQ-00-5 를 가리키는 한 줄(규칙은 정하지 않음)
4. W4 spec-002:1212 처방 사라짐 = `prescriptions_read_ok` = true 인 방문만(b45ff96a · `sync_schedule_sales.py:136 · :144`)
5. W5 spec-002:1196 범위를 `SyncTable` · `Refs.link` · 구매 `upsert` 경로로 좁히고, 비교 없이 쓰는 두 곳(`sync_kos_keys_hospital.py:148` · `sync_kos_keys.py:504-507`)을 예외로 사실대로 적는다(새 정책 아님)
6. W6 머리말 ㊵ ④ · 20-spec.md 요약의 「방문(id 순)」 → 방문은 「정한 순서(`lock_visits`)」, id 순은 행에만
7. W7 spec-002:1199 「늘」 → 방문 수납 새로고침(`visit_payment_sync`)은 방문 잠금 뒤 구매 키만 보충해 병원 잠금을 잡지 않는다는 조건을 적고, 이 경로가 visit · customer 키를 넘기게 되면 역순이 된다는 것을 OQ 하나로(코드 후속 후보)

검증: lint --strict products/day ERROR 0 · WARN 0. 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/spec-2-report.md`(고친 곳 파일:줄) · 완료는 1차와 같은 두 명령(worker_done + terminal send).
