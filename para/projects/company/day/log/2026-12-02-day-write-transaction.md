# 작업 요약 — day-write-transaction (day)

기간: `2026-12-01` ~ `2026-12-02`
결과: Code PR CENTURION_DAY#318 dev 머지(`03262824`) · dev 배포 · dev 펜차트 백필(Blob 7) · SPEC mediness#977(`a41bcaec`) · 마감 #978(`0486be1d`) · Delivery #315 ~ #317 닫음. **prod 배포는 사용자 12-02 저녁**(배포 뒤 명동점 `--stage pen_chart`).

## 1. 무엇을 했나

펜차트(KOS 동의서 양식)를 ext 로 외부 서비스에 주고, 외부가 작성한 서명본을 받아 우리 저장소와 KOS 에 넣는 일로 시작했다(12-01). 레퍼런스(`reference/2026-12-01-pen-chart` — 데모 5 · 7 · 명동점 5 · 64)와 작성 · 업로드 HAR 을 받는 중에, 「사진은 왜 쓰기 큐를 안 쓰냐」 · 「어떨 때는 시스템 계정 어떨 때는 직원 계정」이 나왔다. 확인해 보니 DAY → KOS 쓰기가 화면마다 다른 길(큐 · 직접 호출 · `partner_outbox`)과 다른 계정으로 나가고 있었다.

