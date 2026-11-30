# [frontend] /notes 상세 본문을 DocBody 로 — Mermaid 그리기

너는 **kknaks-dev `frontend` 워커**다. **앞 맥락이 없다** — 이 브리프와 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/roles/kknaks-dev/frontend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/notes-mermaid`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

이 워크트리에는 너 혼자다. 끝난 뒤 reviewer_code 가 read-only 로 같은 워크트리를 본다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/para/projects/summer-star/kknaks-dev/30-work/work-026-notes-mermaid.md` ← 계약의 SoT. **여기 없는 건 발명하지 마라.**

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

공개 글 상세(`/notes/{slug}`)가 본문을 `ReactMarkdown` 으로 직접 그려서 ```` ```mermaid ```` 블록이 코드 텍스트로 나온다.
Mermaid 를 SVG 로 그리는 원장 md 렌더러 `DocBody` 가 이미 있다(career · `/chat` 문서 패널이 사용). 글 상세도 그것을 쓰게 바꾼다. 새 렌더러를 만들지 않는다.

## 3. 계약

백엔드 무변경. `detail.body`(md 전문) · `detail.folder`(note/ 이하 첫 폴더, 없으면 빈 문자열)는 지금 그대로 쓴다.

## 4. 먼저 읽을 핵심 파일

- `app/front/components/notes/notes-explorer.tsx:234-249` — 바꿀 자리. 지금 `<article className="contents-body" style={{ maxWidth: 860 }}>` 안에 `ReactMarkdown` + `urlTransform`(이미지 상대참조 → `assetUrl("para/resources/note/${detail.folder}/…")`)
- `app/front/components/markdown/doc-body.tsx` — 재사용 대상. `assetBase` 를 받아 같은 규칙으로 이미지 경로를 푼다. 자체로 `<article className="contents-body">` 를 낸다. 빈 본문이면 `emptyLabel` 을 그린다
- `app/front/components/markdown/mermaid.tsx` — 참고만

## 5. allowed_paths — 이 밖은 건드리지 마라

- `app/front/` (실제 수정은 `components/notes/notes-explorer.tsx` 한 파일)

## 6. 구현 단계

1. 상세 본문의 `ReactMarkdown` 블록을 `<DocBody body={detail.body} assetBase={`para/resources/note/${detail.folder}/`} />` 로 바꾼다.
   - `folder` 가 빈 문자열일 때 지금 코드는 `para/resources/note//x.png` 를 만든다. **지금 동작과 같게 둘지, `para/resources/note/` 로 맞출지** 판단하고 보고에 적어라(바꾸면 이유를).
2. 폭 860 을 유지한다. `DocBody` 가 `article.contents-body` 를 내므로 바깥은 `article.contents-body` 를 겹치지 말고 폭만 주는 래퍼로 둔다(예: `<div style={{ maxWidth: 860 }}>`).
3. 이 파일에서 안 쓰게 된 import(`ReactMarkdown` · `defaultUrlTransform` · `remarkGfm` · `assetUrl` 등)를 지운다. 다른 곳에서 쓰면 남긴다.
4. 빈 본문일 때 지금은 빈 article, `DocBody` 는 `// 상세 — 준비 중` 문구가 나온다. **차이를 보고에 적기만 하고**, 문구는 새로 지어 넣지 마라.

## 7. 범위 제약 — 하지 말 것

- `doc-body.tsx` · `mermaid.tsx` 수정 금지(career · chat 이 같이 쓴다)
- `contents-detail.tsx` · `project-detail.tsx` · ontology 쪽 손대지 마라(이번 범위 밖)
- Mermaid 테마 · 스타일 조정 금지, 화면 문구 신설 금지
- `para/` · `orchestration/` 수정 금지, 커밋 · push · PR 금지, dev 서버 · 포트 띄우지 마라

## 8. 검증

```
cd app/front && npx tsc --noEmit (네가 만진 파일 0 에러). 전체 빌드 금지 — 사용자 방침. 검증은 1회만
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.
- 보고 리포트는 `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/work/notes-mermaid/fe-report.md` 에 남겨라(변경 요약 · 1번 folder 판단 · 4번 빈 본문 차이 · tsc 결과).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3723c40f-04fa-4093-94c0-058fe5b74641 --from term_9a8a671d-27b0-45f0-8ed1-ea98a050d6bc \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3723c40f-04fa-4093-94c0-058fe5b74641 \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3723c40f-04fa-4093-94c0-058fe5b74641 --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
