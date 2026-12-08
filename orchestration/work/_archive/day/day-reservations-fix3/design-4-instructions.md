# [designer] fix3 시안 — 고침 7 장면 전부 (design-4 · 급함)

너는 **day `designer` 워커**다. 역할 규칙: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/designer/rules.md`(문구 짓지 않기). 앞 맥락 없음 — 아래가 전부다. **로컬 정적 HTML**(Claude Design 아님).

작업 폴더(이 밖 수정 금지): `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/`
먼저 읽기: `../design-1-report.md`(고침 2 · 3) · `_build.py` · `_shoot.py`(`python3 _shoot.py <장면…>` = `<장면>-before.html` · `-after.html` → `shots/` 1440 캡처) · 이미 있는 `E1-after.html`(지금 상세 보기) · `E2-after.html`(지금 고객 정보 수정 중) · `A1-after.html`(등록 창 · DS 콤보 `day-combo` · 달력) · 기준판 `../../../../reference/2026-12-03-day-design/pages/status/reservation-board/res-book-edit.html`(예약 변경 창) · `res-detail-counselor.html` · `res-detail-room.html`(바닥 팝오버). 정본 결정 = `../fix-7-instructions.md` 표(F1 ~ F10). 12-08 dev 의 바닥 [관리실] 목록 = dev `room_picker`(`D5-after.html` 에 이미 그 꼴).

## 장면 (각 `<번호>-before.html` = 지금 dev 모양 · `<번호>-after.html` = 고침 뒤) — 기존 클래스만 · 손 style 0

| 번호 | 장면 | after |
|---|---|---|
| H1 | F1 상세 지정원장 | 「지정원장」 값 = 글자만(콤보 단추 아님 · 다른 보기 줄과 같은 꼴) |
| H2 | F3 · F4 · F5 고객 정보 수정 중 | 국가번호 · SNS 종류 · 성별 · 국적 = 등록 창 `day-combo` 트리거 꼴(28px 줄 안에 맞게 — 안 맞으면 리포트) · 연락처 처음 값 `010-2741-8836` 묶임 · SNS 계정 빈 고객 = 종류 「선택」 · 계정 빈 칸 |
| H3 | F3 콤보 열림 | H2 에서 국가번호 콤보 목록 열림(흰 목록 + ✓ · 등록 창 목록과 같은 꼴) |
| H4 | F6 생년월일 달력 | 생년월일 칸 + 등록 창 달력 부품(`A1-after` 예약일 달력) 열림 · 머리 「1974년 03월」 |
| H5 | F6 연도 고르기 | 머리를 누른 뒤 = 같은 달력 상자 안에 **연도 격자**(예 1966 ~ 1985 · 지금 값 1974 강조 · 위아래 이동 ‹ › 는 기존 달력 화살표 꼴) — 새 클래스가 꼭 필요하면 기존 토큰만 · 리포트에 전부 |
| H6 | F7 · F8 · F9 [예약 변경] 창 | 기준판 `res-book-edit.html` + 우리 R1 ~ R3 칸(이미 `A1-after` 에 있음) · **예약 시간 = 지금 예약 시각 골라짐**(예 11:30) · **유입 경로 = 셀렉트(콤보)** · **예약 메모 = 텍스트 에어리어(값 있음)** · 담당자 = 회색 · 값 = 지금 로그인한 사람(뒤 셸 오른쪽 위 이름과 같게) |
| H7 | F10 바닥 [상담사] 팝오버 | 접수 상태 상세(`D5-after.html` 바탕) 바닥 [상담사 ▴] 열림 = **[관리실] 방 고르기 팝오버와 같은 폭 · 줄 높이 · 선택 표시** · 위로 열림 |
| H8 | F10 바닥 [관리실] 팝오버 | 같은 바탕 [관리실 ▴] 열림 · 지금 고른 방 표시(H7 과 같은 선택 표시) |

글자는 결정 표 · 기존 화면 글자만. 「선택됨」 같은 표시 글자는 기존 부품이 쓰는 것만.

## 끝

1. `python3 _shoot.py H1 H2 H3 H4 H5 H6 H7 H8`
2. `design-1-report.md` 끝에 「## 고침 4(H1 ~ H8)」 — 장면 표 · 새 클래스 · style grep · 못 맞춘 것
3. 커밋 · 아티팩트 발행 금지(코디가 올림)
4. 보고: `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] designer 고침 4 완료 — <한 줄>" --enter`

## 추가(사용자 12-08) — 셀렉트 · 생년월일 각각

| 번호 | 장면 | after |
|---|---|---|
| H3b | SNS 종류 콤보 열림 | 선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타 |
| H3c | 성별 콤보 열림 | 여성 · 남성(지금 화면 값 그대로) |
| H3d | 국적 콤보 열림 | 등록 창 국적 목록 그대로 |
| H5b | 생년월일 월 고르기 | 연도(1974)를 고른 뒤 같은 상자 안 월 격자(1 ~ 12월) → 다음은 H4 일 달력 |

H3(국가번호)은 그대로. `_shoot.py` 에 H3b H3c H3d H5b 도.
