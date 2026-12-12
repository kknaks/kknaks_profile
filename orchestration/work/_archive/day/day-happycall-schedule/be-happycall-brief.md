# [backend] 해피콜/리마인드 백엔드 — Delivery #370 WP H1 · H2 · H3 · H4

너는 **day `backend` 워커**다. **앞 맥락이 없다** — 아래가 전부다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` (브랜치 `kknaksss/day-happycall-schedule` · PR 대상 `dev`). **스케줄 백엔드(S1~S3)가 이미 미커밋으로 들어가 있다**(리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-schedule-1-report.md` — migration 번호 · 레일 「관리」 · 권한 키 · 메뉴 구조를 거기서 확인). 그 변경은 지우거나 바꾸지 마라. **같은 트리에서 프론트 워커가 스케줄 화면(`backend/day/templates/` · `js/` · `styles/`)을 동시에 작업 중** — 그 경로는 건드리지 마라.

## 1. SSOT — 먼저 읽을 것

- **Delivery Issue** #370(`gh issue view 370 --repo MediSolveAIDev/CENTURION_DAY`) — WP H1~H4 · 완료 조건 A1 · A3 · A5. 같은 내용 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery-1-report.md`.
- **계약(SPEC)** — `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/spec-014-happycall.md` 전체(고침 1 · 2 포함) ← SoT. **여기 없는 건 발명하지 마라.** OQ-HC-* 는 **기본값대로**. 개정: `spec-000` ㉖ · `spec-012` 고침 8(+고침 1 · 2) · `spec-002` ㊻ · `spec-007` 고침 26 · `spec-006` ㉓.
- 조사: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/research.md`(행 수명 · 귀가 입구 셋 · 진료항목) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/happycall-research.md`(예약 입구 전수 · 사라짐 → 되살림 · 소켓)
- 검수 리포트(구현 함정이 적혀 있다): `review-doc-happycall-1-report.md` F1 · W3~W6 · `review-doc-happycall-2-report.md` N1~N3(같은 폴더)

## 2. 배경

해피콜(귀가 뒤 n일) · 리마인드(방문 n일 전) 연락 줄을 DAY 가 만들고, 직원이 수동으로 연락한 뒤 체크한다. 실제 발송 기능은 없다.

## 3. 계약 (프론트 워커가 이대로 소비)

- 라우트 · 응답 칸 · 폼 필드 · 오류 코드는 SPEC-014 이름 그대로(「제안」이면 그 이름).
- 리포트 §「FE 계약」에 **설정 목록 · 모달(진료항목 검색 결과 칸 포함) · 고객관리 목록 · 체크 · 기간 요약 · 방문 상세**의 라우트 · 컨텍스트 키 · 폼 필드 · 오류 코드를 표로.

## 4. 할 것

**H1 데이터 · 설정** — migration(스케줄 다음 번호 · downgrade) · `happycall_*` 표(`happycall_type_item` = id PK + 부분 유일) · 종류 CRUD · 진료항목 검색(검색 옵션 다섯) · 끔/삭제 때 체크 안 된 앞날 줄 지움(오늘 포함 · OQ-HC-25)
**H2 해피콜 생성** — 귀가 대기 입구 셋 · 생성 함수 하나 · 멱등 (방문, 주기) · 작업 행 FK(`*_composition` 금지) · 적용일 이후 귀가만 · 귀가 대기 취소 = 지움. **입구 ②③ = `home()` · `undo_home()` 의 `_flow` 뒤 같은 transaction 에서 늘 부르고, KOS 쓰기로 savepoint 가 되돌려지면 확인 뒤 `write_stage.apply` 재생 차이에서 다시(멱등) · `happycall_*` 는 `VISIT_TABLES` 밖**(N3). 입구 ① = `apply_schedules` 에서 **작업(`_apply_tasks`)까지 다 쓴 뒤** 판정(W5).
**H3 리마인드 + 미래 소켓** — `apply_schedules` 앞 행(`before`) 비교: 생성 · 날짜 변경(안 보낸 줄만 다시 계산 · 지난 날짜면 그대로 두고 기한 지남) · 취소 · 노쇼 · 삭제(보낸 줄 남김 · 안 보낸 줄 소프트 딜리트) · 다른 날 옮김(사라짐 → 되살림) 사이 줄 안 지움 · 선택 진료항목 = 희망 시술 · 미리 만든 작업 · 다시 반영 때마다 다시 판정 · 사용 중 리마인드 0 이면 아무것도 안 함. 소켓: `updated` 일정 날짜 ≠ 오늘 → 그 한 건 KOS 상세 다시 읽기 → `save_visit_snapshot`(새 고객 포함 · **옛 스냅샷 가드 켬** — N1) · 읽는 중 온 이벤트는 끝난 뒤 한 번 더 · 404 = KOS 삭제와 같게(방문 잠금 · `deleted_at` + 같은 지움 함수 · FR1 예외 하나). 리스너는 여전히 DB 에 안 쓴다(worker 태스크).
**H4 고객관리 서버 · 탭** — 고객 레일 헤더 탭 「고객관리」(`web.py` 고정 분기 고침) · 목록(한 줄 = 고객 · 연락 날짜 · 칩 · 숨김 · 타입 필터 · 기본 = 오늘 · 방문일 기간) · 체크(누가 · 언제) · 기간 요약 셈 · 방문 상세(고객 · 연락 · 직원 메모 · 시술 내역 — 원내 현황 상세 데이터 꼴 · 고객/방문 기준 새 조회) · 상담실장 빈 칸 「없음」.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/`(models · enums · dtos · services · policies · queries · routers · emr · web.py · menu.py) · `backend/alembic/` · `backend/runtime/` · `backend/tests/`
- **금지**: `backend/day/templates/` · `js/` · `styles/` · `static/` · 앱 · deploy · 스케줄 코드 수정(맞물림이 필요하면 멈추고 보고)
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-happycall-1-report.md`

## 6. 진행

1. 바뀌는 곳 **전부 grep**(`apply_schedules` · `_flow` · `home(` · `undo_home` · `write_stage.apply` · `schedule_listener` · `schedule_signal` · `save_visit_snapshot` · 고객 레일 탭) 표 → H1 → H2 → H3 → H4.
2. 새 시험: 입구 셋 각각 줄 생성 · 두 번 돌아도 한 줄 · 되돌림 · 끔 · 리마인드 생성/날짜 변경/취소/노쇼/삭제/옮김 · 선택 진료항목 · 소켓 미래 한 건(가드 · 404 · 한 번 더 · 새 고객) · 목록 셈 · 체크.

## 7. 범위 제약 — 하지 말 것

- 새 정책 금지(OQ 기본값 외). 로컬 스택 · KOS 실호출 · docker 금지(e2e 는 qa). 커밋 금지. 실제 문자 발송 코드 금지.
- **시험은 직렬로**(병렬 금지 · 같은 트리 프론트 워커와 겹치지 않게 pytest 는 네 시험 파일만 → 마지막 `tests/day` 한 번).

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 마지막에 uv run pytest -q tests/day 1회 · mypy 1회. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
