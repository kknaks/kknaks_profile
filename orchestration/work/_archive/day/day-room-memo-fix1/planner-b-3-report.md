# planner B-3 결과 보고 — review-doc-2 F1 · W1 ~ W3

## 상태: done — 커밋 `0603dd08`(SPEC) · `c5ca4db6`(log) · PR #990 push(머지 X) · Issue #362 contract v2 재승인 적용

## SPEC 고친 곳

| # | 파일 · 곳 | 전 → 후 |
|---|---|---|
| F1 | spec-000 ㉓ 머리(`:78` 근처) · `customer_notes` 행(`:681` 근처) · spec-007 고침 24 고침 1 머리 ① · U-3 특이사항 | 「`get-visitors` 목록을 받는 1시간 회차가 쓴다 · 반영 지연 최대 1시간」 → **읽는 고객 = ⓐ 지금 `get-visitors` 최근 방문 순(오늘 방문 · 장 수 상한 그대로 · `apply_customer_pages`) + ⓑ 오늘 일정(예약 포함 · 0 ~ 24시 KST) 고객의 고객 상세(`get-visitor` 단건 또는 같은 값 조회 · 호출 ≈ 오늘 일정 고객 수 / 시간 · 새 고정 한도 없음 · 구현 때 확인)** · 이들 지연 최대 1시간 · 그 밖(내일 이후 예약 · 지난 날)은 그날 회차나 수동 백필 |
| F1 | spec-007 OQ-D106 | 「지연 최대 1시간 감수」 취소선 → 범위 문장 · 완료 조건 + **오늘 예약만 있고 접수 전인 고객 1건이 1시간 회차 뒤 보임** |
| F1 | spec-007 고침 24 고침 2 · spec-000 ㉓ 고침 1 머리(새) | 근거 = 코드 `services/emr_kos_keys.py:194-256` · 사용자 (가) |
| W1 | spec-007 고침 24 머리 ③ · ⑤ | 「원인 · 고칠 곳 = 조사 뒤 추가 · OQ-D106」 · 「OQ-D105 · OQ-D106」 취소선(→ 고침 1 에서 닫음) · OQ-D104 는 열린 채 |
| W2 | spec-000 `customer_notes` 행 | + 같은 매퍼를 쓰는 고객 단건 읽기(`emr/kos/ext_reads.py:60`)가 DB 에 쓰는지 = 구현 때 확인 |
| W3 | spec-000 `customer_memo` create 다시 보냄 | + 같은 중요 표시 · 안 지운 행(같은 고객 · 병원) |
| W3 | spec-007 U-3b 삭제 확인 | 「직원 메모를 삭제할까요」 → 「직원 메모를 삭제할까요?」 |

- lint `--strict` → 0 error · `products/day/` WARN · ERROR 0
- 263 WARN 은 전부 다른 제품이라 무관하다.
- 적용 중 SPEC-000 쪽 스크립트가 한 번 문자열 불일치로 멈췄다. 그때 sources 줄만 써진 상태였고, 다시 돌려 나머지를 넣었다. 중복은 없다(확인함).

## Issue #362 갱신(같은 key · contract_version 2)

- `scope_delta` = review-doc-2 F1 · 사용자 (가) 범위 · B4 추가 · SPEC `0603dd08`
- 바뀐 곳
  - target_delta [특이사항 원천 — A]: 범위 ⓐ + ⓑ · 호출 수 · 한도 관례 · ext_reads 확인
  - review_surface 「동작 변화」: 오늘 방문 · 오늘 일정 고객 = 1시간 · 그 밖 = 그날 회차나 백필
  - acceptance B4: 회차 시험에 오늘 일정 고객 · **④ 오늘 예약만 있고 접수 전인 고객 1건 실물** · ⑤ 회차 호출 수 · 시간 로그 1회
  - 계약 원천 SHA → `0603dd08`
- 절차: plan → apply(`scope-delta-recorded` · `delivery-plan:review`로 돌아감) → 승인 receipt(사용자 위임) → **plan-approved**
- plan_digest `sha256:7f9acbcb…e74d` · contract_digest `sha256:d419dbc5…0293`
- 라벨 `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` · next = `implement-and-open-code-pr`
- json: `delivery/gen-b-v2.py` · `reservation-modal-memo-{request,plan,apply,approval}-v2*.json`

## 미결

- OQ-D104 는 열린 채다.
- ext_reads 단건 경로가 DB 에 쓰는지 · 회차 호출 한도는 구현 때 확인한다.
- `lastVisitedDateTimeUtc` 가 예약 생성 때 바뀌는지(review-doc-2)는 ⓑ 로 덮여 이제 판정에 영향이 없다.
