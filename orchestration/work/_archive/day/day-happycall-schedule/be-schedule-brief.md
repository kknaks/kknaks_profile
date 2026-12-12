# [backend] 직원 스케줄 백엔드 — Delivery #370 WP S1 · S2 · S3

너는 **day `backend` 워커**다. **앞 맥락이 없다** — 아래가 전부다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 루트 `AGENTS.md`(#369 뒤 웹 구조 · 계층 규약)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` (브랜치 `kknaksss/day-happycall-schedule` · base origin/dev `e10ee459` · alembic head 0049) → PR 대상 `dev`(PR 은 코디가). **너 혼자 쓴다.** 이번 범위는 **스케줄 백엔드만** — 화면(템플릿 · JS · CSS)과 해피콜은 뒤 워커 몫.

## 1. SSOT — 먼저 읽을 것

- **Delivery Issue**: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/370 (`gh issue view 370 --repo MediSolveAIDev/CENTURION_DAY`) — WP 표 · 완료 조건 A1 · A2 · A4 · A6. 같은 내용 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery-1-report.md`.
- **계약(SPEC)** — mediness 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/`:
  - `spec-013-staff-schedule.md` 전체 ← 계약의 SoT. **여기 없는 건 발명하지 마라.** OQ-SC-* 는 **기본값대로** 구현한다.
  - `spec-000-data-model.md` 개정 ㉕(staff team · rank · work_shift_type group 6값 · kind · staff_work_day source · schedule_* 표) · `spec-011-hospital-board.md` 고침 7(출근 = 확정본) · `spec-010-room-settings.md` 개정 ⑦(근무 설정 탭) · `spec-002-procedure-board.md` 개정 ㊺(`schedule` 키)
- 조사(코드 사실 · 파일:줄): `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/schedule-research.md`
- 시안(동작 참고 · 화면은 뒤 워커): `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/STAFF-SCHEDULE.md` · `pages/manage/schedule/schedule.js`(`merge()` · `teamState` · 셈)

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/para/areas/concept/db/as-of-visibility.md` — 작업본 · 제출본 · 확정본 「누가 무엇을 보나」를 서버 판정으로.

## 2. 배경

직원 스케줄을 DAY 에서 짜고 확정한다. 확정한 것만 `staff_work_day` 에 써서 원내 현황 출근이 확정본을 읽게 한다. 지금 근무표는 넣기 명령(`runtime.staff_roster`)이 넣은 출근 행뿐이다.

## 3. 계약 (프론트 워커가 이대로 소비)

- 화면 · API 경로 · 응답 칸 · 오류 코드(409 `schedule_stale` 등)는 **SPEC-013 이름 그대로**. 스펙에 이름이 「제안」이면 그 이름을 쓴다.
- 끝에 리포트 §「FE 계약」에 **라우트 · 템플릿이 받을 컨텍스트(또는 JSON) 키 · 폼 필드 · 오류 코드**를 표로 적어라 — 프론트 워커가 이것만 보고 붙인다.

## 4. 할 것 (WP 순서)

**S1 데이터** — migration 0050~(새 번호 · downgrade 있게) · 모델 · enum
- `staff.team` · `staff.rank`(DAY 소유 · **KOS 동기화 SyncTable 소유 칸 밖 · 덮지 않음**) + 처음 값(013 처음 값 표 · migration 이 기존 행 전부 · 그 뒤 **그 회차 insert 된 새 행만** — `team IS NULL` 로 판정 금지 · OQ-SC-27)
- `work_shift_type.group` 6값(오전/오후 반차 · 복지 반차 나눔) · `kind` 칸 · 「직접 입력」 행 처리(013 대로) · 기본 행 상수 옮김(8행 · kind 포함 · migration 과 짝 · 시험이 지킴)
- `staff_work_day.source` 에 `schedule` · `schedule_*` 새 표 전부(칸 · 제약 · 유일 키 · `merge_version_id` 포함) · 권한 키 `schedule`
**S2 서버** — 조회 · 등록 · 임시저장 · 제출 · 총괄 초안 · 3방향 병합(시안 `merge()` 표 4줄 · 빈 칸도 값) · 충돌 · 확정 · 조회 [저장] → `staff_work_day`(빈 칸 = 종일 행 · 쉼 = kind) · 편집 판정(팀 · 직급 · Rule 1 · `DAY_ADMIN_EMAILS` = 총괄) · revision 409 · 병원 × 달 잠금 · 원내 현황은 그대로 읽게(011 고침 7 확인 시험)
**S3 메뉴 · 은퇴 · 변환 · 설정 쓰기**
- `menu.py` 레일 「관리」(아이콘 · 보임 = 아래 탭 하나라도 · 링크 = 보이는 첫 탭) + 헤더 탭 · **prod 임시 분기(`PROD_HREFS` · `board_only()`) 제거** · 근무 설정 탭(설정 헤더 끝)
- `runtime.staff_roster` 넣기 명령 은퇴(코드 · 시험) · **`scripts/seed_demo_roster.py` 는 남긴다**(로컬 e2e 변환 입력 — 넣는 길은 013 대로)
- `runtime.schedule_convert`(12월 변환 · `--dry-run` 이 X · W 수 출력 · 행 없음 = 휴무 · 대상 = 다섯 팀 활성 · 직접 입력 = 종일 · 시각 스냅샷 남김 · 확정 v1)
- 근무 설정(근무 유형 표 · 같이 볼 팀) · 직원 설정 팀/직급 저장(권한 = `may_manage_staff_settings`) — **서비스 · 라우터 · 폼 처리까지**(템플릿은 프론트 워커)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/`(models · enums · dtos · services · policies · queries · routers · menu.py · runtime) · `backend/alembic/`(새 migration) · `backend/runtime/` · `backend/tests/` · `scripts/seed_demo_roster.py`
- **금지**: `backend/day/templates/` · `backend/day/js/` · `backend/day/styles/` · `backend/day/static/` · 앱 · deploy · 해피콜
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-schedule-1-report.md`

## 6. 진행

1. AGENTS.md · SPEC-013 · 조사 → 바뀌는 곳 **전부 grep**(`staff_work_day` · `work_shift_type` · `group` 값 비교 · `staff_roster` · `PROD_HREFS` · `board_only` · `RAIL`) 해서 표 → S1 → S2 → S3.
2. 새 시험: migration up/down · 처음 값(기존 · 새 행 · 운영이 비운 팀 안 채움) · 동기화가 team/rank 안 덮음 · 병합 4줄 · 충돌 → 확정 막힘 · 확정 → staff_work_day(빈 칸 종일 · 쉼 kind) · 409 · 편집 판정 · 변환 dry-run 수 · 메뉴 보임/링크 · prod 분기 제거.

## 7. 범위 제약 — 하지 말 것

- 새 정책 금지(OQ 기본값 외). 로컬 스택 · KOS 호출 · docker 띄우기 금지(e2e 는 qa). 커밋 금지.
- **시험은 직렬로** — pytest 를 병렬(-n · 여러 터미널)로 돌리지 마라(메모리 부하 사고 12-11). 바꾼 시험 파일만 + 마지막에 `uv run pytest -q tests/day` 한 번 · mypy · ruff 각 한 번.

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
