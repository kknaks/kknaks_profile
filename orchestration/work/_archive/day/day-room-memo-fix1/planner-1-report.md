# planner-1 — 방 배정 임시 만들기 되돌림 결과 보고

## 상태: done

- 작업 워크트리 `mediness-mediness/day-room-memo-fix1-spec` · branch `kknaksss/day-room-memo-fix1-spec` · base `origin/main` `e8feca22`
- **draft PR = mediness #990**(머지 안 함) · 커밋 `42d81f0e`(SPEC) · `a4adff5d`(30-work · log) — push 완료(remote head `a4adff5d`)
- **Delivery Issue = CENTURION_DAY#361** · 라벨 `spec-baseline:ready` · `execution-plan:ready` · `delivery-plan:approved`
- 승인 receipt 적용 = **성공** → `status: plan-approved` · `next_action: implement-and-open-code-pr`(human_gate false)

## 개정 번호 (브리프 예시 번호와 다름)

브리프 예시는 「SPEC-002 개정 ㊲ · 000 ⑭」였지만 지금 base 의 최신이 002 = ㊸ · 000 = ⑳ · 001 = ⑲ 이다. 그래서 **다음 번호 ㊹ · ㉑ · ⑳** 을 썼다. 열린 mediness PR 에 같은 번호를 쓴 것은 없다(#556 · #522 만 열려 있고 둘 다 다른 제품).

## 고친 SPEC 절 (전 → 후 · 파일:줄 = 커밋 `42d81f0e` 기준)

### DAY-SPEC-002 `products/day/20-spec/spec-002-procedure-board.md` (개정 ㊹)

| 절 | 전 | 후 | 줄 |
|---|---|---|---|
| sources 첫 줄 | hold-stg 3줄이 위 | 이번 근거 한 줄(`hot-fix/.../day-room-memo-fix1/_RESUME.md` §2 · research §1-1 · §1-3 · §1-7) 추가 · hold-stg 줄은 이력으로 둠 | 11 |
| 개정 머리 ㊹ | — | 새 행: ① 갈래 하나 ② 시술 완료 = 만들지 않음 ③ 만드는 곳 = [점유 이동] 하나 ④ 귀가 대기 = 규칙 17 ⑤ 점유 판정 그대로 ⑥ 고친 곳 | 67 |
| 개정 ㊱ · ㊱ 고침 1 머리 | 그대로 | 앞에 「(→ 개정 ㊹ 되돌림)」 표시만(㊱ 은 「만들기 되돌림 · ④ 배정됨 귀가 대기 뺌 · OQ-124 그대로」) | 89 · 90 |
| §2 흐름 5 | [종료] / 다음 회차가 카드 방에 「방 배정」 만듦 | 취소선 → 만들지 않음 · KOS 빈 방 · DAY 카드는 [귀가 대기] 전까지 그대로 · 만드는 곳 = [점유 이동] | 647 |
| 케이스 매트릭스 [종료] ⑦-ⓐ 8행 | 이어 쓰기 · 4xx · unknown · 보내기 전 확인 등 | 한 행으로: 「마지막 카드 시술 → 완료만 · 만들지 않음」(지난 행 = `e8feca22` 판) | 1005 |
| 케이스 매트릭스 [귀가 대기] ⑦ 2행 | DAY · KOS 귀가 대기에 ⑦ 의 「방 배정」 | 삭제(규칙 17 그대로) | (1005 아래) |
| §3 동기화 「방 배정」 자동 완료 | (개정 ㊱) 전부 완료 방문은 완료 안 하고 만듦 · KOS 모달 문장 | 취소선 → 같은 판정(완료) · 만들기 없음 | 1110 |
| KOS 쓰기 표 [종료] 행 | 「방 배정」 만들기 2 · 3 이어짐 | 취소선 → 이어 쓰기 없음 · 이 쓰기 하나 | 1269 |
| KOS 쓰기 표 「방 배정 만들기 — 카드 시술 전부 완료」 행 | 경로 · 본문 · ⓐ/ⓑ 토큰 | 「개정 ㊹ 거둠」 한 행(만들기 본문은 점유 이동 행 그대로) | 1276 |
| 규칙 12 [종료] | 마지막이면 「방 배정」 이어 보냄 | 취소선 → `change-tasks-complete` 하나 | 1390 |
| 규칙 17 [귀가 대기] | 「⑦ 이 만든 것도 같이 완료」 | 그 구절만 취소선(규칙 본문 그대로) | 1404 |
| 규칙 35 귀가 대기 취소 | 「다음 회차가 「방 배정」 새로 만듦(⑦ · X31)」 | 취소선 → 만들지 않는다 | 1430 |
| 규칙 41 머리 | (개정 ㊱ 둘로 나눔 ⓐ/ⓑ) | 취소선 → **갈래 하나** · 「다 끝났나」 판정 없음 · 이 규칙은 만들지 않음 | 1451 |
| 규칙 41 ① 대상 | 시술 대기 · 진행은 안 끝난 시술이 있을 때만 | 취소선 → 다 끝났어도 대상 | 1451 |
| 규칙 41 ⑦ (≈8,000자) | ⓐ [종료] 이어 쓰기 · ⓑ 동기화 · 보내기 전 확인 · 재사용 · 감수한 틈 | 짧은 표시 하나: 「⑦ ~~…~~ → 개정 ㊹ 으로 거둠 · 남은 열린 것은 ① 이 완료 · 지난 본문 = `e8feca22` 판 · log」 | 1451 |
| §4 「개정 ㊱ — 충돌 검토」 | 첫 표 5행 · X27 ~ X40 | 머리말 + 남는 것 = 점유 쪽(배정됨 · DAY 점유 판단 · X33 · X37) · 첫 표 첫째 행(→ 앞 판으로) · 셋째 행(⑦ 구절 취소선) · X27 ~ X32 · X34 ~ X36 · X38 ~ X40 = 「~~ID~~ · 개정 ㊹ 거둠」(ID 는 남김) · **X41**(배포 전 hold 「방 배정」 → 다음 회차 ① 이 완료 · 정리 없음) · **X42**(마지막 [종료] ~ [귀가 대기] 사이 KOS 빈 방 · DAY 점유 — 어긋남 · 새 규칙 없음) 더함 | 1616 · 1648 · 1649 |
| OQ-122 | 열림(미확인) | **닫음** — 결정표 셋째 행(사용자 확인 2026-12-10 · qa-1): KOS 는 자동으로 바꾸지 않음 · ⑦ 없어 영향 없음 | 1821 |
| OQ-123 | 닫힘(ⓑ · ⑦ · X38 언급) | 꼬리 「(개정 ㊹) ⓑ · ⑦ · X38 거둠 — 결론 그대로」 | 1822 |
| **그대로** | 귀가 대기 점유 문장 · 「배정됨」 표(1574 근처) · X6 · OQ-111 · OQ-124 · X33 · X37 · 규칙 28 · U-15 | 손대지 않음 | — |

### DAY-SPEC-000 `spec-000-data-model.md` (개정 ㉑)

| 절 | 전 | 후 | 줄 |
|---|---|---|---|
| sources 첫 줄 · last_updated | — · 12-09 | 근거 한 줄 · 12-10 | 11 · 8 |
| 개정 머리 ㉑ | — | 새 행(자동 조작 목록 · §2.2.8 행 · ⑧ [종료] 이어 쓰기 거둠 · 자동 조작 = auto_complete · auto_room · auto_start) | 76 |
| 개정 ⑧ · ⑧ 고침 1 머리 | — | 「(→ 개정 ㉑ 으로 되돌림)」 표시 | 106 · 107 |
| §2.2.2 토큰 표 「자동 조작」 행 | + 규칙 41 ⑦ 만들기 · `room_assign.auto_hold` | 그 괄호 취소선(→ ㉑ 거둠) · 나머지 문구 그대로 — `SYSTEM_ORIGIN_EVENTS` 목록 세 값은 이미 맞았음 | 324 |
| §2.2.8 케이스 매트릭스 「자동 조작」 행 | 「방 배정」 만들기(⑧) 포함 | 그 항목 취소선 | 460 |

### DAY-SPEC-001 `spec-001-login-session.md` (개정 ⑳) — 브리프 목록에 없지만 같은 「만들기」를 인용하고 있어 고침

| 절 | 전 | 후 | 줄 |
|---|---|---|---|
| sources · last_updated | — · 12-06 | 근거 한 줄 · 12-10 | 11 · 8 |
| 개정 머리 ⑳ | — | 새 행(규칙 4 예외 ① 에서 「방 배정」 만들기 · `auto_hold` 거둠) | 61 |
| 개정 ⑲ · ⑲ 고침 1 머리 | — | 「(→ 개정 ⑳ 으로 되돌림)」 | 63 · 64 |
| 규칙 4 예외 ① · 가르는 기준 | ⑦ 만들기 · `+ auto_hold` | 둘 다 취소선(→ ⑳ 거둠) | 571 |

### DAY-SPEC-007 · DAY-SPEC-011 — 바꾸지 않음

- 007: `sources` 24줄(hold-stg — 「귀가 대기 방문은 점유로 안 센다」) · 91줄 고침 12(관리실 「사용 중」 귀가 대기 뺌 — 개정 ㊱ **점유** 쪽 인용) — 둘 다 점유라 그대로 둠. 127줄 고침 5 는 규칙 41 「완료」(원래 규칙)를 인용해 영향 없다. **「만들기」를 인용한 문장은 0건이다.**
- 011: `개정 ㊱ · 규칙 41 · auto_hold` 인용 0건이다.
- 그 밖: `40-architecture/deployment.md:21 · :153` 이 「개정 ㊱ 작업부터 stg」를 쓴다. 이것은 배포 브랜치 이력이라 무관하고 그대로 뒀다.

### 키워드 전수 (`auto_hold|점유 유지|개정 ㊱|규칙 41 ⑦|임시|⑦-ⓐ|ⓑ|이어 쓰기`)

`products/day/` 안의 SPEC · map 을 전부 다시 훑었다. 남은 것은 다음뿐이다.
- 되돌림 표시가 붙은 개정 머리
- 취소선 안의 옛 문장
- 이력 줄: sources(hold-stg) · `log.md` 12-05 / 12-06 행
- 무관한 같은 글자: 개정 ⑦ · 규칙 40 ⑦ · 규칙 39 ⓑ · 「임시 이름」 탭 이름

## WP (= Delivery #361 결과 계약 · 별도 WP 파일 없음 — 규칙상 Delivery Issue 가 원장)

- 범위: backend 만 · 웹 화면 · 앱 변경 없음 · migration 없음 · L2
- 걷어낼 것(research §1-3 파일 단위 그대로)
  - hold 파일 둘과 시험 셋을 지운다.
  - 「되돌릴 곳」 가운데 **만들기 쪽만** 함수 · 줄 단위로 걷어낸다: board_room_assign · board_tasks · board_rooms · board_rule_values `:47~50 · :76~118` · outbox_delivery · emr_sync · write_stage · dtos · kos/writes · outbox* .
- 남길 것: `_enqueue` · `outbox_wake.note`(:332 · :366 · :394) · `kos_assigned` 교집합 · `room_moves` · `ROOM_ASSIGN_ORIGIN_EVENTS`(두 값)
- **점유 행은 고치지 않는다**: research §1-3 의 `board_rule_values:39~43` · `board_room_rules:49` · `reservation_treatments` · 원내 현황 시험이 여기에 해당한다. 「되돌릴 곳」 표가 점유도 함께 되돌리던 판(취소된 결정)이라 이 행들을 명시적으로 뺐다.
- 완료 조건
  - R1 규칙 41 시험(X19 시험 되살림)
  - R2 [종료] 한 행
  - R3 hold 키워드 grep 0건 · 점유 파일 diff 0
  - R4 로컬 KOS DEMO e2e 1회 ① ~ ④
- 되돌리기: Code PR revert

json · 스크립트: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/`
- `gen.py`
- `room-assign-revert-request-v1.json`
- `-plan-v1.json`
- `-apply-v1.json`
- `-approval-v1.json`
- `-apply-v1-approved.json`

## 승인 receipt

- 파일 = `room-assign-revert-approval-v1.json`
  - `decision: approved` · reviewer `kknaksss`
  - `plan_digest sha256:3a977fe4…5916`
  - note = 사용자 위임(브리프 「승인을 자동으로」)으로 planner 가 작성
- 결과 = `plan_review.status: approved` · 라벨 `delivery-plan:approved`
- contract_digest = `sha256:e3392a9b…7c04`
- task_projection = `pending`: MCP Task 초안 요청 문구만 돌려받았다. pm-dashboard MCP 가 연결 실패 상태라 걸지 않았다(best-effort · 차단 아님).

## 검증

- `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning** · `products/day/` 범위 WARN · ERROR 0
- WARN 263 은 전부 다른 제품(selly 등 `doc_no` · `version` 누락)으로 **무관**하다.
- pre-commit 은 통과했다(`--no-verify` 쓰지 않음).

## 미결 · 주의점

1. **spec-baseline 라벨 = `ready`(브리프 기대 `pending`)**
   - 같은 방식(origin/main + target_delta · review_surface 첫 줄 = #990)으로 냈는데 CLI 가 `ready` 로 판정했다. target SPEC 셋이 main 에서 이미 stable 이라서다.
   - day-bug-fix #358 도 같은 이유로 `ready` 였고, day-status-fix1 #355 는 SPEC-011 이 draft 라 `pending` 이었다.
   - 계약 원천이 미머지 #990 이라는 것은 target_delta · review_surface 첫 줄에 적었다. 머지 뒤 같은 key · v2 로 재결속하면 된다.
2. **[점유 이동] 표현 차이**
   - 브리프는 「새 방에 「방 배정」 만듦」이라고 썼다.
   - SPEC 규칙 28 ① · 코드 C1 은 「만들어 **원래 방**에 두고 나머지를 새 방으로」다.
   - 새 정책을 만들지 않으려고 SPEC · 계약 · e2e ③ 을 규칙 28 ① 그대로 적었다. review_surface 에도 남겼다. 사용자 뜻이 「새 방」이라면 정해야 한다.
3. **배포 순간 쓰기 큐의 `room_assign.auto_hold` 행**
   - 값을 `SYSTEM_ORIGIN_EVENTS` 에서 빼면 그 행이 직원 토큰 경로로 판정된다(research §1-4 5).
   - 결정표에 처리 방법이 없어 open_questions · predeploy 에 「구현 중 확인 · 보고」로만 뒀다. 정책은 정하지 않았다.
4. 회차 요약 로그 키(`held=` 등)를 읽는 운영 쿼리가 있는지는 미확인이다(open_questions).
5. **SPEC-001 개정 ⑳ 추가**: 브리프 목록 밖이지만 같은 ⑦ 만들기를 토큰 예외로 인용하고 있었다. 그대로 두면 SPEC 끼리 어긋나서 같이 되돌렸다(allowed_paths 안).
6. **브리프 안 지시 충돌**: §9 · 역할 문서는 「커밋 · push · PR 금지」인데, §3 · 제목은 draft PR · Issue · 승인까지를 요구한다. 이 태스크 고유 지시인 §3 을 따랐다. PR 머지는 하지 않았다.
