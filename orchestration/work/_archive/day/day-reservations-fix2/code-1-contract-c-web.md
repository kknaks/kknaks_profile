# C 웹 템플릿 ↔ service dict 키 (frontend 제안 · 코디 확정 11-30)

backend 는 웹 상세 service dict 를 이 이름으로 넘긴다(앱 JSON 은 같은 값의 camelCase — delivery-1-report 계약 그대로).

- 시술 줄 `t.round = {used, total, current}` — `used` 는 None 가능(살아 있는 작업 행) · 기존 `rounds` 글자는 템플릿이 더 안 읽음
- `d.health` = 뱃지 글자 `list[str]`(값만 · 시술 주의 항목)
- `previous_visits[]` 원소:
  - `reception_at` = `"HH:MM"` 글자 또는 None
  - `procedure_doctors` = `list[str]`(시스템 계정 뺌 · 중복 없음)
  - `consult_doctor` = 지금 그대로
  - `skipped` = `list[str]`(취소 시술 이름)
  - `paid` = `int`(원 · 0 이면 템플릿이 숨김)
  - `discharge_reason` = `str | None`
  - `treatments` = 지금 그대로
- 신분 = 기존 `id_checked` · `ed.scan` 그대로(서버 판정만 고객 단위로)

다르게 지어야 하면 코디 터미널에 `[질문]` — 템플릿을 고친다.

## 추가(11-30 · backend 질문 → 코디 확정)

- 고객 차트 service `risks` = **`list[str]`**(뱃지 글자 값만 · 예약 상세 `d.health` 와 같은 함수 · 같은 값). 옛 `(label, value)` 쌍 없음.
- frontend 가 `partials/customer_chart.html:47` · `partials/customer_info.html:50` 의 `{% for label, value in risks %}` → `{% for value in risks %}{{ value }}` 로 고친다(뱃지 꼴 = 지금 고객탭 그대로).

## 회차 셈(11-30 · backend 답 · 코디 확인)

- 살아 있는 작업 행 `{used: null, total, current}` · 취소 작업 행 `{used: current − 1, total, current: null}` · 작업 없는 방문 `{used: 쓴 횟수, total, current: null}`
- 화면 숫자 = `used ?? current`(웹 `reservations_detail.html:212-213` 이미 이렇게 · 앱 `TreatmentRound.text` 같음)
