# be-fix-4 — A4 시간 표 = 예약 현황 기준 (SPEC-008 개정 ① 고침 6 + 보충 + 보충 2)

> 보충 2(fix6-addendum-2)는 첫 worker_done 뒤에 와서 반영 · 이 보고서를 고쳐 다시 알림. 아래 「계약」이 최종.

## 상태: done (커밋 없음)

## 계약 (최종 — 보충 2)
- `rows[].hour` → **`rows[].startMin`**(병원 시각 자정부터 분). 줄 = 예약 현황 `reservation_layout.row_starts` 를 그대로 부름: 운영 시작(`opening_hours` · 없으면 08:00) **분 그대로**(09:30 오픈 → 09:30 · 10:30 …) · 그날 더 이른 예약(살아 있는 그룹 · 취소 · 노쇼 포함 — 예약 현황 `seat_visits` 기준)이면 1시간씩 위로 · 24:00 까지(마지막 줄은 짧을 수 있음 · 자정 앞으로 안 늘려 첫 줄도 짧을 수 있음). 줄 끝 = 다음 줄 시작.
- `counts` = 그 줄 [startMin, 다음 줄 시작)에 시작하는 예약(취소 · 노쇼 뺌). 보충 2 의 [startMin, startMin+60) 과 같다 — 다만 첫 줄이 자정에서 잘린 경우만 실제 줄 경계로 셈(겹쳐 세지 않게).
- `closed` = 그룹 `gray_spans` 가 그 줄 전부를 덮으면 true · 운영 끝 뒤 · 시간표 행 없음 = 회색 아님(예약 현황 그대로).
- `groups[].times` = `reservation_detail.slots` 중 회색 · 지금보다 이른 시작 뺌(앞 보고 그대로).
- 병원 2열 U-6 = 그대로(정시 10 ~ 22 · `hour_counts` 는 같은 원천 `counted_starts` 로만 정리).

## 파일
- `day/policies/agency_day.py`(새 · 순수) — `rows` · `closed` · `counts` · `group_hours`. 예약 현황 함수(`row_starts` · `opening_hours` · `gray_spans` · `day_window` · `slots`)를 부름 · 다시 짓지 않음.
- `day/policies/reservations.py` — `_hours` → `opening_hours`(공개 이름만 · 동작 같음).
- `day/queries/reservations.py` — 시간표 · 휴무 읽기를 `timetable_rows` · `day_off_rows` 로 떼어 `day_rows` 와 A4 가 같이 씀(쿼리 같음 · 쿼리 수 테스트 통과).
- `day/queries/reservation_hours.py` — `counted_starts`(셈 원천 · `hour_counts` 가 이것으로) · `earliest_start` 추가. `FIRST_HOUR` · `LAST_HOUR`(병원 2열 U-6)는 그대로.
- `day/services/agency_reads.py` `day_summary` · `day/schemas/ext_agency.py`(`times` · `closed`) · `day/routers/api/ext_agency_docs.py` A4 글.
- 테스트: 새 `tests/day/test_agency_day_rules.py`(DB 없음 7 — 10:30 오픈 줄 · 이른 예약 · 자정 잘림 · 칸 숫자 포함) · 새 `tests/day/test_agency_day_summary.py`(infra 1 — 10:30 ~ 19:00 그룹 · 09 ~ 18 그룹 간격 60 · 종일 휴무 그룹 · 시간표 없는 그룹 · 07:40 취소 예약 · 지난 날 · 토큰 = 키 같은 응답) · `test_agency_flow.py` A4 단언 고침(`startMin` 480 ~ 1380 · `times`).

## 검증
- `scripts/test.sh -q` agency_day_rules · agency_day_summary · agency_flow · ext_contract · reservation_queries · reservation_rules · reservation_request_flow · web/reservations_screen · reservation_request_rules · web/reservation_requests_screen · architecture — 510 passed.
- ruff · ruff format · mypy(backend/day + 새 시험) 통과.

## 코디가 볼 것
1. FE 는 `rows[].hour` 대신 `startMin` 을 읽어야 한다(이름 바뀜 · 하위 호환 아님 — 보충 2 결정).
2. 오늘: 회색은 「지금 든 정시까지」(예약 현황 그대로) · `times` 는 지금보다 이른 시작을 뺀다 → 11:20 이면 11시가 든 줄은 closed=false 여도 times 는 11:30 부터.
3. 쉬는 시간도 회색이라 closed · times 에서 빠짐(예약 현황 회색과 같음). 병원 웹 예약 등록 목록은 쉬는 시간 · 휴무를 빼지 않는다 — 그 화면은 안 건드림.
