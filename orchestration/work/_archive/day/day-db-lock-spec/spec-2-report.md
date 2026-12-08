# planner 2차 리포트 — review-doc-1 WARN 7 고침 (2026-12-08)

워크트리 `day-db-lock-spec-spec` · 1차 미커밋 변경 위 · 커밋 안 함. 코드 근거는 CENTURION_DAY `origin/dev` 에서 다시 확인(`sync_schedule_sales.py:136 · :144` · `sync_kos_keys_hospital.py:148` · `sync_kos_keys.py:504-507` · `services/visit_payment_sync.py:97 · :117`).

## 고친 곳

| W | 파일:줄 | 고친 것 |
|---|---|---|
| W1 | products/day/20-spec/spec-000-data-model.md:491 | 「처방 읽기 결과(있음 · 없음)」 → 「받아들인 방문 가운데 처방 읽기 결과(`prescriptions_read_ok` true · false — 온전히 읽음 · 못 읽음)」 |
| W2 | products/day/20-spec/spec-000-data-model.md:795 | 「일정 응답에 있었지만 **구매 · 처방 참조**를 뽑지 못한 방문(구매 · 처방 참조 매핑이 실패한 일정 — 일정(방문) 매핑 실패와는 다름)」 |
| W3 | products/day/40-architecture/system.md:155 | 「DAY 테이블에는 세 시각만」 밑에 한 줄 — 코드엔 DAY 표 동기화 칸이 있고 관계는 열림 → DAY-SPEC-000 §6 OQ-00-5(규칙은 정하지 않음) |
| W4 | products/day/20-spec/spec-002-procedure-board.md:1214 | 처방 사라짐 = `visit.prescriptions_read_ok` = true 인 방문만 · false 면 연결도 사라짐 표시도 안 함(b45ff96a · `sync_schedule_sales.py`) |
| W5 | products/day/20-spec/spec-002-procedure-board.md:1196 · :1198 | 같은 값 안 쓰기 범위 = `SyncTable` · `Refs.link` · 구매 `upsert`(`sync_sale_writes.py`) 경로 / 새 하위 줄 「비교 없이 쓰는 곳(코드 사실 · 새 정책 아님)」 ⓐ 병원 운영 시간표(`sync_kos_keys_hospital.py`) ⓑ 복합 PK 되살리기(`sync_kos_keys.py` `_insert`) — 둘 다 `updated_at` 은 안 올림 |
| W6 | products/day/20-spec/spec-002-procedure-board.md:65 · products/day/20-spec.md:42 | 「방문(id 순)」 → 「방문(정한 순서 · `lock_visits`)」 · 행만 「id 순」 |
| W7 | products/day/20-spec/spec-002-procedure-board.md:1200 · :1202 · products/day/20-spec/spec-000-data-model.md:3047 | 「늘 이 순서」 → 「이 순서(… 아래 「방문 수납 새로고침」 조건)」 · 새 하위 줄: `visit_payment_sync` 는 방문 잠금 뒤 구매 KOS 키만 보충 → 병원 잠금 없음 · visit · customer 키를 넘기게 되면 역순 / **OQ-00-8**(코드 후속 후보 — 정하지 않음) 신설 |

연동 맞춤: spec-000:67 개정 ⑬ 머리말 「OQ-00-5 ~ OQ-00-8」 · spec-002:65 개정 ㊵ 머리말 끝 「OQ-00-8」 · log.md:17 「OQ-00-5 ~ 8」.

## 검증

`python3 scripts/lint-pipeline.py --strict` → 0 error · 263 warning · exit 0. products/day 범위 ERROR 0 · WARN 0. 263 WARN 은 모두 타 제품(기존 · 무관).

## 정책 · 주의

- 새 정책 없음. W5 · W7 은 코드 사실만 적었고 W7 의 대처는 OQ-00-8 로만 열었다.
- OQ-00-8 번호는 기존 OQ-00-* 와 겹치지 않음(grep 확인).
