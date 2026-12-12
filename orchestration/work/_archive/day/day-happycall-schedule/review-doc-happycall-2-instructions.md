# [reviewer_doc] 해피콜 스펙 재검수 — 고침 1 (커밋 9d3110ce)

너는 **day `reviewer_doc` 워커**다. **앞 맥락이 없다.** 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더 rules · skills · tools · workflow).

검수 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec`. **범위 = `git diff 39622ae2 9d3110ce -- products/day/`** (1차 검수 뒤 고친 것만). 읽기 전용.

## 기준
- 1차 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-happycall-1-report.md`(F1 · W1~W11 · 고칠 문장 제안)
- 코디 처분 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/spec-happycall-fix-1-instructions.md`(리포트와 다르면 이게 우선 · W6 ⓐ · W7 013 도 고침 · W8 일괄 판정 없음)
- 결정 정본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2 [해피콜] · [공통] 행
- 코드(읽기 전용): `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` — 특히 `services/ext_sync.py:608-648`(save/stage) · `write_confirm.py:127` · `write_stage.py` · `sync_schedules.py:381-391`

## 무엇을 보나
1. F1 · W1~W11 · 30-work 014 `proposed` 가 처분대로 반영됐나(항목별 있음 · 어긋남 · 빠짐).
2. 고치며 새로 생긴 어긋남 — 특히 `save_visit_snapshot`(자체 commit)으로 바꾼 뒤 「리마인드 판정이 `apply_schedules` 안 같은 transaction」 · 열린 쓰기 확인(`schedule_signal_confirm`)과 겹칠 때 순서 · 013 고침 2 가 013 다른 문장과 맞는지.
3. lint `--strict` products/day/ ERROR 0.

## 산출물
리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-happycall-2-report.md` · 판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 근거 + 고칠 문장.

## 하지 말 것
파일 수정 · 커밋 · push 금지. 결정 다시 논의 금지.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_9514a86d-babb-4b52-a21e-5984bffdfc59 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
