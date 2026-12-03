
# [hubimg] 허브 원리 · 방법 그림을 전 항에 넣기

너는 **skin-textbook `builder` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/builder/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리에서 **집필 워커 여러 명이 `book/NN-*/` 에 병렬로** 쓰고 있을 수 있다. `book/_shared/` 밖의 `book/` 는 건드리지 마라.

⚠ 같은 워크트리에서 1 장(01-toxin) 재검수가 돌고 있다 — 01 장 파일은 **그림 줄 추가만** 하고 다른 줄은 건드리지 마라. 빌드 워커가 `scripts/` 에서 docx 빌드를 만들고 있다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/_RESUME.md` §2 「허브 그림 사용」 행 ← 이번 작업의 결정
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` §3.6 그림 · 사진 참조 표기 · §7 그림 규칙(표기는 이대로)
- 허브 그림: `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/README.md` · `images/mechanism/MEC-*.svg` · `images/method/MET-*.svg`
- 허브 연결 데이터(읽기만): `/Users/kknaks/git/PROCEDURE-HUB/data/medallion/silver/` — `procedure.csv`(code → mechanism_code) · `procedure_case.csv`(procedure_code → case code) · `case_method.csv`(case → method_code) · `mechanism.csv` · `method.csv`(이름 · 설명) · `concept_image.csv`(그림 경로)
- 항 파일 머리 `hub:` 칸의 `PRC-…` 코드가 연결 열쇠다.

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

교과서 69 항 중 ① 원리에 그림이 있는 항은 22 개뿐이다. 사용자는 「원리 그림 · 시술 방법 그림은 필요하다」고 했다. 프로시저 허브에 원리 그림(MEC 54) · 방법 그림(MET 49)이 이미 있고, 코디 대조로 원리 64 항 · 방법 65 항이 이어진다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 그림 파일은 `book/_shared/hub-img/mechanism/MEC-NNN.svg` · `book/_shared/hub-img/method/MET-NNN.svg` 로 **복사**한다(허브 원본 수정 금지 · 한 그림을 여러 장이 같이 쓴다).
- 항에서 참조: SPEC §3.6 그림 표기 그대로, 상대 경로 `../_shared/hub-img/...`. 캡션 끝에 「(개념도 · Procedure Hub · 의료 검수 전)」.
- 빌드(docx)는 이 경로를 그대로 읽는다.

## 4. 먼저 읽을 핵심 파일

- 위 SSOT · 항 파일 몇 개(`book/07-ultrasound/7-1-1-ultherapy-prime.md` 처럼 이미 그림이 있는 항)의 표기.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `book/_shared/hub-img/`(새로 만듦)
- `book/[0-9]*/*.md` 의 **그림 줄 추가만**(① 원리 칸 · 방법 그림 자리). 다른 줄 수정 금지
- `book/[0-9]*/img/REQUESTS.md`(허브 그림이 없는 항의 새 그림 요청만)

## 6. 구현 단계

1. 스크립트로 항마다 연결표를 만든다: 항 id · hub PRC · MEC(그림 있음/없음) · 후보 MET 목록. 표를 `{W}/hub-image-map.md` 에 둔다(코디 확인용).
2. 원리 그림: 항의 ① 원리 칸 **첫 그림 자리**에 MEC 그림을 넣는다(이미 우리 그림이 있으면 우리 그림 뒤에).
3. 방법 그림: 후보 MET 가 여럿이면 **그 항 본문(④ · ⑤ · ② 칸)이 설명하는 방식**에 맞는 1 장을 고른다. 넣을 자리는 SPEC 이 허용하는 칸 중 방식을 설명하는 칸(보통 ④ 성분 · 설계 또는 ②). 고른 이유를 연결표에 한 줄. 맞는 게 없으면 넣지 않고 표에 「맞는 방법 그림 없음」.
4. 그림과 본문이 **어긋나 보이면 넣지 말고** 표에 「불일치 의심: 무엇」으로 남긴다(예: 허브 원리 그림이 이 항의 원리와 다름).
5. 허브 그림이 없는 항(1-0 · 6-5 · 11-1 · 13-2-4 · 그리고 표에서 새로 나온 것)은 그 장 `img/REQUESTS.md` 에 원리 그림 요청을 SPEC 형식으로 추가하고, 보고에 목록을 적는다(코디가 codex 그림 워커를 띄운다).
6. 장마다 `uv run scripts/check.py book/<장>` 0 실패.

## 7. 범위 제약 — 하지 말 것

- 본문 문장 · 각주 · 다른 칸을 고치지 마라(그림 줄만).
- 허브 레포 파일을 고치지 마라.
- 그림을 직접 그리지 마라(없는 것은 요청만).

## 8. 검증

```
빌드 1회(md → HTML → PDF) 성공 · 기계 검사 스크립트 시험 1회. 장 본문은 고치지 않는다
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
  --to term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "hubimg 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] hubimg 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] builder: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
