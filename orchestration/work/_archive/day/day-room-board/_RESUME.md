
# 재개 노트 — day-room-board (day)

**지금**: 마감 — #292 dev d03baacb 배포 성공(dev 컨테이너 revision d03baacb · worker ERROR 0) · #967 main ae8cec61 · Delivery v2 재승인(사용자) → planner close-1 apply · 마감 PR → 회고 · 개념 씀 → archive-work.sh → 마감 PR · prod 는 사용자 지시 때
**다음**: planner done → reviewer_doc 같은 턴 발주 → PASS → 스펙 PR(머지 금지) → Delivery → 코드(be·fe·mobile) → reviewer → 로컬 실물 → dev

세팅: `scripts/new-work.sh day day-room-board` · 설정 SSOT `config/projects/day.json`
코디handle: `term_968eb194-bdff-4189-b9a1-1b5c41fdabae`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `spec`: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-board-spec` (branch `kknaksss/day-room-board-spec`, base `origin/main` → PR `main`)
- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` (branch `kknaksss/day-room-board`, base `origin/dev` → PR `dev`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] planner r1 — SPEC-002 ㉚(규칙 40 · 41 · U-17 · 충돌 X1~X16 · OQ-99~108) · SPEC-003 ㉑
- [x] reviewer_doc r1 FAIL — `review-doc-r1-report.md`
- [x] planner r2 — `spec-r2-report.md` (X18 예약 상세 관리실 목록도 맞춤 — 결정 4 범위로 받음)
- [x] reviewer_doc r2 FAIL — `review-doc-r2-report.md`(r1 전부 닫힘)
- [x] planner r3 — `spec-r3-report.md`
- [x] reviewer_doc r3 PASS — `review-doc-r3-report.md`
- [x] 스펙 PR mediness#967 (9154e771) — 머지 안 함
- [x] Delivery 1 — #289 · #290 · #291 · PR #967 head a42b5546 · 승인 receipt 적용(사용자 승인 · reviewer kknaksss)
- [x] mobile #291 — `mobile-impl-r1-report.md` (analyze 0 · test +428 / -1 무관 base 부터 board_messages_contract · build ios OK · A4 iPad 실물 pending)
- [x] backend #289 — `backend-impl-r1-report.md` (2962 passed · A9 실물 pending · 웹 컨텍스트 `snapshot.roomView`)
- [x] frontend #290 — `frontend-impl-r1-report.md` (조작 뒤 방 칸 다시 받기 day.js · test_screen_copy.py 2줄(allowed 밖) · kit sort)
- [x] reviewer(code) r1 FAIL — `review-code-r1-report.md`
- [x] fix-1 — be · fe · app 완료 · planner sync-1 PR #967 d80a958e
- [x] reviewer(code) r2 FAIL — `review-code-r2-report.md`
- [x] fix-2 — be · fe 완료
- [x] reviewer(code) r3 WARN — `review-code-r3-report.md`
- [x] be fix-3(P1~P6) — 고친 시험 81 passed
- [x] e2e-1 — `e2e-1-report.md`(B1 KOS 400 담당자 없는 방 배정 완료)
- [x] fix-4 be B1(1411 passed · static 0) · app U1 · planner sync-2(PR #967 18ed759d)
- [x] fe fix-4 U1 · U2(재현 안 됨 → #day-toasts 맨 글자 지움)
- [x] reviewer code r4 WARN — `review-code-r4-report.md` · 결정 `fix-1-decisions.md` 「r4 결정」
- [x] fix-5 be(W1ⓐ · L1 L2 L6 · 1414 passed) · fe(L4 L5) · planner sync-3(PR #967 fab947be)
- [~] 사용자 E2E · 고객 시연(`e2e-2-checklist.md`)
- [x] fix-6 be(코드만) · planner sync-4(PR #967 edb0951f · X20)
- [ ] 시연 뒤: KOS 담당자 = 누른 직원(규칙 25 개정 · planner → backend · §2) 
- [ ] 나중(사용자): fix-6 시험 · reviewer · [복귀하기] 오판 — KOS 에서 시술만 옮겨도 완료된 「방 배정」이 점유로 잡힘(추천: 완료된 방 배정은 점유 아님 · DAY 점유 이동이 만든 방 배정은 자동 완료 안 함) 사용자 결정 대기
- [ ] 스택 재시작 → e2e 1 · 3 다시(새 sequence 필요 — 오늘 failed 건너뜀) · OQ-110 ⓔ 닫기
- [!] 로컬 스택 11240 떠 있음(마감 때 stop · 볼륨) · DEMO 시드 4건 남김(박선호 · 서서연 · 정재원 · 신하윤 · 11:30)
- [ ] 코디 화면: 웹 방별 순 ①~④ 스크린샷 · iPad 시뮬레이터
- [ ] 코드 PR → dev · 배포
- [?] 앱 기존 실패 board_messages_contract_test(base 부터) — 사용자에게 같이 고칠지 물음 · 답 없음
- [ ] planner r2 = 검수 r1 지적 + 사용자 결정(OQ-99 · 105 ⓐⓑ · 51 · 108 → SPEC-001 · 002 · 003 · 007) 한 브리프로
- [ ] reviewer_doc 검수(PASS 까지)
- [ ] 스펙 PR(머지 금지) → Delivery(baseline = origin/main ready + review_surface · target_delta 첫 줄 「계약 원천 = 스펙 PR #N 브랜치 sha · main 판은 개정 전 · 머지 뒤 같은 key · contract_version 2 재결속」) · 승인 receipt 는 사용자
- [ ] 코드 be · fe · mobile → reviewer(작은 지적도 전부 고침)
- [ ] 로컬 스택(11140 아닌 다른 포트 · day-kos-call-notify 스택 건드리지 말 것) + KOS DEMO 실물 → dev PR · 배포 · prod 는 사용자 지시 때
- [!] 방 옮기기 · 점유 이동 충돌 검토 결과가 「② 방 옮기기 막음」 기본값과 다르면 사용자 확인

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-11-25 | 원천 = `day-시술/orchestration/work/_archive/day/day-kos-call-notify/handoff-day-room-board.md` (A 방 배정 완료 · B 방별 순 · 진행 순서) | 사용자 |
| 2026-11-25 | 스펙 PR 은 코드 끝날 때까지 머지 안 함 · Delivery 는 머지 없이 발행 | 사용자 「이슈 발행 할때 머지 안하고」 |
| 2026-11-25 | 충돌 검토(방 옮기기 · 점유 이동 · 복귀하기 · hold) 표를 스펙에 | 사용자 |
| 2026-11-25 | 코드 검수 지적은 크기 상관없이 전부 고침 | 사용자 |
| 2026-11-25 | OQ-99: 「방 배정」 자동 완료 KOS 쓰기 = 병원 시스템 계정 토큰(SPEC-001 규칙 4 예외 개정 · 데모 실물 1회) | 사용자 |
| 2026-11-25 | OQ-105 ⓐ · OQ-51 닫음: 상담 대기 · 상담 진행 방문의 방도 방 옮기기 목록 「배정됨」(`ROOM_TAKEN_STEPS` 에 더함) | 사용자 「방배정이 되어있는데 방이 사용중이 아니라고?」 → 「배정됨으로 셈」 |
| 2026-11-25 | OQ-105 ⓑ: 점유 이동으로 잡아 둔 방 칸 = 「{옮겨 간 방 이름} 시술 중에서 이동 진행중입니다」(사용자 글자 그대로) · 빈 방 아님 | 사용자 「000 시술 중에서 이동 진행중입니다」 · 000 = 옮겨 간 방 이름 |
| 2026-11-26 | Delivery v2 재승인(plan_digest 바뀜 — 늘어난 범위 · v1 A5 반대) · receipt reviewer kknaksss | 사용자 「v2 세 개 승인」 |
| 2026-11-26 | **점유 = 열린 「방 배정」(KOS · DAY 같은 기준)** · 자동 완료 = 카드 방(고객 지금 방)과 같은 방의 「방 배정」만(방 없으면 방이 들어와 같아질 때) · 다른 방 「방 배정」은 열어 둠(점유) · 방 없는 시술에 카드 방 넣기는 **회차마다** · DAY 가 점유를 추측해 만들지 않음 · [귀가 대기]는 남은 것 전부 완료 그대로 — E2E 3차 2 · 3 · 4 한 규칙 | 사용자 「응 고쳐줘」(박선호 · 오소율 · 시연고객06) |
| 2026-11-26 | 시술 대기 뒤 새로 넣은 「방 배정」도 자동 완료 = 그대로(수정 안 함) | 사용자 「어차피 들어오니가」 |
| 2026-11-26 | KOS 에서 방 옮기는 경우는 사용자가 HAR 여러 케이스를 줌 → 그걸로 [복귀하기] 오판 규칙 정함(추측 금지) | 사용자 「kos에서 방을 옮기는 경우는 내가 har 을 여러 케이스를 줄게」 |
| 2026-11-26 | [복귀하기] 오판(완료된 「방 배정」이 점유로 잡힘)은 지금 안 고침 — 할 것 끝낸 뒤 e2e 에서 다시 재현 · 확인 | 사용자 「테스트 하면서 생긴 오류 같아서 … e2e 하면서 확인해보자」 |
| 2026-11-26 | KOS 담당자(`change-tasks-assignees`) = **누른 직원(로그인)의 KOS id** — 의사 호출 · 재호출 · 바로 시작 · [귀가 대기] · KOS id 없으면 시스템 계정 · 집도의는 지금 그대로(수락 원장 / 바로 시작 규칙 34) · 「방 배정」 자동 완료만 시스템 계정 · 규칙 25(cc D-24 · 시스템 계정) 개정 · 이번 작업에 넣음 · 시연 뒤 착수(스펙 → 코드 → 검수) | 사용자 「로그인 기반으로 해도 되는거 아닐까」 · 「응 그래야 이벤트 로그도 잘 남지」 |
| 2026-11-26 | 급함(고객 시연) — fix-6 은 코드만 · 시험 · 검수는 나중 | 사용자 「테스트도 하지말고 일단 나중에 할거야」 |
| 2026-11-26 | 「방 배정」 자동 완료 때 그 방문의 **방 없는 시술 작업**에도 방을 넣는다 — 넣을 방 = 카드 방(visit.room_id · 평소 「방 배정」 방과 같음 · 점유 중 흔들림 막기 · 코디 ⓑ) (`change-tasks-room` · 방 있는 작업은 그대로 · 끝난 · 취소된 작업 제외) — 순서 assignees → room → complete · [귀가 대기] 경로는 안 함(시술 끝남) | 사용자 「방배정 완료하면서 시술담긴 시술도 방배정 해야하는거 아니야?」(E2E 오소율 · 시술 방 비어 있음) |
| 2026-11-26 | 코디는 수정 · 스택까지만 — 새 고객(시드)은 사용자가 넣음 · iPad 시뮬레이터는 나중 | 사용자 「새고객 넣는거는 내가」 · 「아이패드는 나중에」 |
| 2026-11-26 | E2E 는 사용자가 직접 — 코디는 스택 · 시드 · 시뮬레이터 준비 + 체크리스트 `e2e-2-checklist.md` | 사용자 「e2e는 내가 할거야」 |
| 2026-11-26 | 담당자 없는 「방 배정」 완료 = `change-tasks-assignees`(시스템 계정) → `change-tasks-complete` 순서로 쌓음(자동 완료 · [귀가 대기] 둘 다) — 선례 `board_calls.py:86` 바로 시작 · KOS 웹 HAR 순서 | 코디(e2e-1 실물 버그: KOS 400 complete NotAvailable) |
| 2026-11-26 | e2e 데이터 = seed-demo --kos-demo(연결) + seed_demo_board.py --count 4(11:30 KST · 접미어 e883 · 전부 시술 대기 · 시술 4~5) — 기존 홍길* 방문 안 건드림 | 코디(워커 질문 ⓐ) |
| 2026-11-26 | 코드 검수 r1 결정(W6 승인 · W7 D-7 배포 순서 · W8 플랫폼 머리 · L13 ③ 내용 높이 · L3 시스템 직원 없으면 안 쌓음 등) — `fix-1-decisions.md` | 코디(사용자 「작은 지적도 전부」) |
| 2026-11-25 | Delivery #289 · #290 · #291 승인 | 사용자 「세 개 모두 승인」 |
| 2026-11-25 | OQ-108: 이번에 같이 고침 — 예약 상세 「방 배정 있음」 판정 = 「취소 아님」(SPEC-007 개정 · BE) | 사용자 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| planner | `term_e4e1de3c-5140-4330-afe4-249af69ac8aa` | `task_4a88e1add2b2` | `ctx_4abc7858667c` | `day-room-board-spec-brief.md` | 완료 |
| reviewer_doc | `term_a92ed9f9-2990-48c1-b508-d5c61faecf15` | `task_4f66ed7d4723` | `ctx_b54a4deb9b9f` | `day-room-board-review-doc-brief.md` | r1 FAIL · release |
| planner r2 | `term_e4e1de3c-5140-4330-afe4-249af69ac8aa` | `task_df2c96621834` | `ctx_cdc765f50d06` | `planner-r2-instructions.md` | 완료 |
| reviewer_doc r2 | `term_a92ed9f9-2990-48c1-b508-d5c61faecf15` | `task_0ca2f08c7f6e` | `ctx_da3fd80c247b` | `review-doc-r2-instructions.md` | FAIL · release |
| planner r3 | `term_e4e1de3c-5140-4330-afe4-249af69ac8aa` | `task_2909b8c25349` | `ctx_917a53dd2680` | `planner-r3-instructions.md` | 완료 |
| reviewer_doc r3 | `term_a92ed9f9-2990-48c1-b508-d5c61faecf15` | `task_a0628a7fa0a7` | `ctx_1f38f1aa27c1` | `review-doc-r3-instructions.md` | PASS · release |
| planner delivery-1 | `term_e4e1de3c-5140-4330-afe4-249af69ac8aa` | `task_cb4a735c759c` | `ctx_2e3eeb844ab2` | `planner-delivery-1-instructions.md` | 완료 |
| backend | `term_c178ad58-6526-475a-a60f-e34697050867` | `task_98e1f352b21b` | `ctx_6d1e8a730825` | `day-room-board-be-brief.md` | 완료 |
| frontend | `term_2c4d086f-5f1f-475f-9c79-a43535699ce5` | `task_b82e56da8bba` | `ctx_01b87d38fdee` | `day-room-board-fe-brief.md` | 완료 |
| reviewer code | `term_5c19ff52-0ce3-434a-8483-da7f88629ecc` | `task_529dbd562fa7` | `ctx_9ca37c6ffaac` | `day-room-board-review-brief.md` | r1 FAIL · release |
| backend fix-1 | `term_c178ad58-6526-475a-a60f-e34697050867` | `task_2b30f4d8e085` | `ctx_786fd4f6f9ad` | `be-fix-1-instructions.md` | 완료 |
| reviewer code r2 | `term_5c19ff52-0ce3-434a-8483-da7f88629ecc` | `task_2b21eeba4bae` | `ctx_4a5eb8c1c2b7` | `review-code-2-instructions.md` | FAIL · release |
| backend fix-2 | `term_c178ad58-6526-475a-a60f-e34697050867` | `task_ffb15e2bad63` | `ctx_ce8e77dc82f1` | `be-fix-2-instructions.md` | 완료 |
| reviewer code r3 | `term_5c19ff52-0ce3-434a-8483-da7f88629ecc` | `task_ef962b869572` | `ctx_2d378a1eaa7f` | `review-code-3-instructions.md` | WARN · release |
| backend fix-3 | `term_c178ad58-6526-475a-a60f-e34697050867` | `task_2d1b19e2cdac` | `ctx_fddcd8527ec1` | `be-fix-3-instructions.md` | 완료 |
| backend e2e-1 | `term_c178ad58-6526-475a-a60f-e34697050867` | `task_afda96d3cbc3` | `ctx_483af7e678b9` | `e2e-1-instructions.md` | 발주 |
| frontend fix-2 | `term_2c4d086f-5f1f-475f-9c79-a43535699ce5` | `task_c859c3f9d9fc` | `ctx_ff00db1f8c75` | `fe-fix-2-instructions.md` | 완료 |
| frontend fix-1 | `term_2c4d086f-5f1f-475f-9c79-a43535699ce5` | `task_50d41e06fe14` | `ctx_487d87f98ba1` | `fe-fix-1-instructions.md` | 완료 |
| mobile fix-1 | `term_30d56a3b-20fd-457e-8902-1b6f9c0b088a` | `task_1f707905289d` | `ctx_5e72f2cbdeb8` | `app-fix-1-instructions.md` | 완료 |
| planner sync-1 | `term_e4e1de3c-5140-4330-afe4-249af69ac8aa` | `task_440d217b10d5` | `ctx_31c1d012e702` | `planner-sync-1-instructions.md` | 완료 · PR #967 d80a958e |
| mobile | `term_30d56a3b-20fd-457e-8902-1b6f9c0b088a` | `task_a323d251ecbf` | `ctx_a68c7d1555ec` | `day-room-board-app-brief.md` | 완료 |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: https://github.com/MediSolveAIDev/mediness/pull/967 (9154e771)
- Delivery: CENTURION_DAY#289 (BE) · #290 (웹) · #291 (앱)
- code PR: https://github.com/MediSolveAIDev/CENTURION_DAY/pull/292 (52efe8e3)
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-11-25` new-work.sh(spec b152d463 · code de0d0dab) · Run 생성 · planner r1 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
