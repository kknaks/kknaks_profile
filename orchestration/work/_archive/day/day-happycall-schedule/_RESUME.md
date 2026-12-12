
# 재개 노트 — day-happycall-schedule (day)

**지금**: 로컬 QA e2e 끝(FAIL 0) · 최종 보고함 · 코드 미커밋(워크트리) · 로컬 스택 11440 + 리스너 떠 있음 · 다음 = 사용자 확인(팀 없는 직원 원내 현황 · 팀/직급 글자 · 코드 PR 여부) → 마감 · 코드 워크트리 `CENTURION_DAY/day-happycall-schedule` · 사용자 요청 = **최종(로컬 QA e2e)까지 가서 한 번에 보고** (run `run_d761027f8af7`)
**다음**: BE 스케줄 done → FE 스케줄(S4) ∥ BE 해피콜(H1~H4) → FE 해피콜(H5) → reviewer 코드 → qa 로컬 e2e → 최종 보고(사용자는 최종만 원함)

세팅: `scripts/new-work.sh day day-happycall-schedule` · 설정 SSOT `config/projects/day.json`
코디handle: `term_47e68e3d-361b-4406-a64d-caaec7784a9c`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디 = 이 워크트리 하나(`day-스케쥴-해피콜` · 브랜치 `kknaksss/day-스케쥴-해피콜`) · slug 하나에 기능 둘 · 코드 기준 CENTURION_DAY dev `e10ee459`


## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] 해피콜 조사 완료 — `happycall-research.md`(정할 것 R-1~5 · L-1~2 · S-1~3 · U-1~4 · 워커 release)
- [x] 스케줄 조사 완료 — `schedule-research.md`(정할 것 S1~S19 · 워커 release)
- [ ] 결과는 기능별로 나눠 사용자에게(해피콜 / 스케줄 따로 · 사용자 12-11)
- [!] **마감 때**: 코드 워크트리 `deploy/local.env` · `kos-demo.env`(ignored · 정본 복사 · 포트 11440/11442/11443) 삭제 · 로컬 스택 stop · KOS 로그인 자리 `(local)` 해제
- [!] 정본: 해피콜 `reference/2026-12-03-day-design/HAPPYCALL.md` §4 · 스케줄 `STAFF-SCHEDULE.md` §8

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-11 | 해피콜 · 직원 스케줄 두 기능을 한 워크트리 · 한 slug 로 | 사용자 |
| 2026-12-11 | 구현 전 구현 가능성 조사 먼저 · 워커 2개 병렬 | 사용자 |
| 2026-12-11 | 질문 · 보고는 늘 기능별로 나눠서 | 사용자 |
| 2026-12-11 | [스케줄] S4~S16 · S19 · U-1 추천대로(빈 칸 → 종일 행으로 채워 확정 · 쉼 유형에 kind 칸 · source `schedule` + import 명령 은퇴 · 버전 테이블은 스펙 · 원내 현황 = 확정본만 읽음 · 반차 group 오전/오후 분리 · 시각·언어는 운영이 화면에서 · placePop · hospital-board.css 재사용 · 관리 레일은 스케줄이 만들고 해피콜이 탭을 붙임 · 근무표 안내 범위 밖) · 팀 = 직원 칸 · ~~12월은 1월부터만~~(12-11 뒤집음 ↓) · prod 임시 메뉴 분기 같이 걷어냄 | 사용자 「나머지 추천」 |
| 2026-12-11 | [스케줄] **12월도 띄운다** — 지금 12월 변경분을 화면에서 반영해야 함. 기존 `staff_work_day`(출근 행만)를 12월 확정 v1 로 옮기고 빈 칸 = 휴무로 채움(추천 기본값 · 사용자 다음 답에서 이의 없음) · prod 는 나중 배포 때 같은 변환 | 사용자 |
| 2026-12-11 | [스케줄] **근무 유형 = 근무 설정에 있는 유형만** 쓴다. 「직접 입력」은 설정 표 · 물감에 없음 → 안 씀. 12월 그 1칸은 변환 때 종일로 보이고 시각 스냅샷은 DB 에 남김(기본값) | 사용자 「설정에 있는 유형만」 |
| 2026-12-11 | [스케줄] 마취의사 = 비활성화 예정 → 근무표 대상 아님(비활성 직원 제외) | 사용자 |
| 2026-12-11 | [공통] 프론트는 #369 모듈 구조: JS `backend/day/js/` 새 모듈 + `names.js` 끝 한 줄 · CSS `styles/` 새 파일 + `app.css` @import 끝 한 줄 · 이름은 names.js 에서만 · 생성물(static/day.js · day.css)은 build-js.sh · build-css.sh 로 · PR 전 scripts/check.sh | 사용자 공지 |
| 2026-12-11 | [공통] 순서: 스케줄 결정 → 스펙 → 해피콜 결정 → 스펙 → 이슈 · pending baseline 승인(머지 없음) → 구현 → 로컬 e2e | 사용자 |
| 2026-12-11 | [해피콜] 리마인드 = 예약 생성 때 트리거로 줄 생성 · 예약 취소 = 트리거 종료 · 보낸(체크된) 줄은 기록으로 남김 · 보내기 전 취소면 소프트 딜리트 · 날짜 변경 = 안 보낸 줄 날짜 다시 계산 · 트리거 자리 = `apply_schedules` 한 곳(모든 입구가 모임) · 멱등 (예약, 리마인드 주기) | 사용자 · `happycall-research.md` Q2 |
| 2026-12-11 | [해피콜] 미래 예약 = **소켓 이벤트 → 그 예약 한 건 KOS 상세 다시 읽기**(payload 직접 저장 안 함 — 일부 칸 비어 옴 · 쓰기 확인과 같은 길) · **주기 미래 조회 없음 · 재연결 때 미래 읽기도 없음** · 소켓 끊긴 동안 놓친 건 사람이 그 날짜를 열 때 가져옴(기존 경로) · 오늘 예약은 지금 그대로 | 사용자 「소켓 끊어지면 수동 날짜 조회로」 |
| 2026-12-11 | [해피콜] 리마인드 대상도 **설정 그대로**(모든 시술 / 선택 진료항목 · 해피콜과 같은 모달). 사용 중인 리마인드가 없으면 아무것도 안 만듦. 선택 진료항목 판정 원천 = 예약의 희망 시술 · 미리 만든 작업(예약이 다시 반영될 때마다 다시 판정 — 나중에 붙으면 그때 생성 · 기본값) | 사용자 「설정에 리마인드 없으면 안 해도 됨」 |
| 2026-12-11 | [해피콜] 「발송」 = **직원이 수동으로 보냄** · DAY 는 체크(보낸 사람 · 시각)만 기록 · 실제 문자 · LINE 발송 기능 없음 | 사용자 |
| 2026-12-11 | [공통] 범위 끝 = **로컬 e2e 까지**. 배포 · 추가 e2e 는 사용자가 직접(코디는 배포 안 함 · 묻지도 않음) | 사용자 |
| 2026-12-11 | [스케줄] 검수 WARN 코디 기본값: 팀 없는 직원은 확정된 달 원내 현황에서 안 보임(**최종 보고에서 사용자 확인**) · 데모 근무표 seed 은퇴 안 함(로컬 e2e 변환 입력) · 팀/직급 편집 = 설정 메뉴 권한 · DAY_ADMIN = 총괄 · 총괄 칠하는 중 팀 제출 = 409 다시 읽기 | 코디 · `review-doc-schedule-1-report.md` |
| 2026-12-11 | [해피콜] HAPPYCALL §4-2 추천 채택(칩 = 이름 · 주기 · 날짜 안 온 줄 숨김 · 타입 필터 = 구분) · §4-4 상담실장 빈 칸 「없음」 · 고객 이름 = 링크 + 클릭 가로채기(시안 정적 도우미 사정) | 사용자(§4 추천 그대로 진행) · 코디 |
| 2026-12-11 | [해피콜] 검수 코디 기본값: 미래 한 건 반영 = `save_visit_snapshot`(새 고객 포함 · F1) · 404 = KOS 삭제와 같게 · 리마인드 켤 때 일괄 판정 없음(다음 반영부터 — 「한 곳」 유지) · 끄면 지우는 「앞날」 = 오늘 포함 · 다시 계산해 지난 날짜 = 그대로 두고 기한 지남 · 레일 「관리」 = 탭 하나라도 보이면 · 링크 = 보이는 첫 탭(013 같이) | 코디 · `review-doc-happycall-1-report.md` |
| 2026-12-11 | [해피콜] 재검수 N2 = ⓐ(404 지움만 `apply_schedules` 밖 예외 · 판정은 한 곳) | 코디 |
| 2026-12-11 | [스케줄] 총괄 저장 · 확정 몸통에 직원이 없는 팀 = 지금 값 그대로(같이 볼 팀 끔이 칸을 지우지 않게) | 코디 · `fe-schedule-1-report.md` 85행 |
| 2026-12-11 | [해피콜] 코드 검수 처분: 고객관리 상세 전화 = 기존 `customer.phone` 권한대로 가림(F1) · 단계 시각 없으면 해피콜 줄 안 만듦(W3 · SPEC OQ 추가 필요) · 새 예약 직후 404 = 한 번 더 · 입구 ③ = 바뀐 방문만 · 같은 transaction 유지(W6) | 코디 · `review-code-1-report.md` |
| 2026-12-11 | [스케줄] 직원 테이블에 **직급** 칸 추가(DAY 소유 · KOS 는 role 만 있음). 값 후보 팀원 · 부팀장 · 팀장 · 총괄 · 대표 — 팀장 원천(S1) · 자기 팀 권한(S3)의 바탕 | 사용자 · `schedule-research.md` Q3 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher(해피콜) | `term_1402d71c-62e8-43d5-92d2-599930135bce` | `task_fe702724a50e` | `ctx_d2df597ed482` | `day-happycall-schedule-research-happycall-brief.md` | 완료 · release |
| researcher(스케줄) | `term_8709ef81-d80a-41b8-a960-4891b6563a1f` | `task_0c709660dc1a` | `ctx_ab25a03d86f7` | `day-happycall-schedule-research-schedule-brief.md` | 완료 · release |
| planner(스케줄 스펙) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_4b4a680ef746` | `ctx_49860a6f98fb` | `day-happycall-schedule-spec-schedule-brief.md` | 완료(커밋 `eb82f4e9` · 리포트 `spec-schedule-1-report.md`) |
| reviewer_doc(스케줄) | `term_39dbd3d2-28cf-434c-802c-5c1dfab67f24` | `task_0486ab35322a` | `ctx_aafdcc96ad28` | `day-happycall-schedule-review-doc-schedule-brief.md` | 완료 WARN 14 · release · 고침 = `spec-schedule-fix-1-instructions.md`(해피콜 작성 뒤 planner 에) |
| planner(해피콜 스펙 · 같은 터미널) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_d8c363c2c6ba` | `ctx_8a855710966f` | `day-happycall-schedule-spec-happycall-brief.md` | 완료(커밋 `39622ae2` · 리포트 `spec-happycall-1-report.md`) |
| reviewer_doc(해피콜) | `term_29211d35-3341-4d48-97cf-a94355c66f14` | `task_0e961196085e` | `ctx_5e0d248b5b6a` | `day-happycall-schedule-review-doc-happycall-brief.md` | 완료 FAIL 1 · WARN 11 · release · 고침 = `spec-happycall-fix-1-instructions.md` |
| planner(스케줄 고침 1) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_65adf5b4f517` | `ctx_f86818e65dac` | `spec-schedule-fix-1-instructions.md` | 완료(커밋 `ac6d6d32`) |
| planner(해피콜 고침 1) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_b55649da2cbe` | `ctx_3f4aee739476` | `spec-happycall-fix-1-instructions.md` | 완료(커밋 `9d3110ce`) |
| reviewer_doc(해피콜 재검수) | `term_9514a86d-babb-4b52-a21e-5984bffdfc59` | `task_e559ea31df9e` | `ctx_a0eb8c3bdd86` | `review-doc-happycall-2-instructions.md` | 완료 WARN 4 · release |
| planner(해피콜 고침 2) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_a8ea7ed2f248` | `ctx_cee58797a2fe` | `spec-happycall-fix-2-instructions.md` | 완료(커밋 `3bbba519`) |
| planner(Delivery 1) | `term_b293b0e0-c661-404f-931d-44022c8df6b9` | `task_bf89da2b0a79` | `ctx_7e4f0e1887a4` | `planner-delivery-1-instructions.md` | 완료 #370 · plan 승인 receipt 적용(코디 · 위임) |
| backend(스케줄 S1~S3) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_85e980524a1d` | `ctx_a870204e4505` | `be-schedule-brief.md` | 완료(`be-schedule-1-report.md` · infra 시험 pending → 코디가 scripts/test.sh · deployment.md staff_roster 절 = 코디 확인) |
| frontend(스케줄 S4) | `term_a37f00f8-75ce-4e83-88c2-6b9e61b32964` | `task_8557bf2c6cfd` | `ctx_830b3806d5b9` | `fe-schedule-brief.md` | 완료(`fe-schedule-1-report.md`) |
| frontend(해피콜 H5 · 같은 터미널) | `term_a37f00f8-75ce-4e83-88c2-6b9e61b32964` | `task_78d4fac478f0` | `ctx_c640509d3423` | `fe-happycall-instructions.md` | 진행 |
| backend(해피콜 H1~H4 · 같은 터미널) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_4a164bb7085c` | `ctx_a7ddb7b49a7e` | `be-happycall-brief.md` | 완료(`be-happycall-1-report.md` · retain) |
| backend(고침 1 총괄 몸통 · 같은 터미널) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_dfdf67993fdd` | `ctx_57e0753a4c62` | `be-fix-1-instructions.md` | 완료(retain) |
| backend(고침 2 infra 실패 2) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_e39d2a525cc3` | `ctx_63b212647686` | `be-fix-2-instructions.md` | 완료(시험 준비 문제 둘 · 코드 변경 0) |
| frontend(해피콜 H5) | (위) | | | `fe-happycall-instructions.md` | 완료(`fe-happycall-1-report.md` · retain) |
| backend(고침 3 check 실패 9) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_e4cea13bdf46` | `ctx_cd45ef747b33` | `be-fix-3-instructions.md` | 완료(입구 ③ 자리 이동 · 영수증 재동기화 — 독립 확인 = 코드 리뷰어) |
| reviewer(코드 1) | `term_937166be-1012-4433-a852-c52c98c5f097` | `task_0fb6a50627ac` | `ctx_64f05b8c12f2` | `review-code-brief.md` | 완료 FAIL 1 · WARN 17 · 영수증 독립 확인 PASS · release |
| backend(고침 4) | `term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a` | `task_c23305defb85` | `ctx_8f0869bdf5fc` | `be-fix-4-instructions.md` | 완료(`be-fix-4-report.md`) |
| frontend(고침 1) | `term_a37f00f8-75ce-4e83-88c2-6b9e61b32964` | `task_0efe1303b020` | `ctx_ec4ac2149a1f` | `fe-fix-1-instructions.md` | 완료(`fe-fix-1-report.md`) |
| reviewer(코드 재검수 2) | `term_2e4b7578-0dbd-46e5-aa1d-d8ee087c2d45` | `task_b0647f53b1c8` | `ctx_eecd5bde65b5` | `review-code-2-instructions.md` | 완료 WARN 6 → be-fix-5 · fe-fix-2 둘 다 완료 · check.sh 전체 통과 · be-fix-6(seed 루프 버그) 완료 |
| qa(로컬 e2e 1) | `term_a65e0c7b-508c-4b7c-bc77-41f59d7647b5` | `task_8d26b24c3d5c` | `ctx_86ace7319ffe` | `qa-brief.md` + `qa-prep.md` | 완료 FAIL 0 · 확인 못 함 4(S3 팀장 화면 · S6 무권한 · H6 KOS 삭제 · H9 전화 권한 — 계정 없음) · release · 코디 스크린샷 확인(S1 · H1 · H7 · H8 시안과 맞음 · H1 모달 기기 칸 글자 세로 꺾임 1) |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: https://github.com/MediSolveAIDev/mediness/pull/993 (`3bbba519` · 머지 안 함 · pending baseline)
- code PR: <링크>
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-11` main #195 로 ff · 조사 워커 2명 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.


## 12-12 사용자 확인
- 스케줄 1~3(팀 밖 직원 원내 현황 빠짐 · 팀/직급 글자 · 물감 재클릭 해제) = **의도대로**. 고칠 것 없음.
- 해피콜 설정 모달 「기기」 칸 꺾임만 고침 → fe-fix-3(task_f4724beefbeb · ctx_b8e207cfc21e · frontend term_a37f00f8) 발주.
- 코드 PR 여부는 아직 답 없음.
- 총괄원장 처음 직급 = **총괄**(사용자 12-12 · OQ-SC-21 닫힘) → planner 스케줄 고침 2(task_c17e130729b6 · ctx_e94d002d7409 · `spec-schedule-fix-2-instructions.md`) · backend 고침 7(task_9e3692bebf9a · ctx_817d83990bc6 · `be-fix-7-instructions.md` · 0050 직접 수정 · 로컬 DB 행 UPDATE) 발주.
- 다음 = 셋(fe-fix-3 · spec-fix-2 · be-fix-7) 끝 → 코디 check.sh 전체 → 모달 스크린샷 · 리마인드 「발송 체크 → 당일 취소 → 기록 남음」 로컬 1회 → 사용자 보고.
- spec-fix-2 완료: 커밋 `ea9ceece`(SPEC-013 고침 4 · OQ-SC-21 닫힘 · lint 0) · #993 브랜치 push. 남은 = fe-fix-3 · be-fix-7.
- be-fix-7 완료: 0050 직접 수정 · 시험 25+1 · 로컬 UPDATE 0행(총괄원장 직원 없음). 남은 = fe-fix-3.
- fe-fix-3 완료(기기 칸 한 줄 · 코디 스크린샷 확인 OK). HC-4 = 기본값 유지(리마인드는 앞으로 적용 · 지금 안 씀 — 사용자 12-12). 다음 = check.sh 전체.
- 해피콜 생성 = **귀가(completed) 때만**(사용자 12-12 · 인계 문서 「귀가 대기 때」 뒤집음 · 강제 귀가 = 시술 취소라 판정에서 빠짐) → planner 해피콜 고침 3(task_a8e32fea5085 · ctx_0df6d5e5cd7f) · backend 고침 8(task_238a97cca6a5 · ctx_676d5c2f478e). 진행 중 check-4 는 이 변경 전 코드 — 고침 8 뒤 check.sh 다시.
- spec-hc-fix-3 완료: 커밋 `d07bcd1c`(014 고침 3 · 002 ㊻ · 007 고침 26 · 입구 ① 하나로) · push. **남은 것: Delivery #370 H2 WP 본문(입구 셋 · savepoint) · digest 어긋남 → be-fix-8 뒤 planner 플랜 갱신 + 승인 receipt 재적용.**
- be-fix-8 완료(completed 때만 · 입구 ② on_flow 통일 · 시험 통과 · 주의 = 연결 없는 병원은 해피콜 안 생김).
- planner Delivery 2(task_e988231bff98 · ctx_c0e4c0104424) — #370 WP 갱신 · 재바인드 → 코디 receipt 재적용.
- Delivery 2 완료: #370 contract_version 2 · baseline main 83d03183 · plan_digest sha256:62106010… · receipt v2(코디 · 위임) 적용 → plan-approved · 라벨 approved/ready/pending · PR #993 head 59a30c4d.
- 사용자 e2e 피드백 받는 중 → `user-feedback-2.md` 에 기록만 · 다 들은 뒤 한 번에 발주.
- check-5 전체 통과(be-fix-7 · 8 · fe-fix-3 반영 · .local/checks/20261212-112952-24228).
- **피드백 2(F1~F6) 발주(사용자 「발주 하고 고치고 e2e 하고 보고」 12-12)** — 계약 `contract-fb2.md` · planner spec-fb2 + Delivery 3(task_9d1959230e27 · ctx_4a73115aedff) · backend 고침 9(task_b6817c8768c7 · ctx_eca1eb547f8c) · frontend 고침 4(task_9e20d96c01e8 · ctx_f74ef6e3c8f7). 다음 = 셋 끝 → 코디 스택 재시작 · migrate(0050 바뀜 → 로컬 DB downgrade/upgrade 필요할 수 있음) → check.sh → QA 워커 e2e(F1~F6 + 귀가=해피콜 · 총괄원장) → receipt v3 → 사용자 최종 보고(기능별).
- spec-fb2 + Delivery 3 완료(PR #993 head 94e878dc · contract_version 3 · digest bc69e6b8…) · receipt v3 적용. 사용자 확인 남음 = OQ-SC-11(종일 찾기 — 이름 바꾸면 확정 409 · 추천 is_default) · SC-31 · OQ-HB-17 · OQ-R59(기본값).
- 03:30Z 로컬 api 가 --reload 중 SSE 연결 대기로 멈춤(fe 보고) — be-fix-9 끝난 뒤 코디가 stop/start + migrate. fe 는 정적 렌더 스크린샷으로 진행.
- be-fix-9 완료(API 셋 · 0050 칸 둘 · 비활성 새 칸 422 · F2 staff_groups · 시험 통과). 스택 재시작은 fe-fix-4 끝난 뒤 한 번(0050 바뀜 → downgrade 0049/upgrade + seed · 12월 변환 다시).
- check-6 FAIL: taut-check EXC001 ×4(errors.py 오류 코드 재사용) · API002 ×4(ShiftTypeIn examples) — 고침 9 코드. tests 는 통과. be-fix-10 브리프 작성 · **QA-2 끝난 뒤 발주**(reload 멈춤 피하려고). QA-2 = term_64661e70 · task_2cf667510cfb · ctx_1699724a9661.
- QA-2 중간: F1 · F2 · F4 · F5 · F6 · S-reg 전부 PASS. H-2~5 용 오늘 방문 없음 → KOS DEMO 쓰기 허용(시험고객하나/둘 재사용 · 귀가 방문은 취소 불가 · 기록).
- QA-2 완료 FAIL 0(확인 못 함 = T1 · F2 팀 없는 묶음 · REG 콘솔 1 = dev 기존 board_main hx-disabled-elt · 해피콜 설정 이름 중복 허용 관찰) · release. KOS: 시험고객하나 방문 a11c65ef 귀가(미수 11,000) · 시험고객둘 ad74f6b1 귀가 · QA 근무 유형 끔 남음. be-fix-10 발주(task_5c7aa43f4e39 · ctx_387ce2c7dc6b).
- be-fix-10 완료(새 오류 코드 2 · 영수증 재동기화 · taut 0). 스택 재시작 04:36Z(포트 probe 충돌 2회 → 재시도 성공 · 리스너 attached). check-7 진행 중.
- check-7 FAIL 1(칸 스냅샷 work_shift_type is_active · short_label) → be-fix-11 발주. 그 밖 4579 passed · taut 통과.
- be-fix-11 완료 · **check-8 전체 통과**(.local/checks/20261212-134328-43201). 다음 = 사용자 최종 보고(기능별) → 코드 PR 여부 · 직접 e2e → 마감.
- 사용자 12-12: 해피콜 설정 같은 이름 = **막음**(근무 유형처럼 409). 발주 대기 — 남은 결정(종일 찾기 · 야간 · 같은 이름 문구 · 코드 PR) 답 받은 뒤 한 번에.
- **결정 3(사용자 12-12)**: 기본 근무 유형(종일 · 오전/오후 반차 · 휴가 · 휴무 = 코디 해석 · 이름/구분/사용 여부 잠금 · 종일/휴무 찾기 = is_default+구분) · 야간 없음 · 토스트 = 상황별 글자 · 해피콜 같은 이름 막음 → 계약 `contract-fb3.md` · spec-fb3+Delivery 4(task_bd82affbf892) · be-fix-12(task_10041fc7c35e) · fe-fix-5(task_38953efd4a11). **그 뒤 = 커밋 → origin/dev 리베이스(dev 9커밋 앞섬 · 겹침 = source-map.json · day.css(생성물 → 다시 빌드) · test_alembic.py) → check.sh → push → dev 대상 코드 PR(머지 안 함) — 사용자 지시.**
- spec-fb3 + Delivery 4 완료(6ac28367 · v4 digest c70faa4b…). receipt v4 는 be-fix-12 토스트 글자 확정 · 스펙 맞춘 뒤(글자 바뀌면 planner 한 번 더 → digest 바뀜).
- fe-fix-5 완료(기본 유형 잠금 화면 · 토스트 · 591/285).
- be-fix-12 완료(기본 다섯 · 잠금 422 · 토스트 ~습니다 · 해피콜 409 · 영수증). → fe-fix-6(schedule.js 종일 찾기) · planner 글자 맞춤 발주.
- spec 글자 맞춤 7170ce31(재결속 없음) · receipt v4 적용 → plan-approved. 남은 = fe-fix-6.
- fe-fix-6 완료. 로컬 DB 0050 재적용 · 12월 재변환. **커밋 fa86fa5e → origin/dev 2e35b4ab 위로 리베이스 = 23b57a7a**(충돌 source-map.json · day.css → dev 쪽 + 다시 빌드). be-fix-13(영수증 재동기화) 발주 → amend → check.sh → push → PR.
- **코드 PR CENTURION_DAY#372**(dev 대상 · 2d3e856e · skip-ci · 미머지) · check-10 전체 통과(4589) · 스택 재시작(11440 · 리스너). 다음 = 사용자 직접 e2e → 마감.
- 12-12 16:39 사용자 「dev까지 배포」 → #372 머지(dev `50d6f0f1`) · deploy-dev run 48948025494 진행 중. prod 안 함.
- 12-12 16:42 dev 배포 성공(run 48948025494 · migration · 헬스 · HTTPS 모두 success). dev 12월 근무표 변환은 미실행(사용자 결정).
- **12-12 사용자 결정(스케줄 re1)**: dev 는 빈 채로 둔다 · 조회 = 근무표(`staff_work_day`) 바로 읽기 · 「지금 확정본」 칸 중복 없앰 · 12월 변환 없앰 · 테이블 최소 · 고친 뒤 dev 배포. 코드 브랜치 `kknaksss/day-happycall-schedule-re1`(origin/dev 50d6f0f1 · 같은 워크트리). 1단계 = planner 설계안(task_59b89fc8a710 · ctx_54d6deac06cf · read-only) → 표 전 → 후를 사용자에게 보이고 → 스펙 · 코드 · 0052 · check · PR · dev 배포.
- **12-12 사용자 결정(구분)**: 근무 유형 「구분」 = 병원 공통만(출근 · 오전 반차 · 오후 반차 · 휴무 · 대체 휴무 · 휴가 = 확인 중). 복지 반차는 구분에서 뺌 → 병원이 유형으로 등록(구분 = 오전/오후 반차 · 뱃지 문구 「오전복반」). 출처 = 12-10 #354 명동 근무표 옛 칸을 구분으로 잘못 올림. planner 설계안에 추가(msg_e06ee052bc22).
- **12-12 사용자 결정(최종)**: 스케줄 데이터 표 = **하나**(staff_work_day 에 확정 · 팀 작업본 · 제출 · 총괄 초안 · 상태 칸). version/draft/conflict/month 표 전부 없앰. 설정 표(work_shift_type · schedule_share)는 별개. 휴가 = 구분 남김(기본값 통보). 구분 정리 + 표 하나 같이 dev 배포. planner 에 기준 변경 전송.
- **12-12 정정(사용자 최종)**: 「표 하나」 = 겹치는 확정본(schedule_version confirm + cell)만 없앰. staff_work_day 구조 안 건드림 · draft/submit/conflict/share/month 그대로(깨지는 참조만 최소 수정). 앞의 「근무표에 다 담기」 철회. planner 에 대체 기준 전송.
- 12-12 dev DB 조회만(day_dev): 근무표 12월 살아 있는 행 537(source import) · 지운 행 0 · schedule_* 표 전부 0행 · work_shift_type 8 · alembic 0051 → 데이터 안 꼬임(조회 화면이 빈 표를 읽는 것뿐). prod(0049)는 이번 수정과 같이 나가면 같은 문제 없음.
- 12-12 dev 조회: 12월 근무표 종일 522 · 복지 반차 12 · 직접 입력(지운 유형) 1 · 반차 2 · 휴무 행 없음. 사용자 「work day 기준 기존 스케줄 마이그레이션」 → 0052 데이터 이관(복지 구분 이동 · 직접 입력→종일 · 빈 날 휴무 채움 · 멱등) planner 에 추가.
- schema-min-1 완료(설계 `schema-min-1-report.md`). 사용자 승인(Q1 번호 뺌) → 계약 `contract-re1.md`(D1~D7 · 0052 근무표 이관 · 바꾼 칸만 저장 · 구분 6 · 빈 달 안내) 발주: spec-re1(task_bb88ab418b9b · ctx_0fdafd36c394) · be-re1(task_2684f5ea9ea3 · ctx_b8a658145564) · fe-re1(task_a72337e0916a · ctx_ba88d8c7ee43). 다음 = 셋 끝 → receipt v5 → 커밋 → check.sh 전체 → PR(skip-ci) → dev 머지 · 배포 확인 → 사용자 보고(사용자 「진행해서 dev 배포 하고 알려줘」 = dev 머지 승인).
- fe-re1 완료(칩 · token · 행 없는 칸 휴무 · 지운 유형 · 빈 달 자리 SC_EMPTY 비움(스펙 문구 대기) · 구분 6 · npm 286 · 46 passed). 남은 = spec-re1 · be-re1.
- spec-re1 완료(013 고침 7 · 000 ㉙ · #993 head 92a5ed48 · Delivery v5 digest 688e92ba…) · receipt v5 적용 → delivery-plan:approved. 사용자 확인: 빈 달 문구(OQ-SC-6) · OQ-SC-23 대상 밖 행(dev = 팀 없음 9명: 직무 관리자 8 · ADMIN 1 · 80행 → 원내 현황엔 보이고 스케줄엔 없음).
- be-re1 완료(0052 두 길 · 구분 6 · 변환 삭제 · 관련 시험 통과). check-11 시작. 사용자 질문 둘(빈 달 문구 · 팀 없는 9명) 미답 → 기본값(문구 비움 · 그대로)으로 진행 · 나중에 추가 가능.
- check-11 전체 통과 · 커밋 5f1adec7 · 로컬 DB 0052 적용 확인 · PR #373 머지(dev cc787b71) · deploy-dev run 48956368806 진행 중.
- dev 배포 성공(run 48956368806). dev DB 조회: alembic 0052 · 12월 work 537 + day_off 318(대상 25명×31=775 − 457) · 직접 입력→종일(523) · 복지 반차 = half_am/pm · schedule_version 0. 다음 = 사용자 dev 화면 확인 → 남은 결정(빈 달 문구 · 팀 없는 9명) → 마감.

### 12-12 해피콜 시험 데이터 (사용자 요청)
- 「KOS 데모 지점 오늘 접수 → 시술 완료 → 귀가 10명 · 필러 + 다른 시술 1」 → 내일(12-13) dev 해피콜 화면 확인용.
- dev 필러 해피콜 = selected 22 항목 · 주기 1일 · 적용 시작 12-12 19:28 KST.
- 로컬 스택 · 리스너 내림(로컬 워커가 dev 조작을 되돌림).
- 발주: backend `term_d5be14d0-…` · `task_1cb1350b52e5` · `ctx_210657c53008` · `seed-happycall-1-instructions.md`.
- 시드 결과: 10명 귀가 19:41 · 필러 = 26-PPSFL-SLST-1CC(목록 안) · 해피콜 줄 10(due 12-13) · 비필러(보톡스 3종 · 블랙필) 줄 0 · 진료항목 빈 작업 0.

### 12-12 dev 피드백 (모아서 한 번에 고침)
- F1 예약 현황 오른쪽 「직원 현황」 탭 스크롤 안 됨 — #370 에서 새로 넣은 탭. `reservations_parts.html:183` 감싼 `<div data-day-res-staff>` 에 flex:1 · min-height:0 없음 → 안쪽 `.day-res-in`(overflow-y:auto)이 늘어나기만 함.
- seed-happycall-1 worker_done(`msg_a7ea8dfe9434`): 멈춤 원인 = 원장 없는 시술 작업 KOS 완료 거부(400 complete:NotAvailable) → 담당자 · 원장 지정 뒤 완료하게 시드 `--happycall` 추가. DEMO 필러 옵션 1개뿐. 시드 코드 미커밋(scripts/seed_demo_board.py · demo/*.py · dtos/demo_board.py · tests) — F1 고침과 같이 PR 할지 결정 대기.
- F1 발주(사용자 승인 「이거 먼저 작업만」): frontend `term_a37f00f8-…` · `task_3ac09804d58d` · `ctx_210a3dcd6173` · `fe-fix-f1-instructions.md`. 배포 · PR 은 사용자 지시 대기. 시드 코드 PR 포함 여부 미정.
- 다음 작업(사용자): 스케줄 화면(/manage/schedule) 「확정」 칩 왼쪽에 탭 「캘린더 | 직무별」 · 출근 인원 캘린더 — **디자인 시안 먼저**. 범위 확인 뒤 발주.
- F1 완료(`msg_6869bcfec198`): res-board.css `.day-res-side [data-day-res-staff]` 높이 사슬 + day.css 빌드 · 헤드리스 scrollTop 0→400 · npm check 286 · pytest 57. 미커밋. dev 실물 확인 = 배포 뒤.
- 캘린더 시안: 사용자 답 「출근자 이름 나열」 뒤 「직무별 · 출근 인원 보여주면 되잖아」 — (가) 칸 = 직무별 출근 인원 수 로 이해, 확인 대기.
- 캘린더 시안 결정(사용자): 칸 = 직무 묶음별 출근자 이름 ` | ` · **한 칸 안 3명씩 줄바꿈** · 직급 아이콘 다섯(대표원장 · 총괄원장 · 총괄실장 · 팀장 · 부팀장) · 탭 「캘린더 | 직무별」 = 「확정」 칩 왼쪽.
- 발주: designer = planner 터미널 `term_b293b0e0-…` · `task_4ec94485e3fb` · `ctx_b77dd9e2bbaa` · `design-cal-1-instructions.md`.
- 배포(사용자): **캘린더(시안 → 구현)까지 하고 한 번에 dev 배포.** F1 · 시드 코드는 그때 같이.
- 사용자 추가 결정: 캘린더 = 보기 전용 · [수정] 누르면 직무별(잔디) 수정 중으로 전환 — designer 에 send.
- design-cal-1 완료(`msg_21b8bc8a2f3e`): #V1-cal(안 A) · #V1-cal-b(안 B 반차 점) · 아이콘 star/sparkles/layers/users/user-round · 월요일 시작 · 칸 높이 늘림 · 셈 일치. 코디 렌더 확인 OK. 사용자 확인 5(안 A/B · 아이콘 · 시작 요일 · 묶음 수 · 등록 적용) 대기.
- 캘린더 결정 2: 안 B 확정 · 아이콘 셋(대표 · 총괄원장 star(기본값) / 총괄실장 · 팀장 users / 부팀장 user-round) · 아이콘 · 점 호버 표시 · 점 키움. 발주 design-cal-2 (task_f02234398ee3).
- 캘린더 결정 3: 조회 기본 탭 = 캘린더 · 열면 오늘 날짜 포커스(스크롤 + 표시) — design-cal-2 에 send.
- design-cal-2 완료(`msg_0a21978d3459`): 안 B 8px 점 · 아이콘 셋 · .day-tip 툴팁(시안에선 schedule.js 작은 띄우기 — 앱은 data-tip 만) · 기본 = 캘린더(#V1 = 직무별) · 가짜 오늘 12-18 스크롤 + is-today. 코디 렌더 확인 OK. 남은 확인 = 총괄원장 star.
- 사용자 「발주 하자 배포까지」(총괄원장 star 그대로). 발주: fe-cal-1 frontend(task_c3944503344c · ctx_44948ed1ba63) · spec-cal-1 planner(task_e15b6d4a20c1). 다음 = FE 완료 → 코디 로컬 화면 확인 → check.sh 전체 → PR(F1 + 시드 + 캘린더 · skip-ci) → dev 배포 → dev DB/화면 확인. prod 안 함.
- spec-cal-1 완료: SPEC-013 고침 8 · #993 커밋 317b21dc · lint 0. contract v5 밖 → #993 머지 뒤 contract 재결속 때 같이(기존 v6 재결속 잔여에 합침).
- fe-cal-1 완료(`msg_4fe48ebe4cf7`): npm 292 · pytest 592 · 헤드리스 셈 일치 · 코디 스크린샷 확인 OK · 최악 줄 끝 몇 px 넘침(사용자 판단 거리). check.sh 전체 돌리는 중 → PR.
- check 전체 통과 2회(rebase 뒤 .local/checks/20261212-203955-7900) · PR #375 머지 → dev `461b9f5e` · deploy run 48970463034 진행.
- dev 배포 성공(run 48970463034 · `461b9f5e`) · 서빙 day.css 에 sc-cal · data-day-res-staff 규칙 확인. 화면 실물 = 사용자 확인 대기(로그인 필요).
- 마감 시작(사용자 「마감하고 이슈 닫고 회고」): #370 닫음 · #993 pending baseline 그대로 · ignored = .local · .run · deploy/kos-demo.env(canonical 과 같음) · deploy/local.env(포트 · URL 만 다름 — 워크트리 생성값) → 지워도 됨 · KOS (local) 해제 발주 task_9633021a3894.
- KOS (local) 해제 완료(해제 전 5/5 = local 2 · dev 2 · prod 1 → local 2 해제 → 3). #993 squash 머지(main 07d796d3). SUMMARY.md 작성 · 개념 5(flex-scroll-chain 신규 · derived-predicate · unique-key · idempotency · seed-data 보강). spec-close-1 발주(task_ff154dd4aebd).
- spec-close-1 완료(4eabc472 · #370 implementation:conformant · 재결속 안 함 = draft 라 막힘). 마감 PR mediness#994 열고 머지 대기. 잔여: SPEC-013 · 014 stable 은 prod 뒤.
