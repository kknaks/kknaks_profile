
# 재개 노트 — day-kos-socket (day)

**지금**: #347 · #348 dev 배포(12-09) 뒤 회귀 3건(KOS 중간 상태 사라짐 · 되살림 뒤 화면 신호 0 · 소켓 확인 뒤 사본 옛 값) — 수정 중 `kknaksss/day-kos-socket-re1`(origin/dev 8b97462b) · planner 지시 8(012 고침 7 · 000 ⑯) ∥ backend 지시 13 · **dev listener·worker·scheduler 멈춤(로컬 측정 동안 — 끝나면 다시 켤 것)**
**다음**: 원인 확정 → A~D 수정 · 시험 → 로컬 측정(measure-after-5 · 비었다 생김 0) → reviewer → check.sh 전체 → PR(dev) → 사용자 보고. 근거 dev-cases-20261209.md

세팅: `scripts/new-work.sh day day-kos-socket` · 설정 SSOT `config/projects/day.json`
코디handle: `term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `code`: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (branch `kknaksss/day-kos-socket`, base `origin/dev` → PR `dev`)

## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] backend 추가 지시 2 반영(pure 1188 passed · 새 시험 33 코디 재실행 통과) · 커밋 bca8fdd1(미push)
- [x] P5 실물 로컬(이 워크트리 전용 스택 · 포트 11240 · `.run/` · listener 는 host 프로세스): 붙음 → 회차 1번 · 안전망 60초 · 리스너 정지 → 10초 · 재연결 · 쓰기 32건 전부 confirmed
- [x] 추가 지시 3·4(즉시 발행 · 연쇄 즉시 발송 · 창 0.3초) — 한 명씩 0.4~1.0초 · 여러 환자 번갈아 5~9초(병원 단위 발송 잠금 · 회차 경합)
- [x] backend 추가 지시 5 조사 — 주원인 DAY 잠금 직렬화(회차가 병원+오늘 모든 방문 잠금을 commit 까지 · 발송 병원 단위)
- [x] WP0~3 · 소켓 확인(지시 9) · 연쇄 소켓(지시 10) — 실측 3회: 1.21s/4.67s → 0.45s/2.28s → **0.45s/1.17s 통과** · 리포트 아티팩트 https://claude.ai/artifact/ABxtnzdH1M4LKFmC8aEMgh
- [x] 검수 3 FAIL2 → 3b WARN → 3c PASS · check.sh 전체 통과(4155) · rebase origin/dev c7fbba19 · 실측 4: 중간값 532ms · 최대 1.17s(+KOS 지연 1건 4.8s) · **PR #347**
- [ ] (관찰) DAY 로그아웃 뒤 KOS 기기 자리 남음 — 별도 확인
- [x] (옛) reviewer 코드 검수 3 (`term_2818607b-d127-4581-a26c-99b1e937062b` · task_17b8a35d46d7 · ctx_6ca99876e820 · `review-report-3.md`)
- [!] 로컬 DB 에 dev DEMO 방 설정 복사함(룸 타입 5 · 방 22) — 로컬 전용
- [ ] (옛) WP0 계측(backend-instructions-6) ∥ SPEC 고침 5 WP1~3(planner-instructions-5) → WP1 → WP2 → WP3(단계마다 재측정) → reviewer → dev PR(소켓과 한 번에)
- [!] 로컬 스택 켜 있음(11240 · listener) — dev 와 같은 DEMO 테넌트, 측정 끝나면 바로 내림
- [ ] check.sh 전체 재실행(infra 단계 디스크 부족으로 미실행)
- [ ] 미결: docs/development/deployment.md 비밀·메모리 표 · VM 메모리 합 3378MB · Key Vault day-<env>-kos-schedule-socket-base
- [!] 맥 디스크 /System/Volumes/Data 100%(2.5GB 남음) — Docker 멈춤 원인 · 정리 방법 사용자 결정 대기
- [ ] backend 코드(Delivery 기준) → reviewer → 실물 e2e(DEMO 조작 → 2초 반영) → dev PR
- SPEC PR https://github.com/MediSolveAIDev/mediness/pull/983 — 머지 금지(pending baseline)
- [!] spec-000 개정 ⑬ 번호가 열린 #981 과 겹침 — 우리 유지(사용자: 우리가 먼저), #981 이 ⑭
- [ ] #337 dev 배포 뒤 DB 전후 비교(기준값 = 이 작업 12-08 실측)
- [!] external_ref(29.7M · 최대) · customer_type 은 가드 때문에 제외됨 — 효과는 visit·task·staff·occupied·customer 분만. external_ref 는 소켓 단계(전체 재동기화 감소)나 별도 재설계
- [ ] dev 배포 뒤 DB 측정: `pg_stat_user_tables` n_tup_upd 증가율 · Azure cpu_percent 전후 (배포 범위 = dev 만, 사용자 12-08)
- [ ] 2단계: 소켓 리스너 — mediness SPEC PR → 코드 PR. 착수 전 시스템 계정으로 issue-schedule-socket-token 실물 1회
- [!] 운영 DB 한 대(B1ms)에 day_dev · day_prod 같이 — dev 가 DB 시간 57.7%. 버스트 크레딧 12-08 02시부터 감소

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-09 | **원인 정정**: KOS 중간 스냅샷 아님(로컬 재현 · 소켓 2 · 목록 10번 모두 정상). 옛 스냅샷 가드가 뺀 방문을 자식 사라짐 판정이 그대로 포함 → 시술 · 점유 지움. 수정 = ⓐ 가드 방문을 사라짐 · 지문 기억 등에서 뺌 + C + D. **A · B · OQ-KS-13 확인 회차는 안 함(SPEC 되돌림)** — 코디 결정, 사용자에 보고 | be-report-2 「추가 지시 13 · 0」 |
| 2026-12-09 | 회귀 수정 A 잠잠해진 뒤 읽기(0.3초 · 상한 1초) · B 사라짐은 두 번 본 뒤 · C 소켓 확인 때 expect 칸 사본 반영 · D 실제 바뀐 행 있으면 화면 신호 — 스펙 먼저 · 코드 · 로컬 CI · PR 까지 | 사용자 「응 이거까지 수정하자 … pr 까지 진행해줘」 |
| 2026-12-09 | dev 는 사용자만 써서 회귀 상태로 둬도 됨(리스너 유지) — 로컬 측정 동안만 dev worker 류 멈춤 | 사용자 「dev 는 지금 나만 써서 괜찮아」 |
| 2026-12-09 | Key Vault day-dev/prod-kos-schedule-socket-base 넣음(VM 경유) · #347 dev 머지 f9d5c029 · dev 리스너 메모리 256m(#348) · prod 384m 그대로 | 사용자 지시 |
| 2026-12-08 | 2단계로 나눈다: ① upsert 바뀐 행만(코드 PR, SPEC 없음 — 동작 변경 없음) ② 소켓 리스너(SPEC PR + 코드 PR) · 둘 다 dev 먼저 | 사용자 「dev 최신 확인하고 진행」 · DB 실측 |
| 2026-12-08 | **소켓 = 신호.** 이벤트 → 그 병원 일정 회차 즉시 1번 발행(1초 묶음 · 회차 중이면 「한 번 더」) · 안전망 폴링 소켓 연결 시 60초 / 끊기면 10초 · 재연결 1→30초 백오프 · 재연결 시 회차 1번 · payload 직접 반영은 나중(부하 남으면) | 사용자 「응 그렇게 하자」 · research-socket-report 정할 것 14건 |
| 2026-12-08 | **코드 PR · SPEC PR 모두 머지 금지** — 올리기까지만 | 사용자 「머지는 하지마!」 |
| 2026-12-08 | PR 올리기 전 로컬에서 CI 와 같은 전체 검사(`./scripts/check.sh`) 통과 확인 후 push · PR | 사용자 「깃허브 올리기 전에 ci 돌리고 올리자」 |
| 2026-12-08 | 쓰기 확인 = 소켓 updated 먼저 · 다시 읽기 0.2/0.4/0.8(/1.6) · API 결과 0.1초 · 방 배정 연쇄도 소켓 먼저(SPEC 000 ⑮ · 012 고침 6) | 사용자 「응 그렇게 가고」 · measure-after 원인 = 1초 간격 다시 읽기 |
| 2026-12-08 | WP0~3(계측 · 확인을 회차 잠금에서 분리 + 옛 스냅샷 가드 · 회차는 바뀐 방문만 잠금 · 발송 순서 키 병렬)을 이번 작업에 · 소켓과 한 PR 로 dev | 사용자 「응 바로 진행해」 · research-latency-1s §4 |
| 2026-12-08 | 목표 = 버튼 → 화면 반영 1초 안(접수 · 원장 호출 · 시작 연달아 · 점유 이동 · 여러 환자). 방향 = 소켓 payload 로 그 방문 쓰기 즉시 확인 + 발송 잠금 방문 단위 병렬 + API 회차 대기 제거 — 조사·설계안 먼저(backend-instructions-5) | 사용자 「1초 안으로 다 줄여」 · 실측 접수 2.6초 · 두 환자 번갈아 5~9초 |
| 2026-12-08 | 확인 대기 줄이기: ① 묶음 = 즉시 발행 + 뒤따르는 것만(KS-2 바꿈) ② worker 연쇄 쓰기 즉시 발송 · 「반영 중」 화면 표시는 ①② 결과가 용납되면 안 함 | 사용자 「1,2 해서 충분히 용납 가능하면 이번 작업만」 · 로컬 실측 32건 중간값 1.4초 · 최대 9.4초 |
| 2026-12-08 | Delivery #343 계획 승인 | 사용자 「응 !」 |
| 2026-12-08 | SPEC-012 리뷰 통과 — 남은 OQ 기본값 전부 수락 · spec-000 ⑬ 유지(#983 이 #981 보다 먼저) → Delivery 발행 | 사용자 「응 이제 수정하자 · 우리가 먼저 끝날 거 같아」 |
| 2026-12-08 | KS-8: `ticketUpdated` 의 visitorId → 대기 고객 집합 + 회차(시술권만 바뀐 것도 반영) · W2 메모리 = scheduler 값 시작 | 사용자 「추천으로 가야지」 · review-spec-report-1 |
| 2026-12-08 | 1단계는 #337(d855df18 · 다른 세션)로 대체 — #339 닫음 · 브랜치 origin/dev 로 리셋(옛 커밋 로컬 태그 closed-339-27e93ed0) | 사용자 「소켓으로 가자 닫고」 |
| 2026-12-08 | 소켓 리스너는 scheduler 안이 아니라 같은 이미지 별도 compose 서비스(권장안) — 최종은 2단계 SPEC 에서 | 코디 권장, 사용자 「추천이 뭐야」에 답 |
| 2026-12-08 | 소켓 범위 확정: 예약~귀가 · 메모 6종 · 결제/시술권 · 취소/노쇼 · DAY 쓰기 14종 다 옴. 사진은 대상 아님 | HAR 6개 실측 · memory reference_kos_schedule_socket |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| backend | `term_34508022-6228-47ae-aa23-94d3d27acb21` | `task_b30e29d2cc93` | `ctx_704f47265e4a` | `day-kos-socket-be2-brief.md` | 완료(수정 재발주용 유지) |
| reviewer(코드2) | `term_dbffbf66-e0c4-47ee-9007-3308bc9dba3a` | `task_e548c6ff8805` | `ctx_bb994c22e7c1` | `day-kos-socket-review2-brief.md` | 완료 WARN · release |
| reviewer_doc | `term_976acbed-3a3b-4310-8c92-3626c25603cc` | `task_7e5e364d0966` | `ctx_3ef5e5e17e82` | `day-kos-socket-review-doc-brief.md` | 완료 WARN · release |
| researcher | `term_aedc39ca-3eae-4dbc-aa6d-d95205cfe01c` | `task_336ffe1dcf0c` | `ctx_a79ec44e03c3` | `day-kos-socket-research-brief.md` | 완료 · release |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- code PR: https://github.com/MediSolveAIDev/CENTURION_DAY/pull/347 (머지 금지)
- spec PR: https://github.com/MediSolveAIDev/mediness/pull/983 (`aed17656` · 고침 2 커밋)
- Delivery: https://github.com/MediSolveAIDev/CENTURION_DAY/issues/343
- ~~code PR(1단계) #339~~ 닫음(#337 중복)
- 리포트: `be-report-1.md`

## 5. 이력 (최신이 위)

- `2026-12-08` backend P1~P4 완료(pure 2843) → reviewer 코드 WARN(FAIL 0 · 유실/폴링 정지 길 없음 · W1 창 경계) → backend 추가 지시 2 · Docker 이미지 정리 234MB(디스크 원인 Docker 아님)
- `2026-12-08` planner 고침 1(KS-8 · W1~W6) → SPEC PR #983
- `2026-12-08` planner 완료 — spec-012-kos-schedule-socket.md(R1~R10 · OQ-KS-2~12) + 000 ⑬ · 20-spec · 30-work · system · deployment · log · lint day ERROR 0(코디 재실행) → reviewer_doc 발주
- `2026-12-08` research 완료 — 실물 A1~A5 통과(토큰 200 · 만료 뒤 유지 · Origin/UA 검사 없음) · 세션 해제 2(승인 브라우저 1 · 자기 1) · planner-instructions-1 전달
- `2026-12-08` #337 이 같은 수정을 먼저 머지 → #339 닫음 · 2단계 researcher 발주
- `2026-12-08` reviewer WARN(FAIL 0) → PR #339 dev
- `2026-12-08` backend 완료(4파일 · 새 테스트 2 · 코디 재실행 2 passed) → reviewer 발주
- `2026-12-08` 작업 생성(base origin/dev ec663a8b) · KOS 소켓 HAR 6개 분석 · DB 부하 실측 → 1단계 backend 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
