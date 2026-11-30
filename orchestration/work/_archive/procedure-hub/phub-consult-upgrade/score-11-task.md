# [reviewer_app] 채점 1.0 → 1.1 — 묶음 이름 기대는 그 묶음 진료항목 이름도 맞음

앱 코드는 고치지 않는다. 고치는 것은 `$W/quality/score.py` · `QUALITY.md` 뿐. `answers.json` 기대값 0 줄 · 커밋 0 · 18105 · 18222 손대지 않음 · 키 · 가격 숫자는 리포트에 옮기지 않음.

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade` · 앞 판 `$W/score-chat-report.md` · 근거 `$W/wp8-report.md` §1-3

## 0. 사용자 결정(11-30)
- 기준 1 에서 기대 핵심이 KOS 시술(묶음) 이름(예: 풀페이스필러)이면, 답 글 · 화면에 **그 묶음에 든 명동점 진료항목 이름**(예: 「얼굴필러 …」)이 나와도 맞음으로 본다. 앱 3차 규칙 R5(진료항목은 블록 name 그대로)를 따른 답이 지지 않게.
- 묶음 → 진료항목은 매핑 데이터로 푼다(손으로 목록 쓰지 않음). 다른 기준은 그대로.

## 1. 할 일
1. `score.py` 1.1 · `QUALITY.md` 기준 1 정의 한 줄.
2. 같은 장부 재채점: WP-7(`out/wp7-after-20261129-2022`) · WP-8(`out/wp8-after-20261130-0938`) — 1.0 과 1.1 나란히(기준 1 · 192 턴 합계). **장부 폴더를 scratchpad 로 복사한 뒤** 매긴다(원본 `score.json` 덮지 않음).
3. 1.1 로 바뀐 턴 목록(시나리오 · 턴 · 까닭 한 줄) · 1.1 에서 새로 너그러워져 엉뚱한 답이 붙은 턴이 없는지 확인.

## 2. 산출
`$W/score-11-report.md`(머리 5 줄) · `score.py` 1.1.

## 보고
`phub-consult-upgrade-review-app-brief.md` §9 두 명령(subject 「reviewer_app 완료: 채점 1.1」) · 핸들은 preamble 값.
