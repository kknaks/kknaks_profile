# 작업 요약 — day-bug-fix (day)

기간: `2026-12-10`
결과: 코드 CENTURION_DAY#360 dev 머지 · 배포(`7d00fdd5`) · 스펙 mediness#988 · Delivery #358 · #359 · 같은 날 prod · dev 접속 불가 장애 복구 · 재발 방지 한도 반영

## 1. 무엇을 했나

사용자 dev · prod 실사용 피드백 4건을 조사 → 스펙 → 코드 → 로컬 QA → dev 배포까지 하루에 닫았다.
① 스크롤 끝 바운스로 흰 배경이 보임 → 직원 셸 화면만 루트 overscroll 막기 + 바탕을 셸 색으로 ② 예약 카드를 「이름 | 국적 [초진/재진] · 영어 이름 · 담당자 ↔ [수납 필요]」로 ③ 귀가 대기 뒤 KOS 「추가 수납」(이미 산 옵션과 같은 옵션)에서 수납 필요 0원 · [수납하기] 없음 → 미수 규칙 R54 를 「같은 옵션 산 회차 vs 줄 수」로 고치고 버튼 · 경고를 수납필요 표시에 묶음 · 「선불 차감」 줄 ④ 예약자명 → 고객 차트(「준비중입니다」 자리표시 제거).
E2E 도중 **prod · dev 가 동시에 응답하지 않는 장애**가 났다. 원인은 edge caddy 컨테이너 메모리 한도 50m 이 caddy 바이너리(48.5MB)보다 작아 자기 코드 페이지를 계속 디스크에서 다시 읽은 것(iowait 94%). caddy 재시작 · 한도 올림으로 복구했고, compose 한도(caddy 128m · dev api 512m · worker 384m)를 같은 PR 로 배포했다.
원본: /Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/projects/company/day/log/2026-12-10-day-bug-fix.md

## 2. 적용한 기술·개념

- **경고 표시와 금액은 같은 원천에서 판정한다** · [[surface-state-matrix]] — 경고는 시술 줄의 `payment_required` 플래그를 보고, 버튼 · 금액은 수납 건 · 옵션으로 셈했다. 이미 산 옵션과 같은 옵션을 한 회 더 추가하면 R54(「같은 옵션 산 적 있으면 뺌」)가 금액을 0 으로 만들어 「경고 O · 0원 · 버튼 X」가 동시에 나왔다.
  - 고친 것: 버튼 · 경고 = 플래그(단계 무관 · 취소 · 노쇼 제외) · 금액 = 같은 옵션 **산 회차(count 합) < 줄 수**면 모자란 만큼. 같은 셈을 쓰는 표면(예약 상세 · 원내 현황 탭 · 원내 현황 화면 · 고객 차트 미수납)을 grep 으로 전수 — 고객 차트만 옛 조회 필터가 남은 것을 코드 검수가 잡았다(WARN-1).
  - 근거: `research-day-bug-fix.md` §3-3 · 2차 KOS 원문 · `review-code-1-report.md` WARN-1 · `backend/day/policies/reservation_amounts.py`
- **규칙을 입력 조합 표로 닫기** · [[input-space-enumeration]] — 미수 셈을 C(산 회차) × L(같은 옵션 줄) × F(수납필요 줄) × 취소 줄 × count 빈 값 표로 짜서 시험 10줄로 지켰다. 문서 검수가 「여러 회차 상품(C 5 · L 2)」 축이 빠진 것을 잡아 OQ-R58 로 남겼다.
  - 근거: `review-doc-1-report.md` W1 · `test_reservation_amounts.py`
