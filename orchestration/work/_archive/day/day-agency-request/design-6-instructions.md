# [designer] 에이전시 요청 페이지 시안 v6 — 요청 목록 금액 단순화

너는 **day `designer` 워커**다. 이 지시서와 아래 「읽을 것」이 전부다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/designer/`
- 작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청` (코디 워크트리 · 혼자 탐)
- ⚠ DesignSync 안 씀. 로컬 HTML 한 파일.

## 1. 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`

- `$W/day-agency-request-design-brief.md`(범위 제약 · 검증 규칙 유효) · `$W/design-5-instructions.md` · `$W/agency-design-5-report.md`
- `$W/design/20261127_에이전시요청_v5.html` — **v6 의 출발 파일**
- `$W/design-v2-feedback.md` 13 번 · `$W/_RESUME.md` §2 2026-11-28 금액 행들

## 2. 바꿀 것 — 탭 「요청 목록」의 금액 부분만

사용자: 「에이전시는 이 사람이 얼마 / 무슨 시술 받는지만 알면 된다」 · 「취소된 거는 삭선」. v3 ~ v5 의 금액 표시는 **잘못 그렸다** — 전부 걷어낸다.

| 뺄 것 | 대신 |
|---|---|
| 할인 줄(「[할인] …」) | 없음 |
| 환불 · 수납 취소 음수 줄 | 없음 |
| 품목 배지(결제 완료 · 부분 환불 · 환불 · 취소) · 줄의 「취소 n · 환불 n」 | 없음 — **취소된 시술은 그 품목 줄 이름 · 금액에 취소선** |
| 품목 줄의 날짜 칸 · 결제 수단 | 없음 |
| 합계 칩 수납 합 · 환불 · 취소 · 실결제 합 · 수납 손님 | 요청 수 · 확정 수 + **시술 금액 합**(취소선 품목 뺀 합) 하나 |
| 손님 줄 「실결제」 열 | **시술 금액**(그 예약에서 받은 시술 금액 합 · 취소 뺌) |

품목 줄(펼치면) = 받은 시술(상품) 이름 · 금액 · 묶음 상품이면 구성 시술 들여쓰기(금액 없음). 그것뿐.

가짜 값만. 표 위 조회 줄 · 상태 필터 · 접기 · 펴기 · 상세 모달 · 다른 탭은 v5 그대로. 모바일 카드도 같은 규칙.

## 3. 장면

v5 장면 유지하되 금액이 보이는 장면(R2 ~ R5 · T1 · T5 · T6 · 모바일)을 다시 찍는다. R4 = 시술 하나 취소(취소선 · 합에서 빠짐) · R5 = 전부 취소(전부 취소선 · 합 0).

## 4. allowed_paths

- `orchestration/work/day-agency-request/design/20261127_에이전시요청_v6.html` (새 파일)
- `orchestration/work/day-agency-request/design/agency-v6-*.png`
- `orchestration/work/day-agency-request/agency-design-6-report.md`

다른 파일 · 코드 레포 수정 금지. 커밋 · push · PR 금지. 새 색 0.

## 5. 리포트

① 장면 ② 바뀐 곳 ③ CSS ④ 지은 문구 ⑤ 질문(금액 관련 질문은 다시 만들지 마라 — 정해졌다).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.**

- **커밋·push·PR 하지 마라.**
- 끝나면 preamble 의 `worker_done` 명령(Task · Dispatch ID 그대로)과 아래 (2)를 **모두** 실행한다.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] designer 완료 — 에이전시 요청 페이지 시안 v6. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] designer: <질문>" --enter`
