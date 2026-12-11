# day-room-memo-fix1 be-4 결과 보고 — origin/dev #363 위로 rebase

## 상태: done · **새 HEAD `ea03f59f`** (push 안 함)

```
ea03f59f feat(reservations): 예약 상세 모달 직원 메모 · 예약 정보 2열 · 특이사항 원천 = KOS 고객 상세 (#362)
bdcab46f fix(board): 방 배정 임시 만들기(hold) 되돌림 — 규칙 41 갈래 하나 · [종료] 완료만 (#361)
c88405c6 feat(day): update customer payments and Charty workflows (#363)   ← origin/dev
```
옛 커밋은 태그 `prerebase-20261210-memo`(ed8eb04f). 메시지 그대로.

## 충돌 파일별 해결
### A (34da6cb4 → bdcab46f)
- `backend/day/services/board_rooms.py` — #363 의 `follow_room_assign(…, sequences)` · `ticketIds` 갈래 · `sequence = sequences[-1]`(아래 `or (sequence,)` 가 씀) **그대로**, hold 확인 블록만 제거. `git diff origin/dev` = hold import · `TaskId` · hold 확인 · `HOLD_FOLLOW` mark 제거뿐.
- `source-map.json` — #363 판을 받고 2b 절차로 다시 기록(아래).
- #363 이 지운 hold 이름을 새로 쓰는 곳 0(`git grep` 확인).
### B (ed8eb04f → ea03f59f)
- `backend/day/services/customers.py` — #363 이 넣은 메모 권한(`access_for(me).memos` · `memo_access` · 숨김이면 목록 안 읽음)을 공용 `memo_values(session, hospital, customer, access)` 로 옮김. `memo_context` = 권한 계산 후 `memo_values`. 예약 상세 `detail_view` = 이미 계산한 `access_for(viewer).memos` 를 넘김 → `staff_memo` 에 `memo_access` 포함(고객 차트와 같은 값 · 같은 꼴 · 새 규칙 없음 — 코디 4차 추가 지시대로).
- `backend/day/templates/partials/customer_memos.html` — #363 규칙 그대로(`can_edit_body = memo_access == 'allowed'` · ⋮/수정/삭제는 allowed 일 때만 · [메모 추가]는 allowed 만 · `importance_only` 없음 · 숨김이면 목록 안 그림) 위에 우리 `pfx()` id(rd/cc) · `memo_list` / `memo_summary` · `memo_scope` 다시 얹음. 예약 범위에서 숨김 = `<section id="rd-memo-summary" … hidden>` 빈 칸(OOB 자리만 · 머리 · 목록 없음). 머리 주석의 맥락 `admin` → `memo_access`.
- `backend/day/routers/reservation_detail.py`(자동 병합 뒤 손봄) — `detail_fragment` 의 `sessions.grants` · `admin` 제거(#363 이후 메모 부품이 `admin` 을 안 씀 · 쿼리 하나 줄어듦).
- `backend/day/static/day.css` — 한쪽을 받고 `npm run build` 로 재생성(`app.css` 는 자동 병합 · `build --check` 통과).
- `day.js` · `app.css` · `routers/customers.py` · `emr/*` — 자동 병합 · 표시 없음 · 시험 통과.
- 시험: `tests/day/web/test_reservation_detail_memo_screen.py` — 옛 관리자/작성자 · `memos/importance` 단언을 #363 규칙으로(쓰기=수정·삭제 / **읽기=목록만 · 쓰기 단추 없음** / **숨김=블록 안 그림** 새 2건) · `grants` 가짜 제거. `test_reservation_detail_staff_memo.py` — `memo_access` 키 · `customer.memos` VIEW → `disabled` 전달 시험 추가.

## 정형 검증(2b · 3차 §4 절차 — 커밋마다)
- A' 시점(HEAD=c88405c6 · overlay = A): 드리프트 `write_stage.py` = #363 판에서 호출 0 인 `drop_changes` 만 빠짐(AST 비교 일치) → 영향 없음 · proof/formal accepted(DB bridge) · source-map `source_commit = c88405c6` + overlay `outbox_delivery` · `outbox_persistence` · `write_stage` → A' 커밋에 포함.
- B' 시점(HEAD=bdcab46f · overlay = B): 드리프트 `mapper_kos_keys.py` = `customer_row` 의 `extra.put("customer_notes","memo",text)` 한 문장(AST diff 10줄) → 영향 없음 · proof/formal accepted · `source_commit = bdcab46f` + overlay `mapper_kos_keys.py` → B' 커밋에 포함.
- 최종 `verification_maintenance formal` → base bdcab46f · head ea03f59f(review_required = B 가 base 뒤 커밋이라 · 3차와 같은 꼴). 증거 `.local/verification/fix1-4a` · `fix1-4b`.

## 시험(수치)
- `./scripts/test.sh -q backend/tests/day/board backend/tests/day/emr` → **1402 passed**(B 해결 트리 · 그 뒤 바뀐 것은 source-map 뿐)
- `./scripts/test.sh -q backend/tests/devtools backend/tests/day/web` → **694 passed**(최종 HEAD)
- `backend/tests/architecture`(pure) → **395 passed**
- 고객 차트 · 예약 상세 infra: `test_customer_chart.py` + `test_reservation_detail_staff_memo.py` → 30 passed · 화면 `test_reservation_detail_memo_screen.py` 15 passed(위 web 에 포함)
- `npm --prefix scripts/frontend run check`(CSS 재현 · ESLint · Stylelint · Prettier · 238 tests) → 통과 · 최종 `build --check` 통과
- ruff · format · mypy strict(1047 파일) 통과

## 코디가 볼 것
- 메모 권한: 예약 모달도 #363 `customer.memos` 그대로(숨김/읽기/쓰기). 숨김이면 빈 `hidden` section 만 남음(OOB 대상 유지용).
- 전체 `check.sh` · push · PR 은 코디.
