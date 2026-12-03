
# [reviewer] 그림 · 본문 일치 검수 (07 08 09 10 11 12 13 14 장)

너는 **skin-textbook `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 같은 워크트리에서 다른 장 집필 워커들이 병렬로 일한다. 어떤 파일도 고치지 마라.

## 0. 이번 작업 = 그림만 본다

- 대상 장: 07 08 09 10 11 12 13 14. 이번에 새로 들어간 그림 — 허브 원리 · 방법 그림(`book/_shared/hub-img/`, 캡션에 「Procedure Hub」) · 새 원리 그림(각 장 `img/` 중 오늘 만든 것) — 을 **장마다 렌더해** 그 그림이 놓인 항 · 칸의 본문(과 각주 출처)과 맞는지 본다. 글 내용 검수는 다시 하지 않는다.
- 연결 근거표: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/hub-image-map.md`.
- 판정: 그림이 본문 원리 · 방법과 다르면 FAIL(어느 항 · 어느 그림 · 무엇이 다른지 · 빼야 하나/바꿔야 하나). 캡션이 그림과 다르면 WARN.
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/review-figures-b.md` 1 개.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` §9 검수 체크리스트(R01~) · §10 완료 조건 ← 판정 기준
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/_RESUME.md` §2 결정(출처 우선순위 · 문체 · 항 단위 규칙) · `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/baseline-toc.md` §2 이 장 행 · §4 확인 필요
- 검수 대상: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1/book/00-basics/` 전체(index.md · 항 파일 · compare · img/REQUESTS.md)

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 보나

시술 교과서 장 하나의 검수다. 독자(사용자)는 의학 비전공이라 이 교과서로 시술 설명이 맞는지 판단한다 — **틀린 사실 · 출처와 어긋난 문장이 가장 큰 결함**이다.
기계 검사(`uv run scripts/check.py book/00-basics`)는 이미 0 실패다. 너는 기계가 못 보는 것을 본다.

## 3. 계약

해당 없음.

## 4. 먼저 읽을 핵심 파일

- SPEC §9 · 이 장 폴더 전체.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 · 생성 금지. 산출물은 브리프가 지정한 리뷰 리포트 파일 1개뿐)`

## 6. 구현 단계

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/review-figures-b.md` 1 개.

1. `uv run scripts/check.py book/00-basics` 1 회 — 0 실패 확인(실패면 그대로 FAIL 로 적는다).
2. 각 항의 내용 줄을 **각주 출처를 실제로 열어** 대조한다(SPEC R 규칙). 열 수 없으면 그 사실을 적는다. 모든 줄을 다 열 수 없으면 항마다 ① 원리 · ② 닿는 층 · ⑤ 단위 · ⑥ 효과 · ⑦ 부작용 · 금기의 수치 · 단정 문장을 우선 대조하고, 대조한 줄 수 / 전체를 적는다.
3. 빠진 중요 금기 · 부작용(허가사항에 있는데 없는 것).
4. 항 나눔(D4 · D13-④): 원리 · 설계가 다른 제품이 한 항에 묶였거나, 같은 것이 쪼개졌는가.
5. 어투(교과서 평서 · 개조식 · 의문문 0) · 광고 어투 · 비교표가 항 본문과 일치하는가.
6. 그림 요청(img/REQUESTS.md)이 있으면 요청이 본문과 맞는가.
7. 「〔확인 필요〕」 중 공개 출처로 닫을 수 있었던 것.

각 지적: `파일:줄` · 무엇 · 근거(출처 URL · 문서) · 고칠 방향. 판정 FAIL(사실 오류 · 출처 불일치 · 빠진 중대 금기 · SPEC 위반) / WARN / PASS.

## 7. 범위 제약 — 하지 말 것

- 어떤 파일도 고치지 마라. 리포트 1 개만 만든다.

## 8. 검증

```
장 하나를 SPEC 체크리스트(내용 · 출처 대조 · 어투 · 개조식 · 그림 일치)로 본다. 각 지적에 파일:줄 + 근거(출처 URL · 문서). 판정 FAIL/WARN/PASS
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
  --subject "reviewer(그림-b) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] reviewer(그림-b) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
