
# [writer] 명동점 상담봇 인수인계서 — 레포 위치 · 명동점 데이터 · 매핑 · 호출 방법

너는 **procedure-hub `writer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/roles/procedure-hub/writer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

코디네이터가 같은 워크트리에 있다 — 아래 allowed_paths 밖은 건드리지 마라.

## 1. SSOT — 먼저 읽을 것

- 앱 코드 정본 = GitHub `kknaks/clinic_chat` main `2b6d8c9`(#4). 사용자 체크아웃 `/Users/kknaks/git/clinic_chat` 은 **fetch 만**(pull · checkout 금지) — `git -C /Users/kknaks/git/clinic_chat fetch` 뒤 `git show origin/main:<경로>` · `git grep origin/main` 으로 읽는다.
- 앱 넘김 문서(흐름 · 측정 · 한계): `origin/main:docs/consult-handover.md` — 인수인계서는 이것을 **되풀이하지 않고 링크**한다.
- 허브 호출 안내(꼴 · 문체 기준): `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/para/projects/company/procedure-hub/gold-api-guide.md`
- 명동점 데이터 · 매핑 근거(앞 작업 아카이브): `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/_archive/procedure-hub/phub-consult-demo/` — `research-kos*.md` · `research-kos-item-map.md` · `research-kos-site-3tier.md` · `research-product-map.md` · `mapping-json-v2/v3-report.md` · `SPEC-009 · 010 · 011 · 012` · `_RESUME.md` §2 · 회고 `para/projects/company/procedure-hub/log/2026-11-24-phub-consult-demo.md`
- 이번 판: `.../_archive/procedure-hub/phub-consult-upgrade/`(`wp7 ~ wp10-report.md` · `_RESUME.md` §2) · 회고 `log/2026-11-30-phub-consult-upgrade.md`
- 매핑 데이터 실물: `/Users/kknaks/git/clinic_chat/data/`(git 제외 · `myeongdong-mapping-20261120-v3.json` · `kos/` · `modal-text-*.json`) — 읽기만.
- 허브 레포: `/Users/kknaks/git/PROCEDURE-HUB`(release/v1.2.0 · stg gold `8f65957f`) — 읽기만.

## 2. 배경

상담봇 작업을 마감하고 개발자에게 넘긴다(사용자 11-30). 개발자는 이 일을 모른다. 「어디에 무엇이 있고 · 명동점 무엇을 썼고 · 어떻게 매핑했고 · 어떻게 띄우고 부르나」 를 한 문서로 본다.

## 3. 산출 — `para/projects/company/procedure-hub/consult-bot-guide.md`(새 · 한국어)

1. **레포 · 위치 표** — 앱(clinic_chat · main sha · 주요 폴더) · 허브(PROCEDURE-HUB · 브랜치 · stg gold 해시 · 허브 호출은 gold-api-guide 링크) · 매핑 데이터 파일(이름 · 어디서 받나 · git 제외 까닭) · 품질 측정 도구(`run.py` · `score.py` · `answers.json` · 아카이브 경로) · 문서(SPEC · 회고 · 넘김 문서).
2. **명동점 무엇을 썼나** — 원천(KOS 어떤 API · 테넌트 종류 · 받은 날 · 필드 — 이름 · 단위 · 옵션 · 가격 칸 **이름만** · 첫방문 · 판매 종료 등) · 개수(진료항목 · 옵션 · 상품 묶음 — 데이터 실물로 셈).
3. **어떻게 매핑했나** — KOS 진료항목 → 허브(시술 · 케이스 · 부위 3 단 · 제품 · 고민) 규칙과 판단 갈래 · v1 → v3 무엇이 바뀌었나 · JSON 한 줄 꼴(필드 표 · 값은 가짜가 아니라 실물에서 가격 숫자만 지운 예 1 개) · 사람 확인이 필요했던 것 · 알려진 데이터 구멍(같은 이름 진료항목 · 실리프팅 0 등).
4. **띄우는 법** — 설치 · `.env` 칸 **이름**과 뜻(값 0) · 서버 명령 · 포트 · 허브 연결(stg) · 매핑 파일 경로 env.
5. **호출 레퍼런스** — `server.py` 의 HTTP 경로 전부(메서드 · 경로 · 요청 · 응답 꼴 · 스트림이면 조각 종류) · 대화 시작 → 말 보내기 → 담기(버튼 · 말) → 장바구니 · 최저가 · 장부 `runs/consult/turns.jsonl` 칸 · LLM 호출 2 개(1차 · 3차 · 모델 · 프롬프트 판 `prompts/consult.json`). **실물 호출 1 회**(§6)에서 뽑아 줄인 예를 넣는다(가격 숫자 · 키 · 환자 정보 지움).
6. **한계** — 넘김 문서 §3 링크 + 한 줄 요약만.
- 그리고 `para/projects/company/procedure-hub/README.md` 지도에 한 줄(gold-api-guide 줄 옆).

## 4. 먼저 읽을 핵심 파일(origin/main)

- `clinic_chat/consult/server.py` — 경로 · 요청 · 응답
- `clinic_chat/consult/turn.py` · `understand.py` · `kos_block.py` · `cart.py` · `price.py` · `verify.py` · `ledger.py`
- `clinic_chat/config.py` · `.env.example` · `README.md`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `para/projects/company/procedure-hub/consult-bot-guide.md`(새)
- `para/projects/company/procedure-hub/README.md`(지도 한 줄)
- `orchestration/work/phub-consult-handover/handover-report.md`(머리 5 줄 · 근거 목록 · 확인 못 한 것)
- 실물 호출용 임시 워크트리(§6) — 끝나면 지운다.

## 6. 실물 호출 1 회

- `git -C /Users/kknaks/git/clinic_chat worktree add --detach /Users/kknaks/orca/workspaces/clinic_chat/phub-consult-handover origin/main` · `.env` · `data/` 는 사용자 체크아웃에서 **복사**(원본 안 건드림) · 포트 **18271**(18105 · 18222 · 사용자 포트 손대지 않음).
- 대화 하나(예: 「울쎄라 300샷 얼마야」 → 「담아줘」)로 경로마다 1 회 · 응답 꼴만 뽑는다. 비용 몇 센트.
- 끝나면 서버 내리고 `git -C /Users/kknaks/git/clinic_chat worktree remove --force <그 경로>`.

## 7. 범위 제약 — 하지 말 것

- 코드 · 데이터 · 허브 고침 0 · 커밋 · push 0.
- **공개 레포**: 가격 숫자 · 키 · 토큰 · 비밀번호 · 내부 비밀 URL 값 · 실명 · 환자 정보 0. KOS 테넌트 키 값 0(이름만).
- 근거 없는 서술 0 — 확인 못 한 것은 「확인 안 됨」. 넘김 문서 · gold-api-guide 를 베끼지 않고 링크.

## 8. 검증

```
모든 결정·요구가 _RESUME §2 결정 · 조사 리포트 · 코드(파일:줄) 중 하나를 근거로 가리킨다. 근거 없는 정책 0 · 열린 것은 열린 것으로. public — 키 · 토큰 · 실명 0(grep)
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237 --from <네 워커handle> \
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
