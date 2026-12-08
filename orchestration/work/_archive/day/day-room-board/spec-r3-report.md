# spec-r3 결과 보고 — 검수 r2 FAIL 반영

## 상태: done (커밋 · push · PR 안 함 — 워크트리 변경만 · 기준 `origin/main` `3b779870` 그대로)

검수 `review-doc-r2-report.md` 의 R2-F1 · R2-W1 ~ W4 다섯 개만 「고칠 방향」대로 고쳤다. 다른 곳은 건드리지 않음(옛 문장은 취소선으로 남김).

## 항목 → 파일:줄

| 항목 | 고친 곳 | 내용 |
|---|---|---|
| R2-F1 | `products/day/20-spec/spec-007-reservation-detail.md:45`(고침 5 ②) | 「방 배정」 방 = 그 방문이 `room_takers` 와 같은 단계(접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행)일 때만 셈 · 귀가 대기(OQ-111) · 귀가 안 셈 · 상태 취소 아님(완료 포함) · 코드 사실(`reservation_treatments.py:102-130` 단계 거름 없음) |
| R2-F1 | `spec-007-reservation-detail.md:230`(U-5 관리실 목록) | 같은 문장 · 옛 「살아 있는 「방 배정」」 취소선 |
| R2-F1 | `spec-002-procedure-board.md:1467`(X18) | 「지금 동작」에 「「방 배정」 쪽은 방문 단계 무관 — 귀가 방문도 들어감」 · 「처리」 = 단계 거름 + 취소 아님 |
| R2-F1 | `spec-002-procedure-board.md:1532`(OQ-117 닫음 행) | 「사용 중」 = 단계 거름(접수 ~ 시술 진행) · 귀가 대기 · 귀가 안 셈 |
| R2-W1 | `spec-002-procedure-board.md:472`(U-17 한 칸에 여럿) | 「④ 는 늘 맨 아래에 쌓는다 · 칸에 ④ 만 있으면 ① 「방이 비었어요」는 그리지 않는다」 · 옛 「때만」 문장 취소선 |
| R2-W2 | `spec-002-procedure-board.md:1325`(규칙 41 ④) | 분기 기준 = op 출처(동기화가 쌓은 자동 완료 op — `event_log` 종류 `room_assign.auto_complete`) · `sender_staff_id` = 기록용 · 옛 「발신 직원이 시스템 계정이면」 취소선 |
| R2-W2 | `spec-001-login-session.md:53`(개정 ⑭) · `:545`(규칙 4 예외) | 같은 기준으로 맞춤 — op 출처로 가름 · 발신 직원 칸은 기록용 · 시스템 계정으로 로그인해 누른 조작은 규칙 4 그대로 |
| R2-W3 | `spec-002-procedure-board.md:1527`(OQ-112) | 질문에 「④ 와 ② / ③(④ 맨 아래)」 · 기본값에 「→ ④ 맨 아래(늘 · ④ 만 있으면 ① 안 그림)」 |
| R2-W4 | `spec-007-reservation-detail.md:520`(W11 행) | 확인 칸 = 「작업 방 = 새 방 · 상태 그대로(`READY` · 완료면 `DONE`)」(확인 조건은 방만 봄 `writes.py:469-470`) · 옛 「`READY` 유지」 취소선 |

## 검증

- `python3 scripts/lint-pipeline.py --strict` → 0 error · 263 warning · `products/day/` 줄 0(263 은 전부 다른 제품 기존 warning — 무관).
- 새 OQ · 규칙 번호 없음(번호 변경 없음).

## 미결 · 주의점

- 없음(검수 r2 「사용자 결정」 없음 그대로). SPEC-003 U-23 4. 은 「서버 순서 그대로(③ → ② → ④)」라 R2-W1 과 맞아 손대지 않았다.
