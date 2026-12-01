
# [reviewer_doc] SPEC 개정 검수 1 — dev 피드백 18건(006 ⑰ · 007 고침 10 · 000 ⑥ · 002 ㉝ · 003 · 008)

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec` — **read-only.** planner 의 미커밋 변경(`git diff` vs `b24430dd`)이 검수 대상이다. 고치지 마라.

**너는 앞 맥락이 없다.**

## 1. 기준 (SoT)

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/_RESUME.md` §2 — 피드백 1 ~ 19(12 제외) · 결정 표 · 코디 기본값 행
- 같은 폴더 `research-1-report.md`(§3 정할 것 · 코디 기본값 열) · `be-probe-1-report.md`(KOS 실물) · `planner-1-report.md`(planner 가 무엇을 어디 고쳤다고 말하는지)
- 앞 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-24-reservation-detail/reservation-detail-decisions.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-23-reservation/reservation-board-decisions.md`
- 코드(읽기만 · 「지금 동작」 대조용): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`(`7ed17b67`)

## 2. 볼 것

1. **빠짐** — 피드백 1 ~ 19(12 제외) 하나하나가 SPEC 규칙 · 케이스로 들어갔나. research-1 「닿는 표면 전수」(웹 · 앱 · /agency · ext)가 SPEC 에서 빠진 곳이 없나.
2. **발명** — 결정 · 기본값 · 리포트 근거 없는 정책 · 화면 문구 · KOS 경로 · 키. 공개(open) KOS 경로 새로 둠.
3. **뒤집기 이력** — R41 · R46 ~ R48 · D52 · D41 · B29 · OQ-D46 ③ · OQ-D20 · OQ-D51 · OQ-D52 를 뒤집거나 닫은 곳에 이력 · 근거가 있나. 같은 사실을 다른 문서가 옛말로 남겨 서로 어긋나지 않나(006 ↔ 003 ↔ 008 30분 · 007 ↔ 000 ↔ 003 JSON 이름).
4. **KOS 순서 제약** — 8 「먼저 넘김」 규칙이 be-probe 8-R1 의 두 쌍(시술 작업 → `PROCEDURE_WAITING` · 작업 → 방 지정)을 지키나. 실패 되돌림 · [다시 시도] 규칙이 기존 outbox 규칙과 맞나.
5. **OQ** — 남긴 OQ 가 정말 사용자 글자 · 결정이 필요한 것뿐인가(기본값으로 닫을 수 있는 걸 열어 두지 않았나 · 반대로 근거 없이 닫지 않았나).
6. 12(여권 국적)가 들어가지 않았나 · WORK · Delivery 를 쓰지 않았나.

## 3. 검증 · 리포트

```
SPEC·WORK 를 DEC·baseline 에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/review-doc-1-report.md` — 판정 · 지적 표(심각도 · 파일:줄 · 근거 · 고칠 방향) · OQ 분류 표(사용자 몫 / 기본값으로 닫을 것) · lint 결과.
- allowed_paths: 위 리포트 1개만 생성. 다른 파일 수정 · 생성 금지.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3449d8b5-d098-4bc3-9004-d939faef4448 --from term_60fff35a-d762-4048-a0f6-62afbdf58cc5 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
