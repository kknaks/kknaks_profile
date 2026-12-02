# delivery-1 결과 보고 — SPEC 커밋 · draft PR · 큰 묶음 3개 Delivery Issue 발행 · 승인

## 상태: done (승인 적용 — 다음 = 구현 · C 는 prepare-spec-baseline)

| 항목 | 값 |
|---|---|
| 커밋 전 고침 | 검수 5 L1(N-7 에 `day.emr.sync_purchase_history`) · L2(N-4 「실물 확인됨(전체 본문) · 메모만 본문 = OQ-W-15」) · L5(006 `:537 · 560` 「쓰기 큐 확인」 → `unknown` 마무리 · 「방 배정」 잇기) · lint 0 error |
| SPEC PR | **mediness#977**(draft · → main · 미머지) https://github.com/MediSolveAIDev/mediness/pull/977 |
| SPEC 커밋 | `40ccb38eae05177ae6eb2b4ce3e063eca2d464c2` — SPEC 1 + 고침 1 ~ 4 + 검수 5 L1 · L2 · L5 |
| Delivery 발행 커밋 | `09747d1e4e851da10601f623049356a3c7d82be8` — 30-work Spec Coverage · log · 같은 PR(push 함 · PR 본문 추적 정보 갱신) |
| pre-commit | 두 커밋 모두 통과(`--no-verify` 안 씀) |
| request baseline | `ae8effbc7e3c2715f48ab6e7e8aa0472f7b532c2`(fetch 한 origin/main) — 아래 「막힌 것」 1 |
| Delivery Issue | **CENTURION_DAY#315**(A 쓰기 원칙 · 쓰기 큐) · **#316**(B ext) · **#317**(C 펜차트) |
| 승인 | 셋 다 `--plan-approval-receipt`(human · kknaksss · 사용자 12-01 「이슈 머지 없이 승인해서 코드까지」) 적용 → **`plan-approved`** · 라벨 `delivery-plan:approved` · `execution-plan:ready` |
| next action | #315 · #316 = `implement-and-open-code-pr` · **#317 = `prepare-spec-baseline`**(spec-baseline:pending — 아래 2) |
| lint | `--strict` 0 error · products/day 0(두 커밋 다) |

**digest(v1 · L2)**

| Issue | key | plan_digest(승인) | contract_digest | 라벨 |
|---|---|---|---|---|
| #315 | `day/day-write-transaction-a-writes` | `sha256:6cd8784542479293eb56808bee2a23be0b63d02df5ec94411fe6ef59fcef1a39` | `sha256:6995c47eb9bffb12ab3492ec261b4e5b94f96be40bd3a104ee751a0e67925ce5` | execution-plan:ready · delivery-plan:approved · spec-baseline:ready |
| #316 | `day/day-write-transaction-b-ext` | `sha256:289f16dacf92d3b7c1db1578a1667227a2bc403dd73d8164712a706bb64991a0` | `sha256:09d0fb8b722544873c6efaabd8c031da5262108829b2ee24416cca4136649cf5` | 같음(#315) |
| #317 | `day/day-write-transaction-c-pen-chart` | `sha256:483ef0fe4614d313c9d7c44426a63320aed98fe7b93e776a4166fcbcd1f48854` | `sha256:6f6705ae7e841d670978a373fabe230f96dcb6a0d11ea8b95e642ab5888fa44e` | execution-plan:ready · delivery-plan:approved · **spec-baseline:pending** |

json · 생성기 = `delivery/`: `{a-writes,b-ext,c-pen-chart}-{request,plan,apply,approval,apply-v1-approved}-v1.json` · `.err` · `gen.py`

## 막힌 것 · 처리

1. **baseline**: 브리프는 baseline = SPEC 커밋 sha 였지만, 하네스는 「`spec_baseline_revision` = command 가 fetch 한 origin/main」만 받는다(`tools/harness/references/requests.md:3` · 앞 delivery-1 에서 같은 거절 exit 2 를 겪고 코디 답 a) 로 정함). 이번엔 처음부터 그 선례대로 했다: baseline = origin/main `ae8effbc` + target_delta · review_surface 첫 줄 「[계약 원천] PR #977 `40ccb38e` · main 판 근거 아님 · 머지 뒤 v2 재결속」. SPEC 커밋 sha 로 시도한 기록은 없다.
2. **#317 = spec-baseline:pending**: main 판에 DAY-SPEC-009 가 없어 하네스가 pending 으로 정했다. 승인은 적용됐고(`plan-approved`) next = `prepare-spec-baseline` — SPEC PR #977 머지 뒤 같은 key · v2 · 새 main SHA 로 재결속하면 ready 가 된다. 우회하지 않았다(코드 착수 = 코디 판단).
3. #315 · #316 은 CLI 가 `spec-baseline:ready` 로 정했다(main 판 target SPEC 이 stable) — 앞 작업과 같이 계약 원천 줄로 「main 판은 근거 아님」을 밝혔다.
4. Task projection(MCP) 안 함 · `30-work.md` 「Delivery Issues (derived)」 도구 블록 안 건드림(Spec Coverage 행만).
5. log.md 의 「(PR 전 · 코디가 PR)」 → 「mediness #977」은 **이번 작업 2026-12-01 행 5개만** 바꿨다(diff 확인).

