
# [backend] SPEC-008 개정 ① 에이전시 — WP-0 바닥 · WP-1 ext 토큰 갈래 · WP-2 에이전시 읽기

너는 **day `backend` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

⚠ **frontend 워커가 같은 워크트리에서 동시에** `backend/day/routers/`(api 제외) · `templates/` · `static/` · `styles/` · 화면 테스트를 만든다 — 건드리지 마라. 병원 화면 「링키」 자리(Rule 14) 중 **템플릿 글자 자리는 FE 몫**, 그 값을 만드는 서비스(`reservation_request_reads._partner` · 알림 제목)는 네 몫. **너는 앞 맥락이 없다.**

## 1. SSOT — 먼저 읽을 것

- **Delivery Issue #304**(승인됨 · plan-approved) — `gh issue view 304 --repo MediSolveAIDev/CENTURION_DAY`(Target Delta · Acceptance · Non-Goals · Review Surface)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery-1-report.md` ← **WP-0 ~ WP-3 표 · BE ↔ FE 계약(A1 ~ A7 · E1 ~ E8 · 인증 · 오류). 둘 사이 계약은 이것**
- SPEC-008 개정 ① `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md`(mediness#973 · `881fb905` · **정본** — main 머지 전) — §2 에이전시 페이지 · §3 계정 · 토큰 · 인증 범위 · A1 ~ A7 · 한도 · Rule 10 ~ 14 · 케이스 매트릭스 · OQ · 같은 폴더 `spec-000-data-model.md` ⑤
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-28-agency-request/agency-request-decisions.md`(AQ1 ~ AQ19) + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/_RESUME.md` §2 2026-11-28 행(원장 · 상담사 칸 되살림 · 직원 목록 A7 · 금액 규칙)
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/research-1-report.md`(코드 파일:줄 근거)
- 코드 레포 `AGENTS.md`(이 워크트리 루트)

**질문하지 말고 기준으로 정해라**: SPEC-008 에 있으면 그대로 · 화면 = 시안 v6 · 글자 = SPEC-008 §2 「에이전시 임시 글자 목록」(없는 글자는 비움) · 데이터 없는 칸 = 빈 값. 이 기준으로도 안 정해지는 것만 코디에게. 열린 OQ(Q04 문구 · Q37 · Q39)는 SPEC 기본값대로 짜고 막지 마라.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

외부 에이전시가 링키 ext 와 같은 예약 요청 계약(E1 ~ E8)으로 요청을 보내는 DAY 웹 페이지(`/agency`)의 서버 쪽. 인증만 「ext 키 또는 에이전시 토큰」으로 넓히고, 에이전시 읽기(A3 ~ A7)와 로그인(A1 · A2)을 더한다. 링키에 보이는 변화 = 한도 60 → 10000 · 스웨거 새 경로뿐(나머지는 그대로여야 한다).

## 3. 계약

`delivery-1-report.md` 「BE ↔ FE 계약」 + SPEC-008 §3 그대로. 경로 · 칸 이름을 바꾸지 마라(바꿔야 하면 코디에게).

## 4. 먼저 읽을 핵심 파일

`routers/api/ext.py`(:111 · :130 한도 · :140 `Partner` · :664 `add_routes`) · `routers/api/ext_reservation_requests.py`(:42-44) · `services/reservation_request_ext.py`(판정 `same_customers` :219-258 · `_replay` :305-324 · E6 :480-495 · 글쓴이 :506) · `services/reservation_request_ext_reads.py` · `services/reservation_request_threads.py` · `services/reservation_request_reads.py`(`read_day` :437-490 · `_partner` :104-107) · `policies/reservation_request.py`(`match_result`) · `models/reservation_request.py` · `models/purchase.py` · `queries/customer_sales.py` · `schemas/ext*.py` · `schemas/ext_directory.py`(:119-172) · `services/sessions.py` · `models/staff.py` · `pyproject.toml`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/` 중: models · migrations(0033) · services · queries · policies · schemas · dtos · enums · `routers/api/` · emr(필요할 때만) · tests(화면 테스트 `tests/day/web/` 제외)
- `pyproject.toml` · `uv.lock` — xlsx 부품 1개(A6 · 가벼운 것) 추가만
- `scripts/` — 데모 에이전시 계정 넣는 스크립트 1개(비밀번호 = 표준입력/env · 레포에 값 금지)

## 6. 구현 단계

1. **WP-0 ① 착수 전 실물 확인**(로컬 DB 사본 또는 KOS 데모 지점 · 읽기만): OQ-Q38 전액 환불 수납 건 항목 `adjusted_amount` 값 · OQ-Q35 「방문 전」 구분 칸 — 결과를 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/be-probe-1-report.md` 에 적고 Rule 12 · `beforeVisit` 구현에 반영. 실물을 못 보면 근거와 함께 SPEC 기본값으로.
2. **WP-0** migration 0033 · 모델 · 「키 또는 토큰」 의존성(8경로 + A 경로만 · 다른 ext 경로는 키만) · 한도 10000 / 에이전시 500 · scrypt · A1 · A2 · 실패 한도(5회 → 15분 · 비교 전 잠김 검사) · 데모 계정 스크립트
3. **WP-1** E1 ~ E8 토큰 갈래(자기 스레드 · `funnelId` 서버가 · `client` · 글쓴이 = 계정 이름 · `customerId` 무시/null · staff id 기존 검사) · 키는 에이전시 스레드 안 봄(남의 것 404) · Idempotency 호출자 범위 · 병원 쪽 보낸 쪽 이름(Rule 14 서비스 값) · 스웨거
4. **WP-2** A3 판정 · A4 시간 표(`read_day` 집계 떼어 공용으로 · 병원 화면 숫자 그대로 유지) · A5 요청 목록 + 금액(Rule 10 ~ 12 · `product_option` 만 · `coalesce(adjusted_amount, price_amount)` · 취소선 표시값 · 결제 수단/할인/환불 줄 없음) · A6 엑셀 · A7 좁힌 직원 목록
5. 테스트: 계약(A1 ~ A7 · 토큰 E1 ~ E8 · 키 회귀) · 범위 밖 접근(남의 스레드 · 고객 정보 경로 토큰 401) · 금액 케이스(부분 환불 · 전액 취소 · 선불카드 결제 시술 · 선불카드 충전 줄 뺌)

## 7. 범위 제약 — 하지 말 것

- 기존 E1 ~ E8 본문 · 응답 · 상태 · 오류를 바꾸지 마라(인증 · 한도 · 에이전시 범위만). 링키 키 동작 회귀 = 실패.
- 판정 · 목록 · 직원 응답에 고객 id · 고객 정보 · 직원 이메일 · 실명 · KOS id 를 싣지 마라.
- 화면(템플릿 · 정적 JS · CSS)은 FE 몫. 커밋 · push · PR 금지. 비밀값 · 실제 고객 이름을 코드 · 테스트 · 로그에 넣지 마라.

## 8. 검증

```
cd backend && uv run pytest -q <네가 만들거나 고친 테스트 파일만> · uv run ruff check <네가 만진 파일> — 각 1회, 통과하면 반복하지 마라. 테스트 DB 는 로컬 compose — 공유 STG·PROD 금지. 사용자 포트·프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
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
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_e65c260a-7826-4874-98cc-24b91b9eb771 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: 에이전시 WP-0 ~ WP-2" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — 에이전시 WP-0 ~ WP-2. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
