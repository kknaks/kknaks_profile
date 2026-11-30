# [app] SPEC-013 0.1.3 프롬프트 반영 + WP-4 2 회차 측정

앞 `wp4-task.md` 규칙 그대로(커밋 0 · `.env` 안 고침 · 18105 · 18222 손대지 않음 · 메인 체크아웃 · 허브 레포 수정 0 · 키 · 가격 숫자 0 · 허브 = stg 프로세스 env 로만 · 말 꼴 규칙 0).

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 1. 프롬프트
- `prompts/consult.json` `pick.rules` 를 `$W/SPEC-013-consult-topic-update.md` 0.1.3 §2-2 새 1 · 4 · 5 · 5-1 **글자 그대로** 바꾼다(재검수 `review-spec-013-r4.md` PASS). 그 밖 줄 · 앱 코드 0 줄.
- 프롬프트 줄 수를 세는 시험이 있으면 맞춘다 · 관련 시험만 1 회.

## 2. 2 회차 측정(새 코드 · 전체 20 시나리오 × 3 · 261 턴)
- 1 회차와 같은 명령 · 같은 정답(`answers.json` 지금 판) · 빈 포트 · `--tag wp4b-after`. 기준선(`wp4-base-…`)은 다시 재지 않는다.
- 채점 `score.py` 0.6 · after6(리포트 표) · **1 회차(`wp4-after-…`)** · 2 회차 세 판을 기준별로 나란히.
- 마감 판정(SPEC §6-3): 192 턴 after6 대비 코드 탓 하락 칸 · 가름은 1 회차와 같은 방식 · **1 회차 코드 탓 줄 가운데 2 회차에도 남은 줄**을 따로 표로(끝나는 꼴 — 두 회차 이어 남으면 멈춤 · 그 목록을 사용자에게).
- 새 시나리오 기준선 → 1 회차 → 2 회차.
- 기록: 턴당 비용 · 1차 토큰 · 기준 6(실행마다 같은 목록) 세 판.
- 고치지 않는다. 남은 줄은 1차 출력 원문 · 사실만.

## 3. 산출
`$W/wp4b-report.md`(머리 5 줄).

## 보고
`phub-consult-upgrade-app-brief.md` §9 두 명령(subject 「app 완료: WP-4 2 회차」).
