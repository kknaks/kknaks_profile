# [reviewer_code] WORK-026 검수 — /notes 상세 DocBody 교체

너는 **kknaks-dev `reviewer_code` 워커**다. **앞 맥락이 없다** — 이 브리프와 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/roles/kknaks-dev/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/notes-mermaid` (read-only)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

frontend 워커는 끝났다. 변경은 워크트리에 **미커밋**으로 있다 — `git diff` + untracked 로 본다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/para/projects/summer-star/kknaks-dev/30-work/work-026-notes-mermaid.md` ← 계약의 SoT
- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/work/notes-mermaid/notes-mermaid-fe-brief.md` — 워커가 받은 지시
- `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/work/notes-mermaid/fe-report.md` — 워커 보고(folder 빈 문자열 판단 · 빈 본문 차이)

**기대는 개념** — 해당 없음.

## 2. 배경

`/notes/{slug}` 상세가 본문을 `ReactMarkdown` 으로 직접 그려 Mermaid 가 코드로 나왔다. 기존 `DocBody`(Mermaid 지원)로 교체했다.

## 3. 계약

백엔드 무변경. `detail.body` · `detail.folder` 를 그대로 소비.

## 4. 먼저 읽을 핵심 파일

- `app/front/components/notes/notes-explorer.tsx` — 변경 파일
- `app/front/components/markdown/doc-body.tsx` — 재사용 대상(수정됐으면 FAIL)

## 5. allowed_paths

- read-only. 산출물은 `/Users/kknaks/orca/workspaces/kknaks_profile/api-설계-기본/orchestration/work/notes-mermaid/review-code-report.md` 1개뿐

## 6. 검수 항목

1. 변경 범위: `notes-explorer.tsx` 외 수정 없음 · `doc-body.tsx` · `mermaid.tsx` · contents/project 상세 무변경
2. 이미지 상대참조: 교체 전 `urlTransform` 과 `DocBody` 의 `assetBase` 규칙이 **같은 URL 을 만드는지**(절대 URL · `data:` · `/` 시작은 그대로, `./` 제거). folder 빈 문자열 처리에 대한 워커 판단이 타당한지
3. 레이아웃: 폭 860 유지 · `contents-body` 클래스 이중 적용 없음
4. 빈 본문 차이(`emptyLabel`)가 화면 문구 신설에 해당하는지 판정
5. 안 쓰는 import 잔존 여부 · 타입 안전
6. **사용자가 실물에서 만날 자리**를 따로 모아라 — 예: Mermaid 가 그려지기 전 잠깐 코드로 보였다 바뀌는 것, 다크 테마 그림이 글 배경과 맞는지, 긴 그림의 가로 넘침

## 7. 범위 제약

- 코드 수정 금지 · 테스트/빌드/dev 서버 실행 금지 · 커밋 금지

## 8. 검증

```
리뷰는 read-only — 코드를 고치지 않고 테스트도 돌리지 않는다. git diff <base>...HEAD + untracked 로 범위를 산정하고, 판정(PASS/WARN/FAIL)과 위반 목록(파일:줄 + 근거 규칙)을 리포트에 남긴다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3723c40f-04fa-4093-94c0-058fe5b74641 --from term_a051e032-d0e7-45eb-9a66-e4d8ed6f43e8 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_code 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3723c40f-04fa-4093-94c0-058fe5b74641 \
  --text "[worker_done] reviewer_code 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3723c40f-04fa-4093-94c0-058fe5b74641 --text "[질문] reviewer_code: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
