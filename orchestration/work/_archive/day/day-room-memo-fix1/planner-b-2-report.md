# planner B-2 결과 보고

## 상태: done — Delivery B = **CENTURION_DAY#362** · 승인 receipt 적용 성공 · PR #990 머지 X

## 커밋 (mediness draft PR #990 · push 완료 · remote head `5a061f38`)

- `04499267` — SPEC 고침(아래 표)
- `5a061f38` — 30-work Spec Coverage(000 · 007) · log 1행

## SPEC 고친 곳

| 파일 | 곳 | 전 → 후 |
|---|---|---|
| spec-007 | sources 첫 줄 | + planner-b-2 지시 · fix-1 §2 · §3 |
| spec-007 | 고침 24 고침 1 머리(새) | OQ-D106 · D105 닫음 요약 |
| spec-007 | U-3 특이사항 | 「원인 · 고칠 곳 = 조사 뒤 추가 — OQ-D106」 취소선 → **원천 = KOS 고객 상세 `memo`(`get-visitors` · 1시간 KOS 키 보충 회차 `mapper_kos_keys.py` `customer_row`) · 지연 최대 1시간 감수 · 일정 동기화는 안 씀(일정별 사본) · 화면 열 때 다시 읽기 없음 · 지난 고객 = 수동 백필 `--stage kos_keys`** |
| spec-007 | U-3b [메모 추가] | + 열린 동안 메모 줄 ⋮ 도 숨김(고객 차트와 같게) |
| spec-007 | OQ-D105 | 닫음 — 숨김 |
| spec-007 | OQ-D106 | 닫음 — 원인(fix-1 §3) · A + B · C 안 함 · 완료 조건(`get-visitors` memo 실측 · 744 특이사항 보임) |
| spec-007 | OQ-D104 | 열어 둠(그대로) |
| spec-000 | sources · 개정 ㉓ 머리(새) | 지금 코드 경로 인용(`mapper.py:338` → `sync_schedule_customers.py:58` → `sync_tables.py:291` · `mapper_kos_keys.py:441-476` 은 `migratedMemo → legacy_notes` 만) |
| spec-000 | §3 02 `customer` 「관리」 `customer_notes` 행 | 설명에 원천 규칙 · KOS 열 = `memo`(고객 상세 `get-visitors` · `get-visitor` — 일정 `visitor.memo` 아님) |

- lint `--strict` → 0 error · `products/day/` WARN · ERROR 0
- 263 WARN 은 전부 다른 제품이라 무관하다.

## Delivery B (#362)

- L2 · target DAY-SPEC-007 · 000
- baseline origin/main `e8feca22` + target_delta · review_surface 첫 줄 = #990 `04499267`
- 라벨 `spec-baseline:ready` · `execution-plan:ready` · `delivery-plan:approved`
- plan_digest `sha256:35304628…c3bb3` · contract_digest `sha256:05d82825…83ac`
- next_action = `implement-and-open-code-pr`
- 범위 = backend + 웹 · 앱 없음 · migration 없음 · 한 Issue
- 완료 조건
  - B1 시안 v2 M1 ~ M8 · M7a 캡처 대조
  - B2 예약 모달 메모 동작 · 겹쳐 열기 id 충돌 없음
  - B3 고객 차트 회귀 0
  - B4 `get-visitors` memo 실측(안 실리면 멈춤) · 매퍼 시험 · dev 고객 차트 744 특이사항 1시간 회차 뒤 보임
  - B5 바꾼 시험만
- **의존(코디 정정 반영)** = A(#361) 커밋 위 같은 브랜치 `kknaksss/day-room-memo-fix1` · A + B 한 번에 dev PR · 배포
- 승인 receipt = `reservation-modal-memo-approval-v1.json`(사용자 위임 · note 에 기록)
  - 처음 적용 때 셸 변수 실수로 receipt 의 digest 가 빈 값이었다. CLI 가 스키마 검증 오류로 거절해 아무것도 적용되지 않았다(`apply-v1-approved.err` 첫 시도는 덮어씀).
  - digest 를 채워 다시 적용했고 성공했다.
- json: `delivery/gen-b.py` · `reservation-modal-memo-{request,plan,apply,approval}-v1*.json`

## 미결

- OQ-D104(다시 그리기 때 편집 칸) — 구현 때 지금 동작을 기록한다.
- `ext_reads` 단건 경로가 `customer_notes` 를 DB 에 쓰는지(fix-1 확인 안 됨) — open_questions 에 넣었다.
- 배포 뒤 dev 백필 `--stage kos_keys` = 코디(predeploy 에 넣음).
