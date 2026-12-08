# planner wp-2 결과 — 늘어난 범위를 WP 문서에 (PR #967)

## 상태: done — 커밋 `70aa6761` push(PR #967 · 머지 안 함) · Issue 댓글 3개

- 원격 head = `70aa6761095738733c6854dfec712ce67bec5b57` · lint `--strict` 0 error · 263 warning(`products/day/` 줄 0)
- WP 자리 = `30-work.md` `## Spec Coverage` 셀(Delivery-1 관례 — Harness v1 이라 `30-work/work-NNN` 파일 없음 · 새로 만들지 않음)

## 30-work.md Spec Coverage

| 행 | 붙인 것 |
|---|---|
| DAY-SPEC-002 | #289 · #290 · #291 공통 꼬리에 「범위 추가(사용자 2026-11-26 …)」 + **WP-1 BE**(①②③⑤ · 시험 · 실물) + **WP-2 웹**(④⑤ · 시험 · 실물) |
| DAY-SPEC-003 | #291 · #289 꼬리에 **WP-3 앱**(④⑤ · 시험 · 실물) |
| DAY-SPEC-001 | 그대로(이번 추가분은 SPEC-001 계약을 바꾸지 않음 — 처음 잘못 붙였다가 SPEC-002 행으로 옮김) |

## ①~⑤ → WP

| # | WP | 스펙 |
|---|---|---|
| ① 담당자 없는 「방 배정」 assignees → complete | WP-1 BE | SPEC-002 규칙 41 ④ · 17 · OQ-110 ⓐ |
| ② 방 없는 시술에 카드 방 | WP-1 BE | 규칙 41 ④ · KOS 쓰기 표 · X20 |
| ③ KOS 담당자 = 누른 직원 · 바로 시작 assignees | WP-1 BE | 규칙 25 · 34 · 17 · X21 |
| ④ 칸 높이 | WP-2 웹(U-17 · L4) · WP-3 앱(U-23 · r4 W2) | SPEC-002 U-17 · SPEC-003 U-23 |
| ⑤ 검수 결정 | BE: L3 · L10/L16 · r4 W1 / 웹: L12 · L14 · L10/L16 · U2 · W6 / 앱: W7 · W8 · L10/L16 | `fix-1-decisions.md` |

## Delivery Issue 댓글 (다시 apply 안 함)

- #289 https://github.com/MediSolveAIDev/CENTURION_DAY/issues/289#issuecomment-7182798167
- #290 https://github.com/MediSolveAIDev/CENTURION_DAY/issues/290#issuecomment-7182798607
- #291 https://github.com/MediSolveAIDev/CENTURION_DAY/issues/291#issuecomment-7182798978

각 첫 줄 = 「범위 추가(스펙 PR mediness#967 `70aa6761` · 사용자 2026-11-26) — #967 머지 뒤 contract_version 2 재결속 때 같이 반영」.

## 주의

- `## Delivery Issues (derived)` 표에는 #289 ~ #291 행이 아직 없다(ledger 파생 표 — 이번 지시 범위 밖 · 손대지 않음).
- L1 · L2 · L5 · L6 · L7 · L17 · L18 등 스펙에 안 들어간 검수 항목은 Spec Coverage 에 따로 적지 않았다(「`fix-1-decisions.md`」 원천만 링크).
