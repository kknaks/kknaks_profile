# [reviewer_doc] 해피콜/리마인드 스펙(spec-014 + 개정) 검수

너는 **day `reviewer_doc` 워커**다. **앞 맥락이 없다.** 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

검수 대상 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec`. **검수 범위 = 커밋 `39622ae2`**: `git diff eb82f4e9 39622ae2 -- products/day/`(그 앞 `eb82f4e9` = 스케줄 스펙 · 검수 끝남). 그 뒤 미커밋 변경은 **planner 가 스케줄 스펙을 고치는 중** — 검수 밖이다(보지 마라 · 고치지 마라). planner 보고: 같은 폴더 `spec-happycall-1-report.md`. **읽기 전용.**

## 1. 기준

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2 의 **[해피콜] · [공통] 행**(취소선 = 뒤집힌 것). 여기 없는 정책이 「정한 것」으로 들어갔으면 FAIL(OQ 로 연 것은 OK).
- planner 브리프: 같은 폴더 `day-happycall-schedule-spec-happycall-brief.md` §2 1~8 · §3.
- 화면 · 동작 정본: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/HAPPYCALL.md` + 시안 `pages/manage/manage-happycall.html` · `pages/customer/happycall.html`(+ js) · 상세 사본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/code-ref/`. 화면 문구가 시안 글자 그대로인지 · 지은 문구 0.
- 조사: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/research.md` · 같은 폴더 `happycall-research.md`(dev `e10ee459`).
- 코드(읽기 전용): `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` · `git grep … e10ee459`(checkout 금지).

## 2. 무엇을 보나

1. **결정 대조 표**: [해피콜] · [공통] 결정마다 → 스펙 자리(있음 · 어긋남 · 빠짐). 특히: 리마인드도 설정 대상 선택 · 사용 중 리마인드 없으면 안 만듦 · 해피콜 귀가 대기 입구 셋 · 작업 행 FK(composition 금지) · 멱등 · 끄면/되돌리면 체크 안 된 줄 지움 · **리마인드 = `apply_schedules` 한 곳 앞뒤 비교 · 생성/날짜 변경(안 보낸 줄만)/취소 · 노쇼 · 삭제(보낸 줄 남김 · 안 보낸 줄 소프트 딜리트)** · 다른 날 옮김(사라짐 → 되살림) 때 줄이 지워졌다 다시 생기지 않음 · **미래 예약 = 소켓 이벤트 → 한 건 KOS 상세 다시 읽기 · 주기 조회 없음 · 재연결 읽기 없음** · 발송 = 직원 수동 · DAY 는 체크만 · 목록 칩 · 숨김 · 타입 필터 · 상담실장 빈 칸 「없음」.
2. **코드로 구현 가능한가**: `apply_schedules` 앞 행(`before`) 비교로 생성 · 변경 · 취소가 잡히는가 · 소켓 리스너(신호만 · `NormalizedScheduleSignalData.schedule`) → 한 건 다시 읽기 → `stage_visit_snapshot` 길이 지금 구조로 되는가 · 귀가 입구 셋(`apply_schedules` · `board_transactions._flow` · `write_stage.apply`)에 생성이 같은 transaction 으로 걸리는가 · 새 표 칸 · 유일 키가 멱등을 보장하는가.
3. **전수 grep**: products/day/ 전체에서 옛 뜻이 남은 문장 — 소켓 「신호로만 · payload 안 넣음」 · 「다른 날짜 = 열 때만」 · 귀가 · 고객 레일 탭 목록 · 관리 레일 탭 목록(spec-013 과 맞는지).
4. **spec-013 과의 맞물림**: 관리 레일 · 권한 키(OQ-HC-1 ↔ OQ-SC-1) · 개정 번호 겹침 없음.
5. **planner 가 결정 없이 정한 것** · OQ 판정(닫힌 것을 OQ 로 열었거나 정책을 OQ 없이 단정).
6. 화면 문구: 시안에 없는 글자 0.

## 3. allowed_paths

- 읽기 전용. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-happycall-1-report.md`

## 4. 하지 말 것

- 파일 수정 · 커밋 · push 금지. 결정 §2 를 다시 논의하지 마라.

## 5. 검증

```
python3 scripts/lint-pipeline.py --strict(products/day/ ERROR 0) · 지적마다 파일:줄 + 근거 + 고칠 문장 제안 · 판정 PASS / WARN / FAIL
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_29211d35-3341-4d48-97cf-a94355c66f14 \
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
