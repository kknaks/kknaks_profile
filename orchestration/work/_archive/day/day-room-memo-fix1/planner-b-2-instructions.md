# [planner] B-2 — OQ-D106 닫기(특이사항 원인 · 고칠 곳) · OQ-D105 기본값 · Delivery Issue B 발행 · 승인 자동(머지 X)

읽을 것: `fix-1-report.md`(원인 확인됨) · 앞 `planner-b-1-report.md`.

## 사용자 · 코디 결정(12-10 · 다시 열지 마라)

- **OQ-D106 닫음 = 후보 A + B**(사용자 「1시간에 가져오자」):
  - A: `customer_notes` 원천 = **KOS 고객 상세 `memo`**(`get-visitors` 목록 — 1시간 KOS 키 보충 회차 `emr/kos/mapper_kos_keys.py` `customer_row` 에 `memo → customer_notes`). 반영 지연 최대 1시간 = 감수.
  - B: 일정 동기화(`visitor.memo` = 일정별 사본 · 원천 아님)는 `customer_notes` 를 **쓰지 않는다**(빈 사본이 덮지 않게).
  - C(모달 열 때 KOS 단건 다시 읽기) **안 함**.
  - 배포 뒤 지난 고객 채우기 = 수동 백필 `--stage kos_keys` 한 번(코디 · dev).
  - 구현 전 확인: `get-visitors` 목록 응답에 `memo` 값이 실제 실리는지(fix-1 「확인 안 됨」) — 완료 조건에.
- **OQ-D105 닫음** = [메모 추가] 열린 동안 ⋮ 숨김 — 고객 차트와 같게(공용 부품).
- OQ-D104(다시 그리기 때 편집 칸) = 열어 둠 · 구현 때 확인.

## 할 것

1. SPEC 반영: OQ-D106 → 규칙(원천 = 고객 상세 · 1시간 · 일정 사본 안 씀) · SPEC-000 / 동기화 절에서 `customer_notes` 원천 문장 고침(지금 코드 경로 · fix-1 §3 표 인용). OQ-D105 닫음. lint ERROR 0 → 커밋 · push(#990).
2. **Delivery Issue B 발행**(A #361 과 따로 · 같은 방식 `--plan` → `--apply` · json `delivery/` · baseline 은 A 와 같은 방식). 범위 = backend + frontend(웹만 · 앱 없음 · migration 없음). WP 묶음은 한 Issue. 완료 조건: 시안 v2 장면(M1 ~ M8 · M7a) 화면 대조 · 고객 차트 직원 메모 회귀 0 · 특이사항 = KOS 고객 상세 값이 1시간 회차 뒤 보임(dev 실물 1회 · JANG CHAN 차트 744) · `get-visitors` memo 실측 · 바꾼 파일 시험만. **의존 = A(#361) dev 머지 뒤 같은 브랜치에서**.
3. 승인 receipt 자동 적용(사용자 위임). **PR 머지 금지.**

보고 `planner-b-2-report.md`(SPEC 고친 곳 · sha · Issue 번호 · 승인 결과) 뒤
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner B-2 완료 — Issue #<번호>" --enter`
