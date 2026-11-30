---
type: work
id: KDEV-WORK-026
title: "/notes 상세 본문에서 Mermaid 그리기 — DocBody 로 교체"
status: done
product: kknaks-dev
work_type: fix
owner: kknaks
roles:
  pm: "kknaks"
  design: ""
  fe: "worker:frontend"
  be: ""
  qa: "worker:reviewer_code"
  ops: "kknaks"
progress: 100
created_at: 2026-11-30
updated_at: 2026-11-30
tags:
  - product/kknaks-dev
  - doc/work
  - status/done
links:
  baselines: []
  decisions: []
  specs: []
  works: []
  releases: []
  related: []
---

# /notes 상세 본문에서 Mermaid 그리기 — DocBody 로 교체

공개 글 상세(`/notes/{slug}`)는 본문을 `ReactMarkdown` 으로 직접 그려서 ` ```mermaid `
블록이 **코드 텍스트로** 나온다. 2026-11-30 공부 자료
`para/resources/note/frontend/2026-11-30-fetch-http-client.md`(note id 149, 그림 7장)를
공개하면서 드러났다.

Mermaid 를 그리는 원장 md 렌더러 `DocBody`(`components/markdown/doc-body.tsx`)가 이미 있고
career·`/chat` 문서 패널이 쓴다. **글 화면도 그것을 쓰게 바꾼다.** 새 렌더러를 만들지 않는다.

**비목표**: 유튜브 교안(`components/contents/contents-detail.tsx`)·프로젝트 상세
(`components/projects/project-detail.tsx`)도 같은 방식이라 Mermaid 가 안 나오지만
**이번 범위가 아니다**(2026-11-30 사용자 결정 — 글만). Open Issues 에 남긴다.

## Meta

- Covers spec: 없음 — SPEC-015 가 리뉴얼 전(`persona/posts` · `/api/posts`) 상태라 현행
  note 표·`/api/notes` 와 어긋난다. **SPEC 정리는 이번 범위 밖**(2026-11-30 사용자 결정 —
  WORK 한 장으로 진행). 근거는 이 문서의 결정 줄과 아래 계약이다.
- Depends on work: 없음
- Parallel work: 없음

## Work Summary

| Field | Value |
|---|---|
| Type | fix |
| Owner | kknaks |
| Status | done |
| Progress | 100% |
| Branch/PR | #166 (squash `4bba1634`) |
| Blocker |  |
| Next | — |

## Scope

포함:

- `components/notes/notes-explorer.tsx` 상세 본문의 `ReactMarkdown` 블록을 `DocBody` 로 교체
  - `assetBase` = `para/resources/note/${detail.folder}/` — 지금 `urlTransform` 이 쓰는
    기준과 **같은 값**이다. 이미지 상대참조 동작이 바뀌면 안 된다
  - 지금 바깥 `<article className="contents-body" style={{ maxWidth: 860 }}>` 의 **폭 860 을 유지**한다.
    `DocBody` 가 자체로 `article.contents-body` 를 내므로 클래스가 이중으로 걸리지 않게 한다
  - 교체 후 이 파일에 안 쓰게 된 import(`ReactMarkdown`·`defaultUrlTransform`·`remarkGfm`·`assetUrl`)는 지운다
- `DocBody` 자체는 고치지 않는다(career·chat 이 같이 쓴다)

제외:

- contents-detail · project-detail · ontology answer-blocks
- Mermaid 테마·스타일 조정
- 백엔드 — 무변경

## Code Surface

| 경로 | 설명 |
|---|---|
| `app/front/components/notes/notes-explorer.tsx` | 상세 본문 렌더러 교체 (유일한 수정 파일) |
| `app/front/components/markdown/doc-body.tsx` | 읽기만 — 재사용 대상 |

## Execution

### Phase 1 — FE: notes 상세를 DocBody 로

- **Status**: DONE
- **작업**:
  - [x] `ReactMarkdown` → `DocBody body={detail.body} assetBase=...` 교체, 폭 860 유지
  - [x] 안 쓰게 된 import 제거
- **검증**:
  - [x] `cd app/front && npx tsc --noEmit` — 만진 파일 0 에러
  - [x] reviewer_code 검수: 이미지 상대참조 기준 불변 · 빈 본문 처리 차이(`DocBody` 의 `emptyLabel`) 확인
- **완료 증거**: 2026-11-30 — tsc EXIT 0(워커 + 코디 재현) · reviewer_code PASS(위반 0) · 운영 `/notes/2026-11-30-fetch-http-client` 헤드리스 확인 `.mermaid-diagram svg` 7 · 코드로 남은 mermaid 0

## Pre-deploy Check

- [x] Vercel 배포 후 `https://profile.kknaks.cloud/notes/2026-11-30-fetch-http-client` 에서 그림 7장이 SVG 로 보인다
- [x] 이미지가 있는 기존 글 하나에서 이미지가 그대로 뜬다 — URL 전후 동일(리뷰). 단 note 원장에 이미지 파일이 0개라 `Day31` 등 이미지 9장은 **교체 전부터** 깨져 있음(Open Issues)

## Rollback

- 해당 커밋 revert. 백엔드·DB 무변경.

## Done Criteria

- [x] Phase 1 DONE · 리뷰 PASS · 운영 화면에서 Mermaid 확인

## Open Issues

- note 원장(`para/resources/note/`)에 이미지 파일이 하나도 없다 — bitcamp `Day31`·`Day102` 의 `![](image-N.png)` 가 운영에서 깨진다(이번 변경 전부터, 이관 때 누락으로 추정 — 미확인)

- 유튜브 교안(`contents-detail.tsx`)·프로젝트 상세(`project-detail.tsx`)도 Mermaid 미지원 — 같은 교체 후보
- SPEC-015 가 리뉴얼 전 상태 — 현행 note 표·`/api/notes`·`/notes/{slug}` 로 정리 필요

## Related

- 원인 글: `para/resources/note/frontend/2026-11-30-fetch-http-client.md` (#165)
