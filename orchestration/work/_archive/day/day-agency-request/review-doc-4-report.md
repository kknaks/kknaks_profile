# 리뷰 리포트 — day-agency-request / doc 검수 4 · SPEC-008 개정 ① 고침 7 재검수 (2026-11-29)

- 역할: day `reviewer_doc` · read-only · 대상 = spec 워크트리 `day-agency-request-spec` 커밋 `59f21e0d`(`spec-008` 14+/10− · `log.md` 1줄)
- 대조: `review-doc-3-report.md` W3-1 ~ W3-3 · 코디 결정 `fix6-addendum-2.md` · BE 최종 계약 `be-fix-4-report.md` · 코드 `CENTURION_DAY/day-agency-request` 워크트리(BE 미커밋): `policies/reservation_layout.py:127-135` `row_starts` · `policies/reservations.py:128-159` `gray_spans` · `:200-208` `_card_span` · `:220-238` `_seat_visits` · `queries/reservations.py:159-185`(예약 현황 방문 읽기) · 새 `policies/agency_day.py` · `queries/reservation_hours.py:35-80` · `services/agency_reads.py:66-105` · `schemas/ext_agency.py:83-95`
- 줄 번호 = 워크트리 현재 파일(「008」 = `products/day/20-spec/spec-008-reservation-request.md`)

## 판정: **WARN** (FAIL 0 · WARN 3 — 가벼움 · W3-1 ~ W3-3 은 모두 닫힘)

| # | 파일:줄 | 무엇이 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| W4-1 | 008:714(A4 `times`) | **`times` 에서 빼는 범위가 BE 와 다르다.** SPEC 은 `slots` 결과에서 「그 그룹 휴무에 든 것 · 지난 시각(지금 이전)」만 뺀다. BE 는 그 그룹 **`gray_spans` 에 든 시작을 전부** 뺀다. 그래서 휴무 · 지난 시각 말고 **쉬는 시간**(`break_start` ~ `break_end`)에 시작하는 시각도 빠진다. 운영 시작 전 · 꺼진 요일 · 지난 날도 회색이지만, 이건 `slots`/지난 시각 셈이 이미 빼므로 결과가 같다. 결과가 실제로 갈리는 건 쉬는 시간 하나다. 예: 13:00 ~ 14:00 쉬는 시간 · 30분 간격 → SPEC 은 13:00 · 13:30 을 내고 BE 는 안 낸다 | `agency_day.py` `group_hours` `if start <= now or any(s.start_min <= minute < s.end_min for s in gray)` · `be-fix-4-report.md` 「코디가 볼 것」 3 「쉬는 시간도 회색이라 closed · times 에서 빠짐」 · 고침 7 이 「회색 = `gray_spans` 그대로」로 맞춘 것과도 어울림 | SPEC `times` 를 「`slots` 중 그 그룹 회색(`gray_spans` — 운영 시작 전 · 쉬는 시간 · 꺼진 요일 · 휴무 · 지난 시각)에 시작이 든 것 · 지금 이전 시작 뺌」으로 고친다(BE 와 같게). 병원 등록 목록은 쉬는 시간을 빼지 않으니 「병원 예약 등록 목록과 같은 셈」은 「`slots` 에서 시작해」로 읽히게 적는다 |
| W4-2 | 008:714(`rows` · `earliest_start` 「`seat_visits` 기준 그대로」) | **이른 예약에 취소 · 노쇼가 드는지 글에 없다.** 코드에서는 취소 · 노쇼도 줄을 늘린다. 예약 현황 `_seat_visits` 는 상태를 거르지 않고, 열이 있는 방문(지워지지 않음 · 살아 있는 그룹)은 다 자리를 가진다(닫힌 카드도 그린다). BE `earliest_start` 도 상태를 거르지 않는다(주석 「취소 · 노쇼 카드도 자리를 가지므로 포함 · 숫자 셈과 다름」). 그러니 **코드끼리는 같다**. 그런데 SPEC 은 바로 옆 `counts` 에는 「취소 · 노쇼 뺌」을 적고 줄 늘림에는 「`seat_visits` 기준 그대로」만 적었다. 그러면 「이른 예약 = 셈에 드는 예약」으로 잘못 읽힌다. 케이스(008:948)도 취소 예약 경우를 다루지 않는다 | `reservations.py:220-238`(`state in CLOSED_STATES` 를 표시만 · 빼지 않음) · `queries/reservations.py:179-184`(방문 읽기 = `deleted_at` · 날짜만) · `reservation_hours.py:63-80` · BE infra 시험 「07:40 취소 예약」 | A4 `rows` 줄에 「이른 예약 = 그날 열(살아 있는 예약 그룹)이 있는 지워지지 않은 예약 · **취소 · 노쇼 포함**(예약 현황에서 자리를 가짐 · `counts` 와 다름)」을 적는다. 케이스 한 줄도 더한다: 07:40 취소 예약만 있음 → `rows` 07:30 부터 · 그 줄 `counts` 0 · 회색 |
| W4-3 | 008:714(`closed` 「`[startMin, startMin + 60)`(24:00 에서 자름)」 · `counts` 「`[startMin, startMin + 60)`」) | **줄 구간 글이 BE 와 한 경우에서 다르다.** BE 는 줄 = `[startMin, 다음 줄 시작)`(마지막 = 24:00)이다. 그런데 `row_starts` 는 자정 앞으로 늘리지 않아 첫 줄을 0 으로 자른다. 예: 00:30 오픈 · 00:10 예약 → 줄 시작 0 · 30 · 90 …. 이때 SPEC 글대로 `[0, 60)` 과 `[30, 90)` 을 세면 00:30 ~ 01:00 예약을 두 번 센다. `closed` 도 실제 줄(30분)보다 넓게 본다. 드문 경우다 | `agency_day.py` `rows` `zip(starts, (*starts[1:], DAY_MINUTES))` · `reservation_layout.py:134` `starts[0] = max(0, starts[0])` · `be-fix-4-report.md` 계약 「첫 줄이 자정에서 잘린 경우만 실제 줄 경계로 셈(겹쳐 세지 않게)」 | 두 곳의 구간을 「그 줄 `[startMin, 다음 줄 startMin)`(마지막 줄 = 24:00 까지 · 첫 줄은 자정에서 잘릴 수 있음)」으로 고친다(BE 와 같게) |