- **컨테이너 메모리 한도에는 실행 파일 페이지도 든다** · [[container]] — cgroup 한도는 힙(anon)만이 아니라 프로세스가 읽은 파일 페이지(바이너리 포함)까지 센다. 한도 < 바이너리 + 힙이면 커널이 코드 페이지를 계속 내쫓고 프로세스는 다시 읽는다(스래싱). 평소엔 버티다가 OS 작업(apt-daily · 에이전트 로그 수집)이 디스크 · 메모리를 같이 쓰는 순간 디스크 상한(~55MB/s)에 닿아 앞단 하나가 VM 의 모든 사이트를 멈췄다.
  - 진단 순서: 컨테이너 Up 인데 응답 없음 → VM 안 127.0.0.1 로도 타임아웃 → `/proc/pressure/io` 94 → 프로세스별 `read_bytes` 차이 → `memory.events max` 증가 → 한도 vs 바이너리 크기.
  - 근거: `research-3-caddy-incident.md` · `deploy/compose.edge.yaml`

## 3. 막혔던 것 / 사고

- **prod · dev 동시 접속 불가(12-10 14:25 ~ 14:32 KST)** — 사용자가 「서버 죽었냐」고 물었을 때 처음엔 로컬 스택을 의심했다(사용자도). 로컬은 VM 에 붙지 않는다. VM 을 열어 보니 caddy 가 초당 93MB 를 읽고 있었다. 재시작(사용자 승인)으로 복구 → 1분 만에 다시 한도에 닿음 → `docker update --memory` 로 런타임 한도를 올려 멈춤. 한도 50m 은 11-09 첫 배포부터였다 — 한 달 동안 늘 아슬아슬했다.
- **「왜 메모리가 높아지냐」 질문에 원인 대신 조치를 먼저 말함** — 사용자는 원인을 물었다. 실제로는 메모리가 늘지 않았고(anon 12MiB 그대로) 바이너리가 한도에 안 들어가는 구조였다. 이것을 먼저 말했어야 했다.
- **원인 조사를 코디가 직접 함** — 사용자 「조사는 발주해야 하는 거 아니야?」. 긴급 복구(몇 개 명령)까지는 코디, 계기 · 과거 흔적 조사는 researcher 로 다시 발주했다.
- **로컬 스택을 API 만 띄움** — `scripts/dev.sh` 는 `dev` 동작(uvicorn 만)이라 DB · Redis 가 안 떴다. QA 가 「degraded」로 멈춰 물어 왔다. `scripts.devtools.local start --migrate --scheduler --kos-demo` + 새 DB 면 `seed-demo --kos-demo` 가 맞다.
- **KOS 화면 가격(99,000 「VAT 포함」)과 실제 결제액(108,900)이 다름** — DB `price_amount` 는 공급가(VAT 별도)로 실측(17/17). DAY 는 실결제와 같은 108,900 을 유지했다.
- **스펙 번호 충돌** — 미머지 #987 이 007 고침 21 · 22 · OQ-D89 ~ D100 을 먼저 써서 우리 것을 고침 23 · OQ-D101 ~ D103 으로 바꿨다.
- **로컬 전체 검사 1 실패** — dev 한도를 올리고 배포 문서 표 · 계약 시험(`test_메모리_상한이_배포_문서_표와_같다`)을 같이 안 바꿨다. 이때 한도 합이 VM 실메모리와 같아지는 것(3904m vs 3906MiB)을 보고 caddy 를 256m → 128m 로 낮췄다.
- **백엔드 워커 터미널이 조용히 exited** — 고침 지시가 안 닿아 새 워커로 다시 발주했다.

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-10 | 예약 카드 = 사용자 배치 그대로 새로(다른 카드 부품에 맞추지 않음) · 말줄임은 이름만 · 재진 = `is_new` false · 모름 = 뱃지 없음(R11 뒤집음) | 사용자 |
| 2026-12-10 | 앱(Flutter)은 이번 작업에서 안 건드림 | 사용자 「앱은 신경 쓰지 마」 |
| 2026-12-10 | 수납 버튼 · 경고 = 수납필요 표시 · 단계 무관 · 취소 · 노쇼 제외 · 금액 = 그 줄 옵션 가격 | 사용자 「수납필요 체크가 뜨면 확인할 수 있잖아」 · 「추가할 때 가격이 있는데」 |
| 2026-12-10 | 「선불 차감」 줄 = 할인 금액 위 · 수납 완료 = 실입금(R49) 그대로 | 사용자 「할인 위에」 |
| 2026-12-10 | 바운스 = 직원 셸 화면만(문진 · 로그인 · 약관 · 에이전시 그대로) | 코디 기본값(문서 검수 W6 · 고객 폰 당겨서 새로고침) |
| 2026-12-10 | 진행 = 스펙 PR 머지 없이 Delivery 승인(코디 위임 receipt) → 코드 → QA | 사용자 「머지 없이 이슈 승인하고 … qa 한 다음에 알려줘」 |
| 2026-12-10 | caddy 128m · dev api 512m · worker 384m 를 같은 dev PR 로 | 사용자 「이번에 같이」 · 「dev 쪽도 살짝」 · 한도 합 3776m |
| 2026-12-10 | DAY CI: 로컬 `check.sh` 전체 → PR `skip-ci` → 머지 → dev 배포 | 사용자 「깃에서는 ci 안 돌릴 거야 · 시간 초과」 |

