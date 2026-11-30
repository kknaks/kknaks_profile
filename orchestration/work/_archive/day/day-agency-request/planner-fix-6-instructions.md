# [planner] 에이전시 시간 표 · 폼 셀렉터 — SPEC-008 개정 ① 고침 6

같은 spec 워크트리 · 브랜치 `kknaksss/day-agency-request-spec`. 고친 뒤 커밋 · push(PR #973 위 · 머지 금지 · lint 0 error). BE · FE 가 같은 내용으로 동시에 코드를 고친다 — 아래 계약을 그대로 적어라.

## 배경(사용자 2026-11-29 화면 확인 · `e2e-feedback-1.md` F1 ~ F3)
- 「왜 시간테이블이 우리 예약현황이랑 달라?」 → 「예약현황이랑 동일 해야지」
- 「시간대에 - 이거는 머야?」(지난 시각 「—」)
- 성별 셀렉트 스크린샷 「이 셀렉터가 맞아?」(브라우저 기본 select) → 「응 수정해」

## 고칠 곳 (`/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md`)
1. **AG-T2 · U-A7 · A4**(:301 · :428 ~ · :707): 줄 = 10 ~ 22 고정 → **병원 예약 현황(DAY-SPEC-006 · `policies/reservations.py` 의 운영 시작 · 회색 규칙)과 같은 기준**.
   - 줄 = 그날 켜진 시간표 중 가장 이른 운영 시작이 든 정시부터 24:00 전까지 한 시간(시간표 없으면 예약 현황 기본 08:00 — 예약 현황과 같음).
   - 칸 = 그 그룹이 그 시간에 운영하지 않음(운영 시간 밖 · 휴무) 또는 지난 시각(오늘 · 지금 든 정시 전 / 지난 날 전부)이면 **회색 · 숫자 없음 · 못 누름**(예약 현황 회색과 같은 판정). 그 밖 = 예약 수. 「—」 없앰.
   - A4 응답 추가(하위 호환 · 기존 칸 그대로): `groups[].times: ["HH:MM" …]` = 그날 그 그룹에서 고를 수 있는 시작 시각(병원 예약 등록 시간 목록과 같은 셈 — `policies/reservation_detail.slots` · 그룹 간격 · 운영 시간 안 · 휴무 · 지난 시각 뺌) · `rows[].closed: [bool …]` = `counts` 와 같은 순서 · true = 회색 칸.
   - 병원 2열(U-6 · :121 · :238)은 **안 바꿈**.
2. **AG-F2 고르기 칸**(:297): 폼의 고르기 칸 전부(국적 · 성별 · 국가번호 · SNS · 날짜 · 시각 · 예약 그룹 · 원장 · 상담사 · 통역) = 병원 예약 등록과 같은 **DAY 드롭다운(`day-combo`)**. 시각 목록 = 고른 예약 그룹의 `times`(병원 예약 등록처럼 그룹에 묶임 · 그룹 안 고르면 시각 못 고름 — 병원 동작 그대로). 칸 누르기 = 날짜 · 그룹 · 그 시간에 든 그 그룹 첫 `times`.
3. 케이스 매트릭스 줄 · log 한 줄 · 머리 고침 이력. 새 화면 글자 없음.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — 고침 6 시간 표 · 셀렉터. 상세는 인박스." --enter
```
