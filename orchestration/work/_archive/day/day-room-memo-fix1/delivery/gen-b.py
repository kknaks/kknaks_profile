"""day-room-memo-fix1 Delivery B request v1 — 예약 상세 모달 직원 메모 · 2열 · 특이사항 (DAY-SPEC-007 고침 24(+고침 1) · 000 ㉒ · ㉓)."""
import json, sys
BASE, SPECSHA = sys.argv[1], sys.argv[2]
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/"
SRC = ("[계약 원천] mediness draft PR #990 브랜치 kknaksss/day-room-memo-fix1-spec " + SPECSHA +
 "(+ 이번 Delivery 발행 커밋 — 30-work Spec Coverage · log) — DAY-SPEC-007 고침 24 · 고침 24 고침 1 · DAY-SPEC-000 개정 ㉒ · ㉓ · 미머지(머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속). main(" + BASE[:8] +
 ") 판 DAY-SPEC-007 에는 예약 모달 직원 메모 · 2열 배치 · 특이사항 원천 규칙이 없어 이 계약의 근거가 아니다. 사용자 결정 2026-12-10(코디 day-room-memo-fix1 `_RESUME.md` §2 「예약 모달」 · 「KOS 특이사항」 행 · planner-b-1 / b-2 지시 「사용자 결정」 — 시안 v2 승인 · 특이사항 (가) · OQ-D106 = A + B 「1시간에 가져오자」 · C 안 함 · OQ-D105 = ⋮ 숨김): Issue 하나(backend + 웹 · 앱 없음 · migration 없음) · 코드 기준 CENTURION_DAY origin/dev 7d00fdd5 · **A(Delivery #361 방 배정 되돌림) 커밋 위 같은 브랜치(kknaksss/day-room-memo-fix1)에서 · A + B 한 번에 dev PR · 배포**(사용자 — 예약 모달까지 같이 나감 · A 와 별개 Issue) · 코드 자리 = research-1-report.md ② §2-8 ~ §2-12 · fix-1-report.md §3 · 시안 = design/review.html · M1 ~ M8-after.html · design-1 / 2-report.md.")
