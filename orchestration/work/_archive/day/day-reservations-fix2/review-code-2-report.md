# 리뷰 리포트 — day-reservations-fix2 / code 2 (고침 1 반영 확인 · 2026-11-30)

- 대상: 워크트리 미커밋 변경(`git diff 48f224c3`) 중 고침 1 몫 — `code-fix-1-be-report.md` · `code-fix-1-fe-report.md`
- 기준: `code-fix-1-instructions.md` 코디 결정(W2 ① · W3 · W4 · W6 = 받아들임으로 닫음) · `review-code-1-report.md`
- read-only. infra(DB)는 지시대로 안 돌렸다.

## 판정: **WARN**

F1 · W1 · W2 ② · W3 · W4 · W5 는 결정대로 들어왔고 관문도 초록이다.
F2(표 카드 먼저 넘김)는 **넘김**은 맞다. 다만 **KOS 실패 때 카드를 되돌리는 경로가 없다**(N1). 한 줄짜리 수정이라 FAIL 대신 WARN 으로 두지만, 고치기 전에는 SPEC 007 ⑧ ② 「실패면 앞 단계 모양으로 되돌린다」를 카드가 지키지 못한다.

## 관문

| 명령 | 결과 |
|---|---|
| `PYTHONPATH=..:. uv run pytest -q tests/architecture` | **395 passed** |
| `uv run pytest -q tests/day/test_reservation_fix1_rules.py tests/day/test_reservation_rules.py tests/day/test_reservation_care_rules.py` | **34 passed** |
| `uv run ruff check day tests` | All checks passed |
| infra | 안 돌림 — 새 `chain_made` · `pending_actions` 쿼리와 앞 루프 infra 9파일은 **실제 DB 로 아직 한 번도 안 돎** |

## 확인 표

| # | 결정 | 확인 | 결과 |
|---|---|---|---|
| F1 ① | 화면 테스트 700줄 이하 · 책임별 | `test_reservation_detail_screen.py` 456줄(상세 모달) · 새 `test_reservation_book_screen.py` 281줄(등록 · 변경 창 · 쓰기 응답 · 고객 찾기 + 동행 저장 · 표 SSE · 우클릭) — 테스트 이동만 | 통과. 참고: 새 파일 끝 3개(`:206` 동행 저장 · `:226` 표 SSE · `:263` 우클릭)는 「등록 창」이 아니라 표 책임이다. 다음에 표 테스트 파일로 옮기면 이름과 맞는다(차단 아님) |
| F1 ② | 근거 표 · baseline 없음 | `tests/architecture/test_screen_copy.py:297-303` VISIBLE 두 줄 — 007 고침 10 ⑧ ② · 보충 2 ③ OQ-D63 / ⑤ ① · be-probe 5-R3. 제외 목록 · baseline 추가 없음 | 통과(SPEC 절 맞음) |
| F2 원천 | `pending_action` = 모달 `detail.pending` 과 같은 원천 | `queries/reservations.py:241-261` vs `services/reservation_detail.py:85-103` — 같은 조인(outbox ↔ event_log) · 같은 거름(PENDING · SENT · `reservation.` 머리) · 같은 고름(가장 늦은 seq) · 묶음 조회 한 번 | 같음. 참고: 같은 셈이 두 곳에 복사돼 있다(`ACTION_PREFIX` 도 두 번 정의) — 한쪽만 바뀌면 모달과 카드가 갈린다 |
| F2 카드 | 다음 단계 모양 + `보내는 중…` | `reservations_parts.html:72-91` — 모달과 같은 `NEXT` 표 · 색 · 툴팁 = 다음 단계 · 필터 키 · 우클릭은 서버 상태 그대로 · 단계 아닌 동작(room · memo 등)은 `NEXT` 에 없어 안 넘김 | 같음 |
| F2 계약 | 웹 `pending_action` · 앱 `pendingAction` | `schemas/reservations.py` `Card.pendingAction`(기본 null) · 앱은 안 읽음 | 같음 |
| F2 되돌림 | 확인 / 실패 때 다시 그림 | 단계 쓰기 큐 응답 때 `resRefresh()`(`day.js:2767-2770`) ✓ · **실패(`kos_failed`) → `resSettle(…, false)`(`day.js:2713-2743`)는 모달만 다시 받고 표는 안 받음** | **N1** |
| W1 | 409 공용 처리 | `web_errors.py` `ReservationOverlap: board_error_handler` · `board_messages.py` `UNSET_MESSAGES` 에 `reservation_overlap` · fix2 화면 테스트가 409 · `X-Day-Error` · `HX-Reswap none` · 토스트 없음 확인 | 통과. 옮기기 409 = 끄는 동안 카드가 DOM 에서 안 움직이고 놓을 때 미리보기를 지우므로 제자리(FE 확인 · 코드 변경 없음) — 실물 눈 확인만 남음 |
| W2 ② | 판정 = 이 방문 앞 [시술 대기] 조작이 만든 작업 | `queries/reservation_treatments.py:299-314` — 그 방문 · `reservation.procedure_waiting` 조작의 시술 작업 만들기 쓰기(`expect.room_assign_added.procedures`)가 CONFIRMED · 방 인자 없앰 | 결정대로. 남은 틈은 N2 |
| W3 | `chain_complete` False = 경고 한 줄 | `board_room_assign.py:461-472` `_chain_skipped` — 이유 4가지 · id 만(값 원문 없음) · 단위 테스트 1(unsupported) | 통과 |
| W4 | UX 가드 주석 | `queries/reservation_detail.py` `overlapping_visit` 독스트링 | 통과 |
| W5 | `dial_nations` 쌍 | `services/reservation_detail.py:321` `[{nation, dial}]`(DIALS 그대로) · `reservations_book.html:61-64` 번호마다 나라 하나인 쌍만(「1」 = 짝 없음) · 라벨 비교 없앰 | 통과 |
| 층 · 문구 | 다른 층 경로 · 문구 짓기 | BE = `backend/day` 비화면 · FE = 템플릿 · `day.js` · 화면 테스트 · `board_messages.py` · `test_screen_copy.py`(이번만 허용). 새 글자 = `보내는 중…`(SPEC) 하나 · migration 0 · 인라인 script/style 0 | 통과 |

