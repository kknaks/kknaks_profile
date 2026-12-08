# 리뷰 리포트 — day-room-board / doc r3 (2026-11-25)

대상: 워크트리 `mediness-mediness/day-room-board-spec`의 미커밋 diff. 기준은 `origin/main` `3b779870`(지금 원격과 같음)이고, 바뀐 파일은 SPEC-001 · 002 · 003 · 007 · `log.md`다.
코드 대조: CENTURION_DAY `day-room-board` `origin/dev` `de0d0dab`(읽기만 함).

## 판정: PASS

r2의 R2-F1과 R2-W1 ~ W4는 모두 닫혔다. r3 변경은 다른 곳을 깨지 않았고, 새 FAIL · WARN도 없다.

## r2 지적 닫힘 확인

| r2 | 결과 | 위치 · 근거 |
|---|---|---|
| R2-F1 예약 상세 「사용 중」 거름 | **닫힘** | `spec-007:45` 고침 5 ② · `spec-007:230` U-5 · `spec-002:1467` X18 · `spec-002:1532` OQ-117 — 「「방 배정」 방은 그 방문이 `room_takers` 와 같은 단계(접수 ~ 시술 진행)일 때만 · 귀가 대기 · 귀가 안 셈 · 상태 취소 아님(완료 포함)」. 코드 대조 결과: `queries/reservation_treatments.py:118-130`(「방 배정」 쪽, 방문 단계 거름 없음 · 완료 뺌) 사실 기재가 맞다. 기준 단계도 `room_takers`(`ROOM_TAKEN_STEPS`에 상담 두 단계를 더한 것 − 귀가 대기 점유는 OQ-111)와 맞다. `visit.room_id` 쪽(`flow_step ∉ {RESERVED, COMPLETED}` = 접수 ~ 귀가 대기)은 그대로라 문구와 코드가 맞다 |
| R2-W1 U-17 ④ 두 갈래 | **닫힘** | `spec-002:472` — 「④ 는 늘 맨 아래에 쌓는다 · 칸에 ④ 만 있으면 ① 「방이 비었어요」는 그리지 않는다」(옛 「때만」 문장은 취소선). `roomView` 주석(`③ → ② → ④`)과 SPEC-003 U-23 4.(서버 순서 그대로)와 한 가지로 맞는다 |
| R2-W2 토큰 분기 기준 | **닫힘** | `spec-002:1325` 규칙 41 ④ · `spec-001:53` 개정 ⑭ · `spec-001:545` 규칙 4 예외 — 기준 = op 출처(`event_log` 종류 `room_assign.auto_complete`) · `sender_staff_id`는 기록용 · 시스템 계정으로 로그인해 누른 조작은 규칙 4 그대로. 세 곳 문구가 같다. op ↔ 이벤트 연결 칸(`external_outbox.event_id` — `outbox_delivery.staff_token(op.event_id, …)`이 이미 씀)이 있어 구현할 수 있다 |
| R2-W3 OQ-112 ④ | **닫힘** | `spec-002:1527` — 질문 · 기본값에 ④ 맨 아래(늘 · ④ 만 있으면 ① 안 그림) |
| R2-W4 W11 확인 칸 | **닫힘** | `spec-007:520` — 「상태 그대로(`READY` · 완료면 `DONE`)」 · 확인 조건은 방만 봄(`emr/kos/writes.py:469-470` `_tasks_expect(..., room_external_id=...)` — 코드 사실 맞음) |

## r3가 다른 곳을 깨지 않았나

- `git diff origin/main` 범위: 위 5개 파일뿐(+158 / −32). 지워진 줄 24개는 r2와 같은 집합이다 — 이번 개정이 취소선을 남기고 다시 쓴 옛 문장과 `last_updated`.
- **main #965 개정 ㉚ · 규칙 40 · OQ-99 ~ 107 줄 삭제 · 변경 0**(지운 줄 중 「KOS 에서 건 · 규칙 40 · 개정 ㉚」 0건).
- OQ ID 중복: 새 ID(OQ-108 ~ 118 · OQ-A63 ~ A66) 중복 0. 남은 OQ-35 · 59 · 62 · A3 · A9는 origin/main에 이미 있는 중복이라 무관하다.
- 번호 변경 없음(새 OQ · 규칙 없음).
- lint: `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning · products/day 줄 0개**. warning 263개는 다른 제품의 기존 경고라 무관하다.

## 새 지적

- 없음(구현이 틀리게 나갈 것 0).

## 사용자 결정

- 없음.

## 직원이 실물에서 만날 자리(앞 판과 같음 · 실물 확인 거리)

- OQ-110 ⓐ ~ ⓔ — 「방 배정」 완료 · 완료된 기타 작업 `change-tasks-room` · 복귀 삭제 · 시스템 계정 토큰 쓰기의 KOS 실물. 데모 지점 1회로 배포 전에 본다.
- 귀가 대기 취소 뒤 점유 띠 · [복귀하기]가 다시 보인다(X13 · OQ-111).
- 자동 완료가 `pending` · `sent`인 동안 누른 [귀가 대기]는, 그 자동 완료가 실패하면 같이 실패 토스트로 보인다(OQ-109 주의).
