---
type: concept
id: client-rendered-diagram
title: 브라우저에서 그려지는 다이어그램 (Client-rendered Diagram)
aliases:
  - 머메이드 렌더
  - Mermaid 렌더링
  - 다이어그램 렌더 확인
up:
  - 2026-11-30-notes-mermaid
tags:
  - 프론트
  - Mermaid
  - 렌더링
  - 검증
---

# 브라우저에서 그려지는 다이어그램 (Client-rendered Diagram)

**md 안의 ```` ```mermaid ```` 블록은 서버가 그림으로 바꿔 보내지 않는다. 브라우저가 받은 뒤 스크립트로 SVG 를 그린다.** 그래서 그림이 나오는지는 응답 HTML 이 아니라 그려진 DOM 에서 확인해야 하고, 그림 색은 md 가 아니라 화면 테마가 정한다.

## 정의

1. **렌더러가 블록을 알아봐야 한다.** 마크다운 렌더러는 ```` ```mermaid ```` 를 그냥 코드블록(`<pre><code class="language-mermaid">`)으로 낸다. 그 블록을 골라 다이어그램 컴포넌트로 바꾸는 처리가 있어야 그림이 된다.
2. **그리는 곳은 브라우저다.** mermaid 는 `window` · DOM 을 만지므로 서버 렌더(SSR) 중엔 못 돈다. 동적 import 로 클라이언트에서만 불러 `mermaid.render()` 로 SVG 를 만든다. 그리기 전이나 실패하면 원본 코드를 보여 준다.
3. **색 · 글꼴은 초기화 때의 테마가 정한다.** md 에 `style X fill:…` 로 칸 색을 직접 주면 그 색이 테마 위에 그대로 얹힌다. 다크 테마면 밝은 칸 위에 밝은 글자가 된다.

## 사용 예시

kknaks.dev 글 상세는 `ReactMarkdown` 만 써서 그림 7장이 코드로 나왔다. `pre` 를 가로채 `language-mermaid` 면 `<Mermaid>` 로 바꾸는 `DocBody` 로 교체했다.

확인은 `curl` 로 안 된다. 헤드리스 브라우저로 열고 몇 초 기다린 뒤 센다.

```js
await page.goto(url, { waitUntil: 'networkidle0' });
await new Promise(r => setTimeout(r, 4000));
const r = await page.evaluate(() => ({
  svg: document.querySelectorAll('.mermaid-diagram svg').length,           // 그려진 그림
  code: [...document.querySelectorAll('pre code')]
          .filter(c => /flowchart|sequenceDiagram/.test(c.textContent)).length, // 코드로 남은 것
}));
// → { svg: 7, code: 0 }
```

md 를 쓸 때 문법 검사는 mermaid-cli 로 하되, **사이트와 같은 테마 · 배경**으로 렌더해 본다(`mmdc -t dark -b '#0a0b0d'`). 기본(라이트)으로 보면 다크 사이트에서 흐려지는 색을 못 잡는다.

## 왜 중요한가

- 응답 본문 검사로는 「코드로 나온다」가 고쳐졌는지 판정할 수 없다 — 고친 뒤에도 HTML 에는 여전히 코드가 들어 있다.
- 그려지기 전에는 코드가 잠깐 보였다 그림으로 바뀐다. 높이가 달라 아래 본문이 한 번 출렁인다. 이것을 버그로 오인하지 않으려면 「로딩 중」과 「실패해서 코드로 남음」을 콘솔로 구분한다.

## 경계와 오해

- **문법 오류 ≠ 렌더러 누락** — 둘 다 화면엔 코드로 남는다. 다른 블록은 그려지는데 하나만 코드면 문법, 전부 코드면 렌더러가 블록을 안 잡는 것이다.
- **mermaid-cli 통과 ≠ 화면에서 읽힘** — 문법만 보장한다. 테마가 다르면 색 대비는 따로 봐야 한다.
- **같은 md 를 그리는 화면이 여럿이면 렌더러도 하나** — 화면마다 `ReactMarkdown` 을 따로 두면 어떤 화면만 그림이 안 나온다. kknaks.dev 는 교안 · 프로젝트 상세가 아직 그 상태다.

## 함께 보는 개념

- [[script-loading]] — 브라우저가 스크립트를 언제 불러 실행하는지. 동적 import 가 늦게 그려지는 이유
- [[stale-while-revalidate]] — 먼저 보이고 뒤에서 바뀌는 화면. 코드 → 그림 전환과 같은 결

## 출처

- [[2026-11-30-notes-mermaid]] — 글 상세가 Mermaid 를 코드로 내던 것을 DocBody 로 고치고 헤드리스로 확인 · 다크 테마 색 대비를 운영 스크린샷에서 잡은 회고
