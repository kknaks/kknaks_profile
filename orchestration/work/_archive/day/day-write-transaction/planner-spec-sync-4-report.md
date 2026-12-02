# planner spec-sync 4 결과 보고 — 검수 7 FAIL Z1 · WARN W1 ~ W4

- 작업: day `planner` · task `task_649e95af9cd2` · dispatch `ctx_03d07f8cfdd6` · 2026-12-02
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`
- **커밋 `8242b43d`** · `kknaksss/day-write-transaction-spec` push · remote = HEAD 확인 · #977 draft 그대로 · 머지 안 함
- 근거: `review-doc-7-report.md`(Z1 · W1 ~ W4 고칠 방향 그대로) · 코드 CENTURION_DAY dev 스쿼시 `03262824`(읽기만)

## 상태: done

## Z1 — 고친 줄 7(검수 지목 6곳 · 003 케이스 표가 2행)

모두 「비어 있음 · 미정」 조각을 `~~…~~` 로 긋고 「(→ 2026-12-02 spec-sync 3 — 실패 · `conflict` 글자 = DAY-SPEC-000 §2.2.5 「쓰기 원칙 오류 글자」 · 「반영 중」 표시는 코드 그대로 · OQ-W-5 닫음)」을 붙임.

| 자리 | 처리 |
|---|---|
| `spec-002` 개정 ㉟ 머리 끝(:68) | 줄 긋기 + 가리킴 |
| `spec-007` 고침 11 끝(:54) | 줄 긋기 + 가리킴 |
| `spec-003` 개정 ㉕ 머리(:115) 「글자는 비어 있음」 | 줄 긋기 + 가리킴 |
| `spec-003` 방 복귀(:575) | `conflict` 몫만 긋고 표로 · `room_not_held` · `visit_not_on_board` 는 「글자 미정(OQ-A57)」 그대로 |
| `spec-003` 케이스 표 방 복귀(:1089) · 방 옮기기(:1090) | 같음 — `conflict` 만 · 나머지 코드 미정 그대로 |
| `spec-006` 개정 ⑱ ⑥ 뒤(:62) | 줄 긋기 + 가리킴 |

## WARN

| # | 처리 |
|---|---|
| W1 | `spec-008` :217(목록 조건) · :219(빨간 점) 식 뒤에 「`hospital_seen_at` 비어 있음 = 안 읽음」 + 코드 `reservation_request_reads.py:141 ~ 144` · `:189`(코드 확인함). 006:80 은 008 을 가리키는 줄이라 그대로 |
| W2 | `spec-009` OQ-P8 꼬리 「~~구현 전 데모 확인~~ **prod 전 데모 확인(삭제 칸 — 계약 P6 서명본 삭제가 기댐)**」 — **코디 prod 체크 목록에 한 줄 넣어 주세요**(`AGREEMENT` 행 `delete-visitor-images` 삭제 확인) |
| W3 | `spec-009` 머리 「이름 제안(구현 전)」 취소선 줄에 「본문에 남은 「이름 제안」 꼬리(§3 · §4 6곳)도 이 줄로 갈음 — 이름 = 코드 그대로」(검수 방향 「머리 한 줄로 갈음」) |
| W4 | `spec-000` :323 SSE 이름 — 「**합치지 않음**: `write_settled` · `write_confirmed` · `kos_failed` 셋 다 그대로(`routers/board_streams.py:108 ~ 128` · `routers/reservations_streams.py:116 ~ 118`)」(코드에서 셋 다 내보냄 확인) |

## 다시 grep (`products/day/20-spec/*.md` · `~~…~~` 안 뺌)

패턴 「OQ-W-5」 · 「글자 미정」 · 「빈 토스트」 · 「UNSET」 · 「글자는 비어」 · 「비어 있음(DAY-SPEC-000 OQ-W-5」 → 살아 있는 맞춤 **25**.

- **반대 말(쓰기 원칙 글자를 「비어 있음 · 미정」이라 하는 줄) = 0.**
- 남은 25 의 내역:
  - 「OQ-W-5 닫음」 표시 · 가리킴 = 17(000:59 · 323 · 329 · 334 · 001:56 · 60 · 477 · 002:68 · 1356 · 003:115 · 575 · 1089 · 1090 · 006:60 · 62 · 007:54 · 009:260(P6 = ext `message` 는 닫지 않음 설명))
  - 000:334 「UNSET」 = 「그동안 비어 있던(UNSET · 미정) 자리에 글자만 넣었다」(닫은 일 설명)
  - 다른 대상의 「글자 미정」 = 6 — 003:575 · 1089 · 1090(`room_*` · `visit_not_on_board` — 검수 방향대로 둠) · 003:554(「글자 미정 코드는 뺌」 일반 규칙) · 003:618(`chart_too_long` · SPEC-002 OQ-90) · 001:652(UA 환경 표시) · 002:1447(OQ-62 지난 기록 행)
- 「빈 토스트」 = 0.

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day 범위: ERROR 0 · WARN 0 (263 은 전부 타 제품)
```

## 계약 준수 · 주의

- 결정 다시 열지 않음 · 새 글자 없음(가리키기 · 줄 긋기 · 코드 식 보충만) · 코드 · 머지 안 함 · `log.md` 한 행.
- 브리프 §9 머리 「커밋 · push 하지 마라」 ↔ 본문 「커밋 · push」 → 본문대로(앞 spec-sync 와 같음).
- 검수 L1(30-work SPEC-009 행 옛 sha `40ccb38e`)은 그대로 — Delivery 재결속 몫.