## WP 표 (큰 묶음 3개 · 한 Issue 안에 BE · 웹 · 앱)

| WP | Issue | SPEC 절 | 의존(실제 순서만) | migration |
|---|---|---|---|---|
| A 쓰기 원칙 · 쓰기 큐 | #315 | 000 §2.2 전부 · §2.2.9 N-2 · N-4 ~ N-6 · 001 ⑱ · 002 ㉟(규칙 21 · 22 · 24 · 31 · 32 · 39 · 40 ⑥ · 41) · 003 ㉕ · 006 ⑱ · 007 고침 11 · 코드 문서 `AGENTS.md:110` · `backend-reliability.md:28` | 바닥 — B · C 가 이 위 | `external_outbox` 새 칸(`order_key` · `kind` · `confirm` · `error_kind`) · enum `unknown` · 0036 뒤 |
| B ext | #316 | 008 개정 ② · 고침 1 ~ 4 · 000 §2.2.5 검사 순서 · §2.2.9 N-1 | A 위(큐 확장 · 상태 종합 · `writeId`) | `partner_outbox` 드롭(A 뒤) |
| C 펜차트 | #317 | 009 전부 · 000 §3 07 표 셋 | A 위(큐 `kind` · 파일 · 여러 장 = 한 건) · P7 = B 의 `GET /writes/{writeId}` | 표 셋 · 캐시 표 둘 드롭(A 뒤) |

각 Issue 에 든 것: target_delta(SPEC 절 인용) · acceptance(A1 ~ A9+ · B1 ~ B9+ · C1 ~ C7+) · non_goals · review_surface · execution(code surface · dependencies · phases · verification · predeploy · rollback · open_questions).

- **완료 조건 공통**: 바꾼 파일 · 그 테스트만 + **PR 전 `scripts/check.sh` 한 번**(마지막) · **로컬 KOS 데모 지점 실물 e2e 1회**(A = 쓰기 1종씩 · B = ext 상담 메모 → KOS 상담 카드 「상담 메모」 칸 · C = 펜차트 업로드 · 삭제) · KOS 시스템 계정 로그인은 로컬 표시(`KOS_CLIENT_TAG=local`) · 끝나면 해제.
- **검수 5 L3**(상담 기록 없는 방문 메모 → KOS 상담 기록 생김) = #315 review_surface · Code PR · QA 시나리오 · **L4**(차티 상담 시작 uuid → 연동처 알림) = #316 review_surface 배포 전 단계 · **L6**(N-2 상태 대응 · C1 · OQ-W-15) = #315 review_surface · open_questions.
- **연동처 알림**(결정 C · OQ-Q43 · P4) = #316 · #317 predeploy(배포 전 단계 · 코디 몫).

## BE ↔ 웹 · 앱 · ext 계약 (SPEC 이름 그대로)

- 쓰기 결과 네 값 `pending` · `unknown` · `confirmed` · `failed` — 화면 `writeStatus` · 앱 `writeStatus` · ext `status` · `GET /api/ext/writes/{writeId}` 같은 뜻.
- 오류 코드: `kos_rejected` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · 409 `conflict`(반영 대기) · 409 `reservation_not_linked` · 400 `staff_not_found` · 404 `write_not_found` · `signed_agreement_not_found` · `template_not_found`.
- ext: 202 `{writeId, status}` · P3 202 `{writeId, status, signedAgreementIds}` · `X-Ext-Staff-Id` = DAY 직원 uuid(KOS 쓰기 ext 경로) · 검사 순서 = 000 §2.2.5.
- SSE 마무리 이름 `write_settled`(이름 제안 · 합칠지 = OQ-W-5).

## 되돌리기

- A: Code PR revert + migration downgrade(`unknown` 행은 `failed` 로 바꾼 뒤 enum 값 · 새 칸 제거) · 배포 전 반영 대기 행 0 확인.
- B: revert + partner_outbox 다시 만듦(데이터는 드롭 전 백업 덤프) · 연동처에 되돌림 알림.
- C: revert + 표 셋 드롭 · 캐시 표 다시 만듦 · 저장소 `agreement/…` 파일은 남김.

## 남은 사람 gate

- 구현(#315 → #316 · #317) · Code PR review-delivery · 머지 · 배포.
- SPEC PR #977 머지(구현 끝난 뒤) → 셋 다 같은 key · contract_version 2 · 새 main SHA 로 재결속(#317 은 그때 ready).
- 배포 전 연동처 알림(OQ-Q43 · P4 · 검수 5 L4) · `event_log ext_reservation` 행 수 1회(결정 D) · 남은 `partner_outbox` 행 정리(OQ-Q40).
- 구현 전 데모 확인: OQ-W-11 · W-15 · P8.
