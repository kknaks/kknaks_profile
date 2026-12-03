
# [reviewer_doc] SPEC-001 검수

너는 **skin-textbook `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

- 검수 대상: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md`
- 기준: 같은 폴더 `_RESUME.md` §2 결정 · `baseline-toc.md` · `textbook-v1-write-brief.md` §6(SPEC 이 담아야 할 절)

## 2. 배경 / 무엇을 보나

**재검수(3 회차 · 좁게)**: 2 회차 리포트 `review-spec-001-r2.md` 의 F01 · F02 · W01 · W03 이 고쳐졌는지와 W02(순서 WARN 제거)만 확인하고, 고친 곳 주변 회귀만 본다. 전체를 다시 훑지 마라. 이 아래 문단은 2 회차 배경이다 — : 1 회차 리포트 `review-spec-001.md` 의 F01~F05 · W01~W04 가 고쳐졌는지 먼저 확인하고, 고치면서 새로 생긴 문제를 본다. 표기(칸 제목 · 각주 · 고정 표기)는 이미 장 집필이 시작돼 바꾸지 않기로 했다 — 표기 변경 요구는 FAIL 이 아니라 WARN 으로. §11 #16 · #17 은 _RESUME §2 「K1 · 항 배정」 행으로 닫혔다(SPEC 반영 중).

SPEC-001 은 장 15 개를 병렬로 쓰는 집필 워커 · 빌드 워커 · 장 검수 워커가 함께 쓰는 규격이다. 규격이 모호하면 장마다 모양이 갈린다.

## 3. 계약

해당 없음.

## 4. 먼저 읽을 핵심 파일

- 위 세 문서.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 브리프가 지정한 리뷰 리포트 파일 1개만 생성)`

## 6. 구현 단계

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/review-spec-001-r3.md` 1 개.

볼 것:
1. 결정 대조 — SPEC 의 규칙마다 _RESUME §2 · baseline 근거가 있는가. 근거 없이 새로 만든 정책 · 결정과 어긋나는 규칙.
2. 완결성 — write-brief §6 의 11 절이 다 있는가. 8 칸 이름이 결정과 글자까지 같은가.
3. 기계 검사 가능성 — §8 규칙이 정규식 · 문자열 수준으로 구현 가능한가. 오탐(예: 표 · 코드 · URL 안의 `?`) · 미탐 자리.
4. 병렬 일관성 — 두 집필 워커가 같은 SPEC 을 읽고 다르게 쓸 수 있는 모호한 곳.
5. SPEC 자체의 어투 — 개조식 · 평서 · 의문문 0.
6. 예시에 실제 시술 사실(출처 없는)이 들어갔는가.

각 지적: `파일:줄` · 무엇 · 근거 · 고칠 방향. 판정 FAIL(결정 위반 · 구현 불가 · 빠진 절) / WARN / PASS.

## 7. 범위 제약 — 하지 말 것

- 어떤 파일도 고치지 마라. 리포트 1 개만 만든다.

## 8. 검증

```
SPEC 을 _RESUME 결정 · baseline-toc.md 에 대조. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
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
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)


