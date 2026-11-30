# KDEV-WORK-026 코드 검수 — reviewer_code

## 판정: **PASS**

위반 0 · WARN 0. 아래 §6 「실물에서 만날 자리」는 결함이 아니라 Pre-deploy Check 때 눈으로 볼 목록이다.

## 범위 산정

- base `origin/main` (`7b2c0ae5`) 대비 `git diff --name-only` → `app/front/components/notes/notes-explorer.tsx` **1개** (+11 −20)
- untracked 0. ignored 는 `app/front/node_modules/` · `app/front/tsconfig.tsbuildinfo` 뿐(워커의 tsc 준비 · 커밋 영향 없음)
- 테스트·빌드는 돌리지 않았다(read-only 검수)

## 검수 항목

### 1. 변경 범위 — PASS
- 수정은 `notes-explorer.tsx` 한 파일. `components/markdown/doc-body.tsx` · `mermaid.tsx` · `components/contents/` · `components/projects/` diff 0줄
- WORK-026 Code Surface(유일한 수정 파일) · allowed_paths 준수. 백엔드 무변경

### 2. 이미지 상대참조 — PASS (같은 URL)
| 입력 | 교체 전 (`notes-explorer.tsx` 구 urlTransform) | 교체 후 (`doc-body.tsx:44-47`) |
|---|---|---|
| `key !== "src"` (링크 href 등) | `defaultUrlTransform(url)` | 같음 |
| `https?:` · `data:` · `/` 시작 | `defaultUrlTransform(url)` | 같음(정규식 동일 `/^(https?:\|data:\|\/)/`) |
| 상대 (`./a.png` · `a.png`) | `assetUrl("para/resources/note/${folder}/" + url.replace(/^\.\//,""))` | `assetUrl(assetBase + url.replace(/^\.\//,""))`, `assetBase = "para/resources/note/${folder}/"` → **문자열 동일** |

- 유일한 분기 차이는 DocBody 의 `assetBase &&` 조건인데, 넘기는 값이 항상 `"para/resources/note/…/"` 로 truthy 라 영향 없음
- **folder 빈 문자열 판단 — 타당.** 백엔드 `app/back/schemas/note.py:94-101` `_note_folder` 는 note/ 바로 아래 파일이면 `""` 을 준다 → 전후 모두 `para/resources/note//x.png`. WORK-026 Scope 가 「`urlTransform` 이 쓰는 기준과 같은 값 — 동작이 바뀌면 안 된다」를 못박았으므로 정규화하지 않은 게 계약대로다. 현재 원장에 note/ 직하 파일은 0건(`find para/resources/note -maxdepth 1 -type f` 결과 없음)이라 실물 영향도 없다
- 참고(기존 동작 · 이번 범위 밖): `folder` 는 「첫 디렉토리」라 note/a/b/x.md 처럼 2단 이상이면 기준이 어긋난다. 현재 3단 이상 md 0건이라 문제 없음

### 3. 레이아웃 — PASS
- 바깥 `<article className="contents-body" style={{maxWidth:860}}>` → `<div style={{ maxWidth: 860 }}>` (`notes-explorer.tsx:235`). `contents-body` 는 DocBody 내부 `article`(`doc-body.tsx:41`) 한 겹만 남는다 — 이중 적용 없음
- `.contents-body` CSS(`globals.css:369-373`)에 폭·여백 규칙이 없어 래퍼가 div 로 바뀌어도 860 제한과 타이포는 그대로
- 의미상 `article` 안에 `article`(바깥 `notes-explorer.tsx:181` 의 `<article key=…>` ⊃ DocBody article) 중첩이 생기지만 HTML 상 허용되고, 교체 전에도 article ⊃ article 이었다 — 변화 없음

### 4. 빈 본문 `emptyLabel` — 화면 문구 신설 **아님**
- 워커는 `emptyLabel` 을 넘기지 않았다. 나오는 `// 상세 — 준비 중` 은 DocBody 의 기존 기본값(`doc-body.tsx:23`)이고 career · chat 에서 이미 쓰는 문구다 → 새로 지은 문구가 아니다
- 행동 차이는 있다: 교체 전 빈/공백 본문 = 빈 영역, 교체 후 = 위 한 줄. 공개 글은 본문 있는 원장만 공개되므로 실제로 만날 일은 드물다. 이 차이를 받아들일지는 코디/사용자 판단(검수상 위반 아님)

### 5. import · 타입 — PASS
- 제거: `ReactMarkdown` · `defaultUrlTransform` · `remarkGfm` · `assetUrl`. 파일 내 잔여 사용처 0(grep)
- 유지: `api`(`api.noteDetail`) · `useMemo/useState` · 타입 import — 모두 사용 중
- 추가: `DocBody` — 사용 중. 미사용 import 0
- 타입: `detail.body`(string) → `body?: string | null`, `detail.folder`(string, `lib/types.ts:261`) 템플릿 문자열 → `assetBase?: string | null`. 맞음. 워커 보고 tsc EXIT 0 과 모순 없음

## 6. 사용자가 실물에서 만날 자리 (Pre-deploy Check 때 볼 것)

1. **첫 화면에 Mermaid 가 코드로 잠깐 보였다 그림으로 바뀐다.** `mermaid.tsx:40-47` 이 그리기 전·실패 시 원본을 `<pre><code>` 로 둔다. `mermaid` 모듈은 동적 import 라 첫 진입 땐 청크 로드만큼 길다. 그림 높이가 코드 높이와 달라 아래 본문이 한 번 출렁인다(레이아웃 시프트). 실패하면 코드로 남는다 — 「코드로 나온다」가 재현되면 실패인지 로딩인지 콘솔부터 볼 것
2. **다크 테마 정합.** 사이트는 다크 전용(`globals.css:11` `color-scheme: dark` · `--bg-0 #0a0b0d`)이고 Mermaid 도 `theme: "dark"` 고정이라 어긋날 조합(라이트 모드)은 없다. 다만 Mermaid dark 의 노드 면 색(회색 계열)이 본문 배경보다 밝게 떠 보이는지는 눈으로 확인. `fontFamily: "var(--font-mono)"` 라 그림 글자는 모노
3. **긴 그림의 가로 넘침.** `.mermaid-diagram svg { max-width: 100% }`(`globals.css:530`)라 넓은 그림은 스크롤 대신 **860 폭에 맞춰 축소**된다. 가로로 긴 flowchart·sequence 는 글자가 작아질 수 있다. `overflow-x: auto` 는 축소가 안 먹는 경우의 안전망
4. **여러 장 렌더.** 대상 글(`frontend/2026-11-30-fetch-http-client.md`)은 그림 7장 — 각각 독립 비동기 렌더라 순서 없이 하나씩 바뀐다. 다른 글로 이동하면 `key={detail.slug}` 로 다시 마운트되어 매번 코드→그림이 반복된다
5. **Mermaid 를 쓰는 다른 글.** 현재 원장 중 ```mermaid 블록이 있는 글은 4건(frontend 1 · ontology 2 · ai 1). 이번 교체로 공개된 것이 있다면 같이 그림으로 바뀐다 — 문법 오류가 있던 블록은 계속 코드로 남는다
6. **이미지 있는 기존 글** — URL 이 문자열 단위로 같으므로 회귀 없을 것으로 본다. WORK-026 Pre-deploy Check 2번으로 한 건 확인하면 충분

## 위반 목록

없음.
