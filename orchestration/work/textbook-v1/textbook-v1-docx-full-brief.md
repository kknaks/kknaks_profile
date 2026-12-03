
# [docx] 라벨 이름 바꾸기 + 전체 v0.1 docx · PDF

너는 **skin-textbook `builder` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/builder/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리에서 **집필 워커 여러 명이 `book/NN-*/` 에 병렬로** 쓰고 있을 수 있다. `book/_shared/` 밖의 `book/` 는 건드리지 마라.

 다른 워커가 `book/*/*.md` 에 허브 그림 줄을 넣고 있다. 너는 `book/` 를 고치지 마라(읽기만).

## 0. 이번 작업(앞 판 브리프의 이어짐) — 샘플은 사용자 확인 끝

`scripts/build_docx.py` · `scripts/render_check.py` 는 이미 있다(샘플 00 · 07 렌더 검사 통과). 이번엔 두 가지를 순서대로:

1. **이름 바꾸기**(사용자 결정 · _RESUME §2 마지막 행): ⑥ 효과 하위 줄 라벨 `- 나타나는 때: ` → `- 효과 시기: `. `scripts/check.py` · `tests/` · `book/**/*.md`(비교표 열 이름 포함) 전부. **라벨 문자열만** 바꾸고 본문 문장 속 「나타나는 때」 는 건드리지 마라. 이번 한 번은 `book/` 쓰기를 허용한다. 바꾼 뒤 모든 장 `uv run scripts/check.py book/<장>` 0 실패 · `uv run pytest -q tests/` 통과.
2. **전체 빌드**: `uv run scripts/build_docx.py --version v0.1` → `dist/skin-textbook-v0.1.docx` + 같은 내용 PDF `dist/skin-textbook-v0.1.pdf`(LibreOffice). 렌더 검사를 전체에 돌려 **여백 30% 넘는 쪽 · 잘린 표 · 빠진 그림 0** 까지 빌드 규칙을 고친다(원고를 고쳐야만 풀리는 곳은 목록으로 보고). 기존 `dist/skin-textbook-v0.1.pdf`(옛 HTML 빌드)는 덮어써도 된다.
3. 보고: 쪽 수 · 렌더 검사 요약 · 두 파일 경로 · 쪽 PNG 3 장.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/_RESUME.md` §2 「출력 = md → docx」 행 ← 제목 단계 · 목차 · 쪽 넘김 · 그림 크기 · 렌더 검사 기준
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` §2 · §3 · §5 — 원고 표기(front matter · 8 칸 · 각주 · 그림 표기)
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/baseline-toc.md` — 부 · 장 목록 · 순서
- **공식 docx 스킬을 먼저 불러라**: Skill 도구로 `anthropic-skills:docx` — 그 지침(생성 방법 · 렌더 검증 절차)을 따른다.

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

출력물을 지금의 md → HTML → PDF 에서 **md → docx** 로 바꾼다. 사용자가 Word 에서 열어 고치고 인쇄한다. 사용자 걱정: 「아래 여백이 너무 많이 생길까 봐」 — 그래서 렌더 검사가 완료 조건이다. 기존 `scripts/build.py`(PDF)는 지우지 말고 둔다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 명령: `uv run scripts/build_docx.py [--chapters 00,07 ...] [--version v0.1]` → `dist/skin-textbook-<version>.docx` (+ 렌더 검사용 `dist/render/<version>/` PDF · 쪽 PNG · 리포트)
- 제목 단계: 부 = 부 표지 쪽(새 쪽) · 장 = 제목 1(새 쪽) · 절 = 제목 2 · 항 = 제목 3(뒤에 [제품]/[시술] 표지) · 8 칸 · 출처 = 제목 4. 앞: 표지 · 목차(부 · 장 · 절 · 항 · 쪽 번호 · Word 목차 필드 — 열면 갱신되게, 가능하면 LibreOffice 로 미리 갱신). 뒤: 부록 A · B · C.
- 부 배정: 0 장 기초 · 1 부 주사 1~6 장 · 2 부 에너지 기기 7~11 장 · 3 부 관리 · 기법 12~14 장(_RESUME D13 ①).
- 각주: 항 안의 `[^키]` 는 Word 각주 또는 항 끝 「출처」 번호 목록 — 둘 중 Word 에서 읽기 좋은 쪽을 고르고 이유를 보고. 출처 줄은 작은 글씨.
- 그림: SVG 는 docx 에 넣을 수 있는 형식으로 변환(PNG 300dpi 등)해 넣고, **높이는 쪽 본문 높이의 절반 이하**. 캡션 아래.
- 쪽 넘김은 부 · 장에서만. 항마다 새 쪽 금지. 제목 4 는 「다음 단락과 함께」 로 제목만 쪽 끝에 남지 않게.

## 4. 먼저 읽을 핵심 파일

- `scripts/build.py` · `scripts/check.py` — 원고 파서(front matter · 칸 · 각주)를 재사용할 것.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `scripts/`
- `styles/`(docx 기준 서식 파일을 두면 여기)
- `pyproject.toml` · `uv.lock` · `.gitignore`
- `dist/`(산출물 · git 에는 넣지 않음 — .gitignore 확인)

## 6. 구현 단계

1. 도구 설치: python-docx 등은 `uv add`. LibreOffice 가 없으면 `brew install --cask libreoffice` 로 설치하고 보고에 적는다(설치가 막히면 멈추고 `[질문]`).
2. `scripts/build_docx.py` 를 만든다(위 계약).
3. 렌더 검사 `scripts/render_check.py <docx>`: LibreOffice 로 PDF → 쪽 PNG(pdftoppm) → 쪽마다 **아래 여백 비율**(마지막 글자 · 그림 아래 빈 영역 / 본문 높이) 계산. 장의 마지막 쪽은 제외. 30% 넘는 쪽 · 표가 쪽 사이에서 잘린 곳(가능한 범위) · 그림 누락(참조했는데 안 들어감)을 리포트 `dist/render/<version>/report.md` 로.
4. 샘플: `--chapters 00,07` 로 뽑아 렌더 검사 → 문제가 0 이 될 때까지 빌드 규칙(그림 크기 · keep-with-next · 표 행 나눔 허용 등)을 고친다. 원고를 고쳐야만 풀리는 쪽은 목록으로 보고.
5. 시험: 파서 · 제목 단계 · 그림 크기 제한에 작은 시험(tests/). `uv run pytest -q tests/` 1 회.
6. 보고: 샘플 docx 경로 · 렌더 리포트 요약(쪽 수 · 여백 30% 넘는 쪽 수 · 잘린 표 · 누락 그림) · 쪽 PNG 3 장 경로.

## 7. 범위 제약 — 하지 말 것

- `book/` 원고는 라벨 바꾸기 외에 고치지 마라.
- 기존 `scripts/build.py` · `scripts/check.py` 동작을 바꾸지 마라(파서 함수 재사용을 위한 분리 리팩터는 가능 — 시험 통과 유지).
- 본문 내용(라벨 외)을 고치지 마라.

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
  --subject "docx 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] docx 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] builder: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
