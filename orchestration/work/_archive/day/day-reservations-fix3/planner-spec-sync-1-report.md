# planner spec-sync 1 (마감) 결과 보고 — PR mediness#981

## 상태: done — 머지 · draft 해제는 코디 몫

| 항목 | 값 |
|---|---|
| PR head | **`0561d0c6`**(push · force-with-lease — rebase 때문) |
| 커밋 | rebase 된 우리 7개 · `b7d4738b` 번호 바꿈 · `0561d0c6` spec-sync 2 |
| base | origin/main `1635bf85` 위 9 커밋 |
| lint | `--strict` 0 error · products/day 0줄 |
| 코드 | 읽기만(`c7fbba19`) |

## 1. rebase 결과

충돌은 두 파일이었고, 양쪽을 다 살렸습니다(우리 것 위, main 것 아래).
- `spec-000-data-model.md`: sources · 머리 노트 · §6 OQ 제목이 겹쳤습니다.
- `log.md`: 우리 행 3개가 두 번 들어가 있었습니다(53157cf0 이 PR 칸을 「PR 미정」 → 「#981」 로 고친 행과 옛 행). 옛 3행을 지웠습니다.

**000 개정 번호 겹침 → 우리 것을 ⑭ 로 (`b7d4738b`)**

main #984 의 ⑬(처방 확인 · 동기화 쓰기)은 그대로입니다. 000 의 13 · 72 · 234 · 498 · 819 · 2381 · 3086 줄입니다.

우리 「개정 ⑬」(통역 언어 · 희망시술 · 고객 정보 수정 · 보충 2)은 「⑭」 로 바꿨습니다.

| 파일 | 바꾼 곳 |
|---|---|
| 000 | 27곳(머리 노트 · sources · §2.2 · 칸 표 · 보냄 / 안 보냄 표 · §6 제목) |
| 007 | 18곳 |
| 008 | 2곳 |
| 20-spec.md · 30-work.md · 10-decision.md | 각 1곳 |
| log.md | 2곳(우리 행만) |

- 003 · 006 의 「⑬」은 그 SPEC 자기 개정이라 그대로 두었습니다.
- OQ ID `OQ-13-1 · 13-2 · 13-3` 은 ID 라 이름을 바꾸지 않았습니다. 제목만 「개정 ⑭」 아래에 있습니다.

## 2. 고친 줄 (`0561d0c6`)

**spec-007**
- frontmatter sources 첫 줄.
- 머리 노트 「spec-sync 2」 :55.
- §3 새 절 **「spec-sync 2 — 코드 · dev E2E 고침 6 · 7 · 코드 검수에서 정한 것」** — 케이스 매트릭스 바로 앞.
  - **고침 6:** `funnel_id` · `memo`, W4 `funnel` · `reservationMemo`, 실물 5건.
  - **고침 7 F1 ~ F10:** F1 지정원장 보기만 · F2 진행 줄 없앰(`questionnaire_request` · `scan_request` / `questionnaireRequest` · `scanRequest`) · F3 · F4 · F5 · F6 · F8 · F9 `reservationAssignee` · F10.
  - **코드 검수에서 정한 것** (모두 `c7fbba19` file:line):
    - `customer_pending`: `reservation_detail.py:119` · `:254` · 템플릿 `:170-171`
    - 수정 중 SSE 안 받음: `day.js:3170-3178` · `:3499`
    - 바뀐 칸만 · 원값 먼저: `reservation_customer.py:88` · `:107` · `:121` · `:141` · `reservation_writes.py:301`
    - SNS = `can_view_phone`: `reservation_detail.py:264-272` · `:347` · `reservation_customer.py:197-200`
    - 동기화가 새 칸 안 덮음: `sync_persistence.py:30-36` · 시험 `test_sync_fix3_columns.py`
    - DAY 칸 신호: `reservation_writes.py:248-250`
    - 귀가희망시각 비움 = 빈 글: `writes.py:391-393` · `:146-148`
- 취소선 + 가리킴:
  - U-1 바꾸기 모드: 담당자 보기만(D8) → F9 · 유입 · 메모 보기만 → 고침 6
  - U-4 지정원장 고르기 → F1 보기만
  - API `PUT …/doctor` 줄 → 없앰
  - API `PUT …/schedule` 줄에 `funnel_id` · `memo` · 담당자 더함
  - W4 근거 칸 · W16 줄 · [상담 대기] 순서 묶음의 W16 문장
  - 화면이 읽는 칸 「띄우기 진행」
  - 문진 QR 절 「진행 줄 그대로」
  - 케이스 「시한 지남」 → 처음 상태
  - OQ-D79 절 「유입 · 메모 보기만」
  - [상담사 ▴] → F10
  - 시안과 다른 곳 OQ-D02 줄 · 닫힌 OQ 표 OQ-D02 줄
  - 결정 ↔ 바꾼 곳 표에 한 행
- 남긴 OQ: OQ-D82 · OQ-D83 행에 「다 그대로(사용자 12-08)」를 적었습니다.

**spec-003**
- sources 첫 줄.
- 머리 노트 「개정 ㉖ spec-sync 2」(앱 F2 — 진행 줄 없앰 · 초진 문진 줄 · 신분확인 줄 + [취소] · `questionnaireRequest` · `scanRequest`).
- 취소선: U-26 진행 줄 · 「앱 [취소] 없다」.
- OQ-A96 = 지금 값 그대로(「다 그대로」).

**spec-006**
- OQ-R51(지난 날짜 예약) = 막힘 유지(「다 그대로」).

**20-spec.md · log.md**
- 20-spec.md 묶음 줄 「구현 전」 → #345 · #346 · spec-sync 2.
- log.md 에 spec-sync 2 행 하나.

## 3. 남긴 OQ (열린 채)

사용자 12-08 「다 그대로」 대상:
- OQ-D82: 앞날 바닥 줄 비움
- OQ-D83: 내국인 이름 = 고객 차트
- OQ-A96: 앱 회색 값
- OQ-R51: 지난 날짜 막힘 유지

다른 기존 OQ 는 그대로입니다.

## 알아 둘 것

- **30-work.md Spec Coverage 는 손대지 않았습니다.** 지시 범위 밖입니다. 「contract v2 · 재승인 대기 · 머지 뒤 v3 재결속」 문장이 남아 있어서, 이슈를 닫을 때 코디 · Delivery 쪽에서 맞춰야 합니다.
- `20-spec.md` 완료 조건 줄의 KOS 실물 목록은 그대로 두었습니다.
- F1 경로 이름이 리포트끼리 다릅니다. backend 리포트는 `POST …/doctor`, frontend 리포트와 코드(`3be71269`)는 `PUT …/doctor` 입니다. SPEC 은 코드(`PUT`) 기준으로 적었습니다.
