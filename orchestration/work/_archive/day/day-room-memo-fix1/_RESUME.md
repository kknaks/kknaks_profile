
# 재개 노트 — day-room-memo-fix1 (day)

**지금**: **prod 배포 끝(2026-12-11 · `095fb54a` = b5e78b7c + 배포 스크립트 mergepoint 수정 · prod DB 0049 · #366 제외)** · #365 닫음(stg 직접 fast-forward) · dev 에 #367 일반 머지(`1a3741e8`).
**다음**: 마감(PR #990 머지 · Delivery v2 재결속 · archive · 회고 · 개념). 회고에 넣을 것 = migrate-prod `(mergepoint)` 멈춤 · PR 없이 stg push 한 절차 실수.

세팅: `scripts/new-work.sh day day-room-memo-fix1` · 설정 SSOT `config/projects/day.json`
코디handle: `term_5516afc8-a2f1-446e-afc0-14af2c1f8c94`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `spec`: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec` (branch `kknaksss/day-room-memo-fix1-spec`, base `origin/main` `e8feca22` → draft PR `main` · 머지 X)
- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (branch `kknaksss/day-room-memo-fix1`, base `origin/dev` → PR `dev`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] researcher — research-1 완료(`research-1-report.md`)
- [~] A 규칙: planner(spec → Issue → 자동 승인 · 머지는 나중에 한 번에 — 사용자) → reviewer_doc → backend 발주(hold 걷어내기 · `outbox_wake.note` 남김 · 기본값 Q-C 상담 단계 만들기 그대로 · Q-D 데이터 정리 없음 · Q-E `_enqueue` 남김)
- [~] B 모달: designer 시안(로컬 HTML · fix3 방식 · `design/review.html` → 코디가 아티팩트)(예약 정보 2열 · 예약메모 칸 키움 · 건강정보 아래 직원 메모 · 기본값 웹만 · 권한 API 그대로 · 중요 또는 3개) — 시안 보며 Q-J 공용 부품 · 특이사항(KOS 고객 메모) 위치
- [ ] 조사 보고 → 사용자와 정할 것 → backend 발주(be 브리프는 아직 스켈레톤) → reviewer → 로컬 e2e → dev PR · 배포
- [!] 코디 워크트리 = `kknaks_profile/hot-fix`(브랜치 `kknaksss/hot-fix`)

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-10 | **방 배정 = 12-05 day-room-hold-stg 이전 원래 안**: 시술 대기·진행 진입 = 「방 배정」 완료 + 시술 작업으로 방 이동(갈래 하나) · 시술 완료 뒤 「방 배정」 안 만듦(ⓐ [종료] 이어 쓰기 · ⓑ 동기화 만들기 걷어냄) · 만드는 곳 = [점유 이동] 하나 · 귀가 대기 = 남은 것 완료(규칙 17) | 사용자 「방배정 자동완료처리 · 시술 완료 이후 방배정 생성 안되기 · 점유이동 일때만 임시방생성」 |
| 2026-12-10 | ~~귀가 대기 = 점유 아님~~(12-05) → ~~**귀가 대기도 DAY 점유**(`ROOM_TAKEN_STEPS` 에 `PROCEDURE_DONE` 되돌림 · 예약 상세 「사용 중」도). KOS 빈 방 표시는 감수~~ **같은 날 취소** — 귀가 대기는 명시적으로 누르고, 누르면 원내 현황 방 설정 매핑(`room_seating.py:58~64` customer_scope)으로 「접수/귀가」 방에 간다 → 점유 판정 `ROOM_TAKEN_STEPS` · 원내 현황 **그대로 둔다**(Q-A · Q-B 소멸). 누르기 전 = 시술 진행 = 카드 방 점유 | 사용자 「귀가 대기 명시적으로 눌러야 · 누르면 접수/귀가로 · 방설정에서 매핑」 |
| 2026-12-10 | KOS 는 시술 전부 완료 때 귀가 대기로 자동 안 바뀜(qa-1 OQ-122) — 사람이 수동으로 누름 | 사용자 확인 · day-room-hold-stg qa-1 |
| 2026-12-10 | **예약 모달 「건강정보」 아래 직원 메모**(고객 정보 쪽 직원 메모 블록 · 바로 추가) — 같은 slug | 사용자 스크린샷 `shot-reservation-modal.png` · `shot-staff-memo.png` |
| 2026-12-10 | **A 순서 = 스펙 먼저 → Delivery Issue → 승인 자동 적용 → 코드**(spec PR 머지는 나중에 한 번에) · **B = 시안(기존 ↔ 바뀐 것 아티팩트 · fix3 꼴) 먼저** · 예약 정보 2열 · 예약메모 칸 키움 · KOS 반영 대기 중에도 메모 가능 · 메모 = DAY 만(KOS 안 감) | 사용자 「핫픽스는 스펙부터 발주해서 이슈 생성하고 자동 승인(머지는 나중에 한번에) 코드 구현 · 예약 모달은 디자인 작업 해서 변경 전 · 후 아티팩트」 |
| 2026-12-10 | 코디: 배포 순간 큐의 `auto_hold` 행 = 코드 처리 없이 **배포 전 dev 큐 확인** · [점유 이동] = 규칙 28 ① 그대로(원래 방에 둠) · reviewer_doc 와 backend 병렬(핫픽스 속도 · 승인 자동 위임) | planner 미결 2 · 3 |
| 2026-12-10 | **KOS 특이사항이 DAY 에 안 뜨는 버그 = B 범위**(띄우는 것까지 우리 일) → fix 조사 먼저 | 사용자 「띄우는 것까지가 우리 일이겠네」 · 스크린샷 `shot-kos-customer-notes.png` · `shot-day-modal-no-notes.png` |
| 2026-12-10 | **시안 v2 승인** · 특이사항 = (가) 건강정보 아래 줄 그대로 · 메모 부품 = 고객 차트와 공용 · **B 순서 = 스펙 지금(같은 PR #990 · Delivery 는 B 용 따로) → B 코드는 A dev 배포 뒤 같은 브랜치에서** | 사용자 「시안 승인 · 스펙 먼저 · 핫픽스 끝나면 코드」 · 「추천대로」 |
| 2026-12-10 | **특이사항 = fix 후보 A+B**(원천 = KOS 고객 상세 `memo` · 1시간 KOS 키 보충 회차 · 일정 사본은 안 씀) · C(모달 열 때 바로 읽기) 안 함 · prod 백필 안 함(1시간 회차가 채움 · 사용자 12-11) · OQ-D105 = ⋮ 숨김(고객 차트와 같게) | 사용자 「1시간에 가져오자」 · `fix-1-report.md` |
| 2026-12-10 | ~~A dev 먼저 배포 → B 코드~~ → **A+B 한 번에 dev 로**: A 커밋(로컬 check 통과 뒤) 위에서 B 코드 바로 · 같은 브랜치 · dev PR 하나 · 배포 한 번 · e2e 한 번 | 사용자 「예약 모달까지 하고 같이 나갈 건데」 |
| 2026-12-10 | 특이사항 1시간 회차 범위 = 오늘 방문 고객 + **오늘 일정(예약 포함) 고객** 고객 상세 읽기 · 내일 이후는 그날 · C 안 함 | review-doc-2 F1 · 사용자 「추천으로」 |
| 2026-12-10 | **전체 검사(check.sh)는 A+B 끝나고 PR 전에 한 번만** — 지금은 2b 의 devtools 시험만 | 사용자 「b까지 다 구현하고 나가야」 · 메모리 「검증은 단계마다 부분 · 전체는 마지막」 |
| 2026-12-10 | e2e = dev 배포 뒤 dev 에서(사용자 이의 없음 · 「해도 돼?」에 코디 답) | 대화 |
| 2026-12-10 | **dev → stg PR 만(#365) · 이 묶음(#360 · #363 · #364)이 prod 로 나간다** | 사용자 「stg 에 올리자 pr 만 · 여기까지 prod 로」 |
| 2026-12-10 | QA = 리포트만 · 수정 금지 · 데모 지점 로그인 막히면 가장 오래된 세션 로그아웃 | 사용자 |
| 2026-12-10 | 배포 = dev 만 · 통째 revert 아님(#329 에 stg 워크플로 섞임 · 뒤 변경 겹침) → dev 위에서 다시 씀 | 사용자 「dev 에서 픽스」 · 「다시 작성」 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher | `term_f1732b32-bc3b-4a63-9fa4-011585c943fd` | `task_3d4954808d82` | `ctx_2862ae7939fd` | `day-room-memo-fix1-research-brief.md` | 완료 |
| planner | `term_29fdb438-96cb-45e5-a3b6-0edcca89555d` | `task_1c8522f6b515` | `ctx_19301c63d139` | `day-room-memo-fix1-spec-brief.md` | A 완료(`planner-1-report.md`) · 고침 1 `20a0a815` · **B-1 진행**(`planner-b-1-instructions.md` · Delivery 는 fix 결과 뒤) |
| backend | `term_875ce00d-fb69-4b22-bfcc-dd89acc055d2` | `task_a09ec81365b9` | `ctx_0c9b814cb53d` | `day-room-memo-fix1-be-brief.md` | 2 · 2b 완료(시험 추가 · 정형 검증 source-map) · **A 커밋 `34da6cb4`** · 3차(B) 완료(`be-3-report.md` · emr 690 · devtools 245 · staff_memo 최상위 · A/A2/B · 정형 검증 source_commit 34da6cb4 overlay mapper_kos_keys) · 1차 완료(`be-1-report.md` · board 701 passed) · 코디 검증: no_create+auto 29 passed · R3 grep 0 · 점유 diff 0 · note 남음 |
| reviewer | `term_4e1e5fe2-52aa-41c8-bd4b-3b4d2ee7b28a` | `task_143ea4560ef6` | `ctx_bb98f626e567` | `day-room-memo-fix1-review-brief.md` | 2차(B) WARN 3(`review-2-report.md` · W1 JS 실물 0 → dev e2e · W2 단건 읽기 시간 실측 → dev · W3 get-visitors memo → fix-2) · 1차 완료 WARN 3(`review-1-report.md`) — W1 → be-2(시험 추가) · W2 = 배포 전 dev 큐 hold 행 0 확인(pending·sent·unknown · prod 때도) · W3 로그 키 = 기록 |
| reviewer_doc | `term_ad6dc454-e953-43d4-a993-c11c6862f3a0` | `task_18aacabb6c82` | `ctx_7164fd228ce0` | `day-room-memo-fix1-review-doc-brief.md` | 완료 WARN 4(`review-doc-1-report.md`) — W1·W2 planner 고침 1 `20a0a815` push(재검수 생략 · 문구 한정만) · W3 = #990 머지 뒤 #361 v2 재결속 · W4 = R3 그대로 · 배포 전 dev 큐 확인 |
| designer | `term_24d07807-d42e-4c9a-8396-243b0456f62d` | `task_e147e796b908` | `ctx_48ce8e224094` | `day-room-memo-fix1-design-brief.md` | 고침 1 완료(`design-2-report.md` · 아티팩트 v2 · 동행 맨 아래 · M8) · 특이사항 (가)/(나) 사용자 답 대기 |
| frontend | `term_b8ab85ee-095d-465a-8f22-790236c872b8` | `task_21f3577c8e9c` | `ctx_13af4b679a6a` | `day-room-memo-fix1-fe-brief.md` | 1 · 2차 완료(`fe-1-report.md` · `fe-2-report.md` · OQ-D104 = 메모 칸 열림 동안 다시 그리기 미룸) |
| qa | `term_44a29f56-d7e4-4591-85c1-82f546015cfd` | `task_d8ccb5cdccf7` | `ctx_164e0dbed3a8` | `day-room-memo-fix1-qa-brief.md` | 완료(`qa-1-report.md` · `qa-shots/`) |
| fix | `term_36eadb4b-a87b-4a14-9e99-eb92bc08658c` | `task_7a3430a4c4da` | `ctx_864c8abc4560` | `day-room-memo-fix1-fix-brief.md` | 완료(`fix-1-report.md`) — 원인 확인: DAY 는 일정 `visitor.memo`(일정별 사본 · 고객 상세 수정 안 따라감)만 읽음 · 1시간 KOS 키 보충(`get-visitors`)은 `memo` 를 버림 · 후보 A+B(+C) · 사용자 답 대기(반영 지연 1시간 OK?) |

Run = `run_20cc83c7cd81`

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: mediness #990(draft · 머지 X · 커밋 `42d81f0e` · `a4adff5d`) · Delivery CENTURION_DAY#361(`delivery-plan:approved`)
- code PR: CENTURION_DAY #364(dev 머지 `b5e78b7c`) · **#365 dev → stg(열림 · 머지 안 함)**
- 리포트: `research-1-report.md` · `planner-1-report.md` · `design-1-report.md`
- 시안 아티팩트: https://claude.ai/artifact/XcQqZM55WLiUMYscwnCAc6 (`design/review.html` v1 · M1~M7b 지금|바뀐 것)
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-10` slug 세팅(code base origin/dev `7d00fdd5`) · researcher 조사 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
