# [writer] SPEC-013 — 상담 상태 = 주제 목록 한 벌, 판단은 1차 LLM

너는 **procedure-hub `writer` 워커**다. 앞 판 맥락이 없다고 보고 아래 파일로만 안다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/writer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담` (코디 워크트리 — 코디와 같이 쓴다. 아래 산출 파일 1개 밖은 만들기 · 고치기 금지)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade` · `P=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/_archive/procedure-hub/phub-consult-demo`

- **`$W/research-consult-structure.md`** — 구조 진단(정본). §2 합치기 규칙 전수(뜻 27 · 데이터 21) · §3 1차 입출력 · §4 입력 전수 표 · §6 원인
- `$W/_RESUME.md` §2 — 사용자 결정(아래 §2 와 같음)
- 앱 코드(read-only): `/Users/kknaks/git/clinic_chat` main `a21c888` — `clinic_chat/consult/`(`topics.py` · `turn.py` · `state.py` · `verify.py` · `understand.py` · `detect.py` · `site_filter.py` · `turn_kind.py`) · `prompts/consult.json`(`pick.rules`)
- 앞 스펙(대체 대상): `$P/SPEC-010-consult-myeongdong.md` D-22 · D-23 · §5-0b · §5-3 / `$P/SPEC-012-consult-quality.md` §3-A · §3-D · §3-E · 부록 C
- 측정 판: `$P/quality/QUALITY.md` · `scenarios.json` · `run.py` · `score.py` · `after6-report.md`(기준선 99.3% · gold `8f65957f`)

기대는 개념: 해당 없음.

## 2. 사용자 결정(다시 묻지 마라 · 갈래를 사용자 결정 항목으로 올리지 마라)

- **판단은 LLM 이 한다.** 손님이 더하나 · 바꾸나 · 빼나 · 묻기만 하나 · 다른 주제로 가나 — 전부 1차 소넷 판단이다. 앱은 뜻을 해석하지 않는다.
- **상태 = 주제 목록 한 벌.** 주제 = 칸 묶음(부위 · 고민 · 효과 · 시술 · 제품 · 국가 · 뺌 …) + 지금 주제 표시. 매 턴 1차가 「지금 주제 목록 + 대화 + 이번 말」 을 보고 **바뀐 주제 목록 전체**를 낸다(이번 말의 대상이 아니라 갱신된 상태).
- **앱은 데이터 확인만**: 1차가 낸 코드가 허브 · 목록에 있나 · 명동점 진료항목이 몇 개인가 · 0 이면 앞 목록 + 까닭. 그 밖의 앱 판단 0.
- **최대한 가볍게.** 앱 규칙 · 상태 · 프롬프트 규칙 줄 모두 줄이는 쪽. 새 규칙 · 새 칸을 더해 막지 마라.
- 품질 기준은 그대로(22 기준 · 13 시나리오 × 3 · 같은 gold · 같은 정답표 · 같은 채점 판 · 기준선 after6). 비용은 기록(새 고정 한도 금지).

## 3. 계약

해당 없음(SPEC 자체가 계약이다).

## 4. 먼저 볼 곳

- 리포트 §1 재현 표 · §3-3(1차가 이미 앞 상태를 본다 · A2 실물)
- `topics.py:160-200`(merge) · `:300-560`(decide · _deepen) · `state.py` 전부 · `understand.py:100-210`(1차 입력) · `prompts/consult.json` `pick`

## 5. allowed_paths — 이 밖은 건드리지 마라

