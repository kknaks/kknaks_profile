# [backend] 3차 — B: 예약 상세 모달 직원 메모 읽기 맥락 · 특이사항 원천 (Delivery CENTURION_DAY#362)

같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` · 같은 브랜치. **A 는 코디가 커밋했다(HEAD `34da6cb4`) — 그 위에서.** `write_stage.py` · `outbox_delivery.py` · `outbox_persistence.py` · 차트 모듈을 건드리게 되면 끝에 2b 절차(정형 검증 sync)를 다시 돌려라. frontend 워커가 같은 워크트리에서 템플릿 · static · styles · routers(api 제외)를 동시에 고친다 — **그 경로는 건드리지 마라.**

읽을 것: `gh issue view 362 -R MediSolveAIDev/CENTURION_DAY` · SPEC(#990 · `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec`) `spec-007` 고침 24(+ 고침 1) · `spec-000` ㉒ · ㉓ · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ② · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/fix-1-report.md`(원인 · 후보 A · B · 파일:줄) · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2.

## 계약 (backend ↔ frontend · 이대로)

- backend 는 예약 상세 읽기(`services/reservation_detail.py` `detail_view`)에 **`staff_memo`** 키를 더한다 = 지금 고객 차트가 쓰는 `services/customers.py` `memo_context` 와 **같은 값 · 같은 꼴**(`customer` · `memo_token` · `memos` · `staff_names`) — 새 꼴을 만들지 않는다. 고객 id 는 지금 `detail.customer.customer_id`.
- frontend 는 라우터 · 템플릿에서 `chart_path`(= `/customers/{customer_id}/chart` — 기존 쓰기 API 그대로) · `admin`(`sessions.grants` — 고객 차트와 같은 방식)을 붙여 **공용 메모 부품**을 그린다. 쓰기 API(`routers/customers.py` `/chart/memos/{operation}`)는 그대로 쓰되, 응답 조각 · 토스트 대상이 예약 모달에서도 맞게(조사 §2-12 2 · 4).
- 특이사항: 템플릿 줄(`reservations_detail.html` 「특이사항」 `cu.notes`)은 그대로 · 값의 원천만 backend 가 바꾼다.

## 할 것

1. `detail_view` 에 `staff_memo`(위 계약). 읽기 쿼리 하나 늘어남 — N+1 없게.
2. 특이사항 원천(fix-1 후보 A + B · 사용자 결정 · C 안 함):
   - A: KOS 키 보충 `emr/kos/mapper_kos_keys.py` `customer_row` 에 `memo → customer_notes`(`text()` 같은 규칙).
   - **A2(사용자 12-10 · review-doc-2 F1)**: 1시간 회차(`services/emr_kos_keys.py` `apply_customer_pages` 근처)는 지금 오늘 방문 고객만 읽는다 → **오늘 일정(예약 포함)에 있는 고객**의 고객 상세 `memo` 도 1시간마다 읽어 `customer_notes` 를 맞춘다(`get-visitor` 단건 등 · 새 고정 한도 만들지 마라 · 지금 회차 관례). 내일 이후 · 지난 날은 범위 밖. 모달 열 때 다시 읽기 안 함.
   - B: 일정 동기화가 `customer_notes` 를 쓰지 않게(`emr/kos/mapper.py:338` · `emr/sync_schedule_customers.py:58` · `emr/sync_tables.py:291` — 생성 파일이면 생성 도구로 · fix-1 표). 고객을 **처음 만들 때**도 일정 사본을 안 쓰는지 SPEC 대로.
   - 파트너 가드(`sync_partner_guards`) · 백필 경로 · ext 단건 경로가 어긋나지 않나 확인.
   - **`get-visitors` 목록 응답에 `memo` 가 실제로 실리는지** — 레포의 KOS HAR/픽스처 · 매퍼 시험으로 확인하고, 실물 확인은 코디가 dev 에서(보고에 「실물 미확인」 표시).
3. 시험: `staff_memo` 맥락 · A(목록 memo → customer_notes) · B(일정 사본 빈 값이 덮지 않음 — fix-1 의 그 고객 꼴) · 바꾼 파일 시험만 + 마지막 `./scripts/test.sh -q backend/tests/day/emr` 1회 · ruff · mypy.

금지: 템플릿 · static · styles · routers(api 제외) · migration · 앱. 커밋 금지.

보고 `be-3-report.md` 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] backend 3차(B) 완료" --enter`
