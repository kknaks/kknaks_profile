# [app] WP-2 P2 닫기 + SPEC-013 WP-3 — 새 시나리오 정답

앞 브리프 `phub-consult-upgrade-app-brief.md` · `wp2-task.md` 규칙 그대로(커밋 0 · `.env` 안 고침 · 18105 · 18222 손대지 않음 · 메인 체크아웃 · 허브 레포 수정 0 · 키 · 가격 숫자 출력 0 · 말 꼴 규칙 0).

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 1. WP-2 검수 P2 닫기(`$W/review-wp2.md` · PASS · P2 6)
- P2-1 D10 `answered`: 검수 「고칠 꼴」 대로 — 이번 턴 `changed[]` 의 새 값으로 본다(데이터만) · BK1(선택지 없는 물음)도 판정이 서게.
- P2-2 지운 시험 2 개 — 사는 계약은 새 꼴로 되살린다.
- P2-3 죽은 코드 지움. P2-4 · 5 · 6 — 검수 고칠 꼴대로, 결정이 필요하면 고치지 말고 리포트 「코디 결정」 에.
- 관련 시험만 1 회.

## 2. WP-3 새 시나리오 정답(SPEC §6-2 · §7 WP-3)
- `$W/quality/scenarios.json` 에 S14 ~ S20 을 더한다(SPEC §6-2 문장 그대로). **S15 = 장부 conv `376daf0bd919440b` 말 그대로 T1 ~ T10**(사용자 결정 11-28: SPEC 의 8 말 + 실물 T9 「볼 이마 에 보톡스 울쎄라 받는다닉 ㅏ」 · T10 「응 보톡스 진료항목은 왜 안보이냐고」 · 메인 장부 L311 ~ L333 에서 원문 그대로 · 오타 고치지 않음). T9 · T10 정답은 SPEC 꼴(기존 키만 · 허브 · 매핑 값으로만)로 더한다.
- `$W/quality/build_answers.py` `SPEC` 에 S14 ~ S20 정답 · 「사각턱」 부위표 한 줄(SPEC §6-2). 허브 주소 상수(`HUB` = 18105)는 stg(`https://api-stg-csp.medisolveai.com/procedure-hub/gold`)로 — 경로 · 주소 상수만, 정답 짓는 로직 0 줄.
- `answers.json` 을 다시 짓는다. **기존 13 시나리오 64 말의 정답은 바이트가 같아야 한다**(전 · 후 비교 결과를 리포트에) · gold `8f65957f`.
- ⚑ 사람 확인 칸 목록을 `$W/wp3-check.md` 로 — 시나리오 · 턴 · R1/R2 묶음 이름 목록(진료항목 이름 · 가격 0) · 코디가 사용자에게 보인다.
- `$W/quality/score.py` 로 새 시나리오 키가 판정 자리에 서는지 확인(`ask="adverse"` · `not_named` · `remember`) — 정답만으로 가짜 장부 없이 셀 수 있으면 그 방법으로, 아니면 「WP-4 실측에서 확인」 으로.

## 3. 산출
`$W/wp3-report.md`(P2 닫음 · 시나리오 수 · 정답 전 · 후 비교 · ⚑ 수) · `$W/wp3-check.md`.

## 보고
앞 브리프 §9 두 명령(subject 「app 완료: WP-2 P2 · WP-3」).
