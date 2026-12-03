
# [illustrator] 그림 — 02-ha · 05-lipolysis · 06-nutrient-iv

너는 **skin-textbook `illustrator` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/illustrator/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 같은 워크트리에서 장 집필 워커들이 병렬로 일한다. 지정한 `img/` 폴더 밖은 고치지 마라.

## 0. 이번 작업 = 다시 그리기 4 장 — 품질 기준이 핵심

사용자가 지금 그림을 보고 「교과서에 쓸 수준이 아니다」 했다(바늘이 층에 안 닿음 · 층을 네모 상자로만 · 라벨이 떠 있음 · 화살표가 바늘 대신). 아래 파일을 **같은 이름으로 덮어써서** 다시 그린다. 내용(무엇을 보여 주나)은 기존 그림 · REQUESTS.md 요청 · 본문을 그대로 따른다 — 바뀌는 것은 **그림 품질**이다.

다시 그릴 파일: `2-1-1-layers.svg` · `5-2-hypotonic.svg` · `6-4-infusion.svg` · `6-5-systemic.svg`

**견본(이 스타일에 맞춘다 — 먼저 열어서 렌더해 봐라)**
- `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/images/method/MET-004.svg`(피내 주사) · `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/images/method/MET-002.svg`(근육 주사) · `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/images/method/MET-003.svg`(피하 주사) · `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/images/mechanism/MEC-001.svg`(아세틸콜린 차단) · `/Users/kknaks/git/PROCEDURE-HUB/assets/procedure-images/images/mechanism/MEC-010.svg`(채움)
- 견본의 피부 단면(표피 질감 · 진피 섬유 · 지방 덩이 · 혈관 · 신경), 색, 선 굵기, 글자 크기 · 라벨 지시선 방식, 주사기 모양을 그대로 따른다. 견본 SVG 의 요소를 **재사용해도 된다**(같은 피부 단면 위에 이 그림만의 표시를 얹는 식).

**품질 기준(전부 지킬 것)**
1. 주사기 · 바늘 · 기기는 실제로 그 층에 닿아 있다(바늘 끝 = 약물이 놓이는 자리). 화살표로 바늘을 대신하지 않는다.
2. 층은 견본처럼 질감 있는 단면 — 단색 네모 상자 금지.
3. 라벨은 견본처럼 작은 글씨 + 가는 지시선, 그림 밖 여백에 정렬. 그림 위에 둥둥 뜬 말풍선 상자 금지(꼭 필요한 수치 1~2 개만 허용).
4. 얼굴 · 몸 그림(근육 · 침샘 · 겨드랑이)은 해부 비례가 맞는 옆얼굴 · 정면 외곽선 + 표적 근육 · 샘 음영. 안경처럼 보이는 고리 · 덩어리 얼굴 금지.
5. viewBox 1200 × 800(견본과 같음) · 배경 투명 · 글자는 한국어 `<text>`.
6. 기존 그림에 있던 정보(층 이름 · 수치 · 표적 이름)는 빠뜨리지 않는다. 본문 · 각주에 없는 정보를 새로 넣지 않는다.

**확인**: 그린 뒤 견본 하나와 나란히 PNG 로 떠서(두 장 붙인 한 장) 경로를 보고에 적는다. 견본 옆에 두어 어색하면 다시 그린다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1/book/02-ha/img/REQUESTS.md`
- `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1/book/05-lipolysis/img/REQUESTS.md`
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

- `book/02-ha/img/`
- `book/05-lipolysis/img/`
- `book/06-nutrient-iv/img/`

## 6. 구현 단계

1. REQUESTS.md 의 요청마다 그림 1 개를 만든다.
2. 만든 뒤 각 SVG 를 PNG 로 떠서(예: `rsvg-convert` 또는 Chrome headless — 없으면 `uv run python` 으로) 눈으로 확인한다: 글자 겹침 · 잘림 · 층 순서 · 화살표 방향.
3. `uv run scripts/build.py --chapters 02 05 06` 로 PDF 에 들어가는지 1 회 확인한다(실패해도 그림 문제가 아니면 보고만).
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
  --subject "illustrator(02-05-06) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] illustrator(02-05-06) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] illustrator: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