## 새 지적

| # | 심각도 | 파일:줄 | 근거 | 고칠 층 | 고칠 방향 |
|---|---|---|---|---|---|
| N1 | WARN(높음) | `backend/day/static/day.js:2713-2743` `resSettle` | SPEC-007 고침 10 ⑧ ② 「KOS 실패(`kos_failed`)면 앞 단계 모양으로 되돌린다」 · 코디 F2 「확인 / 실패 SSE 오면 다시 그림」 | frontend | 단계 쓰기가 실패하면 KOS 값이 그대로라 예약 현황 `reservation` 신호(`emr_date_sync.py:279-282` — 값이 바뀔 때만)가 오지 않는다. 그래서 카드는 `보내는 중…` + 다음 단계 모양에 **머문다**(새로고침 · 다른 변경 전까지). `resSettle` 에서 표가 보이면 `resRefresh()` 를 부른다(ok · 실패 둘 다). 확인 쪽도 지금은 date sync 신호에 기대므로 같은 한 줄로 확실해진다. 화면 테스트로는 못 잡는 자리다 — e2e 에서 단계 실패를 한 번 만들어 카드를 본다 |
| N2 | WARN(낮음) | `queries/reservation_treatments.py:299-314` · `services/reservation_care_writes.py:459` | 007 ⑧ ④ 「이미 있는 작업은 다시 만들지 않는다」 | backend(또는 코디가 받아들임 기록) | 판정이 **시술 작업 만들기 쓰기 확인**만 본다. 그 앞 단계인 「방 배정」 추가는 성공하고 **「방 배정」 방 지정(W9)이 실패**하면 시술 작업 쓰기는 막혀 failed 가 된다. 이때 판정은 거짓이다. 이 경우 사본에 시술 작업이 없어 상세가 스냅샷이 아니므로 「오늘」 ✓ · [시술 대기] 가 **웹에서 다시 눌린다**(W2 ① 의 「[다시 시도] 하나」 가정 밖). 다시 누르면 KOS 에 「방 배정」이 하나 더 생긴다. 막으려면 판정에 「이 방문 [시술 대기] 조작의 방 배정 추가 쓰기 확인」도 넣고 `_remaining` 이 남은 W9 · 시술 작업을 쌓게 하거나, 받아들인다고 적는다 |
| N3 | 참고 | `queries/reservation_treatments.py:309` `ExternalOutbox.expect[ROOM_ASSIGN_ADDED]["procedures"].is_not(None)` | testing-strategy 「DB 가 보장하는 것은 실제 PostgreSQL 로」 | backend(infra 몫) | JSON 경로 거름이 실제 PostgreSQL 에서 맞는지(키 없음 = SQL NULL) 테스트가 없다 — BE 보고대로 Docker 복구 뒤 infra 로 한 건 둔다. `pending_actions` 도 같음 |
| N4 | 참고 | `reservations_parts.html:91` | Rule 15 ⓗ(30분 행 70) | — (실물 눈 확인) | 카드에 `보내는 중…` 한 줄이 더해진다. 30분 카드(높이 70)에 이름 · 국적 · 담당자 · 보내는 중이 다 들어가는지 눈으로 본다 |

## 직원이 실물에서 만날 자리
- [접수] · [상담 대기] · [시술 대기] · [귀가 처리] 를 누르면 모달과 **표 카드가** 같이 다음 단계 색 · `보내는 중…` 이 된다.
- KOS 가 그 단계를 거절하면 모달은 되돌아오지만 **표 카드는 `보내는 중…` 그대로 남는다**(N1 고치기 전).
- 같은 고객 겹침 등록 · 변경 · 옮기기 = 글자 없이 막힘(창 · 카드 제자리).
- 체인 자동 완료를 못 쌓으면 서버 로그에 `room assign chain complete skipped … reason=…` 한 줄이 남는다(10초 뒤 규칙 41 이 대신 완료).