- 사용자가 **원칙 5줄**을 먼저 고정했다: ① 읽기 = 시스템 · 쓰기 = 그 직원(ext 는 `X-Ext-Staff-Id`) ② DAY → KOS 쓰기는 `external_outbox` 하나 ③ 2xx = 성공 · 4xx = 실패 · 2xx 면 바로 다시 읽어 확인 ④ 쓰기 한 건 = DAY + KOS(KOS 실패면 DAY 도 실패 · 5xx · 시간 초과만 `unknown`) ⑤ ext `POST /reservations` 제거.
- 범위를 펜차트 + 비포애프터 사진 + 여권 + 공지 + ext 3종 + 현황판 즉시 확인([복귀하기] 10초)으로 묶었다. 「예약 상세 15개 · 데스크 수납을 DAY 가 먼저 쓰는 꼴로」는 다음 작업으로 뺐다.
- KOS 호출 전수 조사 → SPEC(000 §2.2 정본 · 009 펜차트 신규 · 001 · 002 · 003 · 006 · 007 · 008 개정) · 검수 6회 → Delivery 큰 묶음 3개(#315 A 쓰기 원칙 · 큐 · #316 B ext · #317 C 펜차트) → BE · 웹 · 앱 구현 → 레드팀 2회(fable) → 코드 검수 3회 · 로컬 실물 QA 2회 → 고침 11회 → #318 dev 머지(`03262824`) · 배포 · dev 펜차트 백필(Blob 7장).
- 사이드: KOS HAR 107개를 한곳에 모아 KOS 경로 → HAR 역색인 · OpenAPI 147 경로(`~/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/` · 로컬), 외부 연동처 공지 · DAY 개발자 안내 문서 2개(`reference/2026-12-02-day-write-principles/`), 명동점 prod 예약 화면 확인(VM 프록시), prod 원장 호출 거짓 실패 조사.

## 2. 적용한 기술·개념

- **쓰기 판정 = 2xx 뒤 바로 다시 읽기 · 재전송 없음 · `unknown` 은 동기화가 마무리** · [[external-write-queue]]
  - 왜 이걸 골랐나: 앞 꼴은 2xx 를 받고도 10초 동기화가 맞춰 볼 때까지 「반영 중」이었고, 안 맞으면 재전송했다. 그래서 [복귀하기]가 10초 뒤에 떴다. 사용자 「200 을 믿고 다시 api 요청해서 확인하면 되잖아」 → 2xx 직후 그 API 를 1초 간격 6초 다시 읽고, 4xx 는 바로 실패, 5xx · 시간 초과만 `unknown`. 재전송은 없앴다(KOS 에 이중 쓰기를 남긴다). 화면은 6초 기다리고 넘으면 SSE `write_settled` · 앱은 `GET /api/writes/{writeId}` 1초 폴링 · ext 는 202 + 같은 조회.
  - 무엇이 어려웠나: 실물 QA 에서 확인이 6.4초 걸렸다. 원인은 「동기화 잠금 대기」라는 내 추정이 아니라 **다시 읽기가 읽을 일정을 모르는 것**이었다(고침 8 → 0.6초). [복귀하기]는 10초 → 2.06 ~ 2.20초.
  - 근거: `research-1-kos-calls.md` · `qa-2-report.md` · `code-fix-8-be-report.md` · SPEC-000 §2.2

- **확인 조건이 원천의 사람 조작에 밀린다 — 「밀려남」도 확인** · [[external-write-queue]]
  - 왜 이걸 골랐나: prod 원장 호출 2건이 `failed` 였는데 호출은 KOS 에 들어갔다. 확인 조건이 「호출 뒤 status = WAITING」 하나뿐이었고 원장이 KOS 에서 9초 안에 수락해 READY 로 지나갔다. 재전송 2회가 호출 시각을 두 번 덮었다. 새 꼴에서도 1초 안 수락이면 `unknown` 180초 + 그 방문 409 로 더 나빠질 수 있었다. 「KOS 가 이미 다음 단계(READY · DONE + 호출 전에 없던 집도의)」면 confirmed 로(`call_overtaken`) 넣었다.
  - 무엇이 어려웠나: 「호출 없이 통과」를 막으려 호출 전 집도의와 비교한다. 그래서 호출 전부터 붙은 원장의 선수락은 여전히 `unknown`(검수 3 W1 — 운영 데이터 문제 없음 · 알고 감).
  - 근거: `prod-call-1-report.md` · `code-fix-10-be-report.md` · `review-code-3-report.md`

- **반영 대기 중 같은 대상 쓰기 = 409** · [[pending-write-action-guard]]
  - 왜 이걸 골랐나: 큐에 `pending` · `sent` · `unknown` 이 있는 대상(방문 등)에 다음 KOS 쓰기를 받으면 순서가 엇갈린다. 예약 상세의 D52 를 모든 화면 쓰기로 일반화했다(검수 1 F1). 잠금 순서 = 병원 → 순서 키 → 방문 → 행.
  - 무엇이 어려웠나: 처음엔 409 가 빈 토스트였다(글자 OQ). 마지막에 사용자가 「고객이 알 수 있게」로 글자를 정해 6코드를 채웠다.
  - 근거: SPEC-000 §2.2.5 · `toast-1-instructions.md`

- **공유 시스템 계정 = 공유 토큰만 · 경로마다 sign-in 금지** · [[shared-service-account-quota]]
  - 왜 이걸 골랐나: 사진 가져오기가 시스템 계정으로 매번 새로 sign-in 했다. 사진 탭 5번 = 로그인 5개 = 5기기 한도를 채워 prod · dev 서버 로그인을 연쇄로 끊는다(qa-2 F1). 시스템 계정 경로를 전부 Redis 공유 토큰으로 · 동시 401 은 다시 받기 1회(sign-in 5 → 0).
  - 근거: `qa-2-report.md` F1 · `code-fix-9-be-report.md`

- **원장 = DAY · KOS 는 덧붙임 — 연결 없는 병원 갈래**
  - 왜 이걸 골랐나: 사용자 「나중에 KOS 는 제거하고 독자 DAY 로」. 펜차트 원장을 DAY 표 셋 + Blob 으로 두고 KOS id 는 `external_ref` 에만. 연결 없는 병원은 같은 응답 모양으로 큐 없이 바로 confirmed. 다만 예약 상세 15개는 지금 KOS 가 만들고 동기화로 들어오는 구조라 503 그대로(다음 작업).
  - 근거: SPEC-000 §2.2.0 · SPEC-009 · `_RESUME.md` §2 A6

- **시드 = 마이그레이션이 아니라 백필 단계**
  - 왜 이걸 골랐나: 처음엔 「Blob 에 미리 올리고 마이그레이션에 포함」이었는데, 병원마다 다른 KOS 데이터(dev 데모 · prod 명동점)를 넣는 일이라 기존 백필 스크립트에 `--stage pen_chart` 로 넣었다. 다시 돌려도 같고(upsert · sha256), 마이그레이션은 표만.
  - 근거: `services/pen_chart_backfill.py` · dev 실행(받음 7 · Blob 7/7 크기 일치)

## 3. 막혔던 것 / 사고

- **원칙 없이 시작해 길이 갈렸다** — 펜차트 하나를 보다가 사진 · 여권 · 공지 · ext 가 다 다른 길로 KOS 에 쓰고 있음을 알았다. 사용자 「원칙 안 정해지니까 중구난방」. 원칙 5줄을 먼저 고정한 뒤에야 SPEC 이 닫혔다(그 전 논의가 길게 돌았다).
- **내 오판 정정 다섯** — 「external_outbox 즉시 확인 없음」(D53 있음) · 「상담 메모 = 네 번째 칸」(KOS 상담 카드 상담 메모) · 「가장 최근 상담」 기본값(데모 실물 = 첫 상담) · 「데스크 수납 503」(실은 `awaiting_desk`) · 6.4초 원인 「잠금 대기」(실은 읽을 일정 모름). 열어 보지 않고 말한 것들이다.
- **실물 확인마다 새 결함** — 테스트 · 레드팀을 통과한 뒤에도 실물 QA 가 귀가 500 · 6초 확인 · 시스템 sign-in 연쇄를 냈고, prod 조사가 원장 호출 판정을 냈다. 고침이 11번까지 갔다. 사용자 「왜케 오래 걸려」.
- **죽은 워커를 하트비트로 믿음** — 코드 검수 3 reviewer 터미널이 리포트 없이 `exited` 였는데 하트비트만 보고 진행 중이라 했다. 다시 띄워 검수를 처음부터 했다.
- **check.sh 를 늦게 돌림** — 초기 고침에서 전체 검사를 PR 직전에야 돌려 Taut 16 · mypy 가 몰렸다. 이후 보고 전 check.sh 를 지시서에 넣었다.
- **문서 grep 이 같은 뜻의 다른 말을 놓침** — OQ-W-5(글자 미정)를 닫았는데 옛 줄이 7곳 · 다시 1곳 남아 검수 7 · 8 이 FAIL. 낱말 하나로 grep 하면 「앱도 미정」을 못 잡는다.
- **Docker 엔진 멈춤 · 명동점 KOS 403(테넌트 IP)** — 강제 재기동 · VM SOCKS 프록시 + headless 로 우회.

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-01 | 원칙 5줄(계정 · 큐 하나 · 2xx 판정 · 쓰기 트랜잭션 · ext 예약 쓰기 제거) | 사용자 「지금 안 잡으면 계속 어긋날 것」 |
| 2026-12-01 | 이관 범위 = 펜차트 · 사진 · 여권 · 공지 · ext 3종 · 현황판 즉시 확인 / 예약 상세 · 수납 = 다음 작업 | 사용자 |
| 2026-12-01 | 펜차트 시드 = 백필 단계(마이그레이션은 표만) | 사용자 「다 스크립트 있었는데」 |
| 2026-12-01 | 예약 취소 = 내부 `cancel-reservation`(`CANCELED`) · 서명본 삭제 = `delete-visitor-images` · 상담 메모 = 첫 상담 | HAR · 데모 실물 |
| 2026-12-01 | 공개 API 남김 = 문진 3개만 | 사용자 「나로 가자」 |
| 2026-12-01 | 반영 대기 중 같은 대상 KOS 쓰기 = 409 | 검수 1 F1 · 사용자 「추천으로」 |
| 2026-12-02 | ext 폴링 1초 · 최대 180초 · P3 키 = 병원 + 키 | 코디 · 검수 |
| 2026-12-02 | 원장 호출 「밀려남」 = confirmed(#318 고침 10 · prod 핫픽스 따로 안 함) | 사용자 「그렇게 가자」 |
| 2026-12-02 | 배포 = dev 만(prod 는 저녁) · 오류 토스트 글자 6 · 문서 2개 = profile | 사용자 |
| 2026-12-02 | 확정 스레드에 외부 새 글 → 예약 요청 목록에 다시(상태 그대로 · 「확정」 배지) | 사용자 「가만 해도 되지 않아」 |

## 5. 날짜별 로그

- `2026-12-01` 펜차트 레퍼런스 · HAR · 쓰기 원칙 5줄 · KOS 호출 전수 조사 · SPEC(검수 1 ~ 5) · Delivery #315 ~ #317 · 코드 착수(dev `dbd930fb`) · BE · 웹 · 앱 구현 · 코드 검수 1 · 2
- `2026-12-02` 레드팀 1 · 2(fable) · KOS HAR 라이브러리 · 문서 2개 · 고침 4 ~ 11 · QA 1 · 2 · 명동점 prod 확인 · prod 원장 호출 조사 · 코드 검수 3 PASS · 토스트 글자 · 확정 스레드 목록 · #318 dev 머지 `03262824` · dev 배포 · dev 펜차트 백필 · spec-sync 3 ~ 5 · 검수 7 · 8 · #977 main 머지 `a41bcaec` · Delivery 마감(하네스 증거 부족 거절 → prod 읽기 · qa 실물 3 으로 메움 → #316 · #317 conformant · 셋 다 닫음) · #978 `0486be1d`

## 6. 산출물

- spec PR: MediSolveAIDev/mediness#977(`a41bcaec`) · 마감 #978(`0486be1d` — Delivery v2 재결속 · #316 · #317 conformant · #315 A6 · A9 undetermined · 셋 다 닫음)
- code PR: MediSolveAIDev/CENTURION_DAY#318(dev `03262824` · Delivery #315 · #316 · #317)
- 레퍼런스: `reference/2026-12-01-pen-chart/`(README · fetch_pen.py · catalog — 이미지 · HAR 은 로컬만) · `reference/2026-12-02-day-write-principles/`(외부 연동처 공지 · DAY 개발자 쓰기 안내) · KOS HAR 라이브러리(메인 로컬 `reference/2026-12-02-kos-har`)
- `kknaksss/day-write-transaction-close` → `main`
  - `4a0471f3` docs(day): 쓰기 원칙 Delivery 마감 2 — #316 · #317 conformant · #315 A6 · A9 undetermined · 셋 다 CLOSED
  - `19021f54` docs(day): 쓰기 원칙 Delivery #315 · #316 · #317 v2 재결속(main a41bcaec) · Spec Coverage = Code PR #318 · in_dev (review = conformant 거절 · Issue 열림)
- `kknaksss/day-write-transaction` → `dev`
  - `3e773f94` fix(day): 「예약 요청」 목록 — 확정 스레드 카드는 「확정」 배지 (고침 3 · 사용자 12-02 가 후속)
  - `28f5a10e` fix(day): 확정 스레드에 안 읽은 외부 글이 오면 「예약 요청」 목록에 다시 듦 (사용자 12-02 가)
  - `74fc1da5` fix(day): 쓰기 원칙 오류 토스트 글자 채움 — conflict · staff_login_required · blocked · unknown_timeout · unsupported · 500 (웹 · 앱)
  - `f3c69c13` fix(day): 원장 호출 확인 — KOS 가 이미 수락(READY · DONE + 새 집도의)이면 confirmed (prod 조사 C)
  - `ff479d55` fix(day): 시스템 계정은 공유 토큰만 — 사진 가져오기 sign-in 연쇄 (qa-2 F1)
  - `cf2eba05` fix(day): 2xx 뒤 다시 읽기가 읽을 일정을 늘 알게 — 쓰기 확인 6 ~ 10초 (qa-1 O1)
  - `94adccfd` fix(day): 귀가 처리 500 · 방 배정 이름 원천 (qa-1 B1 · B2)
  - `9eb5e5a0` fix(day): 펜차트 P3 Idempotency-Key 범위를 병원 + 키로 (문서 검수 F1)
  - `1561f183` feat(day): DAY ↔ KOS 쓰기 원칙 — 쓰기 큐 하나 · 2xx 판정 · 쓰기 트랜잭션 · ext 정리 · 펜차트 (#315 · #316 · #317)
- 리포트: `research-1-kos-calls.md` · `review-doc-1 ~ 8-report.md` · `review-code-1 ~ 3-report.md` · `redteam-1 · 2-report.md` · `qa-1 ~ 3-report.md` · `prod-call-1-report.md` · `planner-delivery-close(-2)-report.md` · `code-fix-1 ~ 11-*-report.md`

## 7. 잔여

- **prod 배포(사용자 저녁)** — 배포 뒤 명동점 `python -m runtime.backfill --hospital {명동점 uuid} --from {이번 달} --stage pen_chart`(dry-run 먼저) · prod `event_log` ext_reservation 행 수 · `partner_outbox` 0 확인
- Delivery #315 A6(연결 없는 병원 Acceptance 글 ≠ SPEC §2.2.0 범위) · A9(여권 스캔 실기기) undetermined 로 닫음 · #316 · #317 `spec-sync:pending` 라벨 남음
- 서명본 삭제 뒤 DAY 저장소 파일이 지워지는지 직접 안 봄(계약 = 행 소프트 삭제 · qa-3)
- qa-3 가 데모 테스트 고객에 남긴 것: 귀가한 방문 1(일정 `6c7b34ba…`) · KOS 상담 1 · DAY dev `partner_consultation_start` 1
- 백필 실제 실행 끝 aiohttp 「Unclosed client session」 경고(세션 안 닫음)
- 원장 호출: 호출 전부터 붙은 원장의 KOS 선수락 = `unknown` 180초(W1 · 알고 감)
- 데모 「테스트」 고객 12:00 예약 미결제 초안 구매 1건(0원) · 언어 en 흔적 · 상담 2건 시험 글자
- dev 사용자 e2e: [복귀하기] · 원장 호출 · 토스트 · 확정 스레드 목록
- 다음 작업: DAY 원장 쓰기 — 예약 상세 15개 · 데스크 수납을 「DAY 가 값을 쓰고 → KOS → 실패면 되돌림」 · KOS 없는 병원(503 해제) SPEC 부터

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-write-transaction/README|day-write-transaction]]
<!-- work-links:end -->
