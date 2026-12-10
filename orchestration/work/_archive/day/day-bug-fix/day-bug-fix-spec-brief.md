# [planner] 예약 카드 · 수납 버튼 · 선불 차감 · 예약자명 → 고객 차트 · 바운스 — SPEC 개정 1

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec`
base 브랜치: `origin/main` `3267a1ff` → 최종 PR 대상 `main`

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다. 같은 워크트리를 뒤에 reviewer_doc 가 읽는다(직렬).

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/_RESUME.md` **§1 · §2** ← 사용자 피드백 4건 + 결정 표. **계약의 SoT. 다시 열지 마라.** 여기 없는 정책은 발명하지 마라.
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-day-bug-fix.md` ← 건별 원인 · 코드 자리 · 스펙 조항(1-4 · 2-6 · 3-3 · 3-5 · 「정할 것」) + **2차 KOS 원문** 절. 「정할 것」은 _RESUME §2 결정으로 닫혔다.
- 기존 SPEC(이 워크트리): `products/day/20-spec/spec-006-reservation-board.md`(카드 L270-276 · L799 · R11 · 미수 R49 ~ R54 L109 · L459-467 · 원내 현황 금액) · `spec-007-reservation-detail.md`(수납 칸 · 경고 L389 · 버튼 표 L408-415 · U-9 · D46 고객 차트) · `spec-000-data-model.md`(필요하면) · `20-spec.md` · `10-decision.md` · `log.md`
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `62ae72a5`(`git show` 로만 · checkout 금지 · `AGENTS.md` 먼저)

기대는 개념:
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/areas/concept/design/surface-state-matrix.md` — 카드 · 수납 칸은 표면 × 상태 표로 적는다(직원 유무 · 수납필요 유무 · 초진/재진/모름 · 이름 길이 · 단계)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/areas/concept/qa/input-space-enumeration.md` — 미수 규칙은 「같은 옵션 산 횟수 × 같은 옵션 줄 수 × 결제 직후 플래그 늦게 꺼짐」 조합 표로 케이스를 닫는다

## 2. 배경 / 무엇을 바꾸나

사용자 12-10 dev · prod 실사용 피드백 → 조사 1 · 2차 → 결정까지 닫혔다(_RESUME §2). 너는 **SPEC 개정**까지. WP · Delivery 는 검수 통과 뒤 따로 지시한다.

| # | 무엇 | 바꿀 것 |
|---|---|---|
| 1 | 스크롤 끝 바운스 · 흰 배경(웹) | 웹 공통 규칙 한 줄: 루트 문서가 튕기지 않음 · 루트 바탕 = 셸 색 · `.day-card__scroll` 「판으로 넘김」(006 또는 002 개정 ⑬) 유지. 어느 SPEC 에 둘지는 기존 공통 웹 규칙 자리를 찾아 정한다(없으면 006 에 두고 근거) |
| 2 | 예약 카드(웹) | 1줄 `이름 \| 국적` + 오른쪽 [초진]/[재진] · 2줄 영어 이름 · 3줄 직원(왼쪽) + [수납 필요](오른쪽 · 생길 때만) · 말줄임은 이름만(국적 · 뱃지 항상 보임) · `is_new` true 초진 / false 재진 / null 없음(**R11 뒤집음** · 이력 남김) · 영어 이름 = `Customer.name`, 1줄 이름과 같으면 2줄 없음 · 직원 줄 단계 = 지금 그대로 · 카드 DTO 에 영어 이름 · `is_new` 세 값. 유령 · 미리보기 카드도 같이 |
| 3 | 수납 버튼 · 경고 · 미수(웹 예약 상세) | 경고 · 버튼 = 살아 있는 작업 중 `payment_required` 하나라도 → **단계 무관**(경고 L389 본문 유지 · 코드 `WARN_STAGES` 와 `PAY_STAGES` 를 고친다는 것을 명시 · 「귀가 = —」 등 버튼 표 개정). 미수 ⓑ = 수납필요 줄의 **옵션 가격 그대로**(KOS 시술 추후수납 화면 가격 · VAT 포함 — 「옵션가 + VAT」 가 VAT 를 두 번 더하는지 코드 · 데이터 근거로 확인해 계약에 적거나 OQ) · **R54 개정**: 「같은 옵션이 수납 건에 있으면 뺌」 → 「이 방문 살아 있는 수납 건의 같은 옵션 `count` 합 ≥ 같은 옵션 줄 수(취소 제외)면 뺌, 모자라면 모자란 줄 수만큼 셈」(2차 원문 근거) |
| 3+ | 수납 정보 칸 「선불 차감」 줄 | 순서 = 상품 합계 → **선불 차감** → 할인 금액 → 총 수납 금액(수납 완료 · 수납 필요). 값 = 살아 있는 수납 건 거래 중 `payment_type = prepaid_card` 금액 합(부호 · 상태 규칙은 R49 · R53 과 같게). 수납 완료 · 총 수납 금액 = R49 실입금 그대로. 글자 「선불 차감」은 사용자 말 그대로. 0 일 때 줄을 보일지는 OQ(시안 없음) |
| 4 | 예약자명 → 고객 차트 | 예약 상세 이름 버튼(`data-day-res-chart`) = 고객 차트 열기 · 예약 요청 창 「고객 차트」(`reservations_request_window.html:30-31`)와 같은 방식(`/customers/{id}/chart` → `#customer-chart-root`). D46 「다음 스펙」 자리표시 닫음. 고객 id 없는 경우 동작은 코드 근거로 |

