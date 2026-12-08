# Delivery 1 결과 보고 — 방별 순 · 「방 배정」 자동 완료

## 상태: done — Delivery Issue 셋 발행 · 승인 receipt 는 만들지 않음(사용자 몫)

## Issue

| Issue | WP | target SPEC | 상태 라벨 | plan_digest | contract_digest |
|---|---|---|---|---|---|
| [CENTURION_DAY#289](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/289) | WP-1 BE | DAY-SPEC-001 · 002 · 003 · 007 | delivery-plan:review · execution-plan:ready · spec-baseline:ready | `sha256:45e26498ada8b309e284c3c36d5027760156f8f311f9090f0ee33adaa91a0cf5` | `sha256:e2fa2f09512c1b76e3ebe1a7f69f2ccd94aa514d4a73dc68d24f1fb4913fdfdf` |
| [CENTURION_DAY#290](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/290) | WP-2 웹 | DAY-SPEC-002 | 같음 | `sha256:7aece6101210614520437837556348efea1fc3aebe3a753ef58eb7f7dde1ac64` | `sha256:0d9f4254d9880acec22e6363df2f4b324486910361a1c36a8eecf7c487936125` |
| [CENTURION_DAY#291](https://github.com/MediSolveAIDev/CENTURION_DAY/issues/291) | WP-3 앱 | DAY-SPEC-003 · 002 | 같음 | `sha256:bd625268b95f48258c09a3f5c73ab8138e12a5ed95731eb68b42baa308693bf5` | `sha256:1fb7ca813d33dcec8b4464903c13522d93c7d5208f32ecb1ea26a611edccedee` |

- risk L2 · contract_version 1 · idempotency key `day/day-room-board-be` · `-web` · `-app` · next_action = `review-delivery-plan`(human gate).
- **baseline** = fetch 한 origin/main `3b7798700bb36f17a589c15957015d85468459a9` 그대로(spec-baseline:ready · missing_target_specs 없음).
- 각 Issue 의 review_surface 첫 줄 · target_delta 첫 줄 = 「[계약 원천] mediness PR #967 브랜치 kknaksss/day-room-board-spec `9154e771…`(+ 이번 발행 커밋) · main 판 SPEC-001 · 002 · 003 · 007 은 개정 전 · #967 머지 뒤 같은 idempotency key · contract_version 2 · 새 main SHA 로 재결속」(Issue 본문에서 확인).
- json(요청 · plan · apply · err) = `orchestration/work/day-room-board/delivery/wp{1-be,2-web,3-app}-{request,plan,apply}-v1.*`.

## WP 표

| WP | 범위 | 완료 조건(실물) | migration · 되돌리기 |
|---|---|---|---|
| WP-1 BE #289 | 규칙 41 자동 완료(판정 자리 = confirm · follow_room_assign 뒤 commit 직전 · 방문 잠금 · 건너뜀 · event_log) · 시스템 토큰 분기 = op 출처 · [귀가 대기] 취소 → 완료 · `writes.py` 표 · `ROOM_TAKEN_STEPS` 두 단계 · 귀가 대기 점유 안 셈(OQ-111) · SPEC-007 고침 5(`OPEN_TASK` 두 곳 · 관리실 「사용 중」 단계 거름) · 규칙 42 `roomView`(card · pre · hold) · flow_log 범위 · `sort`(api · 스트림) · 방 목록 순 · 시험 A1 ~ A8 | A9 로컬 KOS DEMO: 시술 대기 진입 → KOS 「방 배정」 완료 · [귀가 대기] → 완료 · OQ-110 ⓐ ~ ⓔ 닫음 | 없음 · Code PR revert(이미 완료된 KOS 「방 배정」은 그대로) |
| WP-2 웹 #290 | U-17 방 칸 ① ~ ④(템플릿 · `empty_state` compact · `--day-st-*` · `ui.elapsed` short · ② 방 옮기기 막음 · ④ 글자만 · 쌓기 순서 · ④ 만이면 ① 없음) | A4 로컬 화면 ①②③④ + 쌓임 스크린샷 | 없음 · revert |
| WP-3 앱 #291 | U-23 정렬 탭 · 스트림 `?sort=room` 다시 연결 · `roomView` 파싱 · ① ~ ④ · 칩 숨김 | A4 iPad 시뮬레이터 ①②③④ · 탭 전환 스크린샷 | 없음 · revert · 새 빌드 · 심사는 사람 gate |

## BE ↔ 웹 · 앱 계약 (세 Issue 에 같은 글로 박음 — 이름 고정)

- 서버는 `sort=room` 일 때만 스냅샷에 `roomView` 를 싣는다 — 웹 `GET /board?sort=room` 렌더 · `GET /api/board?sort=room` · 스트림 `GET /api/board/stream?sort=room` 의 `event: board` 가 같은 객체. `sort` 없으면 칸 없음(지금 앱 · 웹 그대로).
- `roomView: [{ room: {id, title}, items: [ {kind:"card", visitId} | {kind:"pre", visitId, customer:{name, phoneticName, gender, birthDate, nationality, isNew}, paymentRequired, stage:{key:"reception"|"consultation_waiting"|"consultation", label}, since} | {kind:"hold", visitId, toRoom:{id, title}} ] }]`
- 순서: 방 = `room.sort_order` → title → id(지운 방에 앉은 방문 있으면 그 칸 맨 뒤) · items = card(시술대기 순) → pre(consultation → consultation_waiting → reception · since · visitId) → hold(잡은 카드 시술대기 순) · `items: []` = 빈 방 · hold 만이면 「방이 비었어요」 안 그림.
- `card` 내용 = 같은 스냅샷 `cards[]` · `stage.label` = STAGES 글자 · `since` = ISO8601 또는 null · 화면 글자(「방이 비었어요」 · 「● {label} · {경과}」 · 「{toRoom.title} 시술 중에서 이동 진행중입니다」)는 웹 · 앱이 짓는다.

## 문서 커밋

- `products/day/30-work.md` Spec Coverage DAY-SPEC-001 · 002 · 003 · 007 행에 #289 · #290 · #291 · `log.md` wp-add 1줄 → 커밋 `a42b554636c588f268fe8dbff6c16ab42689bfa9` push · **PR #967 head = `a42b5546` · OPEN(머지 안 함)**. lint --strict 0 error · products/day 줄 0. 파생 표(Delivery Issues derived 블록)는 손대지 않음(projection 몫).

## 막힌 것

- 없음. 남은 사람 gate: 세 Issue 의 결과 계약 승인(receipt — 사용자) · #967 머지 뒤 재결속(contract_version 2 · 새 main SHA).
- 주의: target_delta 첫 줄의 원천 SHA 는 `9154e771`(+ 이번 발행 커밋 `a42b5546` — 문서 Coverage · log 만 · 계약 변경 없음).

## 승인 적용 (2026-11-25)

사용자 승인(reviewer `kknaksss` · receipt = 코디 작성 `delivery/wp{1-be,2-web,3-app}-approval-v1.json` · plan_digest = 발행 때 값) — 같은 request v1 로 `start-delivery --apply --plan-approval-receipt` 세 번 · baseline origin/main `3b779870` 그대로(fetch 확인).

| Issue | 결과 | 라벨(Issue 에서 확인) | next_action |
|---|---|---|---|
| #289 WP-1 BE | `plan-approved` · exit 0 · err 없음 | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` · OPEN | `implement-and-open-code-pr`(human_gate false · 그 뒤 `review-delivery`) |
| #290 WP-2 웹 | 같음 | 같음 | 같음 |
| #291 WP-3 앱 | 같음 | 같음 | 같음 |

결과 json = `delivery/wp{1-be,2-web,3-app}-apply-approved-v1.json`(+ `.err` 빈 파일). 세 Issue 모두 구현 가능 상태. 막힌 것 없음. 남은 사람 gate = PR #967 머지 뒤 재결속(contract_version 2 · 새 main SHA) · Code PR 머지.
