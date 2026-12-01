# planner-fix-2 결과 보고 — 검수 2 N1 · N2

## 상태: done

- task `task_bf087213a182` · dispatch `ctx_ab90177d8701`
- 커밋 · push 없음

## 고친 줄 2

| 지적 | 파일 · 자리 | 고친 것 |
|---|---|---|
| N1 | `products/day/20-spec/spec-007-reservation-detail.md` ⑤ ① 메신저 질문 판정 줄 | 비교 대상을 고쳤다. 질문 제목(저장된 한국어 원문)이 **「사용 중인 메신저 (복수 선택 가능)」와 같은** 질문만 메신저 질문으로 본다. 제목 전체와 비교하므로 ⑥ 건강 항목 줄과 꼴이 같다. 값(「없음」 아닌 선택지 전부 · `isSubText` 안 봄)은 그대로다. |
| N2 | `products/day/20-spec/spec-002-procedure-board.md` 바뀐 것만 표 「오늘 고객의 시술권 · 카드」 행 | 끝에 「같은 고객 · 같은 회차는 한 번만 다시 읽음」을 덧붙였다. |

다른 곳은 건드리지 않았다.

## lint

- `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning**
- **products/day = ERROR 0 · WARN 0**
- 나머지 WARN 은 다른 제품에 이미 있던 것이다(무관).
