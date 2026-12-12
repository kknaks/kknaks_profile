# [reviewer] 코드 재검수 — 고침 4(백엔드) · 고침 1(프론트)

너는 **day `reviewer` 워커**다. **앞 맥락이 없다.** 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더) · 코드 레포 `AGENTS.md`.

검수 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule`(미커밋 · base `e10ee459`). **읽기 전용.**

## 기준
- 1차 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-1-report.md`(F1 · W1~W17)
- 코디 처분: 같은 폴더 `be-fix-4-instructions.md` · `fe-fix-1-instructions.md`(리포트 권장과 다르면 처분이 우선 · W6 · W10 · W16 은 처분 없음)
- 워커 보고: `be-fix-4-report.md` · `fe-fix-1-report.md`
- SPEC(읽기만) `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/spec-013-staff-schedule.md` · `spec-014-happycall.md`

## 볼 것
1. F1 · 처분 항목이 처분대로 됐나(있음 · 어긋남 · 빠짐) — 특히 F1 가림이 상세 JSON · 템플릿 둘 다 · W2 입구 ③ 「바뀐 방문만」이 재생 앞/뒤 훅으로 맞게 · W17 배선 시험이 배선을 빼면 실제로 깨지나(한 줄 지워 보는 생각 실험으로 판단 · 코드 수정 금지).
2. 고치며 새로 생긴 문제 — 공용 `reservations_parts.inhouse_card` 변경이 원내 현황 · 예약 현황 출력을 바꾸지 않나 · 형식 검증 영수증에 묶인 파일 무변경(`.agents/skills/verify-day-chart/specs/source-map.json` 대조).
3. 「직원이 실물에서 만날 자리」 갱신(QA 가 볼 것).

## 산출물
리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-2-report.md` · 판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 근거. 시험 실행은 `scripts/test.sh --workers 1 <파일>` 직렬만(코디가 전체 check 를 동시에 돌릴 수 있음 — 무거운 전체 실행 금지).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_2e4b7578-0dbd-46e5-aa1d-d8ee087c2d45 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
