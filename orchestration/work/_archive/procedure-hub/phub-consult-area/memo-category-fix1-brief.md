# [tool_dev] 메모 카테고리 — 칸 두 개 추가(사용자 결정)

너는 procedure-hub `tool_dev` 워커다. 직전 작업(memo-category-brief.md · category-report.md)을 이어서 한다. 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정`. 커밋 · push · PR 금지.

## 사용자 결정

기준서에 없어 애매로 둔 두 종류를 **새 칸으로 따로 둔다.**

| 새 칸 | 뜻 | 예(원문) |
|---|---|---|
| 상담 기록(추천 · 설명) | 상담 중 원장 · 실장이 무엇을 추천했고 무엇을 설명했고 고객이 무엇을 골랐나 | 원장상담: 팔자필러추천 · 써마지보다 울쎄라 rec · 리쥬란 추천드림 -> 눈밑필러만 하시기로 · 매끄럽지 않을 수 있음 설명완 |
| 시술 후 경과 | 시술 뒤 관찰 · 반응 · 경과 | (직전 작업에서 특이사항에 넣고 애매 표시한 것) |

## 할 일

`reference/2026-12-03-counseling-data/단계/메모_항목.csv`
1. 칸 두 개를 `기타` 뒤 · `애매(분류)` 앞에 넣는다.
2. 메모 **전체 행**을 다시 훑어(애매 표시 행만이 아니다) 이 두 뜻의 조각을 원래 칸(진행 · 기록 · 특이사항 · 희망사항 · 기타 등)에서 **새 칸으로 옮긴다.** 원문 그대로 · 다른 칸 조각은 건드리지 않는다. 두 뜻이면 두 칸 모두.
3. 옮겨서 풀린 행의 `애매(분류)` 는 지운다.
4. `category-report.md` 의 칸별 수 · 애매 수를 갱신(건수만), `단계/category-애매.csv` 도 갱신.

## 검증

직전과 같다 — 15,193행 · 순서 · 원문 위반 0 · 덮임 빠진 행 0 · 옮긴 조각 수와 무작위 30행 재독 틀림 수 보고.

## 완료 보고 — 두 명령 모두

```bash
orca orchestration send --to term_feccd4ec-8139-4284-af12-2e159cfe21c7 --from term_78a9921e-94db-4a34-907f-ebda6ea6ac99 \
  --type worker_done --task-id <taskId — preamble> --dispatch-id <dispatchId — preamble> \
  --subject "tool_dev 완료: 카테고리 칸 2 추가" --body "수치 / 검증"
orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[worker_done] tool_dev 완료 — 카테고리 칸 2 추가 <한 줄>. 상세는 인박스." --enter
```
