# delivery-1 결과 보고 — SPEC 커밋 · draft PR · 큰 묶음 3개 Delivery Issue 발행

## 상태: done (사람 gate 대기 — 승인 receipt 미적용)

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#981**(draft · → main · 미머지) https://github.com/MediSolveAIDev/mediness/pull/981 |
| SPEC 커밋 | `ccc55604e337ca2947fb8b4185504fb6000c2c02` — SPEC 1 + 고침 1 · 2 · 출처 한 줄 |
| Delivery 발행 커밋 | `53157cf010de9ec2ce1cd3ce06cc3abc88230cdf` — 30-work Spec Coverage · log · 같은 PR(PR head = 이 커밋) |
| pre-commit | 두 커밋 모두 통과(`--no-verify` 안 씀) |
| request baseline | `45a2e7e3924d303a43b71a52a5a2bdca8f473d2e`(fetch 한 origin/main) + target_delta · review_surface 첫 줄 = 계약 원천 #981 `ccc55604`(main 판은 근거 아님 · 머지 뒤 v2 재결속) — fix2 #974 · room-settings #980 과 같은 방식 |
| Delivery Issue | **CENTURION_DAY#340**(A) · **#341**(B) · **#342**(C) |
| CLI 결과 | 셋 다 `--plan` → `status: planned` · `--apply` → `status: created` · `execution_state: ready` · `next_action = review-delivery-plan`(human_gate) |
| Issue 라벨 | `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready` |
| lint | `--strict` 0 error · products/day 0줄(두 커밋 다) |
| 코드 | 수정 없음(코드 워크트리 `d855df18` 읽기만) |

**digest(v1)**

| Issue | 위험 | digest |
|---|---|---|
| #340 A | L3 | `sha256:2d7f029a74d9cafbcc8fbde7b39080603d425278f64b22c9e33354acab58d3fc` |
| #341 B | L2 | `sha256:8d5140047914ea1581c87bc56dae3973397c711f17a68def8f9a665a9569b30b` |
| #342 C | L3 | `sha256:d440ea50749812ed5116d54cc7f4fe965f764ae4648bde5a6c02a92c4a590cb4` |

json · 생성기 = `delivery/` — `{a-book,b-board,c-detail}-{request,plan,apply}-v1.json` · `.err`(셋 다 비어 있음) · `gen.py`(인자 = origin/main SHA · SPEC 커밋 SHA)

## 막힌 것 · 알아 둘 것

