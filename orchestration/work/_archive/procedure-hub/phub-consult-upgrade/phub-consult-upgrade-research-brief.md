# [researcher] 상담 구조 진단 — 말투마다 상태 규칙이 느는 까닭

너는 **procedure-hub `researcher` 워커**다. 앞 판 맥락이 하나도 없다 — 아래 파일로만 안다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담` (코디 워크트리 — 코디와 같이 쓴다. 리포트 1개 밖 파일 만들기 · 고치기 금지)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**이번 일은 진단이다. 해법을 정하거나 설계하지 않는다.** 원인을 사실(파일:줄 · 장부 줄)로 밝히는 게 끝이다.

## 1. SSOT — 먼저 읽을 것

`P=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/_archive/procedure-hub/phub-consult-demo`

- 앱 코드(정본 · read-only): `/Users/kknaks/git/clinic_chat` (main `a21c888` · 작업 트리 깨끗). 상담 코드는 `clinic_chat/consult/` · 프롬프트 `prompts/consult.json`
- 장부(실물 대화): `/Users/kknaks/git/clinic_chat/runs/consult/turns.jsonl`
- `$P/SPEC-010-consult-myeongdong.md` — D-22 · D-23(주제 = 칸 묶음) · §5-0b · §5-3 · §7 (지금 상태 규칙의 원 계약)
- `$P/SPEC-012-consult-quality.md` — §3-A 입구 · 주제 상태 · §3-D · §3-E · 부록 C(낱말 판정 전수)
- `$P/topic-tuple-decisions.md` · `$P/topic-tuple-report.md` · `$P/topic-widen-report.md`
- `$P/quality/QUALITY.md` · `scenarios.json` · `after6-report.md` — 22 기준 · 13 시나리오(192 턴) 99.3%
- `$P/review-spec-012-final.md` §5 — 넘긴 목록 6
- 회고 `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/para/projects/company/procedure-hub/log/2026-11-24-phub-consult-demo.md` §3 · §7

기대는 개념: 해당 없음.

## 2. 배경

한 턴의 흐름은 (문서상) 1차 소넷(이해) → 앱 상태 합치기(`topics.py` 등) → 목록 → 답(3차)이다. 1차는 「이번 말의 대상」과 `kinds` · `topic.move` 만 내고, 앞 상태와 합치는 판단(교체 · 추가 · 되돌림 · 좁힘 · 넓힘 · 쉼 · 얼림 · 앞 목록 유지)은 앱이 한다. 지난 작업에서 구멍이 보일 때마다 이 규칙이 하나씩 늘었고, 192 턴은 통과했지만 시나리오 밖 말에서 무너진다.

재현(사용자 실물): 「울쎄라 …」 → 「응 맞아 같이 보톡스도 받자!」 → 울쎄라가 빠지고, 앞 조건(볼처짐 + 타이트닝)이 남아 목록 0, 답 「보톡스는 제대로 짚지 못했어요」. 명동점에 이마 보톡스는 있다.

코디 가설(확인 전 — 믿지 말고 검증하라): 「추가」로 읽는 길이 없어 보톡스가 울쎄라를 교체했고, 남은 조건과 겹침이 0 이었다.

## 3. 계약

해당 없음(진단).

## 4. 먼저 볼 곳

- `turns.jsonl` 에서 「같이 보톡스」 가 든 대화(conv id)를 찾아 그 대화 전체
- `clinic_chat/consult/` 의 `turn.py` · `understand.py` · `topics.py` · `state.py` · `carry.py` · `turn_kind.py` · `kinds_pick.py` · `listing.py` · `detect.py` — 단 이 목록에 기대지 말고 **상태를 읽고 쓰는 곳을 전부 grep** 으로 센다

## 5. allowed_paths

- 리포트 1개만 생성: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade/research-consult-structure.md`
- 실험 스크립트 · 중간 산출은 네 scratchpad 에만. 앱 레포 · 장부 · `.env` · `data/` 수정 0

## 6. 할 일

