# [reviewer] 재재검수 — 커밋 64c2f0b9 (재검수 N1 · N2 · N3 · N4 반영 확인)

너는 **day `reviewer` 워커**다. **앞 맥락 없음.** 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더) · 코드 레포 `AGENTS.md`.

대상 = 커밋 `64c2f0b9`(부모 `a06b9143`) — `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket diff a06b9143 64c2f0b9` · `git show 64c2f0b9:<path>` 로만 읽어라(워크트리에서 코디 로컬 스택 · 측정이 돈다 — 파일 · 프로세스 건드리지 말고 시험 실행 금지. 코디가 check.sh 전체 통과 확인: 4155 passed).

- 앞 판정: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-report-3b.md` N1~N4 · 수정 지시 `backend-instructions-12.md`.
- 판정: N1 · N2 · N3 · N4(+R1) 각각 고쳐졌나 · 새로 생긴 문제 · 종합 PASS/WARN/FAIL. **범위는 이 커밋 diff 만** — 짧게.
- 리포트: 같은 폴더 `review-report-3c.md`.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_3aef56b5-0af8-42d1-8160-33dcc5bcef1b \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료(코드3 재재검수): <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
