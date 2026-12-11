# [frontend] B — 예약 상세 모달: 예약 정보 2열 · 동행 맨 아래 · 예약메모 152px · 직원 메모 블록(고객 차트와 공용 부품) (Delivery CENTURION_DAY#362)

너는 **day `frontend` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서와 레포 `AGENTS.md` 를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (branch `kknaksss/day-room-memo-fix1` · HEAD = A 커밋 · PR 은 코디)
⚠ **backend 워커가 같은 워크트리에서 동시에** `services/` · `emr/` · `queries/` · 그 시험을 고친다 — 그 경로는 건드리지 마라. 너는 `routers/`(api 제외) · `templates/` · `static/` · `styles/` · 화면 시험만.

## 1. SSOT — 먼저 읽을 것

- 계약 원장 `gh issue view 362 -R MediSolveAIDev/CENTURION_DAY`
- SPEC(#990 · 읽기만 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec`): `products/day/20-spec/spec-007-reservation-detail.md` 고침 24(+ 고침 1) · OQ-D104 · D105 · `spec-000` ㉒(customer_memo)
- **승인 시안 = 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/review.html` · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/M*-after.html`(마크업 · 클래스 그대로 가져와라) · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/shots/*-after.png` · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design-1-report.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design-2-report.md`(손 스타일 목록 · 「구현 때 같은 범위 문제」 · 사용자 확인)
- 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ② §2-8 ~ §2-12(부품 · JS `[data-cc-chart]` 범위 · `#cc-toasts` · id 충돌 · 다시 그리기 · 권한)

기대는 개념: 해당 없음.

## 2. 무엇을 바꾸나

- 예약 정보 2열: 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술 · **동행 = 맨 아래 전체 폭** → 예약메모 칸 152px(6줄 · 넘으면 칸 안 스크롤).
- 건강정보(· 특이사항 줄 그대로) 아래 · 예약 정보 위 **직원 메모 블록** — 고객 차트와 같은 동작(목록 · 중요 먼저 · 「중요 수 또는 3개」 + [더 보기] · [메모 추가] · 별표 · ⋮ 수정/삭제 · 작성자/수정자 · 날짜). [메모 추가] 열린 동안 ⋮ 숨김(D105 · 고객 차트와 같게). 모든 상태(예약 ~ 귀가 완료) 같은 블록. 웹만.
- **메모 부품 = 고객 차트와 공용**: 템플릿 매크로 · 응답 조각 · 토스트 대상 · JS 범위(`[data-cc-chart]` 일반화) · CSS 범위(`.cc-dialog` 조상 의존)를 두 곳(고객 차트 · 예약 모달)에서 같이 돌게. **고객 차트 동작 회귀 0**(기존 고객 차트 메모 시험 전부 그대로 통과 + 겹쳐 열렸을 때 id 충돌 없음).
- 시안의 손 스타일(2열 grid · `display:contents` · 152px · `grid-column`)은 **손 CSS 0 규칙대로 클래스로**(styles 빌드) 옮겨라.
- OQ-D104(쓰기 · SSE 로 모달이 다시 그려질 때 열어 둔 메모 칸): 지금 동작을 확인해 보고에 적어라(정책 만들지 마라).

## 계약 (backend ↔ frontend · 이대로)

- backend 는 예약 상세 읽기(`services/reservation_detail.py` `detail_view`)에 **`staff_memo`** 키를 더한다 = 지금 고객 차트가 쓰는 `services/customers.py` `memo_context` 와 **같은 값 · 같은 꼴**(`customer` · `memo_token` · `memos` · `staff_names`) — 새 꼴을 만들지 않는다. 고객 id 는 지금 `detail.customer.customer_id`.
- frontend 는 라우터 · 템플릿에서 `chart_path`(= `/customers/{customer_id}/chart` — 기존 쓰기 API 그대로) · `admin`(`sessions.grants` — 고객 차트와 같은 방식)을 붙여 **공용 메모 부품**을 그린다. 쓰기 API(`routers/customers.py` `/chart/memos/{operation}`)는 그대로 쓰되, 응답 조각 · 토스트 대상이 예약 모달에서도 맞게(조사 §2-12 2 · 4).
- 특이사항: 템플릿 줄(`reservations_detail.html` 「특이사항」 `cu.notes`)은 그대로 · 값의 원천만 backend 가 바꾼다.

backend 가 `staff_memo` 를 넣기 전까지는 화면 시험에서 그 꼴로 가짜 값을 넣어 진행하고, 끝에 실제 맥락으로 한 번 더 확인.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `backend/day/routers/`(api 제외) · `backend/day/templates/` · `backend/day/static/` · `backend/day/styles/` · `backend/tests/day/` 의 화면 시험
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/fe-1-report.md`

## 7. 범위 제약

- 문구 = 지금 모달 · 고객 차트 · 시안에 있는 것만(짓지 마라). 인라인 스크립트 · 손 CSS 0. 앱 · migration · services 금지. 로컬 스택 띄우지 마라(화면 확인은 TestClient 렌더 + 시안 대조 · 헤드리스는 코디가 dev 에서). 커밋 금지.
- 끝에 `uv run pytest -q` 화면 시험 + 고객 차트 메모 시험 · CSS 빌드 1회.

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
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_b8ab85ee-095d-465a-8f22-790236c872b8 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
