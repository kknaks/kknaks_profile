# [reviewer] 코드 검수 3 재검수 — 검수 3 FAIL 2 · WARN 반영 확인

너는 **day `reviewer` 워커**다. **앞 맥락 없음.** 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더) · 코드 레포 `AGENTS.md`.

대상 = **커밋 `cce5e868`**(부모 `bca8fdd1`) — 레포 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket`. ⚠ 코디가 같은 워크트리에서 rebase 를 병행한다 — **워크트리 파일을 읽지 말고 `git show cce5e868:<path>` · `git diff bca8fdd1 cce5e868` 로만 읽어라.** 시험 실행 금지(워커가 전체 4022 passed 보고 · 코디가 rebase 뒤 전체 검사).

## SSOT
- 앞 검수: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-report-3.md`(FAIL F1 · F2 · WARN W1~W8)
- 수정 지시: 같은 폴더 `backend-instructions-11.md` · 워커 보고 `be-report-2.md` 「추가 지시 11」(W1 · W5 는 정형 검증 원천 `emr/outbox_delivery.py` 를 피해 다른 자리에서 고침 — 코디 승인)
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec/products/day/20-spec/spec-000-data-model.md` ⑭(고침 1) · ⑮

## 판정
1. F1 · F2 · W1 · W2 · W3 · W5 · W7 · W8 각각 고쳐졌나(파일:줄 · 시험이 회귀를 잡는가 — 코드 읽기로).
2. 고치면서 새로 생긴 문제(특히 W1 「5초 안 새로 받은 토큰 재사용」이 진짜 만료·거절 토큰을 재사용하는 길 · W3 짧은 병원 잠금 transaction 순서 · F1 스냅샷 전체 담당자 판정의 정확성).
3. 종합 PASS/WARN/FAIL. 리포트 `review-report-3b.md`(같은 폴더).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_b9b444dc-706a-49c4-a71a-b7937e16eaef \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료(코드3 재검수): <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
