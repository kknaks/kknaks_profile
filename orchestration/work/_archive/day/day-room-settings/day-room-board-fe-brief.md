# [frontend] 설정 「시술실 관리」 화면 — WP-2 화면 (Delivery #335)

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(브랜치 `kknaksss/day-room-settings` · base origin/dev `6536b08f`). **backend 가 서버 쪽을 미커밋으로 남겼다(35개 파일) — 그 위에 이어 짓는다. backend 파일은 고치지 마라**(계약이 모자라면 질문). 먼저 레포 루트 `AGENTS.md`(웹 = Jinja2 + HTMX + `static/day.js` 하나). ⚠ 너는 맥락이 없다 — 아래가 전부.

## 1. SSOT — 먼저 읽을 것

- **스펙(정본)**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-010-room-settings.md` — §2 장면 S1 ~ S12c · 「시안과 다른 곳」 표(결정이 우선) · §3 DAY 전용 쓰기 · 서버 검사 · 결과 모달 글자 · OQ 기본값(OQ-RS-6 새 타입 = 혼합 · RS-8 혼합 칸 = 타입 이름 + 정원 · RS-18 결과 모달 제목 = 「시술실 관리」 — 사용자 확정).
- **시안(화면 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/design/settings-rooms-v4.html` + `design/rooms-data.js` — 브라우저로 열어 장면 `#S1` ~ `#S12c` 를 직접 본다. **구조 · 간격 · 글자 · 부품 그대로.** 시안에 없는 문구는 짓지 마라(스펙이 정한 결과 모달 글자만 예외).
- **디자인 기준판**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/reference/2026-12-03-day-design/`(kit.html 견본 부품 · README). 오른쪽 사이드바 = 예약 현황 오른쪽 패널과 1:1.
- **backend 계약**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/be-1-report.md` §4(서비스 함수 11 · DTO 필드 · presentation · policies) · §5 · §6-1(구역 · 방 쓰기 결과 다시 보기는 `room_settings.read_write` — 기존 `GET /settings/changes/{event_id}` 는 직무만 읽는다).
- **선례(같은 꼴)**: 기존 설정 화면 `routers/staff_settings.py` · `templates/staff_settings.html` · `partials/staff_settings_*.html`(특히 `staff_settings_write_result.html` 결과 모달) · `static/day.js` 설정 코드(`data-day-settings-*`) · `menu.py:68-75`(헤더 탭).

## 2. 할 것

1. 헤더 탭 셋째 「시술실 관리」(`menu.py`) · 화면 라우터 `routers/room_settings.py`(경로는 스펙 · backend 계약대로 — 예시 `/settings/rooms`) · `main.py` 등록 · 권한 = 기존 설정과 같게.
2. 템플릿 · 조각: 도면(구역 탭 · 모눈 · 방 칸 평문 · 「도면에 놓지 않은 방」) · 사이드바 「구역 / 방 | 룸 설정」 · 방 상세 · 룸 타입 목록 · 상세(**혼합 = 「배치 직원」 + 「내원 상태」 두 줄** — 시안엔 없음, 스펙대로) · 구역 창 · 확인 창 · 결과 모달.
3. `static/day.js`: 도면 끌기 · 크기 · 겹침 막힘 · 순서 끌기 · 구역 탭 끌기 · 구역 크기 · 저장 → 서버 · 6초 결과 · 「반영 중」 다시 보기 · 409 처리. CSS 는 `styles/app.css` → 빌드 `static/day.css`(레포 규칙대로).
4. 막는 동작(방 삭제 · 방 구역 옮기기 · 구역 기본 바꾸기)은 **입구를 두지 않는다**.

## 3. allowed_paths

- `backend/day/routers/`(웹 화면 라우터 — api 제외) · `backend/day/templates/` · `backend/day/static/` · `backend/day/styles/` · `backend/day/menu.py` · `backend/day/main.py`(등록만) · 화면 시험(`tests/` 의 web · architecture 화면 문구 · `scripts/frontend/tests/*.test.mjs`).

## 4. 하지 말 것

- backend 파일(models · services · queries · policies · presentation · dtos · emr · migrations) 수정 금지 — 모자라면 질문.
- 커밋 · push · PR 금지. KOS 에 실제 쓰기 금지 · 사용자 포트 · 프로세스 금지(로컬 화면 확인이 필요하면 네가 띄운 것만 · 끝나면 내린다 · KOS 시스템 계정 자리 쓰지 마라).
- 전체 `scripts/check.sh` 금지(관련 시험만).

## 5. 검증

```
cd backend && uv run pytest -q <만들거나 고친 화면 시험만> · uv run ruff check <만진 파일> · 프런트 시험(node --test scripts/frontend/tests/<관련>) · CSS 빌드 — 각 1회. 장면 S1 ~ S12c 화면 캡처는 QA 가 한다(너는 렌더 한 번 확인만). 실행 못 한 검증은 사유와 함께 pending
```

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/fe-1-report.md` — 변경 파일 · 장면 ↔ 템플릿 · JS 대응 표 · 시험 수치 · 시안과 다르게 한 곳(이유).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.**

```bash
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_1c33e143-5e6e-42ba-993b-f12503395e08 \
  --type worker_done \
  --task-id <preamble 의 taskId> \
  --dispatch-id <preamble 의 dispatchId> \
  --subject "frontend 완료: 시술실 관리 화면" \
  --body "변경 파일 / 요약 / 시험 수치 / 시안과 다른 곳 / 미결"

orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] frontend 완료 — 시술실 관리 화면. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] frontend: <질문>" --enter`
