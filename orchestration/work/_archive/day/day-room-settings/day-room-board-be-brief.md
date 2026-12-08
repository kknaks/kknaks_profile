# [backend] 설정 「시술실 관리」 — WP-0 데이터 · WP-1 KOS 쓰기 · WP-2 서버 쪽 · WP-3 배정 목록 거름 (Delivery #335)

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(브랜치 `kknaksss/day-room-settings` · base **origin/dev `6536b08f`** · alembic head 0040) → PR 대상 `dev`(PR 은 코디). 먼저 레포 루트 `AGENTS.md`. ⚠ 너는 맥락이 없다 — 아래가 전부. 화면 쪽(templates · static · styles · 화면 라우터)은 다음에 frontend 워커가 이 워크트리에서 이어 한다.

## 1. SSOT — 먼저 읽을 것

- **Delivery**: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/335 (계약 · Acceptance A1 ~ A6 · phase WP-0 ~ 3) — `gh issue view 335 -R MediSolveAIDev/CENTURION_DAY`
- **스펙(정본)**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-010-room-settings.md` 전체 · `spec-000-data-model.md` 개정 ⑨(§2.2.0 · 2.2.4 · 2.2.6 · 2.2.8 · §3 06 zone · room · room_type · room_type_job_role) · `spec-002` 개정 ㊲ · `spec-007` 고침 13 · `spec-008` 개정 ④.
- **구현 자리 힌트**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/survey-impl-report.md`(파일:줄 · §1-3 · §2 · §3 · §4 · §7 · §8) · 검수 `review-doc-1-report.md` · `review-doc-2-report.md` §3(코드 대조).
- **선례(같은 꼴)**: #334 `backend/day/services/staff_role_management.py`(큐 종류 쓰기 · `check_create` → `refs.link` → `sync_tables.*.write`) · `emr/kos/staff_management.py`(보내기 직전 KOS 읽어 그대로 싣기) · `services/emr_sync.py:256-266`(`confirmed_since` 가드) · `emr/outbox_delivery.py:469-494 · 531-562` · `services/write_kinds.py` · `emr/write_kinds.py`.
- KOS HAR: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/방구역생성수정순서조정.har` · `INDEX.md`(경로 · 본문 키만 — 값 옮기지 마라).

## 2. 할 것

- **WP-0**: migration `0041`(room_type · room_type_job_role · occupant_kind enum · room 칸 6 · zone 칸 2 — 동기화 INSERT 가 모르므로 NULL 허용 / server_default · sync_contracts 에 넣지 않음) · 모델 · 식별자 · enum. A1: upgrade · downgrade · 동기화 upsert 가 새 칸을 지우지 않음.
- **WP-1**: 쓰기 종류 6(Z1 ~ Z3 · R1 ~ R3 — 스펙 표 그대로) · 업체 인터페이스 · KOS 발송(create 응답 dict 반환 · R1 · Z1 = create → reorder 한 행 · `reorderFailed` · `update-room` 은 보내기 직전 `roomCategoryIds` 읽어 그대로 · reorder 목록 = 보내기 직전 KOS 읽기) · 확인 함수(`Refs.link` + DAY 칸 · 섞인 저장 한 번에 반영) · 순서 키 · 기준 정보 회차 가드(**구역 · 방 행 쓰기만 버림 — 예약 그룹 정원의 구역 연결은 그대로**, 검수 W2) · 연결 없는 병원 = DAY 만 바로 confirmed. A2.
- **WP-2 서버 쪽**: DAY 전용 쓰기 D1 ~ D4 · 서버 검사(겹침 · 구역 크기 줄이기 · 타입 삭제 막힘 · 반영 대기 중 같은 구역 409 · 막는 동작 입구 없음) · 화면이 부를 서비스 · 조회 · presentation · DTO · policies. **화면 라우터 · 템플릿 · JS · CSS 는 만들지 마라** — 대신 frontend 가 쓸 **서비스 함수 · 조회 함수 · 반환 DTO 목록(이름 · 인자 · 필드)** 을 리포트에 계약으로 적어라.
- **WP-3**: 배정 목록 거름 4곳(접수 관리실 · 방 옮기기 · 방별 순 · ext `/rooms`) = 혼합 + 타입 없음(지운 타입 포함) · 목록 밖 방 이동 = 400 `invalid_request`. A4.

## 3. 구현 단계

1. **쓰는 곳 전수 grep 먼저**(목록 아님): `Room` · `Zone` · `sort_order` · 방 목록 쿼리 · `Skipped("assign_room")` · `world.rooms` · `rooms()` · ext rooms · `KIND_SENDERS` · `CHECKS` · `confirmed_since` — 표로 보고.
2. WP-0 → WP-1 → WP-2 서버 → WP-3 순. 시험은 각 WP 의 것만.
3. 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/be-1-report.md` — 변경 파일 · grep 표 · 시험 수치 · **frontend 계약** · 스펙과 다르게 한 곳(이유).

## 4. allowed_paths

- `backend/`(단 `backend/day/templates/` · `backend/day/static/` · `backend/day/styles/` · 화면 라우터(`routers/` 의 웹 화면 파일 — api 제외)는 제외 · `menu.py` 는 frontend 몫) · `backend/migrations/versions/` · 관련 테스트.

## 5. 하지 말 것

- 커밋 · push · PR 금지. 로컬 스택을 띄우거나 KOS 에 실제 쓰기 금지(e2e 는 QA) · 사용자 포트 · 프로세스 금지.
- 전체 `scripts/check.sh` 금지(관련 시험만). 스펙에 없는 정책을 지어내지 마라 — 막히면 질문.

## 6. 검증

```
cd backend && uv run pytest -q <만들거나 고친 테스트 파일만> · uv run ruff check <만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 실행 못 한 검증은 사유와 함께 pending
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.**

```bash
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_c5a91be4-a5c9-4022-9a67-362ea6e01472 \
  --type worker_done \
  --task-id <preamble 의 taskId> \
  --dispatch-id <preamble 의 dispatchId> \
  --subject "backend 완료: 시술실 관리 WP-0 · 1 · 2서버 · 3" \
  --body "변경 파일 / 요약 / 시험 수치 / frontend 계약 위치 / 미결"

orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] backend 완료 — 시술실 관리 서버. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] backend: <질문>" --enter`