req = {
 "idempotency_key": "day/day-room-memo-fix1-reservation-modal-memo",
 "title": "예약 상세 모달 — 직원 메모 블록 · 예약 정보 2열 · 예약메모 152px · 특이사항 = KOS 고객 상세 memo (DAY-SPEC-007 고침 24 · 000 ㉒ · ㉓)",
 "product_id": "day", "document_root": "products/day", "contract_version": 1, "risk_level": "L2",
 "target_specs": ["DAY-SPEC-007", "DAY-SPEC-000"],
 "spec_baseline_revision": BASE,
 "target_delta": [SRC,
  "[직원 메모 블록] DAY-SPEC-007 U-3b(고침 24 · 고침 1): 고객 정보(건강정보 · 특이사항) 아래 · 예약 정보 위 따로 섹션 · 머리 「직원 메모」 + [메모 추가] · 모든 단계 · 날짜 같은 블록 · KOS 반영 대기 중에도 쓰기 · 목록 중요 먼저 → 최신 · max(3, 중요 수) + [더 보기 (n)] / [접기] · 「메모가 없어요」 · 별표 · ⋮(수정 · 삭제 — 작성자 · 관리자) · 삭제 확인 · [메모 추가] 열린 동안 [메모 추가] · ⋮ 숨김 · 토스트 · 오류(409 · 403 · 422 · 404) = 예약 모달 안 · 「기존 고객 메모」 안 그림 · 문구 = 지금 고객 차트 글자만 — 코드 `services/reservation_detail.py` `detail_view`(:151 · 메모 맥락 싣기 — `services/customers.py:499~511` `memo_context` 와 같은 값) · `templates/partials/reservations_detail.html`(:226~232 건강정보 · 특이사항 뒤 · 「예약 정보」 :232 앞).",
  "[공용 부품] DAY-SPEC-007 U-3b 「공용 부품」 ① ~ ③: `templates/partials/customer_memos.html`(`memo_summary` · `add` · `record` · `editor` · 고정 id `#cc-memo-summary` · `cc-memo-menu-{id}` · `cc-more-memos`) · 응답 `customer_memo_reply.html`(OOB · `#cc-toasts`) · `customer_memo_error.html` · JS `static/day.js`(`cc(el)` `[data-cc-chart]` 범위 :6015 · :6868~ · :7101~7270 · :7428~7550) · CSS `styles/app.css`(`.cc-dialog` 범위 · `.cc-memo-*` · `.cc-summary` :4690~ · :4828~ · :6703~ · ⋮ 숨김 `.cc-layout:has(...)`)를 고객 차트와 같은 부품으로 일반화 — 예약 모달에서 같이 돎 · **고객 차트가 예약 상세 위에 겹쳐 열려도(U-3 이름 버튼) id · OOB · 토스트가 섞이지 않음** · 고객 차트 동작 · 모양 그대로.",
  "[API 그대로] DAY-SPEC-000 개정 ㉒ `customer_memo`: `GET /customers/{customer_id}/chart/memos` · `POST …/memos/{create|edit|importance|delete}`(`routers/customers.py:560~623` · `services/customer_memos.py` `change_memo`) 재사용 · 권한 · 낙관 잠금 · 글자 그대로 · 새 경로 · 새 DB · 새 칸 없음 · 예약 모달용 응답 대상(토스트 · OOB)은 요청 맥락으로 가름(구현 선택).",
  "[예약 정보 2열] DAY-SPEC-007 U-4 「배치(고침 24)」: 2열 판 — 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술(오른쪽 비움) / 동행 = 맨 아래 전체 폭 한 줄 → 예약메모 칸 80 → 152px(6줄 · 넘으면 칸 안 스크롤) · 줄 이름 · 값 · 조건 · [예약 변경] · [예약 취소] 자리 그대로 — `templates/partials/reservations_detail.html` 「예약 정보」 섹션 · `styles/app.css` `.day-res-dt__rows` · `.day-res-dt__mbox` · 시안 v2 손 스타일(grid 1 · `display:contents` · `grid-column:2 / -1` · `height:152px`)을 클래스로.",
  "[특이사항 원천 — A] DAY-SPEC-000 개정 ㉓ · DAY-SPEC-007 OQ-D106 닫음: `customer.customer_notes` = KOS 고객 상세 `memo` — 1시간 KOS 키 보충 회차 `emr/kos/mapper_kos_keys.py` `customer_row`(:441~476 · 지금 `migratedMemo → legacy_notes` 만)에 `memo → customer_notes`(`sale_reads.py:349~370` 호출) · 반영 지연 최대 1시간 · 화면 열 때 KOS 다시 읽기 없음(C 안 함).",
  "[특이사항 원천 — B] 일정 동기화는 `customer_notes` 를 쓰지 않음(일정 `visitor.memo` = 일정별 사본 · 빈 사본이 NULL 로 덮지 않게) — `emr/kos/mapper.py:338` · `emr/sync_schedule_customers.py:58` · `emr/sync_tables.py:291`(생성 파일 — `scripts.devtools.sync_contracts` 로 다시 생성하거나 `_customer_values` / `protected` 쪽에서 뺌 · fix-1 §「고칠 후보」 B) · 백필 `services/emr_backfill.py:43` 도 같은 경로라 같이 빠짐 · 템플릿 「특이사항」 줄(`{% if cu.notes %}`) · `legacy_notes` 표시 그대로."],
 "acceptance": [
  "B1(화면 · 시안 대조 · 완료 조건): 로컬 스택에서 시안 v2 장면 M1 ~ M8 · M7a(예약 · 초진 · 메모 0 / 재진 · 메모 5 중요 1 / [메모 추가] 열림(⋮ 숨김) / ⋮ 메뉴 / 예약메모 6줄 / 귀가 완료 · 문진 · 태그 많음 / 특이사항 있음 (가) / 동행 2명 · 메모 2)을 1440×1300 · 1440×900 캡처해 `design/shots/*-after.png` 와 대조 — 직원 메모 자리 · 예약 정보 2열 순서 · 동행 전체 폭 · 예약메모 152px · 문구 일치 · 차이는 목록으로 보고.",
  "B2(직원 메모 동작 · 예약 모달): 만들기 · 수정 · 별표 · 삭제 · [더 보기] · 409(다른 직원이 먼저 바꿈) · 403 · 빈 본문 · 100자 넘음 → 토스트 · 오류가 예약 모달 안에 · 목록 서버 값 · 모든 단계(예약 ~ 귀가 완료 · 취소 · 노쇼 · 지난 날) 같은 블록 · 고객 차트를 예약 상세 위에 겹쳐 연 상태에서 양쪽 쓰기 → id · OOB · 토스트 안 섞임 — 바꾼 파일 시험만(웹 화면 시험 + 필요한 JS 확인은 로컬 실물).",
  "B3(고객 차트 회귀 0): 고객 차트 직원 메모(목록 · 추가 · ⋮ · 수정 · 삭제 · 별표 · 더 보기 · 토스트 · 「기존 고객 메모」) 동작 · 마크업 그대로 — `backend/tests/day/board/test_customer_chart.py` 등 기존 시험 그대로 통과 + 로컬 실물 1회 캡처.",
  "B4(특이사항 · 완료 조건): ① 구현 전 `visitor/v2/queries/get-visitors` 목록 응답에 `memo` 값이 실제 실리는지 실측(데모 지점 · 값 아닌 칸 · 길이만 기록 — 안 실리면 멈추고 보고) ② 매퍼 시험 — 1시간 회차가 `memo → customer_notes` · 일정 동기화는 `customer_notes` 를 쓰지 않음(빈 사본이 값을 덮지 않음) — `tests/day/emr/test_kos_keys_mapper.py` · `test_kos_keys_sync.py` · `test_schedule_customers_lock.py` 중 바뀐 것 ③ dev 실물 1회 — KOS 에 고객 메모가 있는 고객(dev 고객 차트 744)의 예약 상세 「특이사항」 줄에 1시간 KOS 키 보충 회차(또는 수동 백필 `--stage kos_keys`) 뒤 그 글이 보임.",
  "B5(시험 범위): 바꾼 파일의 시험만(사용자) · 전체 스위트 반복 안 함."],
 "non_goals": [
  "앱(Flutter) · DAY-SPEC-003 예약 상세 — 범위 밖(웹만 · 앱 JSON · API 변경 없음).",
  "직원 메모 API · DB · 권한 바꾸기 — 그대로(DAY-SPEC-000 개정 ㉒ = 지금 코드 그대로).",
  "모달 열 때 KOS 고객 다시 읽기(후보 C) — 안 함(사용자).",
  "특이사항 반영 지연을 1시간보다 줄이기 · 소켓 신호로 고객 상세 받기 — 안 함(감수).",
  "예약 모달에 「기존 고객 메모」 넣기 — 안 함(사용자 (가)).",
  "OQ-D104(다시 그리기 때 편집 칸 보존) 정하기 — 열린 채 · 구현 때 지금 동작을 확인해 Issue 에 적음.",
  "새 화면 글자 — 지금 모달 · 고객 차트 글자만.",
  "migration — 없음.",
  "A(Delivery #361 방 배정 되돌림) 범위 — 별개 Issue.",
  "prod 백필 · dev → prod 배포 · SPEC PR #990 머지 — 이 Delivery 밖(사람 gate · dev 백필 `--stage kos_keys` 는 코디)."],
 "review_surface": [SRC,
  "위험 L2 근거: 고객 차트와 공용 부품으로 템플릿 · JS · CSS 범위를 넓힘(고객 차트 회귀 위험) · 동기화 쓰기 경로 변경(`customer_notes` 원천을 일정 → 1시간 KOS 키 보충으로 옮김 — 빈 사본 덮어쓰기 막기) · 예약 모달 배치 변경 · 외부 쓰기 · migration 없음.",
  "동작 변화: 예약 상세 모달에 직원 메모 블록(모든 단계) · 예약 정보 2열 · 예약메모 칸 커짐 · 모달이 길어짐(노트북 900 높이에서 메모 3개 표시 약 +256px 스크롤 — design-1) · 특이사항이 KOS 고객 상세 값으로 1시간 안에 들어옴(지금 비어 있던 고객들 — dev 데모 지점 채워진 고객 4/731) · 일정 화면에서만 고친 일정 사본 메모는 더 이상 반영 경로가 아님(고객 상세 값이 원천).",
  "열린 채 = DAY-SPEC-007 OQ-D104(다시 그리기 때 편집 칸) · 확인 안 됨 = `get-visitors` 목록 `memo` 실측(B4 ①) · `ext_reads` 단건 경로가 `customer_notes` 를 쓰는지(fix-1 확인 안 됨)."],
 "execution": {
  "code_surface": [
   "backend/day/services/reservation_detail.py(:151 `detail_view` — 메모 맥락) · backend/day/services/customers.py(:499~511 `memo_context` 재사용) · backend/day/routers/reservation_detail.py(:230~241) · backend/day/routers/customers.py(:560~623 메모 응답 대상 — 예약 모달 맥락)",
   "backend/day/templates/partials/reservations_detail.html(:226~232 고객 정보 끝 · :232~ 예약 정보 2열 · 예약메모) · templates/partials/customer_memos.html · customer_memo_reply.html · customer_memo_error.html · customer_chart.html(:83 `#cc-toasts` — 회귀)",
   "backend/day/static/day.js(:6015 `cc(el)` · :6868~ `ccCloseDetails` · :7101~7270 클릭 · toggle · :7428~7550 응답 · 잠금 — 범위 일반화) · backend/day/styles/app.css(:4690~ · :4828~ · :6703~ `.cc-memo-*` · `.cc-summary` · `.cc-dialog` 범위 · `.day-res-dt__rows` · `.day-res-dt__mbox`)",
   "backend/day/emr/kos/mapper_kos_keys.py(:441~476 `customer_row` — memo → customer_notes) · backend/day/emr/kos/sale_reads.py(:349~370 호출 · 그대로) · backend/day/emr/kos/mapper.py(:338) · backend/day/emr/sync_schedule_customers.py(:58) · backend/day/emr/sync_tables.py(:291 · 생성 파일)",
   "tests: backend/tests/day/web/test_reservation_detail_screen.py · test_reservation_detail_display_screen.py · test_reservation_detail_stages_screen.py · backend/tests/day/board/test_customer_chart.py(회귀) · backend/tests/day/emr/test_kos_keys_mapper.py · test_kos_keys_sync.py · test_schedule_customers_lock.py — 바뀐 것만"],
  "domain_candidates": [],
  "dependencies": [
   "A(CENTURION_DAY#361 방 배정 되돌림) 커밋 위 같은 브랜치(kknaksss/day-room-memo-fix1)에서 · A + B 한 번에 dev PR · 배포(사용자 — 예약 모달까지 같이 나감) — 겹치는 파일 없음(A = board · emr outbox / B = 예약 상세 · 고객 메모 · kos_keys 매퍼)",
   "SPEC PR mediness#990 머지 뒤 baseline 재결속(사람)",
   "배포 뒤 dev 수동 백필 `--stage kos_keys` 한 번(코디)"],
  "phases": [
   "P0 `get-visitors` 목록 `memo` 실측(데모 지점 · 칸 · 길이만) — 안 실리면 멈추고 보고",
   "P1 특이사항 원천 A + B(kos_keys 매퍼 memo → customer_notes · 일정 경로에서 customer_notes 뺌 · 생성 파일 재생성) + 매퍼 · 동기화 시험",
   "P2 공용 메모 부품(템플릿 맥락 · 응답 대상 · JS 범위 · CSS 범위 · 고정 id 충돌 해소) + 고객 차트 회귀 시험",
   "P3 예약 상세 — 직원 메모 블록 · 예약 정보 2열 · 예약메모 152px · ⋮ 숨김",
   "P4 바꾼 시험만 · 로컬 시안 대조 캡처(B1) · 겹쳐 열기 · 고객 차트 실물 · OQ-D104 지금 동작 기록 · dev 특이사항 실물(B4 ③)"],
  "verification": [
   "uv run pytest -q 바꾼 파일의 시험만(위 tests 중 바뀐 것) + test_customer_chart.py",
   "로컬 스택 캡처 M1 ~ M8 · M7a(1300 · 900) ↔ design/shots/*-after.png 대조",
   "KOS DEMO `get-visitors` memo 실측(P0) · dev 고객 차트 744 예약 상세 특이사항(B4 ③)"],
  "predeploy": ["배포 뒤 dev 수동 백필 `--stage kos_keys` 한 번(지난 고객 특이사항 채움 · 코디) — prod 는 사람 gate"],
  "rollback": ["Code PR revert — migration 없음 · 외부 쓰기 없음 · 특이사항은 다시 일정 사본 원천으로 · 채워진 `customer_notes` 값은 다음 일정 동기화가 사본으로 덮음"],
  "open_questions": [
   "DAY-SPEC-007 OQ-D104 — 다시 그리기 때 열어 둔 메모 칸 보존(구현 때 지금 동작 확인 · 기록)",
   "`ext_reads` 단건 경로가 `customer_notes` 를 DB 에 쓰는지(fix-1 확인 안 됨) — 쓰면 원천 규칙과 맞는지 보고"]
 }
}
json.dump(req, open(OUT + "reservation-modal-memo-request-v1.json", "w"), ensure_ascii=False, indent=1)
print("ok")