- 산출 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade/SPEC-013-consult-topic-update.md`
- 앱 레포 · 장부 · 다른 문서 수정 0 · 실물 호출 0

## 6. 쓸 것(SPEC-013 · 짧게 — 표 위주)

1. **한 턴 흐름(새)**: 1차 입력(대화 · 지금 주제 목록 · 이번 말 — 무엇을 어떤 꼴로) → 1차 출력(갱신된 주제 목록 전체 + 지금 주제 + 답에 필요한 최소 칸) → 앱 데이터 확인 → 목록 → 2차 · 3차. 1차 출력 JSON 꼴을 칸 단위로.
2. **1차 프롬프트 새 판**: `pick.rules` 28 줄을 무엇으로 줄이나 — 남길 줄 · 지울 줄 · 새 문구 전문. 말 꼴별 지시(「~도면 더함」 같은 것)를 넣지 마라. 상태를 갱신하라는 원칙 몇 줄과 출력 꼴이면 된다.
3. **걷어 낼 것 표**: 리포트 §2 의 48 줄 하나하나 → 지움 / 남김(데이터) / 1차 몫으로 감. 뜻 27 은 전부 지움 또는 1차 몫. 데이터 21 은 새 흐름에 필요한 것만 남김(이름 일치 · 셈 · 0 처리 등). `state.py` 상담 객체는 주제 목록으로 합친다 — 객체를 읽던 곳(1차 「# 지금 객체」 · 3차 「## 상담 상태」 · focus · 질문 축 · 답 재료 고르기 · 얼굴 점 등)을 **grep 으로 전수** 세어 각각 무엇으로 바꾸나.
4. **앱에 남는 데이터 규칙**: 코드 검증 · 명동점 셈 · 0 이면 앞 목록 + 까닭(표지 칸 이름) · 주제 수 등 — 줄 수를 적는다. 남는 앱 코드가 대략 몇 줄로 줄어드는지(지금 `topics.py` · `state.py` · 관련 `turn.py` 줄 수 → 예상).
5. **대체되는 앞 계약**: SPEC-010 D-22 · D-23 · SPEC-012 HQ0 · HQ1 · HU1 · HP1 · HW1 · HA1 · 11-23 규칙(표지 낱말 · 교체 0 따름 · 시술 부딪힘 뺌) — 각각 「이 SPEC 의 어디로 대체」 한 줄.
6. **측정**: 192 턴(전체 — 1차 프롬프트가 모든 턴에 실림) + 새 시나리오(리포트 §4 ✗ · △ 칸 꼴 — 추가 · 동의 + 추가 · 「?」 없는 정보 질문 · 추가 + 물음 · 다른 주제와 같이 · 제품 거둠). 새 시나리오 말 · 앞 상태 · 정답(허브 · 매핑 값으로만 · 사람 확인 칸 분리)을 표로. **멈춤 기준**: after6 대비 코드 탓 하락 0 + 새 시나리오 통과율 기록 → 마감 · P2 는 다음으로. 비용 · 1차 토큰 전 → 후 기록.
7. **WP 나눔**: 코드 WP(프롬프트 · 1차 출력 받기 · 앱 걷어 내기 · 상태 한 벌) · 측정 WP. 가볍게 — 3 ~ 4 개.
8. **밖**: 재료 초과 FT5 · 넘긴 목록 6 중 다른 원인 5 · 최저가 · 비용 줄이기 — 이번 SPEC 밖으로 한 줄씩.
9. **사용자 결정 필요**: 새 시나리오 정답처럼 데이터 · 사람 확인이 필요한 것만. 뜻 갈래는 0 이어야 한다.

## 7. 하지 말 것

- 코드 · 프롬프트 파일 수정 0 · 실물 호출 0 · 커밋 0
- 말 꼴별 규칙 · 표지 낱말 · 부호 판정을 새로 넣지 않는다(프롬프트 안에서도)
- 병원 가격 숫자 · 키 값 기재 0

## 8. 검증

```
SPEC 각 절의 근거(리포트 § · 파일:줄). 걷어 낼 것 표는 리포트 §2 48 줄 전부 대응(빠짐 0). 객체 쓰는 곳은 grep 명령과 결과 수를 적는다.
```

- 머리에 요약 5 줄 이내(1차 출력 꼴 한 줄 · 지움 / 남김 / 1차 몫 수 · 앱 줄 수 전 → 예상 · 프롬프트 줄 전 → 후 · 새 시나리오 수).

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
  --subject "writer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 \
  --text "[worker_done] writer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --text "[질문] writer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
