
# 재개 노트 — day-bug-fix (day)

**지금**: CENTURION_DAY#360 머지 `7d00fdd5` · **dev 배포 끝(run 48497915735 success · 12-10 16:44 KST)** · 서버 확인: dev/prod 200 · caddy 128m · dev api 512m · worker 384m · io 압력 ~6 → 사용자 dev 화면 확인 대기 · 그 뒤 마감(archive-work.sh · Delivery #358/#359 닫기 · SPEC #988 처리 · 회고)
**다음**: 사용자 확인 뒤 code PR(→ dev · 미커밋 32 파일 · 머지 · 배포는 사용자) · spec-sync(#358 OQ-R53 VAT 별도 · OQ-R54 null 옛 R54 기록)

세팅: `scripts/new-work.sh day day-bug-fix` · 설정 SSOT `config/projects/day.json`
코디handle: `term_0f3645f9-2804-4417-a607-85a8ac1f3139`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- spec: `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec` (`kknaksss/day-bug-fix-spec` · base origin/main `3267a1ff`)
- code: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix` (`kknaksss/day-bug-fix` · base origin/dev `62ae72a5` · alembic head 0047)



## 1. 지금

- [x] PG 14시대 쓰기 조사 완료 — `research-4-pg-daily-writes.md`. 31일 중 24일 메모리·읽기·쓰기 동시 증가(12/09부터 16시대로 이동), 원인/인과 미확정. Azure 관리 작업 가능성. 별도 11시 반 백업은 하루 쓰기 최고점과 일치. 코디 오늘 1분 지표 독립 재조회 및 단정 문구 검토 완료. 운영 변경 없음.

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] researcher 조사 완료 — 원인: ①루트 흰 바탕·overscroll 없음 ②재진 = 스펙 R11 로 안 그림·영어 이름 DTO 미전달 ③추가 수납이 이미 산 옵션과 같아 R54 로 미수 0 → 버튼 없음(단계 무관)
  1. 스크롤 끝 바운스로 흰 배경(예약 현황 스케줄 · 페이지 전체 · 다른 화면도)
  2. 예약 카드 = 「이름 | 국적 [초진/재진]」/「영어 이름」/「직원(왼쪽) [수납필요](오른쪽)」 · 이름만 말줄임 · 재진 뱃지 누락
  3. 귀가 대기 뒤 KOS 추가 수납 + 강제 완료 → DAY 모달 수납하기 없음 · 수납 필요 0원 · 블랙필 「시술 전」(DEMO 홍길삼 12-10)
- [x] code 1 + 고침 1 · 검수 WARN 5 반영 · QA PASS — 미커밋(code 워크트리)
- [ ] 4. 예약 상세 모달 예약자명 클릭 → 「준비중입니다」 토스트(prod=dev 62ae72a5). 원인 `day.js:4660` D46 자리표시 그대로 · 버튼 `reservations_detail.html:163`. 고칠 방향 = 예약 요청 창 「고객 차트」(`reservations_request_window.html:30-31`)와 같은 hx-get `/customers/{id}/chart` → `#customer-chart-root`
- [ ] 스펙 개정 발주(planner · mediness products/day/ — SPEC-006 R11 카드 · R54 미수 · SPEC-007 수납 칸 · 버튼 · 경고) → reviewer_doc → WP → 웹 코드

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-10 | 예약 카드 배치: 1줄 이름\|국적+초진/재진 · 2줄 영어 이름 · 3줄 직원(항상 왼쪽)+수납필요(생길 때 오른쪽) · 말줄임은 이름만 | 사용자 지시 |
| 2026-12-10 | 「다른 시술 카드」 = 특정 부품 아님. 사용자가 말한 배치 그대로 새로 짠다 | 사용자 답 |
| 2026-12-10 | **앱(Flutter)은 이번 작업에서 안 건드린다** — 바운스 · 카드 · 수납 버튼 전부 웹만 | 사용자 「앱은 신경 쓰지 마」 |
| 2026-12-10 | 수납필요가 있으면 단계와 상관없이 수납하기 버튼 | 사용자 지시 |
| 2026-12-10 | 수납 버튼 · 경고 = 수납필요 줄(`payment_required`) 있으면 · 단계 무관 | 사용자 「수납필요 체크가 뜨면 확인할 수 있잖아」 |
| 2026-12-10 | 수납 필요 금액 = 수납필요 줄의 **옵션 가격 그대로**(KOS 시술 추후수납 화면 가격 · VAT 포함). R54 「같은 옵션 산 적 있으면 뺌」→ 「그 줄만큼 결제됐으면 뺌」(같은 옵션 산 count 합 vs 줄 수). 구현 때 DAY 「옵션가+VAT」 VAT 이중 가산 여부 대조(구매 라라필 108,900 = 99,000×1.1) | 사용자 「추가할 때 가격이 있는데 왜 계산하냐」 · 2차 KOS 원문 |
| 2026-12-10 | 수납 정보 칸에 「선불 차감」 줄 추가 — **할인 금액 위**(상품 합계 → 선불 차감 → 할인 금액). 수납 완료 · 총 수납 금액 = 실입금(R49) 그대로 | 사용자 「할인 위에」 |
| 2026-12-10 | 바운스 = 공통 한 곳(`html`/`body` overscroll 막기 + 바탕을 셸 색) · 웹만 · `.day-card__scroll` 「판으로 넘김」(개정 ⑬) 유지 · 남는 안쪽 튕김은 2루프 | 코디 추천 · 사용자 「응」 |
| 2026-12-10 | 카드 초진/재진 = `is_new` true → 초진 · false → 재진 · null(모름) → 뱃지 없음(R11 「재진 표시 안 함」 뒤집음) · 영어 이름 = `Customer.name` · 1줄 이름과 같으면 2줄 안 그림 · 직원 줄 보이는 단계 = 지금 그대로 | 코디 추천 · 사용자 「응」 |
| 2026-12-10 | 경고 단계 = 단계 무관(SPEC-007 L389 본문대로 · 코드 `WARN_STAGES` 고침) | 코디 추천 · 사용자 「응」 |
| 2026-12-10 | 진행 = 스펙 개정 → SPEC PR **머지 안 함** → Delivery 이슈 발행 · **승인은 코디가**(사용자 위임) → 코드 → 로컬 E2E(QA) → 사용자에게 보고 | 사용자 「발주해서 로컬에서 e2e 하게 이슈 만들고 머지없이 이슈 승인하고 코드 구현하고 qa 한 다음에 알려줘」 |
| 2026-12-10 | 취소 · 노쇼 방문 = 수납 경고 · 버튼 없음(카드 배지와 같게 · 「단계 무관」 = 내원 단계) | 코디 기본값(review-doc-1 W3) · 사용자 통보 |
| 2026-12-10 | 바운스 막기 = 직원 셸(`.day-app`) 화면만 · 로그인 · 약관 · 문진 · 에이전시 그대로 | 코디 기본값(W6 — 고객 폰 당겨서 새로고침 유지) · 사용자 통보 |
| 2026-12-10 | 금액 0 인데 수납필요면 버튼 글자 「수납하기」 · 선불 차감 0 이면 「0 원」 표시 · 앱 JSON `visitType` 안 둠 | 코디 기본값(OQ-D89 · D90 · 의견 ⑧) · 사용자 통보 |
| 2026-12-10 | 이번 dev PR 에 같이: edge caddy `mem_limit` 50m → 256m · dev worker 256m → 384m · dev api 384m → 512m(`deploy/config/dev.compose.env`) | 사용자 「이번에 같이 올릴 거야」 · 「dev 쪽도 살짝 늘리자」 · research-3 |
| 2026-12-10 | caddy 한도 256m → **128m**(한도 합 3904m ≈ VM 3906MiB 라 · 128m = 3776m) | 코디 판단 · 사용자 통보(고침 4) |
| 2026-12-10 | DAY CI: 로컬 check.sh 전체 → PR `skip-ci` → 머지 → dev 배포 | 사용자 「깃에서는 ci 안 돌릴 거야 · 시간 초과」 · 「배포해」 |
| 2026-12-10 | 범위 밖(기록만): VM apt 자동 작업 14시대 KST · 메모리 경보 · Azure 지표 권한 · OS 디스크 등급 · 과거 sar 열람 | research-3 정할 것 3 ~ 7 |
| 2026-12-10 | 예약자명 클릭 → 고객 차트(예약 요청 창과 같은 hx-get 방식) | 원인 확인(D46 자리표시) |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| fix-pg-writes | `term_2634ae1d-ad53-4918-a2da-13b6ea7438a4` | `task_4182c89e7655` | `ctx_5da3c352edee` | `day-bug-fix-pg-writes-brief.md` + `pg-writes-report-review-instructions.md` | 조사·문구 검토 완료 — `research-4-pg-daily-writes.md`、워커 release |
| researcher | `term_62c985bd-2c4f-4eef-9b55-6337675520a5` | `task_2cc96d4ce4f6` | `ctx_0ad0a9dd730f` | `day-bug-fix-research-brief.md` + `research-3-caddy-incident-instructions.md` | 3차(12-10 접속 불가 원인) 진행 |
| planner | `term_61230c34-b3cc-4d89-8f8b-397316a9ccb0` | `task_bfbc89278fc0` | `ctx_9582dfe8e126` | `day-bug-fix-spec-brief.md` | SPEC 개정 1 완료(006 ㉒ · 007 고침 21 · 002 ㊸ · planner-1-report.md) · 유지 |
| reviewer_doc | `term_82da09a0-4018-43f9-9452-ca644f100709` | `task_113d65156406` | `ctx_005a285e1e76` | `day-bug-fix-review-doc-brief.md` | 검수 1 WARN 8 → 재검수 2 WARN(N1~N3 → planner 고침 2 반영) · 유지 |
| backend | `term_cd49c8c5-188b-4e31-ade0-23619b8b1f3d` | `task_4e075fdecbc7` | `ctx_6c6526bd7460` | `day-bug-fix-be2-brief.md` + `code-fix-2-instructions.md` | 고침 2(compose caddy 256m) 진행 · 앞 backend 터미널 exited |
| frontend | `term_19495d69-d7e1-4721-b07c-8e4c3544bf30` | `task_d7cdca531048` | `ctx_daae458276d2` | `day-bug-fix-fe-brief.md` + `code-1-instructions.md` | code 1 완료(pytest 75 · node 231 · code-1-fe-report.md · test_screen_copy.py 범위 밖 허용) · 유지 |
| reviewer | `term_7b6e5adc-1b3a-44b3-8794-81eb5f163e6d` | `task_c1e1460a4646` | `ctx_40cdfffd11b9` | `day-bug-fix-review-brief.md` | code 검수 1 WARN 5 → 고침 1(be · fe) 반영 · 유지 |
| qa | `term_85fb810e-05bc-43e8-8ec9-3243d76374bb` | `task_3ef8709b7165` | `ctx_b648a067677e` | `day-bug-fix-qa-brief.md` + `qa-1-instructions.md` | 로컬 headless PASS(FAIL 0) · 유지 |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: mediness#988(draft · 머지 안 함 · 007 고침 23 · OQ-D101~103 — #987 과 번호 겹쳐 바꿈)
- Delivery: CENTURION_DAY#358 · #359 · code PR: 아직
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-10` 2차 KOS 원문: 추가 수납 = 작업 플래그만(새 구매 없음) · 라라필 산 count 1 vs 같은 옵션 작업 2 · DAY 사본 = KOS 원문(동기화 누락 없음)
- `2026-12-10` 조사 완료 · 리포트 research-day-bug-fix.md (조사 중 dev DB 에 컬럼 오타 SELECT ERROR 1줄 남김 · 쓰기 없음)
- `2026-12-10` 피드백 3건 수집 · 조사 발주

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
