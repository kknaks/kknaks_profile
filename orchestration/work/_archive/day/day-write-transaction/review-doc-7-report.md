# 리뷰 리포트 — day-write-transaction / SPEC 검수 7 (마감 전 · spec-sync 3 · 008 개정 ③ · 2026-12-02)

- 검수자: day `reviewer_doc` (read-only) · task `task_d60a0796855b` · dispatch `ctx_9b76f3d4ba93`
- 대상: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` `git diff c0491f6c ef6138e7`(커밋 `e8f429c2` 008 개정 ③ · `ef6138e7` spec-sync 3 · 9 파일 +83 −40) · HEAD = `ef6138e7` · 워크트리 깨끗
- 대조 원천: CENTURION_DAY dev 스쿼시 `03262824`(`git show` 만) · `planner-spec-sync-3-instructions.md` · `planner-spec-sync-3-report.md` · `toast-1-instructions.md` · `review-code-3-report.md` · `prod-call-1-report.md`
- 줄 번호 = 지금 파일(`ef6138e7`) · `products/day/20-spec/` 밑은 파일 이름만

## 판정: **FAIL (1건 · 기계적 — 줄 긋기 / 가리키기만 · 새 결정 필요 없음)**

바뀐 줄의 코드 근거는 **전부 맞다**(① 표 · file:line 21곳 모두 그 줄에 그 함수가 있음). 토스트 글자 6줄은 사용자 표 · 웹 코드 · 앱 코드와 **글자 하나까지 같다**(②). `call_overtaken` · W1 알고 감 · 개정 ③ · 「확정」 배지도 코드와 같다(③ ④).

FAIL 은 하나다(Z1). OQ-W-5 를 닫아 글자를 정했는데, **「글자 비어 있음 · 글자 미정」이라고 말하는 옛 줄이 6곳에 줄 긋기 없이 살아 있다.** spec-sync 3 은 001 · 002 규칙 22 · 003:554 · 006:60 은 고쳤지만 이 6곳은 놓쳤다.

## ① 바뀐 줄 ↔ 코드 `03262824`

| SPEC 자리 | 인용 | 코드 | 결과 |
|---|---|---|---|
| 000 §2.2.6 「읽을 일정」(000:349) | `write_confirm.py:88` `schedule_of` · `:120` · `:155` `_linked_schedule` · `outbox_delivery.py:608` `_bind_created` · `:672` `bound_expect` | `schedule_of` = `expect[BOUND]` → `body.scheduleId` → `body.id` · `_linked_schedule` = 방문 id 가 하나일 때만 `external_ref`(visit · 안 지운 것) · `_read_visit` 하나를 2xx 직후 · 마무리(`:255`)가 같이 씀 | 같음 |
| 000 §2.2.2 「공유 토큰만」(000:277) · 001 규칙 9 ⓑ ⓔ | `visit_photo_kos.py:187` · `reservation_book.py:23` · `client.py:361 · :384` `rejected` · `bootstrap/kos_tokens.shared_adapter_for` · `tests/architecture/test_kos_system_token.py` | 줄 · 파일 모두 있음 · `internal_token(rejected=…)` = 「지금 토큰 ≠ 401 받은 토큰이면 지금 것을 씀」 | 같음(L3) |
| 000 §2.2.6 「밀려남」 표(000:372 ~) | `outbox_rules.py:157` `decide_on_poll` · `:167` · `:222` · `:250` · `write_confirm.py:143` · `outbox_confirmation.py:122` · `board_calls.py:105` · `call_writes.py:8` | 세 판정 자리 모두 `call_overtaken` 호출 · `consultation_overtaken` 조건(지워짐 · 취소 · 부도 · 완료 · 시술 대기 · 시술 · 시술 끝 · 귀가) 글자대로 · `memo_overtaken` = 보낸 글도 앞 글도 아님 | 같음 |
| 000 §2.2.5 「쓰기 원칙 오류 글자」 | `board_messages.py` `MESSAGES` `:40 ~ 44` · `SERVER_ERROR_MESSAGE` `:48` · `app/lib/core/copy.dart:56 ~ 60 · :66` · `templates/board.html:22` · `reservations.html:31` 500 틀 · `copy.dart:67` `internal_error` | ② | 같음 |
| 009 「P3 재시도 키」 범위 = 병원 + 키 | `pen_charts.py:386` `_replay` | 찾기 = 병원 + `requestKey` · `visit_id` 다름 **또는** digest 다름 = 409 `idempotency_conflict` | 같음 |
| 002 머리 ㉟ spec-sync 3 ③ 「방 배정」 이름 | `crm_connections.py:270` `room_assign_title` | 있음 | 같음 |
| 008 U-1 카드 「확정」 배지 · 목록 범위 | `templates/partials/reservations_request_list.html:23` · `reservation_request_reads.py:153` | `status == "confirmed"` → `status_badge("confirmed")` · 아니면 `kind_badge` · 목록 = `REQUESTED` 또는 (`CONFIRMED` 그리고 unread) | 같음(W1 — 식 한 칸 빠짐) |
| 009 이벤트 이름 | `ext_signed_agreement` · `ext_signed_agreement_delete` | `pen_charts.py:64 · 65` | 같음(W3) |

## ② 토스트 글자 — 글자 단위

`toast-1-instructions.md` 표 6줄 · SPEC-000 §2.2.5 표 6줄 · 웹 `board_messages.py` · 앱 `copy.dart` 를 python 으로 문자열 그대로 비교했다 → **6/6 같음**(`conflict` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · 500). 다른 것은 첫 칸(코드 설명)의 덧붙임뿐이다(「· F1」 · 500 틀 위치) — 글자 칸이 아니라 괜찮다. 001:56 · 001:477 의 `staff_login_required` 인용 · 002:1018 `conflict` 행도 같은 글자다.

## ③ 밀려남 `call_overtaken` · W1 알고 감

- 조건: `doctors_from` 이 모든 sequence 에 있어야 하고(없으면 옛 행 → 해당 없음) · sequence 마다 `_task_met`(처음 = `waiting` · 다시 호출 = `waiting`·`ready` — `call_expect`) **또는** (`READY` · `DONE` **그리고** 호출 전에 없던 집도의) · **전부** 맞아야 True. NOT_STARTED · CANCELED · 작업 안 보임 · 새 집도의 없음 = False. SPEC 000 밀려남 표 3행과 글자대로 같다.
- `doctors_from` = `_doctors_before`(DAY 사본 `t.doctor_ids` → KOS id) — SPEC 「DAY 사본 · ≤ 10초 일정 조회 값」(W2 신선도 줄)과 같다.
- W1 알고 감: 호출 전부터 붙은 원장이 먼저 수락 → 새 집도의 없음 → False → 기존대로 `unknown` → 180초 마무리 상한 · 그동안 F1 409. `review-code-3` W1 · `prod-call-1` 결론 3 · 사용자 「그대로」와 같다. 「다른 작업 쓰기는 넓히지 않는다」도 코드(`call_overtaken` 은 `doctors_from` 있는 호출 행만)와 같다.

## ④ 개정 ③ · 「확정」 배지

- 목록 = 「요청됨」 + 확정 중 unread · 순서 = `last_partner_at desc` · 취소됨 · 닫힘 빠짐 — 008:217 · 006:80 · 시안 표 008:166 과 같다. 008:217 의 옛 「확정 · 취소됨 · 닫힘은 빠진다」는 그어졌다.
- 배지 = 확정이면 상태 배지 「확정」(기존 매크로 · 새 글자 없음) · 아니면 버전 종류 — 008:219 와 같다.
- unread 식이 SPEC 본문과 한 칸 다르다 → W1.

## ⑤ stable · 열린 OQ · prod 대기

- 009 `draft → stable` · `20-spec.md` SPEC List · 펜차트 줄 「stable 2026-12-02 · prod 대기」 · 000 · 001 · 002 · 003 · 008 · 009 머리 줄 모두 「prod 대기」 표시 — 맞다. 선례(007 · 008 = dev 머지 뒤 stable)와 같은 방식.
- 열린 OQ(000 W-6 · 7 · 11 · 14 ~ 20 · 009 P4 · P6 · P8 · P10 · 003 A57 나머지)는 모두 「열린 채」+ 근거 경로가 붙었고, ESC 급은 P10(DAY-ESC-001 · 비차단)뿐이다. stable 규칙(계약 성숙도 · OQ 는 비차단)과 부딪히지 않는다. lint 도 막지 않는다.
- 다만 **009 OQ-P8** 이 「구현 전 데모 확인」 꼬리 그대로다. 남은 두 칸 중 「`AGREEMENT` 행을 `delete-visitor-images` 로 지울 수 있는지」는 stable 계약 P6(서명본 삭제 · 코드 `emr/kos/photos.py:32` `PATH_DELETE`)이 기대는 KOS 동작이다 → W2.

## ⑥ 옛 줄 grep

`OQ-W-5` · `글자 미정` · `글자는 비어` · `비어 있음(DAY-SPEC-000 OQ-W-5` · `요청이 올바르지 않습니다` · `확정 · 취소됨 · 닫힘` · `처리하면 목록에서 빠짐` · `write_settled` 를 001 ~ 009 에서 찾고, `~~…~~` 안을 뺐다. 고쳐진 곳: 000:323 · 329 · 334 · 2924 · 001:56 · 60 · 477 · 002:1018 · 1356 · 1593 · 003:554 · 1617 · 006:60 · 008:217. 남은 반대 말 → Z1.

## FAIL

| # | 파일:줄 | 지적 | 근거 | 고칠 방향 |
|---|---|---|---|---|
| Z1 | ⓐ `spec-002-procedure-board.md:68`(개정 ㉟ 머리 끝) 「화면 글자(「직원 로그인 필요」 토스트 · 「반영 중」)는 비어 있음(DAY-SPEC-000 OQ-W-5)」 ⓑ `spec-007-reservation-detail.md:54`(고침 11 끝) 「실패 · 「반영 중」 화면 글자는 비어 있음(DAY-SPEC-000 OQ-W-5)」 ⓒ `spec-003-mobile-app.md:115`(개정 ㉕ 머리) 「글자는 비어 있음」 ⓓ `spec-003-mobile-app.md:575` 복귀 실패 `conflict`(반영 중) — 「글자 미정(OQ-A57)」 ⓔ `spec-003-mobile-app.md:1089` · `:1090` 케이스 표 방 복귀 · 방 옮기기 거절(`… · conflict`) 「글자 미정(OQ-A57 …)」 ⓕ `spec-006-reservation-board.md:62`(개정 ⑱ ⑥ 뒤) 「6초 안에 못 끝난 저장의 화면 표시 글자는 비어 있음(DAY-SPEC-000 OQ-W-5)」 | **OQ-W-5 를 닫아 글자를 정했는데, 같은 대상을 「비어 있음 · 미정」으로 말하는 줄이 줄 긋기 없이 살아 있다.** ⓐ ⓑ ⓒ 는 실패 글자(`staff_login_required` · `blocked` · `unknown_timeout` 등 — 이제 있음)까지 「비어 있음」이라 한다. ⓓ ⓔ 는 `conflict` 글자를 「미정」이라 하는데, 003:1617 OQ-A57 은 「`conflict` 닫힘」이라 한다(같은 파일 안 반대 말). ⓕ 는 닫힌 OQ 를 「비어 있음」 근거로 가리킨다 | 000 §2.2.5 「쓰기 원칙 오류 글자」 표(000:334 ~ 344) · 000:2924 OQ-W-5 「닫음 — 「반영 중」 표시 · SSE 이름은 코드 그대로」 · 003:1617 · 코드 `board_messages.py:40 ~ 48` · `copy.dart:56 ~ 66` | 각 줄의 「비어 있음 · 미정」 조각을 긋고 「(→ 2026-12-02 spec-sync 3 — 실패 · `conflict` 글자 = DAY-SPEC-000 §2.2.5 「쓰기 원칙 오류 글자」 · 「반영 중」 표시는 코드 그대로 · OQ-W-5 닫음)」을 붙인다. 003:575 · 1089 · 1090 은 `conflict` 만 표로 가리키고, 나머지 코드(`room_*` · `visit_not_on_board`)는 「글자 미정(OQ-A57)」을 그대로 둔다. 001:60 과 같은 꼴이다 |

## WARN — 마감 뒤 / 다음 spec-sync 로 둬도 됨

| # | 파일:줄 | 지적 | 고칠 방향 |
|---|---|---|---|
| W1 | `spec-008-reservation-request.md:217` 「조건 = 빨간 점과 같음: `last_partner_at` > `hospital_seen_at`」 · `:51` 앞 절 · `:219` 빨간 점 식 · `spec-006:80` | 코드는 unread = **`hospital_seen_at IS NULL` 또는** `last_partner_at > hospital_seen_at`(`reservation_request_reads.py:141 ~ 144` · 빨간 점 `:189` 도 같음). 「빨간 점과 같음」이라는 뜻은 맞지만 적은 식에 NULL 칸이 빠졌다. 008:51 뒷절(spec-sync 3)에만 「비어 있으면 안 읽음」이 있다 | 217 · 219 식 뒤에 「(`hospital_seen_at` 비어 있음 = 안 읽음)」을 붙인다 |
| W2 | `spec-009-pen-chart.md:262` OQ-P8 | stable 인데 꼬리가 「**구현 전** 데모 확인」이다. 남은 「`AGREEMENT` 행 `delete-visitor-images` 삭제」는 P6 삭제가 기대는 KOS 동작이고 아직 확인되지 않았다. prod 백필 · 연동 전에 볼 것 | 꼬리를 「prod 전 데모 확인(삭제 칸) — P6 이 기댐」으로 바꾸고, 코디 prod 체크에 한 줄 넣는다 |
| W3 | `spec-009-pen-chart.md:124 · 149 · 156 · 162 · 179 · 198` | 머리(009:24)에서 「이름 제안(구현 전)」을 그었는데 본문에 「이름 제안」 꼬리 6곳이 남았다. 이름은 코드와 같다(`ext_signed_agreement` · `_delete` · `staff_not_found` 등) — 뜻의 반대는 아니다 | 꼬리를 지우거나 머리 한 줄로 갈음한다고 둔다 |
| W4 | `spec-000-data-model.md:323` | 「웹 `write_settled` 신호 · 이름 제안 · 지금 `write_confirmed` · `kos_failed` 를 이 하나로 합칠지는 OQ-W-5 → 닫음 — 코드 이름 그대로」 — 코드에는 셋이 다 있다(`write_settled` 10 파일 · `write_confirmed` / `kos_failed` 5 파일 · `day.js` 7곳). 「코드 이름 그대로」가 「합치지 않음 · 셋 다 그대로」인지 읽는 사람이 알기 어렵다 | 「합치지 않음 — `write_settled`(앱 반영 대기 마무리) · `write_confirmed` · `kos_failed`(웹 판) 그대로」처럼 한 구절로 푼다(code-fix 리포트에서 쓰임새 확인 뒤) |

## 가벼움

- L1 — `30-work.md` Spec Coverage SPEC-009 행의 「#977 `40ccb38e` 미머지」 sha 는 rebase 로 바뀌었다(planner 보고 주의점 그대로 · Delivery 재결속 때).
- L2 — 002:1593 OQ-66 질문 칸의 「지금 구현 = 「요청이 올바르지 않습니다」」는 질문 기록이라 둬도 된다(답 칸 ⓓ 닫음).
- L3 — `client.py` `_shared` 는 Redis 기다림 상한을 넘거나 Redis 를 못 쓰면 혼자 sign-in 한다(그 전부터 있던 동작). 000:277 「경로마다 새 sign-in 을 만들지 않는다」는 정상 경로 기준으로 읽으면 맞다. 고칠 필요는 없다.

## ⑦ lint

```
python3 scripts/lint-pipeline.py --strict   (워크트리 루트 · HEAD ef6138e7)
→ 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 다른 제품)
```

## allowed_paths

이 리포트 1개만 만들었다. 워크트리 · 코드 레포는 고치지 않았다(lint 1회 · `git show` 만).
