# contract-re1 — 스케줄 확정본 중복 제거 + 구분 6 + 근무표 이관 (사용자 12-12 확정 · 되묻지 않음)

설계 정본 = `schema-min-1-report.md`(§0~§6 · 부록 grep). 아래가 그 위에 얹는 **최종 결정**이다. 보고서의 Q1~Q4 는 여기서 닫힌다.

## 결정
- D1 확정본 = 근무표(`staff_work_day`)뿐. `schedule_version kind=confirm` 행 · 그 칸 없앰(보고서 §0-1 · §3). 근무표 구조 그대로(칸 추가 금지).
- D2 (Q1) 조회 칩 = 번호 없이 「확정」 + 마지막 저장 시각. `confirmed` JSON = `{at, token}`.
- D3 (Q4) 조회 [수정]→[저장] = **바꾼 칸만** 씀(빈 칸을 종일로 채우는 지금 동작 = 버그 · 없앰). 몸통 `number` → `token`(그 달 근무표 `max(created_at)` 기반) · 다르면 409 `schedule_stale`.
- D4 12월 변환 명령 · 서비스 삭제. PR 배포 메모에서도 뺌.
- D5 구분 8 → 6(출근 · 오전 반차 · 오후 반차 · 휴무 · 대체 휴무 · 휴가). `work_shift_group` 4값. 기존 복지 반차 유형 행 = group half_am/half_pm 로 옮김(이름 · 시각 · 뱃지 문구 · 사용 여부 그대로). 새 병원 기본 행에서 복지 반차 두 줄 뺌. 데모 씨앗 복반 note 는 반차로.
- D6 (Q2 · Q3 대신) **migration 0052 가 근무표 기준으로 기존 스케줄을 정리**(데이터 이관 — 별도 명령 없음):
  - (a) 지운 「직접 입력」 유형을 가리키는 살아 있는 근무표 행 → 그 병원 「종일」(is_default ∧ 구분 출근) 유형 id 로 · `shift_name` 「종일」 · 시각 스냅샷은 행 값 유지.
  - (b) 근무표 살아 있는 행이 하나라도 있는 (병원 × 달)마다, 근무표 대상 직원(활성 · 시스템 아님 · 팀 있음) × 그 달 모든 날 중 살아 있는 행이 없는 칸 = 그 병원 「휴무」(is_default ∧ 휴무) 유형 행 채움(kind day_off · shift_name 「휴무」 · 시각 NULL · source `import`).
  - (c) 멱등 · 경로 둘(dev 0051→0052 · prod 0049→0050→0051→0052) 다 시험. dev 실측 = 12월 537행(종일 522 · 복지 반차 12 · 직접 입력 1 · 반차 2 · 휴무 0 · 직원 34).
  - 화면 쪽 안전망: 그래도 행 없는 칸은 조회에서 「휴무」로 보임(DB 안 씀) · 지운 유형 칸은 행 스냅샷 이름으로 보임.
- D7 근무표 행이 없는 달의 조회 = 빈 회색 판 대신 안내 문구. 문구는 SPEC-013 에 planner 가 적은 그대로(지어 넣지 않음).
- 해피콜 · 원내 현황 · 예약 현황 코드는 안 건드림(원내 현황은 근무표 그대로 읽음 — 확인만).

## API (backend 가 정의 · frontend 가 씀)
- `GET /manage/schedule?month=` → `confirmed: null | {at: ISO, token: str}` · 칸 = 근무표 행(유형 id · 스냅샷 이름 · 시각).
- `POST /manage/schedule/{month}/confirmations` 몸통 `{token, cells:[바꾼 칸만]}` · 응답 `number` 없음.
- `POST .../confirm` 응답 `number` 없음.
