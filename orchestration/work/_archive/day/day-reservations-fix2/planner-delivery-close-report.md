# planner-delivery-close 결과 보고 — Delivery #306 · #307 · #308 · #309 재결속 + 닫기

## 상태: done

- 네 Issue 를 같은 key · **contract v2** 로 재결속했다.
  - baseline = 머지된 main `f62c58abd42db8f0d65763af8128329c34770245`(#974) · `spec-baseline:ready`
  - 「[계약 원천] 미머지 PR」 줄을 뗐다(target_delta · review_surface).
  - scope_delta = F2 `pending_action` · W1 409 공용 · W2 / N2 다시 누름 · W3 · W4 · W5 `dial_nations` · 2루프 L2 동행 하위 메뉴 · L3 원내 현황 카드 이동 · 유입 FUNNEL
  - 묶음마다 `[v2]` 줄: A = L2 · L3 · B = F2 · W1 ~ W5 · FUNNEL · C = 보내는 중 모달 · F-3 · D = 변화 없음
- **재승인 적용** — 사용자 12-01 「우리꺼 마감하자! 개념 스펙 이슈 등 다 마감 하자」 · receipt `reviewer_type human · kknaksss`
- review-delivery: **#307 · #308 · #309 = `implementation:conformant`**
- #306 = A3 · A5 undetermined
  - 하네스가 conformant 를 거절했다: exit 2 `{"error": "conformant review requires passing evidence for every Contract Acceptance", "status": "conflict"}`
  - 코디 답 a) 대로 우회하지 않았다 · 닫기 코멘트에 기록했다.
- **넷 다 CLOSED.**

## Issue 마다

### 버전 · 상태

