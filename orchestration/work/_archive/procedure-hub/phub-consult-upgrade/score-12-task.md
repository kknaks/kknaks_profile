# [reviewer_app] 채점 1.1 → 1.2 — 최저가 카드 total 도 매핑 값

앱 코드는 고치지 않는다. 고치는 것은 `$W/quality/score.py` · `QUALITY.md` 뿐. `answers.json` 0 줄 · 커밋 0 · 18105 · 18222 손대지 않음 · 키 · 가격 숫자는 리포트에 옮기지 않음.

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade` · 앞 판 `$W/score-11-report.md` · 근거 `$W/wp9-report.md` §2

## 0. 사용자 결정(11-30)
- 기준 51(지어내지 않음)이 답 글 가격을 「매핑에 있는 값」 과 대조할 때, 그 턴 장부의 `recommend()` 최저가 카드 `total`(앱이 매핑 값으로 셈한 값)도 받는다. C02 T2 의 값이 그 꼴이다.
- 카드에 없는 합계(답이 스스로 더한 값)는 그대로 실패다. 다른 기준은 1.1 그대로.

## 1. 할 일
1. `score.py` 1.2 · `QUALITY.md` 기준 51 한 마디.
2. 같은 장부 재채점(scratchpad 사본 · 원본 score.json 안 덮음): WP-8 · WP-9 — 1.1 과 1.2 나란히(51 · 192 턴 합계 · 담기 C).
3. 바뀐 턴 목록 · 1.2 로 새로 통과한 값이 모두 카드 total 인지 확인.

## 2. 산출
`$W/score-12-report.md`(머리 5 줄) · `score.py` 1.2.

## 보고
`phub-consult-upgrade-review-app-brief.md` §9 두 명령(subject 「reviewer_app 완료: 채점 1.2」) · 핸들은 preamble 값.
