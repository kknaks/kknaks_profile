# [app] WP-3 정답 고침 + SPEC-013 WP-4 — 측정

앞 브리프 `phub-consult-upgrade-app-brief.md` · `wp2-task.md` 규칙 그대로(커밋 0 · `.env` 안 고침 · **18105 · 18222 손대지 않음** · 메인 체크아웃 · 허브 레포 수정 0 · 키 · 가격 숫자 출력 0 · 말 꼴 규칙 0 · 허브 = stg 프로세스 env 로만).

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 1. 정답 고침(사용자 11-28 「응」 = 코디 추천대로 · `wp3-check.md`)
- S15 T9 = 울쎄라 @볼 + 보톡스 @볼 꼭 있음(지금 그대로) · S15 T10 = T9 목록 그대로(지금 그대로).
- **S15 T8 을 T9 와 같은 꼴로 올린다**: `must` = 울쎄라 @볼 + 보톡스 @볼 · `crit=[1, 5]`.
- 부위 없는 「보톡스」 · 「필러」(S14 · S18) = 몸 묶음 포함 그대로.
- `answers.json` 다시 짓기 · 기존 64 말 바이트 같음 다시 확인.

## 2. WP-4 측정(SPEC §6 · §7 WP-4)
1. **기준선(지금 코드 · 새 시나리오만)**: `a21c888` 을 네 scratchpad 로 풀어(`git -C /Users/kknaks/git/clinic_chat archive a21c888 | tar -x -C <scratch>/base-a21c888` · `.env` · `data/` 는 작업 워크트리 것을 복사) `run.py --app <그 폴더> --app-commit a21c888 --runs 3 --only S14,S15,S16,S17,S18,S19,S20 --port <빈 포트>`. 메인 체크아웃에서 앱을 띄우지 않는다.
2. **고친 뒤(새 코드 · 전체)**: 작업 워크트리 코드로 20 시나리오 × 3(261 턴) · `--app-commit` 은 `a21c888+wp`(미커밋 표시) · 빈 포트 · `--par` 는 앞 실측 값.
3. `score.py` 0.6 로 둘 다 채점. after6 은 `$W/quality` 에 원본 장부가 없으니 **after6 수치는 `…/_archive/procedure-hub/phub-consult-demo/quality/after6-report.md` 의 기준별 표**와 대조.
4. **마감 판정(SPEC §6-3)**: 192 턴(기존 13 시나리오) 기준별 after6 대비 하락 칸마다 흔들림 / 코드 탓 가름(after6 §4 표 답 글 쪽 방식 — base2 · after3 · after5f · after6 가운데 한 판에서 같은 기준으로 떨어진 적 있으면 흔들림). 새 시나리오 통과율은 기록(문턱 없음) · 기준선 대비 전 → 후.
5. 기록 표: 턴당 비용 · 1차 토큰(입력 · 캐시 쓰기 · 읽기 · 출력) · 허브 호출 수 전 → 후(after6 · 기준선 · 고친 뒤) · review-wp2 P2-4 머리 · 실패 턴 1차 출력 원문(주제 목록).
6. **멈춤**: 이번은 1 회만 잰다. 코드 탓 하락이 있으면 고치지 말고 리포트에 줄 목록 · 1차 출력 · 원인 짐작(사실만) — 코디가 사용자와 정한다.

## 3. 산출
`$W/wp4-report.md`(머리 5 줄: 192 턴 after6 대비 · 코드 탓 하락 수 · 새 시나리오 전 → 후 · 턴당 비용 · 1차 토큰) · 결과 폴더는 `$W/quality/out/`(git 제외).

## 보고
앞 브리프 §9 두 명령(subject 「app 완료: WP-4 측정」). 실측 중 30 분 넘게 멈추면 코디에게 [질문].
