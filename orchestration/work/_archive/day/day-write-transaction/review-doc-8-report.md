# 리뷰 리포트 — day-write-transaction / SPEC 검수 8 (spec-sync 4 `8242b43d` · 검수 7 Z1 · W1 ~ W4 확인 · 2026-12-02)

- 검수자: day `reviewer_doc` (read-only) · task `task_6b45922165da` · dispatch `ctx_78ec5ac370ab`
- 대상: `git diff ef6138e7 8242b43d`(8 파일 +13 −12) · HEAD = `8242b43d`
- 기준: `review-doc-7-report.md` · `planner-spec-sync-4-report.md` · 코드 CENTURION_DAY `03262824`(`git show` 만)
- 줄 번호 = 지금 파일 · `products/day/20-spec/` 밑은 파일 이름만

## 판정: **FAIL (1건 · 한 줄 · 기계적)**

검수 7 이 짚은 7곳(Z1)과 W1 ~ W4 는 **모두 고칠 방향대로 고쳐졌고 코드와 맞는다.** 다시 grep 하니 같은 뜻을 반대로 말하는 줄이 **하나 더** 살아 있다: `spec-003:574`(Z2). 이것은 **검수 7 에서 내가 놓친 줄이다.** 그때 grep 패턴(「글자 미정」 · 「글자는 비어」)이 「앱도 미정」 · 「정해지지 않음」을 못 잡았다. planner 잘못이 아니다. 고칠 방법은 Z1 의 003:575 와 같은 꼴, 한 줄이다.

## 1. Z1 7곳

| 자리 | 처리 | 결과 |
|---|---|---|
| `spec-002:68` | 「화면 글자 … 비어 있음(OQ-W-5)」 줄 긋기 + 「(→ spec-sync 3 — 실패 · `conflict` 글자 = 000 §2.2.5 · 「반영 중」 표시는 코드 그대로 · OQ-W-5 닫음)」 | 닫힘 |
| `spec-007:54` | 같음 | 닫힘 |
| `spec-003:115` | 「글자는 비어 있음」 긋고 같은 가리킴 · 괄호 짝 맞음 | 닫힘 |
| `spec-003:575` | `conflict` 몫만 긋고 표로 · `room_not_held` · `visit_not_on_board` 는 「글자 미정(OQ-A57)」 그대로 | 닫힘(방향대로) |
| `spec-003:1089` · `:1090` | 같음(방 옮기기 행은 `room_held` · `room_same` · `visit_not_on_board` 남김) | 닫힘 |
| `spec-006:62` | 줄 긋기 + 가리킴 | 닫힘 |

7곳 모두 `~~` 짝이 맞다(바뀐 줄의 `~~` 수가 짝수). 가리키는 곳은 모두 000 §2.2.5 「쓰기 원칙 오류 글자」(000:334 ~) · OQ-W-5 닫음(000:2924)으로 정확하다.

## 2. W1 ~ W4 ↔ 코드 `03262824`

| # | 고친 자리 | 코드 | 결과 |
|---|---|---|---|
| W1 | `spec-008:217` 목록 조건 · `:219` 빨간 점 — 「`hospital_seen_at` 비어 있음 = 안 읽음」 + `reservation_request_reads.py:141 ~ 144` · `:189` | `unread = or_(hospital_seen_at.is_(None), last_partner_at > hospital_seen_at)`(:141 ~ 144) · 카드 `"unread": t.hospital_seen_at is None or …`(:189) | 같음 |
| W2 | `spec-009:262` OQ-P8 꼬리 「~~구현 전 데모 확인~~ prod 전 데모 확인(삭제 칸 — P6 이 기댐)」 | P6 삭제 = `emr/kos/photos.py:32` `PATH_DELETE` `delete-visitor-images` | 방향대로 · **코디 prod 체크에 한 줄**(planner 요청 그대로 남김) |
| W3 | `spec-009:24` 머리 취소선 줄에 「본문 「이름 제안」 꼬리 6곳도 이 줄로 갈음 — 이름 = 코드 그대로」 | 이름(`ext_signed_agreement` · `_delete` · `staff_not_found` 등)이 코드와 같음(검수 7 ①) | 방향(머리 한 줄로 갈음) 대로 |
| W4 | `spec-000:323` 「**합치지 않음**: `write_settled` · `write_confirmed` · `kos_failed` 셋 다 그대로(`routers/board_streams.py:108 ~ 128` · `routers/reservations_streams.py:116 ~ 118`)」 | `board_streams.py` 108 ~ 128 줄에 `kos_failed` · `write_settled` 를 `sse(...)` 로 내보냄 · `reservations_streams.py:116 ~ 118` 신호 목록에 `kos_failed` · `write_settled` · `write_confirmed` | 같음 |

## 3. 다시 grep — 「쓰기 원칙 글자를 비어 있음 · 미정이라 말하는 살아 있는 줄」

