# [reviewer_doc] SPEC-013 검수 — 주제 목록 한 벌 · 판단은 1차

너는 **procedure-hub `reviewer_doc` 워커**다. 맥락이 없다 — 아래 파일로만 안다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/reviewer_doc/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담` (코디 워크트리 — read-only · 리포트 1개만)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

- 검수 대상: **`$W/SPEC-013-consult-topic-update.md`**(0.1.0)
- 사용자 결정: `$W/_RESUME.md` §2(2026-11-28 줄들)
- 근거: `$W/research-consult-structure.md`(구조 진단) · 앱 코드 `/Users/kknaks/git/clinic_chat` main `a21c888`(read-only) · 앞 스펙 `orchestration/work/_archive/procedure-hub/phub-consult-demo/SPEC-010-consult-myeongdong.md` · `SPEC-012-consult-quality.md` · 측정 판 `…/phub-consult-demo/quality/`

기대는 개념: 해당 없음.

## 2. 배경

사용자 결정: **판단은 1차 LLM · 상태 = 주제 목록 한 벌 · 1차가 매 턴 갱신된 주제 목록 전체를 냄 · 앱은 데이터 확인만(코드 있나 · 명동점 몇 개 · 0 이면 앞 목록 + 까닭) · 최대한 가볍게.** SPEC-013 은 이것을 계약으로 쓴 초안이다.

## 3. 계약

해당 없음.

## 4. 볼 것(판정 축)

1. **결정 맞음**: 앱에 뜻 판단(말 꼴 · 낱말 · 부호 · 갈래)이 하나라도 남거나 새로 생겼나 — 프롬프트 새 문구 안의 말 꼴별 지시 포함. SPEC 이 더한 새 칸 · 새 규칙(D4 · D7 `zero` 표지 등)이 「가볍게」 와 맞나, 데이터 규칙인가.
2. **전수**: §3 처분 표가 리포트 §2 의 58 행 전부와 대응하나(빠짐 · 중복). §3-3 `state.py` 객체 쓰는 곳 — SPEC 의 grep 을 **직접 다시 돌려** 수가 맞나, 빠진 소비처(2차 · 3차 · 화면 · 장부 · 질문 축 · 얼굴 점 · 측정 `run.py`/`score.py` 가 읽는 장부 칸)가 있나.
3. **실행 가능**: 1차 입출력 꼴로 재현 대화(conv `376daf0bd919440b` 턴 5 ~ 10)와 리포트 §4 ✗ 칸을 손으로 따라가 상태가 어떻게 되는지 — 막히는 곳(코드 · id · 0 처리 · 새 주제 id) 있나. 출력이 커져 생기는 문제(1차 토큰 · JSON 깨짐 · 안 바뀐 주제 다시 내기)를 다뤘나.
4. **측정**: 192 턴 판이 그대로인가(같은 gold · 정답표 · 채점) · 채점이 읽는 장부 칸이 새 꼴에서도 나오나 · 새 시나리오 7 의 정답이 허브 · 매핑 값으로만 됐나(사람 확인 칸 분리) · 멈춤 기준이 끝나는 꼴인가.
5. **WP · 밖**: WP 4 가 코드 워커에게 바로 줄 수 있나 · 밖(FT5 등) 분리가 맞나 · §9 사용자 결정에 뜻 갈래가 0 인가.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개만: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade/review-spec-013.md`

## 6. 할 일

1. 위 축마다 판정 · 근거(SPEC 절 · 파일:줄 · grep 결과).
2. 지적은 P0(결정 어김 · 못 만듦) · P1(빠짐 · 틀림 — 고쳐야 다음 단계) · P2(나중) 로 나눈다. 고칠 곳 · 고칠 꼴을 한 줄씩.
3. 전체 판정 PASS / FAIL(P0 · P1 이 하나라도 있으면 FAIL).

## 7. 하지 말 것

- SPEC · 코드 · 프롬프트 수정 0 · 실물 호출 0 · 커밋 0
- 「규칙을 더 넣어 막자」 꼴 지적 금지 — 결정(가볍게 · 판단은 1차)에 어긋난다. 막을 것이 있으면 1차 입력 · 출력 꼴이나 데이터 규칙으로만 말한다.

## 8. 검증

```
판정마다 근거(SPEC 절 · 파일:줄 · grep 명령 + 결과 수). 확인 못 한 것은 「확인 안 됨」.
```

- 머리 요약 5 줄 이내(판정 · P0/P1/P2 수 · 가장 큰 지적 한 줄).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --from term_eae71ae0-a35f-40fd-967f-a4e54ff6f92a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
