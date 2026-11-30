# [reviewer_app] SPEC-013 WP-1 검수 — 1차 판

너는 **procedure-hub `reviewer_app` 워커**다. 맥락이 없다 — 아래 파일로만 안다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` (read-only — 파일 수정 0 · 리포트 1개만)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

- 계약: `$W/SPEC-013-consult-topic-update.md`(0.1.2) §1-1 · §1-2 · §2 · §2-3 · §4 D1 ~ D5 · D11 · §7 WP-1
- 구현 보고: `$W/wp1-report.md`(고침 1 절 포함) · 지시 `$W/phub-consult-upgrade-app-brief.md` · `$W/wp1-fix1-instructions.md`
- 결정: `$W/_RESUME.md` §2(판단은 1차 · 앱은 데이터만 · 가볍게 · D3 = gold 기준 넓히기)
- 바뀐 것: `git -C <작업 워크트리> diff a21c888 -- prompts/consult.json clinic_chat/consult/understand.py clinic_chat/consult/verify.py` + 새 `tests/test_v06_pick_topics.py`

## 2. 볼 것

1. **계약 맞음**: `pick.rules` 새 1 ~ 9 가 SPEC §2-2 글자 그대로인가 · 10 ~ 17 이 지금 문장 + §2-3 치환만인가(새로 지은 문구 0). 입력 꼴 §1-1 · 출력 받기 §1-2 · D1 ~ D5 · D11 이 표 그대로인가(칸 · 표지 이름).
2. **결정 맞음**: 앱 · 프롬프트 상태 쪽에 말 꼴 · 낱말 · 부호로 뜻을 가르는 줄이 새로 생겼나(0 이어야). D3 넓히기가 이름 같음만 보나.
3. **빠짐 · 틀림**: D4(안 낸 주제 지움 · 한도 밖 그대로 · id · current) 가장자리 · D1 재호출 · D11 이 앞 턴 비교를 맞게 하나 · 시험 17 이 위를 덮나.
4. **WP-2 로 넘길 끊김**: 리포트 「끊기는 곳」 표가 실제 소비처와 맞나(지운 칸을 아직 읽는 곳 grep).
5. 실물 T8 출력이 리포트대로인지는 원문 대조만(다시 부르지 않음).

## 3. 계약

해당 없음.

## 4. allowed_paths

- 리포트 1개만: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade/review-wp1.md`

## 5. 하지 말 것

- 코드 · 프롬프트 수정 0 · 실물 1차 호출 0 · 커밋 0 · 18105 · 18222 손대지 않음
- 「규칙을 더 넣어 막자」 지적 금지 — 결정에 어긋난다
- 검증은 `uv run ruff check <바뀐 파일>` · `uv run pytest -q tests/test_v06_pick_topics.py` 1 회씩만(전체 pytest 금지)

## 6. 산출

`review-wp1.md` — 머리 요약 5 줄(판정 PASS/FAIL · P0/P1/P2 수 · 가장 큰 지적). P0 · P1 이 있으면 FAIL. 지적마다 근거(파일:줄 · SPEC 절) · 고칠 꼴 한 줄.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --from term_65baeeea-5637-4710-838d-e845c0a19749 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_app 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 \
  --text "[worker_done] reviewer_app 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --text "[질문] reviewer_app: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
