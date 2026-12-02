# [planner] SPEC 커밋 · draft PR → 큰 묶음 3개 WP · Delivery Issue 발행 · 승인

같은 터미널(앞 맥락 그대로). Delivery 절차: `start-delivery` 스킬 · `rules/delivery-workflow.md` · `tools/harness/references/requests.md`(이 워크트리). 선례(꼴 참고): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-reservations-fix2/planner-delivery-1-instructions.md` · 같은 폴더 `delivery-1-report.md` · `delivery/`(plan · apply · approval json).

문서 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(branch `kknaksss/day-write-transaction-spec` · base `origin/main` `ae8effbc` · 미커밋 = SPEC 1 + 고침 1 ~ 4 · 검수 5 PASS)
코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(origin/dev `dbd930fb` · 변경 없음)

## 0. 커밋 전 가벼운 고침(검수 5 L1 · L2 · L5 — `review-doc-5-report.md` 고칠 방향 그대로)

L1 N-7 에 `day.emr.sync_purchase_history` 한 줄 · L2 N-4 「실물 확인됨(전체 본문) · 메모만 본문 = OQ-W-15」 · L5 006 `:537 · 560` 「쓰기 큐 확인」 → 「`unknown` 마무리 · 「방 배정」 잇기」. lint 0 error.

## 사용자 결정(12-01 · 다시 열지 마라)

- SPEC PR 은 **머지하지 않는다**(draft · `spec-baseline:pending`).
- Delivery Issue = **큰 묶음 3개**(사용자 「이슈는 잘게 쪼개지 말고」). 한 이슈 안에 BE · 웹 · 앱이 같이 든다:
  - **A. 쓰기 원칙 · 쓰기 큐** — 000 §2.2 전부(계정 · 상태 `unknown` · 순서 키 · 한 행 여러 호출 · 파일 · 2xx 뒤 다시 읽기 1초 × 6초 · 409 `conflict` · 검사 순서 · 직원 토큰 없음 바로 실패 · 연결 없는 병원 갈래 · 6초 대기 → SSE) · 현황판 쓰기(002 개정 ㉟ · 차트 저장 규칙 31) · 예약 상세 쓰기(007 고침 11 · 취소 내부 경로 · [다시 시도] 없앰) · 공지(006 ⑱) · 여권(→ 큐) · 시술전후사진(→ 큐 · 삭제) · 사진 가져오기 = 시스템 계정 · 앱 응답(003 ㉕) · 고객 차트 예약 메모 N-4 · 상담 기록 메모 N-6 · 데스크 수납 시술권 N-2(→ external_outbox) · config 문서(`AGENTS.md` · `docs/development/backend-reliability.md` 의 「외부 쓰기를 기다리지 않는다」 갱신)
  - **B. ext** — 008 개정 ②: `POST /reservations` 제거(PartnerBooking · 임시 고객 흐름 · `pending_bookings` 등 research §7) · `partner_outbox` 없앰 · `X-Ext-Staff-Id` 필수 uuid · 검사 순서 · 언어 · 오더 메모 · 상담 메모(첫 상담) → 직원 계정 · 큐 · 차티 상담 시작 N-1 · 고객 방문 이력 = 내부 `get-schedule-summaries` · `GET /writes/{writeId}` · **ext OpenAPI(Swagger) 전부**(설명 글 · 헤더 · 응답 · 오류 코드 `conflict` · `staff_login_required` · `reservation_not_linked` · 수납 · 상담 시작)
  - **C. 펜차트** — 009 전부(테이블 셋 · `external_ref` · 저장소 `agreement` · ext P1 ~ P7 · KOS 등록 · 삭제 · 32 hex · 백필 「펜차트 템플릿」 단계 · `partner_agreement_catalog` · `partner_visit_agreements` 없앰)
  - 의존: B · C 는 A 위에서(쓰기 큐 확장 · 상태 조회). 그 밖 순서는 실제로 닿는 것만.
- **테스트 = 건드린 부분만**(WP 완료 조건에 「바꾼 파일 · 그 테스트만」) + **PR 전 CI 같은 전체 검사 `scripts/check.sh` 한 번**(마지막).
- 완료 조건에 **로컬 KOS 데모 지점 실물 e2e 1회**(쓰기 1종씩 · 펜차트 업로드 · 삭제 · ext 상담 메모 → KOS 화면 상담 메모 칸) · KOS 시스템 계정 로그인은 로컬 전용 표시로 하고 끝나면 해제(5기기 공유).
- 검수 5 L3(상담 기록 없는 방문 메모 = 상담 기록 생김 → 화면 · QA 알림) · L4(차티 상담 시작 uuid → 연동처 알림) · L6 은 WP 에 적어라. 연동처 알림(결정 C · OQ-Q43 · P4)은 **배포 전 단계**로 WP 끝에.
- migration: dev head(0036) 뒤에 이어 붙임 · 번호 · 되돌리기 WP 에.

## 할 것

1. 0 을 고친 뒤 SPEC **커밋 · push · draft PR**(→ `main`). 제목 예 `docs(day): DAY ↔ KOS 쓰기 원칙(계정 · 쓰기 큐 하나 · 2xx 판정 · 쓰기 트랜잭션) + 펜차트 (SPEC-000 ⑦ · 001 ⑱ · 002 ㉟ · 003 ㉕ · 006 ⑱ · 007 고침 11 · 008 ② · 009 신규)`. 본문은 앞 PR(#974) 꼴. **머지하지 마라.** pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고에 적어라.
2. WP 3개(A ~ C) — 각 WP: 범위(SPEC 절 인용) · BE ↔ 웹 · 앱 · ext 계약(SPEC 이름 그대로) · 완료 조건 · migration · 되돌리기 · 의존.
3. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline = 1 의 커밋 sha(`spec-baseline:pending`). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/delivery/`.
4. **승인까지 한다** — 사용자 12-01 「이슈 머지 없이 승인해서 코드까지」: SPEC PR 은 머지하지 않고, Delivery L2 승인 receipt 를 적용해 이슈를 승인 상태로 만든다(선례 `a-board-approval-v2.json` · `apply-v2-approved` 꼴). 막히면 우회하지 말고 출력 그대로 보고.
5. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(PR 번호 · Issue 번호) → 커밋 · push 해서 같은 PR 에 얹어라(lint 0 error).

## 금지
코드 수정 · SPEC 계약 변경(필요하면 멈추고 보고) · PR 머지 · 공개(open) KOS 호출 · 화면 문구 짓기 · 이슈를 3개보다 잘게 쪼개기.

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/delivery-1-report.md` — SPEC PR 번호 · baseline sha · Issue 번호 3 · 승인 상태 · WP 표 · 막힌 것. 완료 보고는 처음 브리프 §9 두 채널 그대로(subject 「planner 완료: Delivery 1」).
