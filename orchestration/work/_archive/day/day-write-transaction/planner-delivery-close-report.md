# planner-delivery-close 결과 보고 — Delivery #315 · #316 · #317 재결속 + 닫기

- 작업: day `planner` · task `task_877613bd193e` · dispatch `ctx_b887186b9414` · 2026-12-02
- 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` · 브랜치 `kknaksss/day-write-transaction-close`(origin/main `a41bcaec` 위)

## 상태: 부분 완료 — 재결속 · 재승인 끝 · **review-delivery conformant 를 하네스가 거절**(우회 안 함) · **Issue 셋 OPEN**(닫기 = 코디 판단)

- 재결속: 셋 다 같은 key · **contract v1 → v2** · baseline = 머지된 main `a41bcaec8354124f37a060363d6684ddc6592058`(#977) · 「[계약 원천] 미머지 PR」 줄(target_delta · review_surface 첫 줄) 뗌 · **#317 spec-baseline:pending → ready**.
- **재승인 적용** — 사용자 12-02 「이제 마감 처리하자」 · receipt `reviewer_type human · kknaksss` → 셋 다 `plan-approved`.
- review-delivery(merged · code_pr **318** · head `3e773f945ec37e35ec0c57c4aedca1ce8e633810` · merge `032628247c67880438741a20bcece48f74a75e4b`): 셋 다 `--plan` = **exit 2** `{"error": "conformant review requires passing evidence for every Contract Acceptance", "status": "conflict"}` → `--apply` 안 함 · `implementation:conformant` 라벨 없음.
- Issue 닫기 **안 함**: 브리프 순서(conformant → 닫기)가 막혔고, 지난 마감 #306 은 같은 거절 뒤 코디 결정으로 닫았다 — 이번에도 그 결정은 코디 몫으로 남김(아래 「닫기 명령」).

## Issue 마다

| Issue | key | version | plan_digest(승인) | contract_digest | 상태 · 라벨(gh 확인) |
|---|---|---|---|---|---|
| [#315](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/315) A 쓰기 원칙 · 큐 | `day/day-write-transaction-a-writes` | 1 → **2** | `sha256:8d63b08ef6f5ecce1698816f3c474c6e7b39a84de89dadda50a005bae692f84a` | `sha256:543d746a509acd00d5f4e3207877d76028796f6d91aa8ba3ebf279df414a1e05` | **OPEN** · execution-plan:ready · delivery-plan:approved · spec-baseline:ready |
| [#316](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/316) B ext | `day/day-write-transaction-b-ext` | 1 → **2** | `sha256:1dd44730c49648b37d9859af614027d433d2047fa5bb51dbd012524763681e95` | `sha256:2f4d99e46f87aa8e16a4ad051463d8de42616e5877f0449c21535ceb662fe65e` | 같음 |
| [#317](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/317) C 펜차트 | `day/day-write-transaction-c-pen-chart` | 1 → **2** | `sha256:0bcb2822f7935a5bf0c79b085271f68c0a2381c5312474c557de2f5b2c298234` | `sha256:a47f2c93a45a9ea840bebac9e506fab7e8435d926a961c46e443f4c7e6bfa9bd` | 같음(pending → **ready**) |

## harness 흐름 (json = `delivery/` · 생성기 `gen-v2.py` · `gen-review-v2.py`)

1. `start-delivery --plan`(v2 · `a41bcaec`): 셋 다 exit 0 · `spec_baseline_state: ready` · next `review-delivery-plan`(`*-plan-v2.json`)
2. `--apply`: #315 · #316 `scope-delta-recorded` · #317 `baseline-ready` · 재승인 요구(`*-apply-v2.json`)
3. 승인 receipt(`*-approval-v2.json`) `--plan-approval-receipt --apply` → 셋 다 `plan-approved` · next `implement-and-open-code-pr`(`*-apply-v2-approved.json`)
4. `review-delivery --plan`(`review-v2-merged-{315,316,317}.json`) → exit 2 conflict(`review-v2-merged-plan-*.json`)

### v2 에서 바꾼 것(request)

- target_delta · review_surface 첫 줄 「[계약 원천] 미머지 PR #977 `40ccb38e`」 뗌 · target_delta 끝에 묶음별 `[v2]` 줄.
- non_goals 「dev → prod 배포 · SPEC PR #977 머지 — 사람 gate」 → 「dev → prod 배포(+ 명동점 펜차트 백필 `--stage pen_chart`) — 사람 gate(#977 머지됨 `a41bcaec`)」.
- review_surface 데모 OQ 줄 앞에 상태: A = OQ-W-15 확인됨 · W-11 열림 / C = P8 첫 칸 확인됨 · 삭제 칸 prod 전 · W-11 열림.
- scope_delta(공통) = 앱 `GET /api/writes/{writeId}` · P3 `Idempotency-Key`(병원 + 키) · 연결 없는 병원 이번 범위 · 빈 상담 메모 · NUL 400 · 2xx 뒤 다시 읽기 일정 · 시스템 계정 공유 토큰만 · 밀려남 `call_overtaken`(W1 알고 감) · 오류 글자(OQ-W-5) · 확정 스레드 목록(개정 ③ · 「확정」 배지) · 구현 = #318 · migration 0037 ~ 0040 · prod 대기. 묶음별 = A(앱 조회 · 다시 읽기 · 공유 토큰 · 밀려남 · 오류 글자 · 연결 없음 범위 · 귀가 500 · 방 배정 이름) · B(빈 상담 메모 · NUL · 길이 · 예약 생성 503 · 확정 스레드 목록) · C(P3 키 · 연결 없음 · SPEC-009 stable).

## review 증거 — pass 아닌 것(undetermined · 증거를 지어내지 않음)

| Issue | Acceptance | 된 것 | 빠진 것 |
|---|---|---|---|
| #315 | **A6** 연결 없는 병원 | ext 첫 응답 confirmed(`test_ext_writes.py:138`) | 범위가 SPEC-000 §2.2.0 「이번 범위」로 바뀜(예약 상세 = 503 · 수납 = awaiting_desk) — Acceptance 글과 다름 · 현황판 · 사진 · 공지 · 여권 연결 없음 경로를 직접 보는 테스트를 못 찾음 |
| #315 | **A9** 실물 e2e | 방 이동 → [복귀하기] · 접수 · 사진 · 귀가(qa-2) · 오더 · 예약 메모 · 공지 · 상담 기록 · KOS 4xx 1건(code-fix-1) · 예약 취소(code-fix-8) | **여권 스캔 실물 기록 없음** · code-fix-1 데모는 DAY 를 안 거치는 스크립트 |
| #316 | **B1** POST 제거 | `/reservations` 경로 없음(`test_ext_contract.py:96`) | **제거 전 prod `event_log ext_reservation` 행 수 읽기(결정 D) 기록 없음** — PR #318 「배포 전 확인」에 남음 |
| #316 | **B9** 실물 e2e | ext 언어 · 상담 메모 → KOS 상담 카드(code-fix-1) | **상담 시작 · 상태 조회 실물 기록 없음** · 오더 메모는 직원 경로로만 |
| #317 | **C3** P1 · P2 | 이미지 경로 503 · 404(`test_redteam_fix4_pure.py:72`) | 목록 · 이미지 KOS 호출 0 테스트 · 실물 못 찾음 |
| #317 | **C4** P3 | 재시도 키 · 저장 길(`test_pen_chart_request_key.py`) | 검사 순서 · 4xx 행 없음 · 파일 지움 · 연결 없음 즉시 행 테스트 못 찾음 |
| #317 | **C5** P4 ~ P6 | — | 테스트 · 실물 못 찾음 |
| #317 | **C6** 실물 e2e | KOS `AGREEMENT` 올리기 → 보임 → 지움(code-fix-1 · 스크립트 · 한 장) | **DAY ext P3(여러 장) → P6 실물 없음** |

pass 수: #315 10/12 · #316 9/11 · #317 5/9. 나머지 pass 증거 = 테스트 file:line(`03262824` 에서 줄 확인) · check.sh 3651 통과 · qa-2 · code-fix-1/8/9 · review-code-2 OpenAPI 대조.

## 닫기 명령(코디가 닫기로 정하면 — 지난 #306 꼴)

```bash
for i in 315 316 317; do gh issue close $i -R MediSolveAIDev/CENTURION_DAY --comment "CENTURION_DAY#318 dev 머지 \`03262824\` · SPEC mediness#977 \`a41bcaec\` · v2 · 재승인 적용 · prod 배포 대기(펜차트 = 배포 뒤 명동점 \`--stage pen_chart\`) · review-delivery conformant 는 Acceptance 증거 부족으로 하네스가 거절(undetermined — planner-delivery-close-report.md)"; done
```

## 30-work 바뀐 줄 · 커밋

- `products/day/30-work.md` Spec Coverage — DAY-SPEC-000 · 001 · 002 · 003 · 006 · 007 · 008 의 「쓰기 원칙 Delivery」 꼬리(7줄):
  - 전: `(A 쓰기 큐 #315 · B ext #316 · C 펜차트 #317 · L2 · delivery-plan:approved(…) · baseline main ae8effbc · 정본 = mediness #977 40ccb38e 미머지 · 머지 뒤 v2 재결속)`
  - 후: 옛 baseline 줄 취소선 + **2026-12-02 재결속 contract v2 · baseline main `a41bcaec`(#977 머지) · 재승인 적용 · plan-approved · review-delivery merged = conformant 거절(…undetermined) · Issue OPEN(닫기 = 코디 판단)** · Code PR #318(dev 스쿼시 `03262824` · head `3e773f94` · migration 0037 ~ 0040 · dev 배포 · dev 펜차트 백필 끝 · prod 대기)
  - 구현 상태: `in_dev` 그대로
- DAY-SPEC-009 행: spec-baseline:pending 줄 취소선 → v2 · baseline `a41bcaec` · ready · Code PR #318 · **`proposed` → `in_dev`**
- `log.md`: wp-status 한 줄
- 커밋 **`19021f54fa289e160b4694f8f8592291eaed652f`** · push `kknaksss/day-write-transaction-close`(PR 은 코디)
- lint `--strict` = 0 error · products/day 0 warn

## 남은 것

- 코디: Issue 닫기 여부(위 명령) · `kknaksss/day-write-transaction-close` PR · 머지.
- 증거 메우기(원하면): 여권 스캔 실물 · ext 상담 시작 · 상태 조회 실물 · 펜차트 P3 ~ P6 실물(dev) · prod `ext_reservation` 행 수(배포 전) — 메우면 같은 v2 로 review-delivery 다시.
- spec-sync 하네스 단계는 이번에 안 탐(conformant 전 단계).
