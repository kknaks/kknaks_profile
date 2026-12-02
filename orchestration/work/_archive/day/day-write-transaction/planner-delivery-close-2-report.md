# planner-delivery-close-2 결과 보고 — review-delivery 다시(증거 메움) · 닫기

- 작업: day `planner` · task `task_d0d892b3b84a` · dispatch `ctx_9e7093fceed3` · 2026-12-02
- 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` · 브랜치 `kknaksss/day-write-transaction-close`
- 앞 보고: `planner-delivery-close-report.md`(v2 재결속 · 재승인 · 첫 review 거절)

## 상태: done

| Issue | review-delivery(merged · #318 head `3e773f94` · merge `03262824`) | pass | 상태 · 라벨(gh 확인) |
|---|---|---|---|
| [#315](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/315) A 쓰기 원칙 · 큐 | **거절 그대로** — exit 2 `conformant review requires passing evidence for every Contract Acceptance` · apply 안 함(우회 안 함) | 10/12 | **CLOSED**(코디 결정 · #306 방식) · execution-plan:ready · delivery-plan:approved · spec-baseline:ready |
| [#316](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/316) B ext | `--plan` exit 0 → `--apply` **recorded** · next `run-spec-sync` | 11/11 | **CLOSED** · + **implementation:conformant** · spec-sync:pending |
| [#317](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/317) C 펜차트 | 같음 | 9/9 | **CLOSED** · + **implementation:conformant** · spec-sync:pending |

version · digest 는 앞 보고 그대로(contract v2 · contract_digest #315 `sha256:543d746a…` · #316 `sha256:2f4d99e4…` · #317 `sha256:a47f2c93…`).

## 메운 증거(코디 제공 · 앞 보고의 빈 칸)

| Issue | Acceptance | 증거 |
|---|---|---|
| #316 | B1 | 코디 prod DB 읽기 12-02(배포 전): `event_log` `type like 'ext_reservation%'` = 0건 · `partner_outbox` = 0건 + `test_ext_contract.py:96` |
| #316 | B9 | `qa-3-report.md` ext 상담 시작 → `GET /writes` confirmed 1.26초 · KOS `CONSULTATION` + code-fix-1 데모(언어 · 상담 메모 · 오더 메모) |
| #317 | C3 | 코디 dev 실물 12-02: P1 200 분류 5 · 양식 7 · P2 200 PNG 919,634 바이트 · 백필 7 · Blob 7/7 |
| #317 | C4 | qa-3 P3 2장 202 · P7 confirmed 1.32초 · 실패 꼴(헤더 없음 400 · 없는 양식 400) · 같은 키 = 같은 writeId + 재시도 키 테스트 |
| #317 | C5 | qa-3 P4 살아 있는 행만 · P5 sha256 같음 · P6 → confirmed → 소프트 삭제 · 지운 id 404 |
| #317 | C6 | qa-3 KOS `source=AGREEMENT` 2행(32 hex 이름) → P6 → KOS `deleted:true`(OQ-P8 삭제 칸 확인) |

증거 파일: `delivery/review-v2b-merged-{315,316,317}.json` · plan/apply 결과 `review-v2b-merged-{plan,apply}-*.json` · 생성기 `gen-review-v2b.py`.

**주의(pass 로 둔 것의 범위)**: 코디가 「메움」으로 정한 칸을 pass 로 넣었다. qa-3 가 직접 보지 않은 하위 조건이 있다 — C4 의 KOS 4xx = 행 없음 · 파일 지움 · 연결 없는 병원 바로 행, C5 의 반영 대기 id 404 · 반영 대기 409 `conflict`, B9 의 ext 오더 메모(직원 경로 스크립트로만). 이 조건들은 pytest(`test_pen_chart_request_key` 등) · 코드 검수 쪽 근거로 기댔다.

## 남은 undetermined (#315 · 우회 안 함)

| Acceptance | 왜 |
|---|---|
| A6 연결 없는 병원 | Acceptance 글 「같은 조작이 큐 행 없이 DAY 만」 ≠ SPEC-000 §2.2.0 이번 범위(예약 상세 쓰기 · 예약 요청 [예약 생성] = 503 `kos_unavailable` · 데스크 수납 = `awaiting_desk` — DAY 원장 쓰기 = 다음 작업) |
| A9 실물 e2e | 여권 스캔 실기기 e2e 기록 없음(나머지 = qa-2 · code-fix-1 · code-fix-8) |

## 닫기 코멘트(셋 공통 머리)

「CENTURION_DAY#318 dev 머지 `03262824`(head `3e773f94`) · SPEC mediness#977 `a41bcaec` · contract v2 재결속 · 재승인 적용(사용자 12-02 「이제 마감 처리하자」) · migration 0037 ~ 0040 · dev 배포 · prod 배포 대기(펜차트 = 배포 뒤 명동점 `--stage pen_chart`)」 + #316 · #317 = conformant · 메운 증거 경로 / #315 = 거절 · 남은 A6 · A9 · 코디 결정으로 닫음 · 이 보고 경로.

## 30-work · log · 커밋

- `30-work.md` Spec Coverage 7줄(SPEC-000 · 001 · 002 · 003 · 006 · 007 · 008): 「conformant 거절 · Issue OPEN(닫기 = 코디 판단)」 → 「#316 · #317 = implementation:conformant · #315 = 거절(A6 · A9) · 셋 다 **CLOSED**(#315 = 코디 결정)」 · SPEC-009 행: → 「implementation:conformant · **CLOSED**」 · 구현 상태 `in_dev` 그대로(→ done 은 spec-sync 단계).
- `log.md`: wp-status 한 줄.
- 커밋 **`4a0471f3d906f9313144fb67647645ad196e732b`** · push `kknaksss/day-write-transaction-close`(remote = HEAD) · PR 은 코디.
- lint `--strict` = 0 error · products/day 0 warn.

## 남은 것

- spec-sync 하네스 단계(`run-spec-sync` · 라벨 `spec-sync:pending`)는 지난 마감들처럼 안 탐 — SPEC 은 spec-sync 1 ~ 5 로 이미 코드에 맞춤.
- prod 배포(사용자 저녁) · 배포 뒤 명동점 펜차트 백필.
- #315 A6 의 Acceptance 글 · A9 여권 스캔 실기기는 다음 작업(DAY 원장 쓰기 · 앱 실기기) 때.