## 5. 날짜별 로그

- `2026-12-10` 피드백 4건 → 조사 1 · 2차(KOS 원문) → SPEC 개정 · 검수 2회 → Delivery #358 · #359 → BE · FE → 코드 검수 WARN 5 → 고침 → 로컬 QA PASS → 사용자 로컬 E2E 중 prod · dev 접속 불가 → caddy 복구 · 원인 조사 → 한도 고침 → 로컬 전체 검사 → #360 머지 · dev 배포 → 마감

## 6. 산출물

- spec PR: https://github.com/MediSolveAIDev/mediness/pull/988
- code PR: https://github.com/MediSolveAIDev/CENTURION_DAY/pull/360 (dev `7d00fdd5`)
- Delivery: CENTURION_DAY#358 · #359
- 리포트: `research-day-bug-fix.md`(1 · 2차) · `research-3-caddy-incident.md` · `planner-1-report.md` · `review-doc-1/2-report.md` · `delivery-1-report.md` · `code-1-be/fe-report.md` · `review-code-1-report.md` · `code-fix-1~4-*-report.md` · `qa-1-report.md` · `qa-1/`

## 7. 잔여

- **맥 실기 바운스 확인** — headless 는 계산 스타일만 봤다(셸 화면 overscroll none · 바탕 셸 색).
- 실물로 못 본 조합(시험으로만): 예약 · 접수 · 상담 · 귀가 단계 × 수납필요 · 취소 · 노쇼 × 수납필요 · `is_new` 모름 카드 · 15분 카드(OQ-R56 3줄 잘림).
- OQ-R54 `count` 빈 값(dev 132/1070 · group 99) = 옛 R54 유지 · OQ-R58 여러 회차 상품 · OQ-R55 다른 날 시술권 + 플래그 늦게.
- KOS 시술 추후수납 화면 「99,000 VAT 포함」 vs 실결제 108,900 — KOS 표기 확인.
- 이초진 방문 「KOS에서 수납 중」 = KOS 에 결제 대기 수납 건(13:04 생성)이 열려 있어서(규칙대로).
- 장애 후속(이번 범위 밖): VM apt 자동 작업이 14시대 KST · 메모리 경보(`memory.events max` · `oom_kill` · 한도 대비 사용률) · Azure VM · 디스크 Reader 권한 · OS 디스크 등급 · 과거 `sar` 열람. dev-worker OOM kill 2건(12-09 23:15 · 12-10 04:15 UTC)은 384m 로 올림.
- 앱(Flutter) 카드 · 수납 버튼은 그대로(앱 JSON 은 칸 추가만).

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-bug-fix/README|day-bug-fix]]
<!-- work-links:end -->
