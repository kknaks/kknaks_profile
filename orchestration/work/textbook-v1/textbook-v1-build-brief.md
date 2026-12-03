
# [builder] 교과서 레포 뼈대 · 기기 사진 복사 · 기계 검사(check.py) · PDF 빌드(build.py)

너는 **skin-textbook `builder` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/builder/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리에서 **집필 워커 여러 명이 `book/NN-*/` 에 병렬로** 쓰고 있을 수 있다. `book/_shared/` 밖의 `book/` 는 건드리지 마라.

## 0. 순서 — SPEC 이 아직 쓰이는 중이다

- `SPEC-001-textbook-format.md` 는 지금 다른 워커가 쓰고 있다. **§6 의 1 · 2 · 4 · 5(뼈대 · 사진 · build.py · 가짜 원고 빌드)를 먼저** 한다. 이때 표기는 결정(_RESUME §2 「항 8 칸」 · 레포 구조)과 pandoc 기본 각주(`[^키]`)를 가정한다.
- 3(check.py)은 SPEC 파일이 생기고 코디가 `[SPEC 확정]` 을 보내면 시작한다. 그 전에 끝나면 1 · 2 · 4 · 5 결과만 담아 `[질문] builder: 1·2·4·5 끝, SPEC 대기` 로 알린다(worker_done 은 3 까지 끝낸 뒤).
- SPEC 이 확정되면 build.py 표기 가정이 SPEC 과 다를 수 있다 — 그때 맞춘다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` ← 표기 · 기계 검사 목록의 SoT. **여기 없는 규칙을 검사에 넣지 마라.**
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/_RESUME.md` §2 결정(출력물 · 레포 구조 · 기기 사진)
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/baseline-toc.md` §2 장 폴더 · §5 기기 사진 대조

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

교과서 레포가 비어 있다. 장 원고(md)를 **인쇄용 PDF** 로 묶는 빌드와, 집필 워커가 매번 돌릴 **기계 검사**가 필요하다. 출력물로 관리하므로 PDF 가 1 급 산출물이다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 집필 워커가 쓰는 명령: `uv run scripts/check.py book/<장 폴더>` — 실패마다 `파일:줄 규칙번호 메시지`, 실패 0 이면 종료 코드 0.
- 코디가 쓰는 명령: `uv run scripts/build.py [--chapters 00,01 ...] [--version v0.1]` → `dist/skin-textbook-<version>.pdf`(장을 고르면 그 장만).

## 4. 먼저 읽을 핵심 파일

- SPEC-001 §2 · §3 · §8 — 구조 · 표기 · 검사 목록

## 5. allowed_paths — 이 밖은 건드리지 마라

- `scripts/`
- `styles/`
- `book/_shared/`

## 6. 구현 단계

1. 레포 뼈대: `pyproject.toml`(uv · 파이썬 의존은 최소) · `.gitignore` 에 `dist/*.html` 등 중간물 · `book/` 장 폴더 15 개와 `book/_shared/` 를 빈 `index.md`(front matter 만)로 만든다 — 장 폴더 안 원고는 만들지 않는다.
2. 기기 사진: `/Users/kknaks/Downloads/시술기기_이미지_정리 2/1_더데이랩스_사용중/` 을 `assets/devices/` 로 복사한다(하위 폴더 구조 유지 · 파일 이름 NFC 정규화). `2_샘플_우스킨_사용중지` 는 복사하지 않는다. `assets/devices/INDEX.md` 에 파일 목록(장 폴더 · 기기 이름)을 만든다.
3. `scripts/check.py` — SPEC-001 §8 규칙 전부. 각 규칙에 시험(tests/ 의 작은 가짜 원고 — 통과 1 · 규칙마다 실패 1).
4. `scripts/build.py` — pandoc 으로 md → 한 HTML(표지 · 목차 · 장 · 항 · 각주를 항 끝 출처로) → Chrome headless(`/Applications/Google Chrome.app`)로 PDF. `styles/print.css` = A4 · 여백 · 쪽 번호 · 장마다 새 쪽 · 한국어 글꼴(로컬에 있는 것 · 없으면 시스템 고딕) · 표 · 그림 캡션.
5. 확인: 가짜 원고 1 장(시험용 · `tests/fixtures/` 안)을 빌드해 PDF 가 열리는지 · 쪽 수 · 그림 · 각주가 보이는지. 그 PDF 를 1 쪽 PNG 로 떠서 경로를 보고한다.

## 7. 범위 제약 — 하지 말 것

- 장 원고(`book/NN-*/` 안의 항 · 그림)를 쓰거나 고치지 마라.
- SPEC 에 없는 검사 규칙을 만들지 마라. 필요해 보이면 보고의 「미결」에 적는다.
- 사용자 포트 · 프로세스를 건드리지 마라. 원격 서비스 호출 없음.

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
  --subject "builder 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] builder 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] builder: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
