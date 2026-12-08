# planner delivery-1 결과 보고 — SPEC-010 Delivery 발행

## 상태: done (멈춤 = 사람 gate `review-delivery-plan` · 승인 receipt 적용 안 함)

## Delivery Issue
- **CENTURION_DAY#335** — https://github.com/MediSolveAIDev/CENTURION_DAY/issues/335 (OPEN)
- 라벨: `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- 이번에 발행한 Issue 는 하나다. WP-0 ~ WP-3 은 그 Issue 안의 phase 로 두었다 (1 Delivery = 1 Code PR — `rules/delivery-workflow.md`). 모두 같은 레포 (CENTURION_DAY) 라 Issue 를 나누지 않았다.
- idempotency_key `day/day-room-settings` · contract_version 1

## 추적 정보
| 항목 | 값 |
|---|---|
| baseline | origin/main `b87a2e6a23c3214e1411ea36134823c153ab657d` · `spec-baseline:pending` (main 에 DAY-SPEC-010 없음 · 000 · 002 · 007 · 008 개정 전) |
| 계약 원천 | review_surface 첫 줄 = mediness PR #980 `3461f85d` (+ 발행 커밋 `828e30c4`) · 미머지 · 머지 뒤 같은 key · v2 · 새 main SHA 로 재결속 |
| target_specs | DAY-SPEC-010 · 000 · 002 · 007 · 008 |
| risk_level | **L3** — migration 0041 · KOS 외부 쓰기 새 종류 6 · DAY 에 삭제 경로가 없음 · ext `/rooms` 응답 범위가 바뀜 |
| contract_digest | `sha256:6e4873f835ade31c46c0cb6cf7524cbe25da5150c9605dc5083947f31b4112a6` |
| **plan_digest** | `sha256:3b12e1fb186ca68fa05ca2c872020588ebcb67932b1c94d33d77fa72c5cf6037` |
| next_action | `review-delivery-plan` (human_gate) |
| task_projection | blocked — `delivery-plan-review-required` (승인 뒤 재실행) · apply 응답 `partial: true` 는 이것 때문으로 보인다 · core healthy |

## WP 표 (Issue 의 Target Delta · Acceptance · Execution phase)
| WP | 범위 | 계약 (SPEC) | 완료 조건 | migration | 되돌리기 | 의존 |
|---|---|---|---|---|---|---|
| WP-0 데이터 | room_type · room_type_job_role 표 · occupant_kind enum · room 칸 6 · zone 칸 2 (NULL / default · sync_contracts 밖) · 모델 | 000 §3 06 개정 ⑨ · 010 §3 데이터 | A1: upgrade · downgrade · 동기화 INSERT · upsert 가 새 칸을 깨거나 지우지 않음 (pytest infra) | **0041** (새) | downgrade 0041 · Code PR revert | — |
| WP-1 KOS 쓰기 | 쓰기 큐 종류 6 (Z1 ~ Z3 · R1 ~ R3) · 발송 (create 응답 반환 · reorderFailed · roomCategoryIds 그대로 · reorder 목록 = 직전 KOS 읽기) · 확인 함수 (Refs.link + DAY 칸) · 순서 키 · confirmed_since 가드 (구역 · 방 행만) | 010 §3 KOS 쓰기 · 000 §2.2.4 · 2.2.6 · 2.2.8 | A2 (pytest) | 없음 | revert · KOS 에 만든 방 · 구역은 KOS 웹에서만 지움 | WP-0 |
| WP-2 설정 화면 | 헤더 탭 「시술실 관리」 · 도면 · 사이드바 · 룸 설정 · 창 · 확인 창 · 결과 모달 · D1 ~ D4 · 서버 검사 · 반영 대기 중 409 | 010 §2 (S1 ~ S12c) · §3 DAY 전용 · 서버 검사 | A3 (pytest · 화면 문구 시험 · 프런트 테스트) | 없음 | revert | WP-0 · WP-1 |
| WP-3 배정 목록 거름 | 접수 관리실 · 방 옮기기 · 방별 순 · ext /rooms = 혼합 + 타입 없음 (지운 타입 포함) · 목록 밖 400 | 010 §3 거름 · 002 ㊲ · 007 고침 13 · 008 ④ | A4 (pytest) | 없음 | revert | WP-0 (WP-1 · 2 와 병렬 가능) |
| 공통 | 회귀 · 실물 | — | A5 회귀 · **A6 로컬 스택 + KOS 데모 지점 실물 e2e** (방 추가 = 맨 끝 · 이름 · 순서 · 구역 추가 · 이름 · 순서 · 도면 · 룸 타입 · 삭제 막힘 · 막힌 동작 입구 없음 · 네 목록 거름) → **DAY-SPEC-010 OQ-RS-1 · 2 · 3 · 5 를 이 실물로 닫는다** (spec-sync 에서 반영) | | | |

## mediness 문서 (PR #980 에 얹음)
- 커밋 `828e30c4` push 함 (PR #980 head = `828e30c4` · OPEN · 머지 안 함)
- 30-work.md: DAY-SPEC-010 Spec Coverage 행 = Delivery #335 (구현 상태 proposed)
- log.md: 1행 추가 (wp-add)
- lint `--strict` → exit 0 · products/day ERROR 0

## 파일 (delivery/)
`room-settings-request-v1.json` · `room-settings-plan-v1.json` (.err) · `room-settings-apply-v1.json` (.err)

## 막힌 것 · 주의
- 막힌 것은 없다. plan → apply 모두 exit 0 이었다.
- 코드 레포 워크트리에 `.mediness/repo.yaml` 이 없다. 그래도 `--mediness-repo` · `--github-repo` 지정으로 문제없이 돌았다.
- 다음 단계 (사람):
  1. 사용자가 #335 결과 계약을 승인한다 → receipt `{"decision":"approved","reviewer_type":"human","reviewer":"<사람>","plan_digest":"sha256:3b12e1fb…6037"}` 로 같은 request 를 `--apply --plan-approval-receipt` 로 재실행한다.
  2. #980 머지 뒤 v2 재결속 (새 main SHA · ready).
- pending 동안 구현에 들어가도 되는지는 앞 Delivery 들의 방식 (pending baseline 으로 구현 → 머지 뒤 재결속) 을 따를지 코디가 판단할 몫이다.
