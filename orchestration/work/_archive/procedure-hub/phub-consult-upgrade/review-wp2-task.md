# [reviewer_app] SPEC-013 WP-2 검수 — 앱 걷어 내기 · 상태 한 벌

앞 브리프 `phub-consult-upgrade-review-app-brief.md` 규칙 그대로(read-only · 리포트 1개 · 「규칙 더 넣자」 지적 금지 · 18105 · 18222 손대지 않음).

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 읽을 것
- 계약 `$W/SPEC-013-consult-topic-update.md` §3(3-1 ~ 3-5) · §4 D6 ~ D10 · §6-1 · §7 WP-2
- 지시 `$W/wp2-task.md` · `$W/wp2-fix1-instructions.md` · 보고 `$W/wp2-report.md`(고침 1 절 포함)
- 결정 `$W/_RESUME.md` §2(D3 · D9 코디 결정 포함)
- 바뀐 것: `git -C /Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade diff a21c888 --stat` 와 diff 전체 · `$W/quality/` 경로 상수 diff

## 볼 것
1. **전수**: SPEC §3 처분(58 행 · 객체 142 줄 · 없어지는 칸 11 자리 · 3차 14 줄)이 코드에 다 들었나 — 지운 칸 · 객체 이름을 **grep 으로 다시** 찾아 남은 소비처 0 인가(`acc.targets` · `kind` · `obj[` · `st.` · `state.` · 옛 표지 `pick_zero` · `list_held` · `out_pick` · `suspended` 등).
2. **결정 맞음**: 앱 · 3차 프롬프트에 말 꼴 · 낱말 · 부호로 뜻을 가르는 줄이 남거나 생겼나(0). 「주제 보기」 가 저장 · 급 없이 매 턴 짓기만 하나. D9 가 쌓지 않나.
3. **틀림**: D4 · D7 · D10 · D11 가장자리 · 장부 꼴(§6-1 · `score.py` 판정 로직 0 줄) · `excluded` 줄 남음 · `quality/` 바뀐 줄이 경로 상수뿐인가.
4. **시험**: 지운 시험 98 이 지운 계약만 덮던 것인가(새 계약으로 옮겨야 할 것을 지우지 않았나) · 새 시험이 D4 · D7 · D9 · D10 · D11 을 덮나.
5. 검증 1 회씩: `uv run ruff check <바뀐 파일>` · `uv run pytest -q tests/test_v08_topic_state.py tests/test_v06_pick_topics.py` (전체 pytest 금지 — 워커가 678 passed 를 냈다).

## 산출
`$W/review-wp2.md` — 머리 요약 5 줄(PASS/FAIL · P0/P1/P2 · 가장 큰 지적). P0 · P1 있으면 FAIL.

## 보고
앞 브리프 §9 두 명령(subject 「reviewer_app 완료: WP-2」).
