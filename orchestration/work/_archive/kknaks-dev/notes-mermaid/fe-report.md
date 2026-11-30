# KDEV-WORK-026 결과 보고 — frontend

## 상태: done

## 수행 내용
- 수정 파일: `app/front/components/notes/notes-explorer.tsx` (1개, +11 −20)
- 상세 본문 `<article className="contents-body" style={{maxWidth: 860}}><ReactMarkdown …/></article>`
  → `<div style={{ maxWidth: 860 }}><DocBody body={detail.body} assetBase={`para/resources/note/${detail.folder}/`} /></div>`
  - 폭 860 유지. `contents-body` 는 DocBody 의 article 한 겹만 남는다(이중 클래스 없음)
- import 정리: `ReactMarkdown`·`defaultUrlTransform`·`remarkGfm`·`assetUrl` 제거(이 파일에서 다른 사용처 없음 — grep 확인). `api` 는 `api.noteDetail` 에서 쓰므로 남김. `DocBody` import 추가
- `doc-body.tsx`·`mermaid.tsx` 무수정

## 1. folder 빈 문자열 판단 — **지금 동작과 같게 둠**
- 빈 folder 면 이전과 동일하게 `para/resources/note//x.png` 가 된다
- 이유: WORK-026 Scope 가 "assetBase 는 지금 urlTransform 이 쓰는 기준과 **같은 값** — 이미지 상대참조 동작이 바뀌면 안 된다" 로 못박음. 정규화는 이번 범위 밖의 동작 변경이라 하지 않았다
- 참고: 이미지 재작성 규칙(`https?:|data:|/` 제외, `./` 제거, assetUrl)도 DocBody 와 기존 코드가 동일. 차이는 DocBody 쪽이 `assetBase` 가 falsy 면 재작성 안 함인데, 여기선 항상 truthy 문자열이라 영향 없음

## 4. 빈 본문 차이 (기록만, 문구 신설 없음)
- 이전: 빈/공백 본문이면 내용 없는 `article.contents-body`(폭 860)
- 이후: DocBody 가 `.mono` 13px `var(--fg-3)` 로 `// 상세 — 준비 중`(DocBody 기본 emptyLabel) 을 그린다. 공백만 있는 본문도 빈 것으로 취급(`trim()`)
- emptyLabel 은 넘기지 않았다(새 문구 금지)

## 검증 결과
- `cd app/front && npx tsc --noEmit` → **EXIT 0, 에러 0**
- 워크트리에 `node_modules` 가 없어 첫 실행은 tsc 미설치로 실행 불가 → `npm ci --ignore-scripts` 로 설치 후 1회 실행(`app/front/node_modules/` 는 .gitignore 대상, 커밋 영향 없음)
- 전체 빌드·dev 서버 미실행

## 다른 팀 영향
- 없음. `detail.body`·`detail.folder` 그대로 사용, 백엔드 무변경

## 이슈/블로커
- 없음. 화면 확인(Mermaid SVG 7장·기존 글 이미지)은 Pre-deploy Check 몫