- **앱(Flutter)은 범위 밖**(사용자). 백 DTO · JSON 에 칸을 더하면 앱 계약은 **깨지지 않게**(추가만) 적고, spec-003 은 건드리지 않는다(영향 한 줄만 OQ 로).
- 원내 현황(011 · 006 원내 현황 금액)이 같은 미수 함수를 쓴다(research 3-6) — 바뀌는 영향을 그 절에 한 줄로 적는다.

## 3. 계약

문서 단계 — 다른 워커와 합의된 계약 없음. 칸 · 키 이름은 「이름 제안」(코드 근거).

## 4. 먼저 읽을 핵심 파일

- research §1-4 · §2-2 ~ 2-6 · §3-3 · §3-5 · §3-6 · 2차 §2-2 · 2-3
- 코드: `backend/day/policies/reservation_amounts.py:42-88` · `reservation_treatments.py:37 · 239-276` · `reservation_detail.py:78 · 86-88 · 142` · `templates/partials/reservations_detail.html:163 · 326-363 · 396-401` · `reservations_parts.html:73-97` · `dtos/reservation.py:135-158` · `static/day.js:4660`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. _RESUME §2 결정 행 · 위 표 #1 ~ #4 를 SPEC 문서별로 묶는다(마지막에 번호 ↔ 문장 대조표를 리포트에 — 누락 0)
2. spec-006: 카드(#2) · 미수 R54 개정 · 원내 현황 영향 · 바운스(#1, 둘 자리면)
3. spec-007: 경고 · 버튼 표 · U-9 단계 · 수납 칸(선불 차감 줄) · 예약자명 → 고객 차트(D46 닫음)
4. 뒤집는 앞 결정(R11 · R54 · 버튼 표 「귀가 = —」 · D46)은 **취소선 + 개정 번호 + 날짜 + 근거** 로 남긴다
5. OQ(남은 것만) · `20-spec.md` · `10-decision.md` · `log.md`
6. §8 검증 · 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/planner-1-report.md`

## 7. 범위 제약 — 하지 말 것

- 결정 다시 열기 · 화면 문구 짓기(시안 없는 글자는 비우고 OQ) · KOS 경로 · 키 지어내기 · 앱 SPEC(003) 계약 바꾸기.
- 커밋 · push · PR · WP · Delivery(검수 뒤 따로 지시).

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로 · _RESUME §2 · #1 ~ #4 ↔ SPEC 문장 대조표 누락 0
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
  --to term_0f3645f9-2804-4417-a607-85a8ac1f3139 --from term_61230c34-b3cc-4d89-8f8b-397316a9ccb0 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
