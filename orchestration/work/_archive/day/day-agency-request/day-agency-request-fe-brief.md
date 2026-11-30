
# [frontend] SPEC-008 개정 ① 에이전시 — WP-3 화면 `/agency`(시안 v6 · 반응형) + 병원 쪽 보낸 쪽 이름 자리

너는 **day `frontend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

⚠ **backend 워커가 같은 워크트리에서 동시에** models · migrations · services · `routers/api/` · tests(web 제외) · `pyproject.toml` 을 만든다 — 건드리지 마라. 너는 A1 ~ A7 · E1 ~ E8 을 **계약(delivery-1-report · SPEC-008)대로 부른다** — 서버가 아직 없으면 계약대로 짜고 화면 테스트는 응답을 흉내 내라. **너는 앞 맥락이 없다.**

## 1. SSOT — 먼저 읽을 것

- **Delivery Issue #304**(승인됨 · plan-approved) — `gh issue view 304 --repo MediSolveAIDev/CENTURION_DAY`(Target Delta · Acceptance · Non-Goals · Review Surface)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery-1-report.md` ← **WP-0 ~ WP-3 표 · BE ↔ FE 계약(A1 ~ A7 · E1 ~ E8 · 인증 · 오류). 둘 사이 계약은 이것**
- SPEC-008 개정 ① `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md`(mediness#973 · `881fb905` · **정본** — main 머지 전) — §2 에이전시 페이지 · §3 계정 · 토큰 · 인증 범위 · A1 ~ A7 · 한도 · Rule 10 ~ 14 · 케이스 매트릭스 · OQ · 같은 폴더 `spec-000-data-model.md` ⑤
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-28-agency-request/agency-request-decisions.md`(AQ1 ~ AQ19) + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/_RESUME.md` §2 2026-11-28 행(원장 · 상담사 칸 되살림 · 직원 목록 A7 · 금액 규칙)
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/research-1-report.md`(코드 파일:줄 근거)
- 코드 레포 `AGENTS.md`(이 워크트리 루트)

**질문하지 말고 기준으로 정해라**: SPEC-008 에 있으면 그대로 · 화면 = 시안 v6 · 글자 = SPEC-008 §2 「에이전시 임시 글자 목록」(없는 글자는 비움) · 데이터 없는 칸 = 빈 값. 이 기준으로도 안 정해지는 것만 코디에게. 열린 OQ(Q04 문구 · Q37 · Q39)는 SPEC 기본값대로 짜고 막지 마라.

**기대는 개념** — 해당 없음.
- 확정 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/design/20261127_에이전시요청_v6.html`(생김새 · 문구 정본 · 약 4MB — base64 빼고 grep) · 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/agency-design-2-report.md` ~ `agency-design-6-report.md`(새 CSS 클래스 · 배치 · ⑤ 기본값) · 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/design/agency-v6-*.png`

## 2. 배경 / 무엇을 바꾸나

외부 에이전시용 화면 `/agency` 를 같은 서버 · 같은 도메인에 낸다. 화면은 **ext JSON 을 Bearer 토큰으로 부르는** 정적 JS(쿠키 · CSRF 없음 · 토큰 = `sessionStorage`). 선례 = 고객 문진 웹 `/q`(조사 Q3 · `ASSET_NAMES` · CSP 그대로). 병원 쪽 예약 요청 목록 · 상세 · 알림의 「링키」 고정 글자 자리를 **보낸 쪽 이름**으로(Rule 14 — 값은 BE 가 줌).

## 3. 계약

`delivery-1-report.md` 「BE ↔ FE 계약」 + SPEC-008 §2 · §3. 칸 이름을 바꾸지 마라.

## 4. 먼저 읽을 핵심 파일

조사 Q3(정적 화면 선례 · CSP · 반응형) · 문진 웹 `/q` 라우터 · 템플릿 · 정적 JS · `templates/login.html` · `partials/login_card.html`(로그인 모양 · 「DAY for agency」) · `templates/partials/reservations_request_list.html:23` · `reservations_request_window.html`(병원 쪽 「링키」 자리) · 기준 CSS 토큰 · 부품(시안 v6 리포트 ③)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/routers/`(api 제외) — `/agency` 페이지 경로 하나
- `backend/day/templates/` · `backend/day/static/` · `backend/day/styles/` — 에이전시 화면 · 병원 쪽 보낸 쪽 이름 글자 자리
- `backend/tests/day/web/` — 화면 테스트

## 6. 구현 단계

1. `/agency` 페이지 경로 · 템플릿 한 장 · 정적 JS · CSS(DAY 토큰 · 부품만 — 새 색 0)
2. 화면(시안 v6 전부): 로그인(L1 · L2) · 머리(에이전시 \| 병원 · 로그아웃) · 왼쪽 줄 「요청」 · 탭 요청 현황(3칸 · 답변 대기중 묶음 · 요청 일시 · 카드 순서 = 마지막 버전 `receivedAt` 최신 위) · [새 요청] 폼(판정 표시 A3 · 시간 표 A4 · 지정 원장/상담사 A7 · 검증) · 스레드(버튼 규칙 SPEC-008 §2) · 요청 목록(조회 줄 · 상태 다중 선택 칩 · 합계 셋 · 표 · 품목 접기 · 취소선 · 상세 모달 · 엑셀 A6 받기) · 401 = 로그인으로
3. 반응형(≤ 900 한 칸씩 · 모바일 모달 화면 가득 · 표 → 카드)
4. 병원 쪽 「링키」 글자 자리 = BE 가 주는 보낸 쪽 이름
5. 화면 테스트(TestClient — 페이지 렌더 · 정적 파일 · CSP · 병원 쪽 이름 자리)

## 7. 범위 제약 — 하지 말 것

- 글자 지어 넣지 마라 — SPEC-008 §2 「에이전시 임시 글자 목록」에 없는 글자는 비움. 시연 막대 · 가짜 값은 넣지 마라.
- 인라인 스크립트 0 · 손 CSS 0(기준 토큰 · 부품). 서버 코드(api · services · models)는 BE 몫. 커밋 · push · PR 금지.

## 8. 검증

```
uv run pytest -q <네가 만든 화면 테스트만>(TestClient 로 전체 페이지 · HX 조각 렌더 확인) — 1회. CSS 를 다시 빌드했다면 빌드 명령 1회. 인라인 스크립트 0 · 손 CSS 0(grep). 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_65f0d8c4-9a12-4473-9081-8c66de389d6e \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: 에이전시 WP-3 화면" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] frontend 완료 — 에이전시 WP-3 화면. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
