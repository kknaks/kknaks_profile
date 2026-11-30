# [designer] 에이전시 요청 페이지 시안 v4 — 요청 목록을 표 · 기간 조회로

너는 **day `designer` 워커**다. 이 지시서와 아래 「읽을 것」이 전부다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/designer/`
- 작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청` (코디 워크트리 · 혼자 탐)
- ⚠ DesignSync 안 씀. 로컬 HTML 한 파일.

## 1. 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`
`S=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/_archive/agency-settlement/agency-settlement`

- `$W/day-agency-request-design-brief.md` — v2 브리프(범위 제약 · 검증 규칙 그대로 유효)
- `$W/design-3-instructions.md` · `$W/agency-design-3-report.md` — v3 지시 · 결과
- `$W/design/20261127_에이전시요청_v3.html` — **v4 의 출발 파일**(grep · 줄 범위로)
- `$W/design-v2-feedback.md` — 피드백 표(8 · 9 가 이번 것)
- **구성 참고(모양 빌리기만)**: 에이전시 정산 PoC 화면
  - `$S/shots-fe3/agency-one.png` · `agency-all.png` · `monthly.png` · `partial-refund.png` · `refunded-item.png`
  - `$S/design-upload/Ceramique 월별 매출 v3.dc.html` (grep 으로)
  - 빌릴 것 = **구성**: 위 조회 줄(기간 ‹ › · 버튼) → 합계 칩 줄 → 표(손님 한 줄 + 아래 품목 들여쓴 줄 · 오른쪽 금액 · 상태 배지) · 내보내기 단추
  - **빌리지 않을 것 = 생김새**: 색 · 글꼴 · 로고 · 헤더 모양 — 전부 DAY(기준 시안 v15 「CRM 공통」 토큰 · 부품 · v3 에 이미 있는 것)

## 2. 바꿀 것 — 탭 「요청 목록」만

사용자: 「요청 목록은 테이블로 일자별 조회」 · 「필터링으로 기록 확인」 · 「그거(정산 PoC) 활용 · 디자인은 우리 것」. **로직은 아직 안 정했다 — 디자인 단계.** 금액 · 집계 규칙을 정하지 말고 가짜 값으로 그럴듯하게 채우고, 네가 기본값으로 둔 것은 리포트 ⑤ 질문에.

| 자리 | 그릴 것 |
|---|---|
| 조회 줄 | 기간(시작 → 끝 · 달력 아이콘) · 상태 다중 선택(칩 · 요청됨 / 확정 / 취소됨 / 닫힘) · 고객 이름 검색 · [검색] |
| 합계 줄 | 정산 PoC 합계 칩처럼: 요청 수 · 방문 손님 · 실결제 합(가짜) 등 — 칸 이름은 지은 문구 표로 · 오른쪽 [엑셀 다운로드] |
| 표 | 한 줄 = 요청 하나(고객). 열 예: 내원 일시 · 고객명(발음) · 여권 성명 · 국적 · 예약 그룹 · 상태 · 요청 일시 · 실결제. 수납이 있는 요청은 정산 PoC 처럼 **아래 품목 줄**(상품 · 구성 시술 들여쓰기 · 금액 · 상태 배지 결제 완료 / 부분 환불 / 취소 n 숫자). 화면 넓이를 넓게 쓴다(왼쪽 목록 + 오른쪽 상세 3칸 배치를 이 탭에선 안 씀) |
| 줄 누르기 | 그 요청 상세(요약 · 스레드)로 — 창(오른쪽 서랍 또는 모달) 하나로. 어느 것으로 했는지 리포트에 |
| 빈 결과 | 「조회 결과가 없습니다.」(사용자 참고 화면 글자) |
| 모바일 390 | 조회 줄 접기 · 표는 카드로 바뀌거나 가로 넘김 — 네가 정하고 리포트에 |

v3 의 「받은 시술」 블록(상세 안 수납 · 환불 음수 줄 · 정산 기준 합계)은 **목록 표의 품목 줄로 옮기고 상세에선 뺀다**(같은 숫자를 두 군데 그리지 않음). 탭 「요청 현황」 · 로그인 · 폼 · 스레드는 v3 그대로.

## 3. 장면

v3 장면 전부 유지(R2 ~ R5 는 목록 표에서 보이게 고침) + 추가:

| # | 장면 |
|---|---|
| T1 | 요청 목록 기본 — 이번 달 · 상태 전부 · 품목 줄 있는 요청 / 없는 요청 섞임 |
| T2 | 상태 칩 「확정」만 · 이름 검색 |
| T3 | 빈 결과 |
| T4 | 줄 누름 → 상세 창 |
| T5 | 부분 환불 · 전액 취소가 섞인 줄(정산 PoC partial-refund · refunded-item 처럼) |
| M-T | 모바일 390 요청 목록 |

가짜 값만(실제 고객 · 에이전시 이름 금지 · 정산 PoC 스크린샷 이름도 쓰지 마라).

## 4. allowed_paths

- `orchestration/work/day-agency-request/design/20261127_에이전시요청_v4.html` (새 파일)
- `orchestration/work/day-agency-request/design/agency-v4-*.png`
- `orchestration/work/day-agency-request/agency-design-4-report.md`

다른 파일 · 코드 레포 수정 금지. 커밋 · push · PR 금지.

## 5. 검증 · 리포트

v2 브리프 §8 그대로 + 위 장면. 새 색 0(DAY 토큰만 — 정산 PoC 색을 가져오지 마라). 리포트 = ① ~ ⑤ 같은 형식.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.**

- **커밋·push·PR 하지 마라.**
- 끝나면 preamble 의 `worker_done` 명령(Task · Dispatch ID 그대로)과 아래 (2)를 **모두** 실행한다.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] designer 완료 — 에이전시 요청 페이지 시안 v4. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] designer: <질문>" --enter`