1. **baseline 이 pending 이 아니라 ready 로 찍힘**: CLI 가 `spec_baseline_state` 를 정한다. main 판 target SPEC(000 · 003 · 006 · 007 · 008)이 다 stable 이라 ready 다. request 에 pending 을 정하는 칸이 없다. fix2(#306 ~ 309)와 같다. 「main 판은 근거 아님 · #981 머지 뒤 v2 재결속」은 target_delta · review_surface 첫 줄에 적었다.
2. **위험 등급(내 판단 · 승인 때 확인)**:
   - A = L3 — migration 0045 · KOS 쓰기 본문에 새 칸
   - B = L2 — 화면 · 계약 칸 · migration 없음
   - C = L3 — 새 웹 입구가 KOS 고객 개인정보를 씀
   - 근거 = `rules/delivery-workflow.md:60`(external write · migration = L3)
3. 승인 receipt 적용 안 함(사용자 몫) · Task projection 안 함 · PR 머지 안 함.
4. log.md 「PR 미정」 → 「mediness #981」은 이번 작업 2026-12-08 fix3 행 3개만 바꿨다(diff 확인).
5. 코드 기준 `ec663a8b` → `d855df18`(#337)에서 이번 범위 주요 파일(writes.py · reservation_detail.py · reservations.py · reservation_book.py · customer_personal.py · reservation_request_settle.py · reservations_detail.html · day.js)은 바뀌지 않았다. `emr/sync_schedule_customers.py` 는 바뀌었다 — A 의 「동기화가 새 칸 안 건드림」 확인 대상으로 적었다.
6. 앞날 빈 바닥 줄(OQ-D82)은 SPEC 미정이라 C 에 「구현 때 모양을 Issue 에 적고 사람 확인」으로 넣었다(기본값 짓지 않음).

## WP 표 (큰 묶음 3개 · 한 Issue 안에 BE · 웹 · 앱)

| WP | Issue | 결정 # | SPEC 절 | 의존(실제 순서만) |
|---|---|---|---|---|
| A 예약 등록 · 통역 데이터 | #340 | R1 · R2 · R3 · T1 · T2 · T4 · T5 · W4 · 008 확정 복사 · /agency 「지정원장」 | 007 §3 고침 19 R1 · R2 · R3 · U-1 · API 「예약 등록」 · KOS W3 · Rule 18 · 000 개정 ⑬ · 008 개정 ⑤ ② · Rule 15 | 없음(C 가 A 를 읽음) |
| B 현황판 | #341 | B1 · B2 · OQ-D84 | 006 개정 ㉑ U-3 · U-10 · API · 앱 JSON · Rule 18 · 007 고침 19 B2 · U-11 · 003 ㉖ ⑤ | 독립(`day.js` 같은 파일 = rebase) |
| C 예약 상세 | #342 | D1 · D3 · D4 · D5 · D6 · D7 · T3 · OQ-D80 | 007 §3 고침 19 D1 · D4 · D5 · D6 · D7 · U-3 · U-4 · U-5 · U-9 · API 두 줄 · 앱 JSON 짝 · Rule 19 · 20 · 003 ㉖ · 000 ⑬(§2.2.0 · §2.2.6) | **A 의 migration 0045 뒤** |

각 Issue 에 든 것:
- 범위(target_delta — 결정 # · SPEC 절 · 코드 자리)
- BE ↔ 웹 · 앱 계약
- 완료 조건(acceptance — 바꾼 파일 · 그 테스트만 + KOS DEMO 실물 e2e 1회)
- non_goals
- execution(code surface · phases · verification · predeploy · rollback · open_questions)

**완료 조건의 KOS 실물 확인**:
- A = OQ-D85 ①(`desiredDischargeDateTimeUtc` reserve · `BANNED_TOP` 이유 기록)
- B = OQ-R50(오늘 몇 시간 전 시각 reserve)
- C = OQ-D85 ③(D5 `profile` + `passport` 한 행)

## BE ↔ 웹 · 앱 계약 (이름 고정 · SPEC 절 이름 그대로)

- **A**:
  - 등록 form `discharge_at`(`HH:MM` · 빈 값 = 안 보냄) · `desired_procedure` · `interpreter_language`(표 `code` · 빈 값 = 불필요)
  - KOS W3 최상위 `desiredDischargeDateTimeUtc`(UTC ISO · `BANNED_TOP` reserve 만 풂)
  - DB 칸:
    - `interpreter_language`(code PK · name · sort_order · 시드 en · ja · zh · yue)
    - `customer.interpreter_language_code`
    - `visit.desired_procedure_note`
- **B**:
  - 웹 `columns[].past_spans[{start_min, end_min}]` · 앱 `columns[].pastSpans[{startMin, endMin}]`
  - `gray_spans` / `graySpans` = 닫힘만 · `time_gray_spans` 그대로
- **C**:
  - `GET /reservations/visits/{visit_id}/customer/edit` · `PUT /reservations/visits/{visit_id}/customer`
  - 앱 JSON:
    - `customer.interpreterLanguage{code, name} | null`
    - `questionnaire.time` = `YYYY.MM.DD HH:MM`
    - `reservation.desiredDischargeAt` · `reservation.desiredProcedureNote`

## migration

- A 만: **0045**(head `0044_prescriptions_checked` 다음 · 이름 = 구현)
  - 새 표 `interpreter_language` + 시드 4행
  - `customer.interpreter_language_code`(FK · NULL)
  - `visit.desired_procedure_note`(text · NULL)
- B · C 없음.

## 되돌리기

- A: Code PR revert + 0045 downgrade(그동안 넣은 통역 · 희망시술 값은 사라짐) · KOS 에 보낸 귀가희망시각은 KOS 에 남음.
- B: revert(새 `pastSpans` = 더한 칸 · 하위 호환).
- C: revert · KOS 에 쓴 고객 정보는 되돌리지 않음 · 앱은 서버 먼저 배포(새 칸 null 허용).

## 남은 사람 gate

- 결과 계약 승인 3건(#340 L3 · #341 L2 · #342 L3) — 사용자 · receipt 는 코디/사용자가 적용
- SPEC PR #981 머지(구현 끝난 뒤) → 같은 key · contract_version 2 · 새 main SHA 로 재결속
- 기본값 · 사람 확인 OQ:
  - DAY-SPEC-007 OQ-D77 · D78 · D79 · D81 · D82 · D83
  - DAY-SPEC-006 OQ-R52
  - DAY-SPEC-003 OQ-A96 · A97
  - 실물 = OQ-R50 · D85
