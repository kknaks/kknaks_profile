# [frontend] 직원 스케줄 화면 — Delivery #370 WP S4

너는 **day `frontend` 워커**다. **앞 맥락이 없다** — 아래가 전부다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 `AGENTS.md` 「웹 화면」 · `README.md` · `scripts/frontend/README.md`(#369 모듈 구조 · 도구 표)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` (브랜치 `kknaksss/day-happycall-schedule` · PR 대상 `dev`). **스케줄 백엔드는 이미 미커밋으로 들어가 있다**(리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-schedule-1-report.md` — **§FE 계약이 네 계약**). **같은 트리에서 backend 워커가 해피콜 백엔드를 동시에 작업 중**(`backend/day/` 의 models · services · routers · emr 등) — 너는 아래 allowed_paths 만.

## 1. SSOT — 먼저 읽을 것

- **화면 정본 = 시안**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/`(`schedule.html` 장면 해시 `#V1` · `#V1-edit` · `#R1` · `#R1-submitted` · `#R1-pending` · `#R2` · `work-settings.html` · `schedule.js` 동작 · `schedule.css` · `README.md`) + `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/STAFF-SCHEDULE.md`(§3 화면 규칙 · §6 코드 지도). **시안 동작을 그대로 옮긴다**(칠하기 · 끌기 · 팝오버 · 바뀐 칸만 갱신 · 접기 · 상세 · 빨간/파란 점 · 충돌 목록).
- **계약**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/spec-013-staff-schedule.md`(장면 규칙 · 막힘 · OQ 기본값) + BE 리포트 §FE 계약(라우트 · 템플릿 이름 · 컨텍스트 · `schedule_json` · 쓰기 몸통 · 오류 코드).
- 시안이 빌린 dev 부품: 원내 현황 상세 `day-hb-*` = `backend/day/styles/hospital-board.css` · 팝오버 위치 = 기존 `ui/pop.js placePop`(CSS 앵커 대신).

## 2. 배경

관리 레일 › 「스케줄 조회」 · 「스케줄 등록」 · 설정 › 「근무 설정」 · 직원 설정 상세의 팀/직급 칸을 시안대로 실제 화면으로 만든다. 서버는 끝나 있다.

## 3. 계약

BE 리포트 §FE 계약 그대로 소비. 라우트 · 키 · 몸통을 바꿔야 하면 **멈추고 보고**(backend 코드 수정 금지).

## 4. 할 것

1. 템플릿: `schedule.html` · `schedule_register.html` · `work_settings.html` · `partials/staff_settings_detail.html` 팀/직급 고르기(`can_edit_placement` 일 때) · `templates/icons.html` 에 `stethoscope`(시안 `schedule.html` 레일 「관리」 svg).
2. JS: `backend/day/js/` 에 새 모듈(시안 `schedule.js` 를 모듈로 · 데이터는 `schedule_json` / `work_json` 에서) + **`names.js` 맨 끝 한 줄** · 다른 모듈 이름은 `names.js` 에서만 · 다른 모듈 let 은 setX.
3. CSS: `backend/day/styles/` 에 새 파일(시안 `schedule.css` · 토큰만 · `sc-` 접두) + **`app.css` @import 맨 끝 한 줄** · 상세는 `hospital-board.css` 재사용.
4. 생성물: `scripts/build-js.sh` · `scripts/build-css.sh` 로 `static/day.js` · `day.css` 다시 만들기(손으로 고치지 않음).
5. 쓰기: JSON + `X-CSRF-Token` · 실패 = `X-Day-Error` 코드별(409 stale → 다시 읽기 · 안내 글자 비움 — OQ-SC-17 · 28) · 403 화면.
6. 문구: **시안 글자 그대로.** 시안에 없는 글자는 짓지 말고 비운다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/templates/` · `backend/day/js/` · `backend/day/styles/` · `backend/day/static/`(생성물만 · 스크립트로) · `backend/tests/day/` 의 화면 · 프런트 테스트
- **금지**: models · services · routers · emr · migration(backend 워커 영역) · 해피콜 화면
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/fe-schedule-1-report.md`

## 6. 진행

1. AGENTS.md 웹 화면 · 시안 전부 열기 · BE 계약 → 비슷한 기존 화면(설정 · 원내 현황) 템플릿 · 모듈 구조 확인.
2. 템플릿 → JS 모듈 → CSS → 빌드 → 화면 테스트(TestClient 로 전체 페이지 · 장면 컨텍스트 렌더 · `schedule_json` 실림).
3. 리포트에 **장면별 대응 표**(시안 장면 → 라우트 · 상태 · 확인 방법)와 시안과 다르게 한 곳 목록.

## 7. 범위 제약 — 하지 말 것

- 로컬 스택 · 브라우저 · docker 금지(e2e 는 qa). 커밋 금지. 인라인 스크립트(`schedule_json` 의 application/json 블록 외) 0 · HTML `style=` 0 · 새 색 0.
- **시험은 직렬로**(같은 트리 backend 워커와 겹치지 않게 네 시험 파일만 → 마지막 `scripts/check.sh` 의 프런트 부분이 있으면 1회).

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. scripts/build-js.sh · build-css.sh 1회 · 프런트 lint(names.js 직접 import 금지 검사) 1회. 인라인 스크립트 0 · 손 CSS 는 새 styles 파일에만(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_a37f00f8-75ce-4e83-88c2-6b9e61b32964 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