## W3 닫힘 표

| 3차 | 코디 결정 | 지금 | 코드 대조 | 판정 |
|---|---|---|---|---|
| **W3-1** 정각 아닌 오픈 경계 | ⓐ `row_starts` 그대로 · `hour` → `startMin` | AG-T2(008:305) · U-A7(008:436) · A4(008:714) = 운영 시작 **분**부터 · 정시로 안 내림 · 24:00 끝 · `startMin` · 케이스 09:30 오픈 → 09:30 · 10:30 · … · 23:30(008:944) | `row_starts(open_min …)` · `opening_hours` · 없으면 `DEFAULT_OPEN_MIN` = BE `agency_day.rows` 와 같음 · schema `startMin`(`ext_agency.py:90`) | **닫힘**(W4-3 남음 · 자정 끝 경우) |
| **W3-2** 회색 범위 | `gray_spans` 그대로 · 운영 끝 뒤 · 행 없음 = 회색 아님 | 세 곳 모두 「전부 덮이면 회색」 · 운영 끝 뒤 · 행 없음 = false · 케이스 고침(008:944-947): 꺼짐 = 전부 true · 행 없음 = 휴무 칸만 true · 지난 날 = 운영 끝 전 줄만 true · 오늘 14:20 → 14:00 전 회색 · 09:30 오픈이면 13:30 줄 열림 | `gray_spans`: 행 없음 = 휴무만(`:146-150`) · 꺼짐 = 하루 전부 · 지난 날 = 운영 끝까지 · 오늘 = 지금 든 정시까지 — 케이스 다섯 줄 모두 코드 셈과 맞음(손으로 따져 봄). BE `closed` = 한 조각이 줄을 다 덮음(`_merge` 뒤) = 「전부 덮임」 | **닫힘** |
| **W3-3** 이른 예약 늘림 | 보충 · `seat_visits` 기준 | A4 `earliest_start` = 「그날 가장 이른 예약 시작(`seat_visits` 기준 그대로)」 · 자정 앞 안 늘림 · 케이스 07:40 → 07:30 · 08:30 · 09:30 …(008:948) · 그 줄 `closed` true · `counts` 1 | `row_starts(570, 460)` → 510 → 450 = 07:30 ✓ · 450 ~ 570 회색 ✓ · 코드 기준(취소 · 노쇼 포함)은 SPEC 과 BE 가 같음 | **닫힘**(글 명시 = W4-2) |

## 축별 결과

| 축 | 결과 | 메모 |
|---|---|---|
| W3-1 ~ 3 닫힘 · 코드와 같은 글 | PASS(W4-2 · W4-3 빼고) | 위 표. `seat_visits` 의 이른 예약 = 취소 · 노쇼 **포함**(코드 · BE 같음 · SPEC 글엔 안 드러남) |
| BE 최종 계약 ↔ SPEC A4 | **WARN**(W4-1 · W4-3) | 같은 것: `startMin`(이름 바뀜 · 하위 호환 아님 — 008:714 「`hour` → `startMin`」 · #973 미머지라 쓰는 곳 없음) · 줄 · `closed` · `counts`(취소 · 노쇼 뺌 · 회색이어도 셈) · 오늘 회색은 지금 든 정시까지인데 `times` 는 지금보다 이른 시작을 뺌(BE 「코디가 볼 것」 2 = 케이스 008:946) · U-6 은 그대로. 다른 것 = `times` 의 쉬는 시간(W4-1) · 자정에서 잘린 첫 줄의 구간(W4-3) |
| 새 화면 글자 0 | PASS | 고침 7 덩어리(008:52-54 · :305 · :435-436 · :438 · :714 · :944-948)에 새 글자 없음 · 운영 끝 뒤 칸 = 숫자 보임 · 누르면 시각 비움(글자 없음) |
| U-6 그대로 | PASS | diff 덩어리에 U-6(008:121 RW-22 · :238) 없음 · U-A7(008:435)이 「U-6 과 같은 셈 · 줄 경계만 다름(U-6 = 정시)」으로 말을 고침 · BE `FIRST_HOUR` · `LAST_HOUR` 그대로 · `hour_counts` 는 같은 원천 `counted_starts` 로만 정리 |
| 기록 · lint | PASS | 머리 고침 7(008:54) · `log.md:17` 한 줄. `python3 scripts/lint-pipeline.py --strict` → exit 0 · 0 error · 263 warning · **products/day 줄 0** |

## 참고(지적 아님)

- 머리 고침 6(008:52)에 「든 정시 · 하위 호환 · 기존 칸 그대로」가 남아 있다. 고침 7(008:54)이 무엇을 뒤집었는지 적었으니 이력으로는 읽힌다. 다만 고침 6 줄 안에 「(→ 고침 7)」 표시를 붙이면 3차 W2-3 과 같은 오독을 막는다.
- 예약 현황 방문 읽기는 `Customer` 와 inner join 한다(`queries/reservations.py:174`). BE `earliest_start` 는 join 하지 않는다. 고객 없는 방문이 없으면 결과가 같다(고객 FK 필수이면 차이 0). 구현 검수 때 한 번 볼 자리.