1. **재현 추적** — 그 대화를 턴마다: 사용자 말 · 1차 출력 원문(칸 전부) · 합치기 전 상태 · 합친 뒤 상태 · 탄 규칙(코드 파일:줄) · 목록 수 · 답 앞 2 줄. 어느 단계에서 ① 울쎄라가 빠졌나 ② 앞 조건이 남았나 ③ 0 이 됐나 ④ 답이 「짚지 못했어요」가 됐나. 가설이 맞는지 틀린지 판정.
2. **합치기 규칙 전수 표** — 1차 출력이 상태가 되기까지 앱이 내리는 판단 하나당 한 줄: 자리(파일:줄) · 무엇을 판정 · 입력(1차 칸 / 낱말 / 앞 상태 / 허브 · 명동점 데이터) · 근거 종류(**뜻 해석** = 말 → 상태 변화를 앱이 정함 / **데이터 규칙** = 있는지 · 몇 개인지) · 들어온 까닭(SPEC 항목 · H 번호 · 고침 회차 — 문서에서 찾아 적고, 없으면 「출처 없음」) · 시나리오 192 턴 중 그 규칙을 탄 턴 수(장부 · 측정 산출로 셀 수 있으면).
3. **1차가 무엇을 보고 무엇을 내나** — 1차 프롬프트 입력에 앞 상태(부위 · 고민 · 시술 · 효과 · 주제)가 실리나 · 어떤 꼴로 · 출력 칸 정의. 앱이 뜻을 짐작하는 자리 중 1차가 상태를 보면 1차가 직접 낼 수 있었던 것이 무엇인지(사실로만 · 설계 금지).
4. **입력 전수 표** — 말 꼴(추가 · 교체 · 빼기 · 좁힘 · 넓힘 · 되돌림 · 물음 · 섞임(추가 + 물음 등) · 동의 + 추가(「응 맞아 같이 ~도」))× 앞 상태 꼴(시술만 · 고민 + 효과 · 시술 + 조건 · 주제 둘 이상) 칸마다: 192 턴 시나리오에 있나 · 지금 코드가 어느 규칙으로 처리하나 · 맞게 되나(코드를 읽어 판정 · 확실치 않으면 아래 5 로 실물).
5. **실물 확인(소량)** — 4 에서 코드만으로 판정 못 한 칸과 재현 턴만, **1차 호출을 파이썬으로 직접**(서버 띄우지 않음 · `/Users/kknaks/git/clinic_chat/.venv` · 장부는 scratchpad 로 돌림) 넣어 1차 출력 + 합친 뒤 상태 + 목록 수를 본다. 호출 수 · 비용을 리포트에 적는다(30 호출 안쪽으로 시작하고 넘겨야 하면 코디에게 물어라). 허브가 필요하면 `.env` 의 stg 값만 읽기로. **18105 · 18222 포트는 손대지 마라.**
6. **원인 정리** — 「왜 말투가 새로 나올 때마다 규칙이 늘 수밖에 없나」를 위 1~5 의 사실로 몇 줄. 넘긴 목록 6(`review-spec-012-final.md` §5) 각각이 같은 원인인지 다른 원인인지 한 줄씩.
7. **정할 것** — 해법 후보는 쓰지 말고, 해법을 고르려면 사용자가 정해야 할 물음만 모은다.

## 7. 하지 말 것

- 해법 설계 · 스펙 · 코드 고침 · 프롬프트 고침 0
- 192 턴 실측(`quality/run.py`) 돌리지 않음
- 커밋 · push 0 · 키 · 토큰 값 출력 0 · 병원 가격 숫자를 리포트에 옮기지 않음(진료항목 이름은 됨)
- 문서만 보고 단정하지 않는다 — 규칙은 코드 줄로, 동작은 장부 줄 · 실물로

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · 장부 conv id/줄 · 실물 출력). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 리포트 머리에 요약 5 줄 이내(가설 판정 · 규칙 수(뜻 / 데이터) · 입력 표 실패 칸 수 · 원인 한 줄 · 실물 호출 수 · 비용).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --from term_9aaea7c2-b326-41f5-9cf2-63aa6c06fbdc \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
