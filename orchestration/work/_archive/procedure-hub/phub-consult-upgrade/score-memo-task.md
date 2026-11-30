# [reviewer_app] 채점 기준 17 ~ 22 를 메모 꼴로 — `score.py` 0.6 → 0.7

너는 앱 코드를 고치지 않는다. 고치는 것은 `$W/quality/score.py` 의 기준 17 ~ 22(와 기준 2 의 `items_same` · `cond_keep` 갈래 · 기준 5 `remember` 갈래 중 주제를 읽는 곳)뿐이다. `answers.json` 기대값 · 그 밖 기준 · `run.py` 0 줄. 커밋 0 · 18105 · 18222 손대지 않음 · 키 · 가격 숫자 0.

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 0. 사용자 결정(11-29)
- 앱은 주제 구조를 걷어 냈다. 상태 = 상담 메모(상품 · 시술 · 부위 · 고민) 한 벌 · 화면 목록 = 이번 말의 대상(`ask`) 기준, 비면 메모 전체.
- 기준 17 ~ 22 는 없어진 `consult.topics` · `active_topic` 을 읽어 거의 0 점이다(`$W/wp5-report.md` §4-2). **같은 뜻(손님 입장에서 맞는 결과)을 메모 · 목록 · 점으로 재게** 고친다.

## 1. 읽을 것
- `$W/wp5-report.md` §0 · §2(장부 칸) · §4-2 · `$W/wp6-task.md` §2(새 장부 칸 `consult.memo` 네 칸 · `consult.list_from`)
- `$W/quality/score.py` · `answers.json` · `answers.md` · `QUALITY.md`(기준 정의)
- 장부 예: `$W/quality/out/wp5-after-20261129-1746`

## 2. 할 일
1. 기준 17 ~ 22 마다: 옛 뜻(QUALITY.md) · 옛 읽는 칸 → 새 읽는 칸 · 새 판정식 · 기대값은 `answers.json` 의 어느 값 그대로인지 표로.
   - 기대값(턴마다 기대 진료항목 · 부위)은 **바꾸지 않는다.** 읽는 칸만 바꾼다. 예: 「부위마다 고른 것 기억」 = 그 부위로 돌아온 턴의 목록이 앞에 고른 시술을 담는가 · 「주제 표시 = 점」 = 강조 점 = 목록을 지은 부위.
   - 메모 꼴로 뜻이 서지 않는 기준이 있으면 지우지 말고 「서지 않음 · 까닭」으로 표에 남겨 코디에게.
2. 0.7 로 고치고, 새 장부 칸이 아직 없으면(WP-6 진행 중) `consult.memo` · `list_from` 이 없을 때의 대체 읽기(wp5 장부: `consult.memo{conditions, items, sites}`)도 같은 뜻으로 받게 한다.
3. **같은 장부 재채점**: after6 · 2 회차(`wp4b-after-…`) · WP-5(`wp5-after-…`)를 0.6 과 0.7 로 각각 채점해 17 ~ 22 칸 나란히. after6 · 2 회차가 0.7 에서 0.6 과 크게 달라지면 그 까닭(옛 장부 칸 차이)을 적는다 — 기준이 옛 판을 깎지 않는지 확인용.
4. WP-6 측정(`wp6-after-…`)이 끝나 있으면 그것도 채점(없으면 코디가 다시 부른다).

## 3. 산출
`$W/score-memo-report.md`(머리 5 줄 · 기준 표 · 재채점 표) · `score.py` 0.7.

## 보고
`phub-consult-upgrade-review-app-brief.md` §9 두 명령(subject 「reviewer_app 완료: 채점 0.7」) · 핸들은 preamble 값.
