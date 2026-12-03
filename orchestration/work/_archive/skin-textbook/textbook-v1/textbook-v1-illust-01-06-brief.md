
# [illustrator] 그림 — 01-toxin · 06-nutrient-iv

너는 **skin-textbook `illustrator` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/illustrator/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 같은 워크트리에서 장 집필 워커들이 병렬로 일한다. 지정한 `img/` 폴더 밖은 고치지 마라.

## 0. 이번 작업 = 그림 검수 FAIL 2 건 수정

- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/review-figures-a.md` F01 · F02 를 읽고 그대로 고친다. 다른 그림은 건드리지 마라.
- F01 `book/01-toxin/img/1-5-salivary-glands.svg`: 옆얼굴 한쪽 그림을 유지하고 **샘 하나당 주사점 한 개**(귀밑샘 1 · 턱밑샘 1)로 줄인다. 오른쪽 턱밑샘 후보 구역 표기는 그대로.
- F02 `book/06-nutrient-iv/img/6-4-infusion.svg`: 본문(#mfds 국내 한 바이알 제형)에 맞춰 **바이알 하나**에 수용성 · 지용성 비타민이 함께 든 모습으로 바꾼다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1/book/01-toxin/img/REQUESTS.md`
- `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1/book/06-nutrient-iv/img/REQUESTS.md`  ← 그릴 그림 목록(파일 이름 · 무엇 · 층 · 화살표 · 글자 · 본문 · 근거). **요청에 없는 그림을 만들지 마라.**
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` §3.6 그림 · 사진 참조 · §7 그림 규칙

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

시술 교과서(인쇄용 A4 PDF)의 원리 그림이다. 독자는 의학 비전공이라 층 · 깊이 · 방향이 정확해야 한다. 그림이 본문과 어긋나면 틀린 지식을 가르친다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 요청의 파일 이름 그대로 `img/` 에 만든다. 본문은 그 이름으로 이미 참조하고 있다.
- 형식: 요청 확장자 그대로(svg 우선). SVG 는 손으로 쓴 깨끗한 벡터 · 글꼴은 `sans-serif` 지정 · 글자는 한국어 · 흑백 인쇄에서도 구분되게(색 + 무늬/선 굵기) · 가로 폭 기준 A4 본문 폭(약 170mm)에 맞는 비율.
- 그림마다 「근거」 칸의 각주 출처 · 본문 항 파일을 읽고 그 설명과 맞춘다. 요청과 본문이 서로 어긋나면 그리지 말고 `[질문]` 으로 코디에게.

## 4. 먼저 읽을 핵심 파일

- 위 REQUESTS.md · 각 요청의 「본문」 · 「근거」가 가리키는 항 파일.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `book/01-toxin/img/`
- `book/06-nutrient-iv/img/`

## 6. 구현 단계

1. REQUESTS.md 의 요청마다 그림 1 개를 만든다.
2. 만든 뒤 각 SVG 를 PNG 로 떠서(예: `rsvg-convert` 또는 Chrome headless — 없으면 `uv run python` 으로) 눈으로 확인한다: 글자 겹침 · 잘림 · 층 순서 · 화살표 방향.
3. `uv run scripts/build.py --chapters 01 06` 로 PDF 에 들어가는지 1 회 확인한다(실패해도 그림 문제가 아니면 보고만).
4. 보고에 그림마다 파일 이름 · 확인한 PNG 경로를 적는다.

## 7. 범위 제약 — 하지 말 것

- 본문 md · REQUESTS.md 를 고치지 마라.
- 기기 사진(assets/devices)을 고치거나 새로 만들지 마라.
- 요청에 없는 글자 · 수치를 그림에 넣지 마라.

## 8. 검증

```
img/REQUESTS.md 의 요청마다 파일 1개 · 본문이 가리키는 파일 이름과 일치 · 그림 속 글자는 한국어 · 그림이 본문 설명과 어긋나지 않음(층 · 깊이 · 방향)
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
  --subject "illustrator(01-06) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] illustrator(01-06) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] illustrator: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
