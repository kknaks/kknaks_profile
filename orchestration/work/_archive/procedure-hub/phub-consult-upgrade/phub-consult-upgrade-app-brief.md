# [app] SPEC-013 WP-1 — 1차 판(프롬프트 · 입력 · 출력 받기 · D1 ~ D5 · D11)

너는 **procedure-hub `app` 워커**다. 맥락이 없다 — 아래 파일로만 안다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` (branch `kknaksss/phub-consult-upgrade` · base `a21c888`)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

이 워크트리를 너 혼자 쓴다. `.env` · `data/` 는 코디가 메인 체크아웃에서 복사해 뒀다(git 제외 · 커밋 금지).

## 1. SSOT — 먼저 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

- **`$W/SPEC-013-consult-topic-update.md`(0.1.2 · 재검수 PASS)** ← 계약의 SoT. 여기 없는 건 발명하지 마라. 이번 WP = §7 WP-1.
- `$W/research-consult-structure.md` — 진단(SPEC 의 근거)
- `$W/review-spec-013-r3.md` — 마지막 검수(남은 P2 1: `kos_block` 줄 범위는 WP-2 몫)
- `$W/_RESUME.md` §2 — 사용자 결정

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자 결정: **판단은 1차 LLM · 상태 = 주제 목록 한 벌 · 1차가 매 턴 갱신된 주제 목록 전체를 냄 · 앱은 데이터 확인만 · 최대한 가볍게.** WP-1 은 그 1차 쪽이다: 새 `pick.rules`(SPEC §2 · §2-3 치환) · 새 1차 입력(`understand.turn_message` · §1-1) · 새 출력 받기(§1-2) · 앱 데이터 규칙 D1 ~ D5 · D11(§4 · `verify.py`).

## 3. 계약

SPEC §1-1(입력 꼴) · §1-2(출력 꼴 · 칸 단위) · §4 D1 ~ D5 · D11 그대로. 칸 이름 · 표지 칸 이름을 바꾸지 마라.

## 4. 먼저 읽을 핵심 파일

- `prompts/consult.json` `pick` · `clinic_chat/consult/understand.py:100-210` · `verify.py` 전부 · `topics.py:567-570`(`visible_prev`)
- 이 파일 목록에 기대지 말고 SPEC §3-4(없어지는 1차 칸 소비처) 줄은 WP-2 몫임을 확인만 한다

## 5. allowed_paths — 이 밖은 건드리지 마라

- 작업 워크트리 안: `prompts/consult.json`(`pick` 만) · `clinic_chat/consult/understand.py` · `clinic_chat/consult/verify.py` · 새 / 고친 시험 `tests/test_v06_pick_*.py`
- 그 밖(`topics.py` · `state.py` · `turn.py` · 3차 프롬프트 등)은 WP-2 다 — 손대지 마라. WP-1 만으로 앱 전체가 돌지 않아도 된다(WP-2 에서 잇는다). 다만 어디가 끊기는지 리포트에 적는다.

## 6. 구현 단계

1. `pick.rules` 새 판 — SPEC §2-2 새 1 ~ 9 문구 그대로 · 10 ~ 17 은 지금 문장에 §2-3 치환만(문구를 새로 짓지 않음).
2. 1차 입력 — §1-1 꼴(「# 지금 객체」 지움 · 주제 줄 이름(table:code) · `(n)` · 0 인 값 · 이번 말 안 명동점 이름 · 누른 것). 주제 줄은 지금 주제 + `visible_prev` 안 앞 주제.
3. 출력 받기 · D1 ~ D5 · D11 — §4 표 그대로(표지 칸 이름 그대로).
4. 시험: 출력 꼴 받기 · 깨진 JSON 재호출 · 코드 버림(D2) · 넓은 것 하나(D3) · id 매김 · 안 낸 주제 지움 · 한도 밖 그대로 · current 고침(D4) · out 거둠(D5) · D11 talk.
5. **실물 1 회 확인**: 재현 conv `376daf0bd919440b`(메인 체크아웃 장부 `/Users/kknaks/git/clinic_chat/runs/consult/turns.jsonl` L311 ~ L329 · 읽기만) T8 「응 맞아 같이 보톡스도 받자 !」 를 T7 뒤 주제 목록(SPEC §1-1 예시 꼴)으로 새 1차에 넣어 출력 원문 · 받은 주제 목록을 리포트에 붙인다. 허브는 stg(`HUB_REST_URL=https://api-stg-csp.medisolveai.com/procedure-hub/gold` · `HUB_GOLD_MCP_URL=https://api-stg-csp.medisolveai.com/procedure-hub/gold-mcp/mcp`)를 **프로세스 env 로만** · `.env` 안 고침 · health gold `8f65957f` 확인. 1차 호출 수 · 토큰을 적는다.
6. 기록(SPEC WP-1 끝 조건): gold 코드가 없는 명동점 이름이 주제에 못 드는 것 · 메인 장부 `name_hits` 턴 수(P2-3).

## 7. 범위 제약 — 하지 말 것

- 말 꼴별 규칙 · 표지 낱말 · 부호 판정을 앱 · 프롬프트에 넣지 않는다. 막히면 규칙을 더하지 말고 코디에게 물어라.
- WP-2 범위(`topics.py` · `state.py` · `turn.py` · 3차 프롬프트 · `kos_block`) 수정 0.
- 커밋 · push 0 · 키 · 토큰 값 출력 0 · 병원 가격 숫자를 리포트에 옮기지 않음 · **18105 · 18222 포트와 그 프로세스 손대지 않음** · 메인 체크아웃 `/Users/kknaks/git/clinic_chat` 수정 0.

## 8. 검증

```
uv run ruff check <네가 만진 파일> · uv run pytest -q <네가 만들거나 고친 테스트 파일만> — 각 1회. 전체 pytest 금지. 사용자 포트 · 프로세스를 건드리지 않는다. 실행 못 한 검증은 사유와 함께 pending
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 리포트: `$W/wp1-report.md` — 바꾼 파일 · 줄 수 전 → 후 · 시험 수 · 실물 T8 출력 · 끊기는 곳(WP-2 로 넘길 것) · 기록 칸.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --from term_f3808de9-368c-4c4f-9cac-aeb93a26daf1 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "app 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 \
  --text "[worker_done] app 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --text "[질문] app: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
