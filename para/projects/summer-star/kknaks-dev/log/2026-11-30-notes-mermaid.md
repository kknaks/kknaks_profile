
# 작업 요약 — notes-mermaid (kknaks-dev)

기간: `2026-11-30` ~ `2026-11-30`
결과: 머지(#166) · Vercel 운영 배포 · 운영 화면 헤드리스 확인까지 완료

## 1. 무엇을 했나

공부 자료 `para/resources/note/frontend/2026-11-30-fetch-http-client.md`(#165)를 공개(note id 149)했더니 `/notes/{slug}` 상세에서 Mermaid 그림 7장이 코드 텍스트로 나왔다.
원인은 글 상세가 본문을 `ReactMarkdown` 으로 직접 그리고 mermaid 처리가 없어서였다. career · `/chat` 문서 패널이 이미 쓰는 원장 렌더러 `DocBody` 로 바꿨다(1파일 +11 −20).
frontend 워커 → reviewer_code PASS → #166 머지 → Vercel 배포 뒤 헤드리스 브라우저로 SVG 7 · 코드로 남은 블록 0 을 확인했다.
확인 중 다크 테마에서 그림의 강조 칸 글자가 흐린 것을 보고 원장 md 의 `style` 색을 다크용으로 고쳤다.

## 2. 적용한 기술·개념

이 작업의 알맹이다. **새로 쓴 것 · 판단이 갈린 것 · 막혔다가 푼 것**만 적는다.

- **클라이언트에서 그려지는 다이어그램 확인** — [[client-rendered-diagram]]
  - 왜 이걸 골랐나: Mermaid 는 브라우저에서 동적 import 로 그려져 `curl` 응답 HTML 에는 코드만 있다. 「코드로 나온다」의 수정 확인을 응답 본문으로 할 수 없어서 puppeteer 로 `.mermaid-diagram svg` 수와 코드로 남은 블록 수를 셌다
  - 무엇이 어려웠나: Vercel 프리뷰가 로그인 보호(302)라 머지 전 실물 확인이 막혔다 → 빌드 통과만 보고 머지, 운영에서 확인
  - 근거: `app/front/components/markdown/mermaid.tsx:17-47` · #166
- **렌더러 재사용 vs 새로 만들기** — 같은 원장 md 를 그리는 화면이 다섯(`notes` · `contents` · `project` · career · chat)인데 셋이 각자 `ReactMarkdown` 을 갖고 있었다
  - 왜 이걸 골랐나: 새 렌더러를 만들면 네 번째 사본이 된다. `DocBody` 의 `assetBase` 가 기존 `urlTransform` 과 문자열 단위로 같은 URL 을 만든다는 걸 리뷰가 확인해서 동작 불변으로 교체할 수 있었다
  - 근거: `review-code-report.md` §2 · `components/markdown/doc-body.tsx`
- **다이어그램 색은 사이트 테마가 정한다** — [[client-rendered-diagram]]
  - 무엇이 어려웠나: md 를 쓸 때 mermaid-cli 기본(라이트)으로 렌더 검사를 해서 `fill:#ffe0e0` 이 괜찮아 보였는데, 사이트는 `theme: "dark"` 고정이라 밝은 칸에 밝은 글자가 얹혔다. 운영 스크린샷에서 발견 → `-t dark -b '#0a0b0d'` 로 다시 렌더해 확인

## 3. 막혔던 것 / 사고

일이 잘못됐던 지점. **다음에 같은 걸 안 밟기 위해 남긴다.**

- `archive-work.sh --dry-run` 이 2분 넘게 멈춤 → 자식 프로세스가 `docker ps` 에서 걸린 것을 `pgrep -P` 로 확인(Docker Desktop 무응답, `docker version` 8초 무응답) → 사용자가 Docker 재시작 후 통과. 「언제 끝나냐」를 듣고서야 봤다 — **백그라운드로 넘어간 명령은 바로 무엇에 걸렸는지 본다**
- 글 이미지가 운영에서 깨짐 — 회귀 확인용으로 `Day31` 을 열었는데 이미지 9장이 전부 깨졌다. note 원장에 이미지 파일이 0개라 **교체 전부터** 깨져 있던 것(URL 전후 동일). 이번 범위 밖, 잔여로

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-11-30 | 공부 자료는 `para/resources/note/frontend/` 신설 | 사용자 선택(resource.md §8 미결) |
| 2026-11-30 | 범위는 글(/notes)만 | 사용자 선택 — contents · project 는 잔여 |
| 2026-11-30 | SPEC 정리 없이 WORK-026 한 장 + 워커 | 사용자 선택 — SPEC-015 가 리뉴얼 전 상태 |
| 2026-11-30 | `note/` 직하 글 이미지 경로 `note//x.png` 유지 | WORK-026 「동작 불변」 · 해당 파일 0건(리뷰) |
| 2026-11-30 | 빈 본문 `// 상세 — 준비 중` 수용 | DocBody 기존 기본값 — 문구 신설 아님(리뷰) |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ + 뒤집은 날짜·사유.

## 5. 날짜별 로그

잔디가 날짜에 걸기 위한 축이다. `_RESUME.md` §5 이력에서 추린다.

- `2026-11-30` fetch 교육 자료 작성 · 공개(#165) → /notes Mermaid 미렌더 발견 → WORK-026 · 워커 · 리뷰 PASS · #166 머지 · 운영 확인

## 6. 산출물

프로젝트와 당시 작업 문서는 `sync-work-links.py`가 만드는 작업 목차로 연결한다.
아래에는 판단의 근거가 된 리포트·PR·커밋을 구체적으로 남긴다.

- 자료 PR: https://github.com/kknaks/kknaks_profile/pull/165
- code PR: https://github.com/kknaks/kknaks_profile/pull/166

- `kknaksss/notes-mermaid` → `main`
  - `457fafc2` fix(front/notes): /notes 상세 본문을 DocBody 로 — Mermaid 그리기 (WORK-026)
- 리포트: `fe-report.md` · `review-code-report.md`

## 7. 잔여

- 유튜브 교안(`contents-detail.tsx`) · 프로젝트 상세(`project-detail.tsx`)도 Mermaid 미지원 — 같은 `DocBody` 교체 후보
- SPEC-015 가 리뉴얼 전(persona/posts · `/api/posts`) 상태 — 현행 note 표 · `/api/notes` 로 정리 필요
- note 원장에 이미지 파일 0개 — bitcamp `Day31` · `Day102` 이미지 운영에서 깨짐(이관 누락 추정, 미확인)
- 첫 진입 때 그림이 코드 → SVG 로 바뀌며 본문이 한 번 출렁임(리뷰 §6) — 기존 career 와 같은 동작, 손대지 않음

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/kknaks-dev/notes-mermaid/README|notes-mermaid]]
<!-- work-links:end -->
