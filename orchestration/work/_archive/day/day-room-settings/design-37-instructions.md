# designer 4차(정정) — 고객 카드 비교: 예약 현황 기존 vs 기획 · 상태별 · 아티팩트 한 파일 (기획자 컨펌용)

⚠ 앞 4차 지시(방 칸 A · B · C 안)는 **취소**. 사용자 정정: 「예약 현황에 있는 거랑 지금 기획에 있는 고객이랑 각 상태별로 비교해서 보자」.

## 만들 것 — 새 파일 하나
`orchestration/work/day-room-board/design/customer-card-compare.html` — **자기 완결 HTML**(아티팩트로 올림).
- 아티팩트 규칙: `<!doctype>` · `<html>` · `<head>` · `<body>` 태그 쓰지 말고 맨 위에 `<title>원내 고객 카드 비교</title>` + `<meta name="claude:viewport-fit-sides" content="cover">` + `<style>`. 외부 파일 · 이미지 금지 — 기준판 `reference/2026-12-03-day-design/assets/day.css` · `medikit.css` 에서 **쓰는 규칙만 인라인**. 폰트 폴백 `Pretendard, -apple-system, "Apple SD Gothic Neo", "Noto Sans KR", sans-serif`. JS 인라인만. 밝은 화면 하나(body 배경 · 글자색 명시). 400px 폭에서 가로 스크롤 없게(표는 자기 상자 `overflow-x:auto`).

## 구성 — 상태마다 한 줄, 열 셋
| 열 | 내용 |
|---|---|
| ① 예약 현황 기존 | CENTURION_DAY `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings/backend/day/templates/partials/reservations_parts.html` `inhouse_card` 그대로(지금 운영 화면 — 기준판 `pages/reservation/` 원내 현황 탭 시안이 정본) |
| ② 기획(와이어 v4) | 와이어 https://claude.ai/artifact/2wEBhArH1YYceuy9K5HAqj 고객 탭 카드(3단: 발음 이름 + 성명 + 국적 + n분 / 상태 · 관리실 or 데스크 · 실장 · 원장 / 금액 · 수납 필요) — 리포트 `survey-board-wire-report.md` §1-5 · 글자 그대로. 우리 디자인 시스템 부품으로 그린다 |
| ③ 지금 시안(합친 안) | `hospital-board-v2.html` S2 카드(기존 + 관리실 · 원장 · n분 · 성명) |

상태 줄: `접수` · `상담 대기` · `상담 진행` · `시술 대기` · `시술 진행` · `귀가 대기` · 그리고 `수납 필요` · `수납 완료` · `금액 없음` 변형. 줄 머리에 상태 이름 + 한 줄 조건(예: `flow_step = 상담 대기`). 같은 줄의 세 카드는 **같은 가짜 고객**(한국어 이름 · 외국 고객 · 실명 금지).
맨 위: 칩 필터 줄 비교(① 칩 「전체 · 접수 · 상담 · 시술 · 귀가 대기」 / ② 묶음 머리 「귀가 대기 n」…) 한 줄.
각 열 머리에 열 이름만. 차이를 설명하는 긴 글은 넣지 말고, 줄마다 「다른 칸」 한 줄(예: `② 만: 관리실 · 원장 · n분`)만.

## 지켜라
- 글자는 기존 코드 · 기획 글자 그대로 · 없는 글자 짓지 마라.
- 캡처 `design/customer-card-compare-1440.png` · `-400.png` 로 렌더 확인(여백 · 잘림 · 부품).
- `hospital-board-v2.html` 은 건드리지 마라. 앞 지시로 만들던 `hospital-board-options.html` 이 있으면 지워라.
- 리포트 `design-37-report.md` · 보고는 처음 브리프 두 명령(subject 「designer 4차 완료: 고객 카드 비교」).

## 추가(사용자 12-07) — 방 상세도 상태별로 같은 파일에
같은 `customer-card-compare.html` 아래에 **「방 상세」 판**을 더한다 — 관리실 이름 눌렀을 때 오른쪽 사이드에 열리는 관리실 상세(지금 시안 S3 · 기획 PRD 1-4 · 리포트 §1-6). **우리 컴포넌트 그대로**(기준판 사이드 패널 · 지금 시안 S3 부품 · 고객 카드 = ③ 합친 카드).
상태마다 한 장씩: `상담 대기`(고객만 · 실장 배정) · `상담 진행`(실장 상담 중) · `시술 대기`(원장 호출 전) · `원장 호출 중` · `시술 진행`(원장 시술 중 · 시술 줄 이름 + 시작 시각) · `트윈 2명(상태 다름)` · `점유 중`(점유 유지) · `귀가 대기만 남음`(기획 문구 미정 → 비움) · `빈 관리실`(기획 = 열리지 않음 → 「열리지 않음」 라벨만). 각 장 머리 = 상태 이름 + 조건 한 줄. 기획(와이어) 상세와 다른 칸은 장 아래 한 줄.
위쪽에 「고객 카드」 · 「방 상세」 두 판으로 나누는 탭(해시 `#cards` · `#rooms`).
