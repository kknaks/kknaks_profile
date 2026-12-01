# 리뷰 리포트 — day-reservations-fix2 / doc 검수 4 · spec-sync 1 (2026-12-01)

- 대상: mediness #974 커밋 `5231c56a`(`git show 5231c56a` · 7파일 +61/−13)
- 기준: `planner-spec-sync-1-instructions.md` 1 ~ 6 · `planner-spec-sync-1-report.md`
- 코드: CENTURION_DAY 워크트리 `day-reservations-fix2`. HEAD는 `2051ec55`이고, `eeca5301`(#312)과 트리 차이가 0이다. `48f224c3`(#310)도 조상에 있다.
- read-only로 검수했다. 이 리포트 밖에는 아무것도 바꾸지 않았다.

## 판정: **WARN**

- 지시 1 ~ 6은 빠짐없이 들어갔다. SPEC 문장은 코드 file:line과 맞는다. 지어낸 동작이나 화면 글자는 없다.
- WARN 둘:
  - **V1** 뒤집은 두 규칙의 옛 문장이 취소선 밖에 6곳 남아 있다.
  - **V2** 007 §3 새 절 5줄에 스크립트 찌꺼기 `" + E + "`가 그대로 들어갔다.

## 1. 지시 1 ~ 6 반영

| 지시 | SPEC(파일:줄) | 판정 |
|---|---|---|
| 1 L2 우클릭 [동행 추가] 하위 메뉴 | 007:388(U-11 · 옛 줄 취소선 · 모달 「동행」 줄 그대로 D45) · 007:546(API 표 `GET /reservations/visits/{visit_id}/companions`) · 케이스 007:1016 ~ :1018 · 006:57 ② | PASS |
| 2 L3 원내 현황 카드 → 표 카드(R47 뒤집음 · 이력) | 006:57 ① · :179 · :300(취소선 + 이력) · :779 · :795 · 케이스 :648 · :649 | PASS(옛 문장 잔여 = V1) |
| 3 핫픽스 #310 `"FUNNEL"` | 007:740(KOS 쓰기 W3) · 002:57 ② · 000:64 · 케이스 007:1023 | PASS |
| 4 코드 검수 · QA 결정 | 007 §3 「spec-sync 1 — 코드에서 정한 것」(:884 ~ :895): F2 · 보내는 중 모달 · F-3 · W1 409 · W4 · W2/N2 · W3 · W5 · 유입 | PASS(서식 = V2) |
| 5 알고 감 OQ | 007 §5 「spec-sync 1 — 알고 감 · 다음 작업」 OQ-D72(L1) · D73(qa-1 O-1 · O-2) · D74(qa-1 #9 · F-4) · D75(12 · `passport_scan.py:230`) · D76(피드백 7). 모두 근거 경로가 있고 열린 채다. D50 · D54 · D64는 그대로다 | PASS |
| 6 log 한 줄 · lint | log.md:17 · lint 아래 | PASS |

12는 OQ-D75로 「범위 밖 · 사용자 확인 중」만 적었다. 고치는 계약은 넣지 않았다. 결정을 다시 연 곳도 없다.

## 2. 코드 대조 (`eeca5301` · backend/day)

| SPEC 문장 | 코드 | 판정 |
|---|---|---|
| L3: 오늘이 아니면 오늘로 바꾼 뒤 · 가로 · 세로 가운데 스크롤 · `is-sel` 1.6초 · 상세 안 엶 · 필터로 흐린 카드면 안 움직임 · 글자 없음 | `static/day.js:4293-4322` `resFocusCard`(`is-filter` ∧ ¬`is-match` → return · `scrollIntoView({block:"center", inline:"center"})` · `defer(… RES_FLASH_MS)`) · 오늘이 아니면 `resFocus = id; resPick(today)` · `:2523` `RES_FLASH_MS = 1600` | 같음 |
| L2: 하위 메뉴 · 호버로 엶 · 다른 줄 호버 = 닫힘 · 오른쪽이 넘치면 왼쪽 · 그 줄 높이 | `day.js:3688-3705` `resCtxSubOpen`(`sub.style.top = row.offsetTop`) · `resCtxSubPlace`(`is-left`) · `pointerover`(companion 줄 아니면 `resCtxSubOff`) | 같음 |
| L2: 후보 = 모달과 같은 원천 · 조각 값 `{visit_id, candidates[{visit_id, name, nationality, group_id, checked}]}` · 권한 `reservation.companion` edit(403) | `routers/reservation_detail.py:229-245`(`require_permission(COMPANION_KEY, EDIT)`) · `services/reservation_detail.py:246` `companion_candidates` → `_companions` · 후보 dict 키 다섯 | 같음 |
| L2: 글자 = 「같은 시간 예약 없음」 · [취소] · [저장](후보 없으면 [저장] 없음) · 저장 = `PUT /reservations/companions/group` → 메뉴 닫고 표 다시 받기 | `templates/partials/reservations_ctx_companions.html`(`ui.write_attrs("/reservations/companions/group", method="put")` · `{% if candidates %}` 저장) · `day.js` `resCtxGrpSaved` → `resCtxClose(); resRefresh()` | 같음 |
| #310 `category = "FUNNEL"` | `emr/kos/writes.py:102` `FUNNEL_CODE_CATEGORY = "FUNNEL"` · `:297` | 같음 |
| F2 카드 `pending_action` · `보내는 중…` | `policies/reservations.py:289` · `schemas/reservations.py:58` `pendingAction` 기본 None · `templates/partials/reservations_parts.html:91` | 같음 |
| 보내는 중 모달 · 꺼진 ✓ 자리 | `templates/partials/reservations_detail.html:296`(꺼진 버튼 `보내는 중…`) · `:217`(`ed.today_check or sending` · wait면 disabled) | 같음 |
| F-3 값 유지 | `day.js:2671` `resKeep = resSnapshot(visitId)` | 같음 |
| W1 409 공용 · 토스트 없음 · `X-Day-Error` · `HX-Reswap: none` | `web_errors.py:199` → `board_error_handler`(:118-142 · `UNSET_MESSAGES`면 message "") · `templates/partials/board_toast_error.html`(`{% if message %}`) · `routers/board_messages.py:45` | 같음 |
| 옮기기 409 = 모드 유지 | `day.js:2744`: 모드를 푸는 것은 쓰기 결과(move)뿐 · 409는 큐에 넣기 전이라 풀리지 않음 | 같음(간접 확인) |
| W4 UX 가드 | `queries/reservation_detail.py:292-297` 독스트링 | 같음 |
| W2 · N2 다시 누름 ⓐ ⓑ | `queries/reservation_treatments.py:299` `chain_made` · `:317` `room_assign_made` | 같음 |
| W3 경고 로그 · reason 넷 | `services/board_room_assign.py:461` `_chain_skipped`(unsupported · no_system · no_visit_external_id · no_room_assign) | 같음 |
| W5 `dial_nations` · 「1」 짝 없음 | `services/reservation_detail.py:333` · `templates/partials/reservations_book.html:60-64`(번호마다 나라 하나인 쌍만) | 같음 |

## WARN

| # | 심각도 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| V1 | 중간 | **원내 현황 「동작 없음」**: `spec-007-reservation-detail.md:130` 「원내 현황 탭 카드 누르기는 이번에도 **동작 없음**(DAY-SPEC-006 R47 그대로 …)」 · `:1092` 「시안과 다른 곳」 표 「원내 현황 카드 → 예약 상세 \| 동작 없음(R47 그대로)」<br>**우클릭 [동행 추가] = 모달**: `spec-006-reservation-board.md:126` 「카드 우클릭 「동행 추가」 → 예약 상세 「동행」 체크 목록으로」 · `:319` U-9 「동행은 **카드 우클릭 「동행 추가」 → 예약 상세 「동행」 체크 목록**」 · `:373` 시나리오 「카드 우클릭 「동행 추가」 → 예약 상세 체크 목록에서」 · `spec-007-reservation-detail.md:445` S-8 「카드 우클릭 → 「동행 추가」 → 예약 상세가 열리고 「동행」 체크 목록」 | **뒤집은 규칙의 옛 문장이 취소선 밖에 살아 있다.** 006:179 · :300 · :779 · :795 · 007:388은 고쳤지만, 같은 사실을 적은 위 6곳은 놓쳤다. 각 곳의 옛 문장에 취소선을 긋고 「→ spec-sync 1(2루프 L3) 표 그 카드로 이동 · 상세 안 엶」 / 「→ spec-sync 1(2루프 L2) 우클릭 = 하위 메뉴 후보 체크 · 모달 「동행」 줄은 그대로」를 단다. 007:263 U-4 「[수정] · 「+ 동행 추가」 · 우클릭 「동행 추가」 → 체크 목록」은 우클릭도 체크 목록이라 틀리지 않다. 다만 「우클릭 = 하위 메뉴(U-11)」 가리킴을 붙이면 더 좋다. 006:77(개정 ⑫ 머리 ③ · ⑥)은 날짜가 붙은 이력이라 그대로 둬도 된다. |
| V2 | 낮음 | `spec-007-reservation-detail.md:890` · `:891` · `:892` · `:893` · `:894` | §3 「spec-sync 1 — 코드에서 정한 것」 5줄 끝에 `" + E + "`가 글자 그대로 들어갔다(예 `` `resKeep = resSnapshot` " + E + "). ``). 다른 줄(:889 · 006:57 등)의 `@`eeca5301`` 자리에 스크립트 변수가 풀리지 않고 남은 것이다. 뜻은 해치지 않지만 SPEC 본문에 깨진 글자가 남는다. | 5곳의 `" + E + "` → `` @`eeca5301` ``. |

## 참고

- planner 보고 ⚠: Delivery #306 ~ #309의 계약 원천 줄이 rebase 전 sha `0ed48665`를 가리킨다(지금 브랜치 = `15d2bdf0`). 내용은 같다. 코디 판단 몫이다.
- 「R47」이 두 뜻으로 쓰인다. 006 개정 ⑧ R47(원내 카드 누르기)과 006 개정 ⑰ 머리의 R47(오픈 전 늘림 · day-reservations-fix 결정 번호)이다. 이번 커밋이 만든 겹침은 아니지만, 읽는 사람이 헷갈릴 수 있다. 다음 sync 때 출처 접두(예 「board R47」 · 「fix R47」)를 다는 것을 권한다.

## lint 결과

```
python3 scripts/lint-pipeline.py --strict   → exit 0 · 0 error · 263 warning
products/day/        ERROR 0 · WARN 0
무관(이미 있던 다른 제품 WARN): procedure-hub · selly · charty · mediness
```
