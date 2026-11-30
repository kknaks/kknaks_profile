# [backend] A4 시간 표 = 예약 현황 기준 (SPEC-008 개정 ① 고침 6)

같은 워크트리 · 미커밋 변경 위. 커밋 금지. FE 가 같은 워크트리에서 화면(day.js · 템플릿 · CSS)을 동시에 고친다 — 건드리지 마라. planner 가 SPEC 고침 6 을 동시에 쓴다 — 계약은 아래가 정본.

사용자(11-29): 「왜 시간테이블이 우리 예약현황이랑 달라?」 → 「예약현황이랑 동일 해야지」. 지금 A4 = 10 ~ 22 고정(`queries/reservation_hours.py:16`) · 지난 시각은 화면이 「—」.

## A4 `GET /api/ext/agency/day-summary` (하위 호환 — 기존 칸 그대로 · 추가만)
- `rows` 범위 = **병원 예약 현황과 같은 셈**: 그날 켜진 시간표 중 가장 이른 운영 시작(`policies/reservations.py` `_hours` · 없으면 `DEFAULT_OPEN_MIN`)이 든 정시 ~ 23시.
- `rows[].closed: [bool …]`(`counts` 와 같은 순서) = 그 그룹 그 시간이 예약 현황에서 회색인 칸(그룹 `gray_spans` — 운영 밖 · 휴무 · 지난 시각과 같은 판정). 한 시간 전부가 회색이면 true(일부만 회색이면 false — 고를 시각이 남음).
- `groups[].times: ["HH:MM" …]` = 그날 그 그룹 시작 시각 목록 = 병원 예약 등록 시간 목록과 같은 셈(`policies/reservation_detail.slots` · 간격 · 운영 시간 · 휴무 · 지난 시각 뺌).
- **예약 현황 쪽 함수를 다시 짓지 말고 불러 써라**(규칙 한 곳). 휴무 · 시간표 읽기도 예약 현황이 읽는 그대로.
- 병원 2열(U-6 · `reservation_request_reads.py`)은 바꾸지 마라.
- 시험: 운영 10:30 ~ 19:00 그룹 + 다른 운영 그룹 하나 · 휴무 그룹 · 오늘 지난 시각 · 지난 날 · 시간표 없음 → rows 범위 · closed · times. 키 호출도 같은 모양.

검증: 고친 시험 + `test_agency_flow` · `test_ext_contract` 1회 · ruff.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — A4 시간 표 예약 현황 기준. 상세는 인박스." --enter
```