| Issue | key | version | 상태 |
|---|---|---|---|
| [#306](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/306) A 현황판 | `day/day-reservations-fix2-a-board` | 1 → **2** | **CLOSED**(사용자 지시 · A3 · A5 undetermined) |
| [#307](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/307) B 쓰기 흐름 | `day/day-reservations-fix2-b-writes` | 1 → **2** | **CLOSED** |
| [#308](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/308) C 상세 표시 | `day/day-reservations-fix2-c-detail` | 1 → **2** | **CLOSED** |
| [#309](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/309) D 문진 /q | `day/day-reservations-fix2-d-questionnaire` | 1 → **2** | **CLOSED** |

### digest · 라벨(gh 확인)

| Issue | plan_digest(승인) | contract_digest | 라벨 |
|---|---|---|---|
| #306 | `sha256:c5ae67892b2f2a0c2e898eb48d7fa075bd49f27998ab48b8024c77ed282c0c1b` | `sha256:f62b97aab87938cc6b384a8bb1c8698944c33a7a170d1f47dd1bf61b67af40de` | execution-plan:ready · delivery-plan:approved · spec-baseline:ready(implementation 라벨 없음) |
| #307 | `sha256:0bec8cacf571fed62e028466b54cb8f9af4c35982b44bb2b41330826e5eda5f6` | `sha256:f4df8807563c2b341022b2be3dc16f5a66b0f3a9acc55ef7245613d462633ed9` | + implementation:conformant · spec-sync:pending |
| #308 | `sha256:2d03c7785cb1ba93fa37a17a51559c4d9a710a2c26be2708de4264b1cee6ea9d` | `sha256:cbc7b744082e98807a3beeeb2b1718f454358ebfb2f746641e29e1790d851fd5` | 같음(#307) |
| #309 | `sha256:3cebac81bad2a4df256a81390278504a5e97683d2e9d9763770e3dc6b4496964` | `sha256:af6dfd78d559dd3b5d69737e6f124344b51e558ad8ae34a914766ed0c7e9d5f4` | 같음(#307) |

## harness 흐름 (json = `delivery/`)

1. `start-delivery --plan`(v2 · `f62c58ab`): 넷 다 exit 0 · ready · `review-required`(`*-plan-v2.json`)
2. `--apply`: `scope-delta-recorded` · next `review-delivery-plan`(재승인 요구 · `*-apply-v2.json`)
3. 승인 receipt(`*-approval-v2.json`)를 `--plan-approval-receipt` 로 적용 → 넷 다 `plan-approved` · next `implement-and-open-code-pr`(`*-apply-v2-approved.json`)
4. `review-delivery`(merged · per_spec 전부 `none`):
   - #306 = code_pr **312**(L2 · L3 마지막 PR) · head `2051ec55` · merge `eeca5301`
   - #307 ~ #309 = code_pr **311** · head `139e9a8f1c2a845e13747064dc8d812c8ea24707` · merge `712eecd239754592f7fb2567b2c89d44ec5c5402`
   - #307 · #308 · #309: `--plan` → `--apply` = `recorded` · next `run-spec-sync`
   - #306 `--plan` = exit 2 conflict(위) → apply 안 함
5. Issue 닫기: harness 에 닫기 명령이 없어 `gh issue close` + 코멘트로 닫았다.
   - 공통 문구: 「CENTURION_DAY#311 dev 머지 `712eecd2` · #312 `eeca5301` · 핫픽스 #310 `48f224c3` · SPEC mediness#974 `f62c58ab` · v2 · 재승인 적용 · 12 여권 국적은 제외(사용자 정책 확인 뒤)」
   - #306 코멘트에 더한 것: A1 · A2 · A4 · A6 pass · **A3**(6장째 아래 줄 · 옮기기 미리보기 실물) · **A5**(앱 태블릿 실기기 · /agency 실물 — qa-1 #2 · #16) undetermined
6. spec-sync 하네스 단계(`run-spec-sync`)는 지난 마감들처럼 건너뛰었다.
   - 라벨 `spec-sync:pending` 은 그대로 남았다.
   - SPEC 은 #974 spec-sync 1 · 2 로 이미 코드에 맞췄다.

## review evidence (`delivery/review-v2-merged-{306..309}.json` · 생성기 `gen-review-v2.py`)

- 근거 꼴: 머지된 PR 의 테스트 file:line · PR #311 「확인 방법과 결과」 · qa-1 · qa-2
- **#308 A7**: 한 고객이 아니라 **요소별로 확인한 사정을 근거에 그대로 적었다**(코디 답).
  - 뱃지 = 홍콩 고객 qa-1 #7
  - 신분 고객 단위 · 이전 방문 · 스냅샷 · 표 아래 [시술만 진행] = 고객 A(재진 KR) #7 · #10 ~ #14
  - 재진 외국인 [여권 스캔] = 실물 아님 → `test_reservation_detail_fix10.py:90`(실제 PostgreSQL)
- **#309 A4**: KOS 답 memo 다시 읽기는 실물로 하지 않았다(be-probe-1 5-R2 근거) · DAY 행 고객 건너뜀 = `test_kos_questionnaire_sync.py:137`

## 30-work 바뀐 줄 · 커밋

- 브랜치 `kknaksss/day-reservations-fix2-close`(origin/main `f62c58ab` 위) · push 했다 · PR 은 코디.

**Spec Coverage** — DAY-SPEC-000 · 002 · 003 · 006 · 007 · 008 의 「dev 피드백 #306 ~ #309」 꼬리(여섯 줄)

| | 내용 |
|---|---|
| 전 | (… L2 · delivery-plan:review 승인 대기 · baseline main `b24430dd` … 정본 = mediness #974 `0ed48665` · 머지 뒤 v2 재결속) |
| 후 | (2026-12-01 재결속 contract v2 · baseline main `f62c58ab`(#974 머지) · L2 · 재승인 적용 · #307 · #308 · #309 = implementation:conformant · **CLOSED** · #306 = **CLOSED**(사용자 지시 · A3 · A5 undetermined — 닫기 코멘트)) · Code PR #311(`712eecd2` · head `139e9a8f`) · #312(`eeca5301` · head `2051ec55` · 2루프 L2 · L3) · 핫픽스 #310(`48f224c3`) · migration 없음 |
| 구현 상태 | `in_dev` 그대로(→ `done` 은 spec-sync 단계 몫) |

- `log.md`: wp-status 한 줄(2026-12-01 · Delivery 마감)
- 커밋: **`3e090bc4551bc122717bcf1e039a22e4958036b8`**
- lint `--strict` = 0 error · products/day 0

## 남은 것

- 코디: `kknaksss/day-reservations-fix2-close` PR 을 만들고 머지
- #306 미확인
  - 앱 태블릿 실기기 30분 표
  - /agency 실물(에이전시 계정)
  - 6장째 아래 줄 · 옮기기 미리보기
- 다음 작업 OQ-D72 ~ D76(409 신호 · 20:00 [+] · 외국인 초진 웹 신분 · 12 · 기존 외국인 마이그레이션) · 확인 안 됨 D50 · D54 · D64
