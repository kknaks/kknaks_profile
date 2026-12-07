# 재개 노트 — day-room-hold-stg (day)

**지금**: ✅ 배포 끝(12-07 09:07 KST) — prod = stg = `639801ef`(#329 · deploy-prod run 47720008817 · 10분 감시 err 0) · stg → dev #330 머지 `b526165c`(충돌 1 import · dev 배포 성공) · spec #979 머지 `b87a2e6a`. 롤백 = prod `03262824`(DB 변경 없음). 다음 = 마감(archive-work.sh · 회고 · 개념).
**다음**: 사용자 지시 때 — #329 → stg 머지(스쿼시 X · 일반 머지) → stg-gate 성공 확인 → `git push origin <stg 머리>:prod` → deploy-prod 첫 실행 확인(prepare-image · stg-gate 조회) → stg → dev 머지 · #979 머지. 판단 거리 = E7 · 종료 뒤 ~20초 틈.

세팅: `scripts/new-work.sh day day-room-hold-stg` · 설정 SSOT `config/projects/day.json`
코디handle: `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`
코디 워크트리 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백`(브랜치 `kknaksss/day-room-hold-stg` — orca 이름은 옛 것 그대로)

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `spec`: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec` (branch `kknaksss/day-room-hold-stg-spec`, base `origin/main` → PR `main`)
- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg` (branch `kknaksss/day-room-hold-stg`, **base `origin/prod` `03262824` → PR `stg`**) — new-work.sh 가 dev 로 만든 것을 커밋 전 `reset --hard origin/prod` 로 옮김. `stg` 브랜치는 아직 원격에 없음(발주 직전에 prod 에서 만든다)

## 1. 지금

- [ ] WORK → backend 발주(코드 + 워크플로 한 PR → `stg`)
- [ ] (오늘 아님 — 사용자 지시 때) stg PR 머지 → stg-gate 성공 → `git push origin <sha>:prod`(prepare-image) → stg → dev 머지
- [ ] 메모리 「PR 전 전체 검사 필수」 → 「전체 검사 = stg 관문 한 번」 고치기(사용자 2026-12-05 승인)
- [!] KOS 데모 미확인: 시술 전부 완료 시 KOS 가 단계를 귀가 대기로 자동으로 바꾸지는 않는지(HAR 상 사용자가 직접 눌렀음 — e2e 에서 확인)

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-05 | **문제** — 시술이 다 끝나면 KOS 에 방이 붙은 열린 작업이 없어 KOS 는 빈 방으로 보임(고객은 방에 있음 · 코디가 빈 방으로 착각). 원인 = DAY 규칙 41 이 시술 대기 때 「방 배정」을 닫고 방을 시술 작업으로 옮김 → 시술 완료 = 방 표시 끝 | 사용자 피드백 · `시술이동.har` · 옛 `귀가.har`(시술 중에도 「방 배정」 READY) |
| 2026-12-05 | **시술 전부 완료(취소 제외 · DAY 든 KOS 든) → DAY 가 카드 방(`visit.room_id`)에 「방 배정」을 하나 만들어 KOS 점유 유지.** KOS 요청 = `add-flow-tasks`(ETCETERA 「방 배정」) → `change-tasks-room` · 시스템 계정 토큰(규칙 41 과 같음) · 10초 일정 회차가 지금 상태로 판정 | 사용자 「모든 시술이 완료되면 방배정을 하나 임시로 생성」 · `시술강제완료.har`(만들기 두 요청 실물) |
| 2026-12-05 | **규칙 41 을 둘로** — 안 끝난 시술 있음 = 지금 그대로(완료 + 방 넣기) · 시술 전부 완료 = 완료하지 않음 + 카드 방에 열린 「방 배정」 없으면 만든다. 임시 표시 칸 없음(판정 = 「시술 다 끝났나」). 시술이 다시 추가되면 윗줄로 돌아가 자연히 완료 | 코디 추천 · 사용자 「응」 |
| 2026-12-05 | **귀가 대기** — KOS 에서 누르면 KOS 모달 「아직 완료되지 않은 시술이 있습니다 · 방 배정/」→ [취소 후 단계 변경](`cancel-flow-tasks reason=CANCEL` → `change-flow-step PROCEDURE_DONE`) · [닫기]면 귀가 대기 안 됨 → 남는 경우 없음. DAY 에서 누르면 ~~모달 없이 같은 두 요청~~ **규칙 17 그대로**(남은 「방 배정」 완료 → 방 풀림 · 효과 같고 새 쓰기 없음 — 코디 2026-12-05 스펙 브리프 때 정정). 귀가 대기 이후 방문은 만들기 대상 아님 | 사용자 스크린샷 · `시술강제완료.har` |
| 2026-12-05 | **귀가 대기 방문은 DAY 에서도 방 점유로 안 센다**(`ROOM_TAKEN_STEPS` 에서 `PROCEDURE_DONE` 뺌) — KOS 와 같게 | 코디 추천 · 사용자 「응」 |
| 2026-12-05 | **DAY 점유 판단은 DAY 상태(방문 단계 · 카드 방)로만** — 「방 배정」이 있어서 점유 같은 KOS 작업 근거 금지. 임시 「방 배정」 쓰기는 규칙 41 자리(KOS 쓰기 · 연결 없으면 안 돎)에 둔다 → 다음 달 KOS 빠지면 저절로 꺼짐 | 사용자 「다음달에는 kos 가 없어지는데」 |
| 2026-12-05 | DAY 귀가 대기 버튼 조건(`home_block` · 시술 전부 완료)은 「방 배정」을 세지 않으므로 그대로 | `board_rules.py:93` · `:327` |
| 2026-12-05 | **브랜치 prod · stg · dev**. stg = **브랜치만**(서버 없음). 평소 dev → stg(머지 PR · 스쿼시 금지) → prod(fast-forward · 같은 이미지). 핫픽스 · 급한 기능 = stg 에서 브랜치 → stg → prod + stg → dev 머지. dev 엔 끝난 작업만 머지 | 사용자 「prod - stg - dev」 · 「브랜치만 둘거야」 |
| 2026-12-05 | **이번 작업부터 stg → prod**(방배정 수정 + 배포 구조 한 번에). stg = prod `03262824` 에서. 다음 주부터 dev → stg | 사용자 「이번 작업 부터 stg에 해서 prod 로」 |
| 2026-12-05 | **검사 = stg push 관문 한 번**: stg push → `check.sh` 통과해야 이미지 빌드(배포 없음). prod push → 검사 다시 안 함 · stg 가 만든 그 SHA 이미지가 증거 · `check-promotion` = 「stg 에 있는 커밋」 · `migrate-prod` 관문도 stg. 로컬 `check.sh` · PR 검사 = 선택(`skip-ci` 라벨 stg PR 에도). **긴급 우회** = `deploy-stg` 손 실행 입력 「검사 건너뛰기」(Actions 이력에 남음) | 사용자 「옵셔널은 없어」 → 코디 추천 「응 추천으로 가자」 · 실측 PR 검사 ~22분 · prod 배포 ~21분 |
| 2026-12-05 | 확인 = **로컬 스택 + KOS 데모**(서버 확인 없음): ① 시술 전부 완료 → KOS 「방 배정」 생김 · 점유 ② 10초 회차가 지나도 안 닫힘 ③ 귀가 대기 DAY / KOS 모달 둘 다 방 풀림. 워크플로는 `check-promotion` git 시험 + 문법 검사, 실물은 stg 머지 · prod push 때 Actions | 사용자 「로컬에서 만 해도 되는 로직 테스트」 |
| 2026-12-05 | OQ-123 닫음 = 귀가 대기 방문의 남은 「방 배정」은 규칙 41 ① 그대로 완료 · OQ-124 닫음 = 예약 상세 「사용 중」도 귀가 대기 빼기(결정 「DAY 에서도 안 센다」의 뜻) | 코디 · review-doc-1 W1 · W3 |
| 2026-12-05 | **migrate-prod 는 이번에 안 바꿈** — DB 변경이 처음 생길 때 정함. migration 있는 변경은 dev 부터(핫픽스 길엔 migration 없음 — 사용자 예상) | 사용자 「db 변경이 생길때 하자 … db 마이그레이션 있으면 dev 부터 올라오는게 맞지」 |
| 2026-12-05 | **stg 관문 = Azure 없이 검사만 · 이미지는 prod push 때 `prepare-image`(재사용/빌드)** · prod 는 그 SHA 의 stg 관문 성공 실행을 GitHub API 로 확인. 이유 = OIDC federated credential 이 environment dev · prod 뿐(stg 추가는 사용자 권한 밖). 스펙 「stg 가 이미지 만듦」은 나중에 맞춤 | 코디(`~/.config/day/infra.json` azure.deployer) |
| 2026-12-05 | VM `vm-deploy.sh` deploy prod 의 `require_dev_history`(dev 배포 이력 · 같은 digest) 뺌 — stg 머지 commit · 핫픽스는 dev 에 배포된 적 없음. migrate 쪽은 그대로 | backend 질문 → 코디 (a) |
| 2026-12-05 | 검수 F1 = (a): `check-promotion` 은 origin/dev 그대로(migrate-prod 용) · deploy-prod 전용 stg 명령 새로. W4(KOS 모달 틈 · 「방 배정」만 취소하면 다시 생김) = 코드 그대로 · e2e 로 빈도 | 코디 · review-1 |
| 2026-12-05 | **오늘(12-05)은 로컬 테스트까지** — stg 머지 · prod 배포 안 함(다음에 사용자 지시 때) | 사용자 「배포는 오늘 안할거야 로컬 테스트 까지만」 |
| 2026-12-06 | e2e 사실: OQ-122 = KOS 는 시술 전부 완료 때 단계를 귀가 대기로 자동으로 안 바꿈 · KOS 모달 틈 W4 생성 없음 · 「방 배정」만 KOS 취소 → 다음 회차 1번 다시 만듦(E7) | qa-1 |
| 2026-12-06 | **⑦ 을 동기화 회차에만 둔 것은 쓰기 원칙 위반(SPEC-000 §2.2.1 ① 쓰기 = 누른 직원 · ③ 10초 조회 기다리지 않음)** → ① **DAY [종료]로 카드 시술이 전부 끝나면 그 [종료] 조작 안에서 「방 배정」 만들기를 같은 방문 순서로 이어 보냄**(누른 직원 토큰 · 2xx 뒤 바로 다시 읽기 · [종료] 응답 = 방 배정 확인 뒤) — KOS 빈 방 틈 0 · 뒤 [귀가 대기]는 같은 순서 뒤라 안 엇갈림 ② **⑦(동기화 · 시스템)은 KOS 에서 끝낸 경우만** · 보내기 직전 KOS 다시 읽어 귀가 대기 이후 · 방 바뀜이면 안 보냄 ③ e2e 에 틈 시험(종료 직후 KOS 귀가 대기 · KOS 방 이동 · DAY 귀가 대기) | 사용자 2026-12-06 「day 에서 마지막 시술이라는걸 아는데 다음 동기화에서?」 · 「쓰기 큐 넣었는데」 · 「동기화 원칙 정한거 아니야」 · 「20초 동안 kos 조작이나 day 귀가 조작이 들어가면 또 꼬이는거 아니야」 |
| 2026-12-06 | [종료] 이어 쓰기 「방 배정」 실패 = **원칙 ④ 그대로**(쓰기 한 건 = DAY + KOS · 4xx 면 조작 전체 실패 · 5xx · 시간 초과 unknown · 재전송 없음) | 사용자 「원칙으로 가야지」 |
| 2026-12-06 | ⓑ(동기화) 판정 = **지금 상태 하나**(카드 시술 전부 완료 ∧ 카드 방 열린 「방 배정」 없음 ∧ 반영 대기 없음 ∧ 오늘 그 방문 「방 배정」 만들기 실패 없음 — 출처 무관). 「DAY [종료]로 확인된 완료」 구분 없앰 → X39(이어 쓰기 중 KOS 방 이동) = 다음 회차가 새 방에 · X35(이어 쓰기 4xx) = 재전송 없음 | 코디 · planner 5차 빈칸 |
| 2026-12-06 | 검수 3차 WARN = 문서로 남기지 않고 코드로 닫음: 방 넣기도 보내기 직전 확인(unknown 마무리 길 포함) · 까닭에 「열린 카드 시술 있음」 · 읽기 실패 = ⓐ 보냄 / ⓑ 지움 · 틈 시험 | 코디 · review-3 |
| 2026-12-05 | migration 갈림 없음(prod · dev 둘 다 0040). 앞으로 핫픽스 migration 은 stg → dev 머지 때 alembic merge revision | `git diff origin/prod origin/dev` |

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| planner | `term_22276945-93d7-4777-aa7d-166189d8793b` | `task_8cf5019117dd` | `ctx_27d95b509e91` | `day-room-hold-stg-spec-brief.md` | 3차 완료 → 스펙 끝(놓아 둠) |
| reviewer_doc | `term_ce5243d9-cc75-4c87-9305-a17e33ae1b97` | `task_c0d0aa3cb81a` | `ctx_173e3353b21f` | `day-room-hold-stg-review-doc-brief.md` | 2차 재검수 발주 task_e6613e582093(`review-doc-2-instructions.md` → `review-doc-2-report.md`) |

| backend | `term_c911b110-82c9-41e9-babf-f5b7f9acbf90` | `task_8283bb053209` | `ctx_7d5573b3e553` | `day-room-hold-stg-be-brief.md` | 3차 완료(F2 시험 옮김 · auto 671줄 · architecture 394 passed) — 코드 끝 |
| reviewer | `term_28d76582-fe74-4cd3-9dc7-0f5521e2aec3` | `task_7f338857a09f` | `ctx_af14b73b7111` | `day-room-hold-stg-review-brief.md` | 재검수 완료 PASS(F1 · W1 ~ W3) + F2(파일 길이) → be 3차로 해결(옮기기만 · 재검수 생략) |
| qa | `term_71e54fa2-4051-49fb-a5b3-5a93de24803e` | `task_94776ce3c383` | `ctx_9970af4f982f` | `day-room-hold-stg-qa-brief.md` | 완료 E1 ~ E9 PASS · FAIL 0(`qa-1-report.md` · `qa-shots/` 35장) |

Run = `run_3230325b74e2`

## 4. 산출물

- HAR: 메인 로컬 `reference/2026-12-02-kos-har/` `시술이동.har` · `시술완료후이동.har` · `시술강제완료.har`(INDEX · API.md 갱신 · 110개)
- spec PR: mediness #979(`bb731bc2` + `005fc9cb` 배포 문서 구현 맞춤 · **머지 대기 — 사용자**)
- code PR: CENTURION_DAY #329(→ stg · 머리 `b7a6fb1f` · CI 전체 검사 통과 21m · MERGEABLE · **머지 대기 — 사용자**) · 커밋 `9d06f8f6` 구현 · `04205563` mypy · `b7a6fb1f` 시험 기대값

## 5. 이력 (최신이 위)

- `2026-12-06` 로컬 e2e(데모 시드 12-06 방문 4 + 예약 1 · 전부 귀가 정리) E1 ~ E9 PASS · 정리 끝. 23:51 코디 실수(백그라운드 명령 끝의 stop.sh)로 로컬 스택 1분 꺼짐 — 테스트 전이라 영향 없음

- `2026-12-05` 시술 현황 피드백(KOS 시술 완료 = 방에서 나감) → 결정 정리 · 배포 구조 prod/stg/dev 함께 하기로 · slug 세팅(코드 워크트리 prod 기준)
