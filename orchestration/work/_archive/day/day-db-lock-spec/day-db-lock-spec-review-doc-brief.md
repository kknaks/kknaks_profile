# [reviewer_doc] 처방 확인 칸 · 동기화 쓰기 규칙 스펙 동기 검수 (CENTURION_DAY #333 · #337)

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-db-lock-spec-spec`(planner 가 미커밋 변경을 남겨 둠 — **읽기만**)

## 1. SSOT — 먼저 읽을 것

- planner 브리프 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/day-db-lock-spec-spec-brief.md` §2 (바뀐 사실 넷) · planner 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/spec-1-report.md`
- 코드 원천: CENTURION_DAY `origin/dev` 머지 `d855df18`(#337) · `b45ff96a`. 읽기는 `git -C /Users/kknaks/git/CENTURION_DAY show …` 로만(checkout 금지).
- 변경: 워크트리에서 `git diff` (products/day/)

## 2. 무엇을 보나

이번 일은 **코드에 먼저 들어간 사실을 스펙에 옮긴 동기**다. 판정 기준은 「스펙 문장 = 코드 동작」이다.

1. 칸 3개(`hospital.prescriptions_checked_at` · `visit.prescriptions_observed_at` · `visit.prescriptions_read_ok`)의 타입 · NULL 뜻 · 쓰는 때가 코드와 같은가
2. 처방 3상태 판정(늦은 시각 · 본 적 없음 · 회차에서 빠진 방문 = unavailable · 바뀔 때만 쓰기)이 코드와 같은가
3. 같은 값 안 쓰기 · `SNAPSHOT_STAMPED` 예외 · `updated_at` 뜻이 코드와 같고 §2 공통 규칙과 어긋나지 않는가
4. 잠금 순서(병원 → 순서 키 → 방문 → 행 · 300 생략 + 셈)가 코드와 같은가
5. **전수**: products/day/ 에서 `처방` · `prescription` · `updated_at` · `synced_at` · `잠금` · `advisory` 를 grep 해 옛 문장이 남아 서로 어긋나는 곳이 없나(planner 표 밖에서 찾을 것)
6. 코드에 없는 정책 · 지은 화면 문구가 없나 · F4 · F6 는 OQ 로만인가

## 5. allowed_paths

- read-only. 산출물은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-db-lock-spec/review-doc-1-report.md` 1개.

## 8. 검증

```
lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 코드 근거(파일:줄). 판정 FAIL/WARN/PASS
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