패턴 = `OQ-W-5` · `글자 미정` · `글자는 비어` · `비어 있음` · `UNSET` · `빈 토스트` · `미정(OQ-A57` + **`정해지지 않` · `미정` · `글자 없음` 중 앞 160자 안에 `conflict` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · `직원 로그인 필요` · `반영 중` · `500` 이 있는 것**. 001 ~ 009 전부 · `~~…~~` 안 뺌.

| 줄 | 성격 | 판정 |
|---|---|---|
| 000:59 · 323 · 329 · 334 · 2924 · 001:56 · 60 · 477 · 002:68 · 1356 · 003:115 · 575 · 1089 · 1090 · 006:60 · 62 · 007:54 | 「OQ-W-5 닫음」 표시 · 가리킴 · 닫은 일 설명 | 맞음 |
| 003:575 · 1089 · 1090 남은 「글자 미정(OQ-A57 — `room_*` · `visit_not_on_board`)」 · 003:554 「글자 미정 코드는 뺌」 · 003:618 `chart_too_long` · 001:652 · 002:1447 | 다른 코드 · 다른 대상 | 맞음 |
| 009:260 OQ-P6 「비어 있음」 | ext `message` — 토스트가 닫지 않음이라고 적힘 | 맞음 |
| 002:949 점유 이동 409 `conflict` 「토스트 = 구현 공용 글자(새 글자 없음)」 | 공용 글자 = 이제 `MESSAGES["conflict"]` — 반대 말 아님 | 맞음 |
| 002:1720 OQ-49 「— 정해지지 않음」 | 빈 설정 값 처리 전체를 말함(글자 아님) | 맞음 |
| **003:574** | **Z2 — 아래** | **반대 말** |
| 002:100 | 개정 ㉒ 머리(2026-11-17 기록) 「W3(`conflict` 토스트 글자 — 사용자 글자 없음 · OQ-66 ⓓ 로 열어 둠)」 | 지난 개정 기록 — 가벼움 L1 |

`~~` 짝이 홀수인 줄 4개(000:570 · 571 · 1453 · 1454)는 `ef6138e7` 에도 같다. 여러 줄에 걸친 옛 취소선이라 이번 변경과 무관하다.

## FAIL

| # | 파일:줄 | 지적 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| Z2 | `spec-003-mobile-app.md:574` (방 옮기기 「요청」 줄) | 「실패 = `room_held` · `room_same` · `visit_not_on_board` · **`conflict`** — 웹 글자 「정해지지 않음」(DAY-SPEC-002 OQ-41 · 48) → **앱도 미정(OQ-A57)**」. `conflict` 글자는 정해졌다(000 §2.2.5 · 003:1617 OQ-A57 「`conflict` 닫힘」 · 바로 아래 575 · 1090 은 이미 고침). 같은 파일 안의 반대 말이다. 검수 7 에서 내가 놓쳤다 | 000:334 ~ 344 · 003:1617 · 003:1090(같은 방 옮기기 거절의 케이스 행 — 이미 고침) · 코드 `copy.dart:56` | 575 와 같은 꼴로 바꾼다: 「… — 웹 글자 「정해지지 않음」(DAY-SPEC-002 OQ-41 · 48) → 앱도 미정(OQ-A57 — `room_held` · `room_same` · `visit_not_on_board`) · ~~`conflict` 글자 미정~~(→ 2026-12-02 spec-sync 3 — `conflict` 글자 = DAY-SPEC-000 §2.2.5 「쓰기 원칙 오류 글자」 · OQ-W-5 닫음 · OQ-A57 `conflict` 몫 닫힘)」 |

## 가벼움

- L1 — `spec-002:100` 개정 ㉒ 머리 「W3(`conflict` 토스트 글자 — 사용자 글자 없음 · §5 OQ-66 ⓓ 로 열어 둠)」는 2026-11-17 개정의 기록이다. 답 칸 OQ-66 ⓓ 는 이미 닫혔다(002:1593). 기록이라 둬도 되지만 「(→ 2026-12-02 ⓓ 닫음)」 꼬리를 붙이면 읽기 편하다.
- L2 — W2 의 코디 몫 그대로: prod 체크 목록에 「`AGREEMENT` 행을 `delete-visitor-images` 로 지울 수 있는지(P6)」 한 줄.
- L3 — 검수 7 L1(30-work SPEC-009 행 옛 sha `40ccb38e`)은 그대로다. Delivery 재결속 몫.

## 4. 새로 생긴 모순

없음. 이번 diff 가 더한 글은 가리킴 · 줄 긋기 · 코드 식 보충뿐이다. 새 글자 · 새 규칙은 없다. W4 「합치지 않음」은 코드 사실(세 신호 모두 나감)과 같다.

## lint

```
python3 scripts/lint-pipeline.py --strict   (워크트리 루트 · HEAD 8242b43d)
→ 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 다른 제품)
```

## allowed_paths

이 리포트 1개만 만들었다. 워크트리 · 코드 레포는 고치지 않았다(lint 1회 · `git show` 만).
