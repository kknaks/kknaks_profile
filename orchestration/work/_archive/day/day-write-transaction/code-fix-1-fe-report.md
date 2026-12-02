# code 고침 1 — frontend(레드팀 1 웹 몫 H4 · M6 · M5 토스트)

워크트리 `day-write-transaction`(커밋 · push 없음). 근거 `redteam-1-report.md` H4 · M6 · M5.

## 바꾼 파일

| 파일 | 무엇 |
|---|---|
| `backend/day/routers/write_status.py`(새) | 반영 대기 응답 머리 공용 — `settling()` · `mark()` · `settling_response()`. 머리 `X-Day-Write-Status`(pending · unknown) · `X-Day-Write-Id`(= SSE `write_settled.writeId` = 조작 기록 id) · `X-Day-Write-Visit`. confirmed 면 머리 없음 |
| `backend/day/routers/board.py` | `_after` = 반영 대기면 머리 3개(누른 카드 잠금 · M6). 차트 탭 저장 = 반영 대기면 **본문 없는 200 + `HX-Reswap: none`**(옛 DAY 값으로 다시 그리지 않음 · 「최근 저장」 그대로 · H4) |
| `backend/day/routers/board_streams.py` | 웹 시술 현황 스트림이 `write_settled{visitId, writeId, action, status}` 를 보냄(앱 스트림은 안 보냄) · 세션 검사 대상에 포함 |
| `backend/day/routers/board_photos.py` | 올리기 · 삭제 반영 대기면 `X-Day-Write-Status` · `X-Day-Write-Visit`(사진 탭 잠금 · 같은 업로드 두 벌 막기) |
| `backend/day/routers/reservations.py` | 공지 반영 대기 = 본문 없는 200 + `HX-Reswap: none`(쓴 글 · 편집 상태 그대로 · 옛 글로 덮지 않음) · confirmed 때만 칸 다시 그림 + 알림. 앞선 `getattr` 를 `saved.write_status` 로 |
| `backend/day/routers/board_messages.py` | `MESSAGES["kos_unavailable"] = KOS_FAILED_MESSAGE`(코디 결정 b — 기존 글자 재사용) |
| `backend/day/templates/board.html` | `<div data-day-board-sse sse-swap="write_settled" hx-swap="none" hidden>` |
| `backend/day/static/day.js` | 아래 「화면 동작」 |
| `backend/tests/day/web/test_board_write_pending_screen.py`(새) | 라우트 계약 11건 |
| `backend/tests/day/test_reservation_stream.py` | 시술 현황 웹 스트림 `write_settled` 1건 |
| `scripts/frontend/tests/write-pending.test.mjs`(새) · `chart-save.test.mjs` | day.js 동작 8건 + 차트 반영 대기 1건(기존 테스트에 새 전역 2개 주입) |

## 화면 동작(day.js — 새 글자 없음)

- **현황판 카드(M6)**: 응답 머리가 있으면 `#card-{방문}` 을 `inert` + `aria-busy`(OQ-W-5 미정 → 「보내는 중…」 같은 글자는 현황판에 없어서 버튼 잠금만). 결과 전 board 신호 · 판 다시 받기에도 다시 건다. SSE `write_settled`(같은 writeId) 때 풂 — 판은 서버의 `board_changed` 신호로 다시 그려짐.
- **차트 탭(H4)**: 반영 대기 200 = form 그대로 · 보낸 줄 「바뀐 줄」 · 「최근 저장」 그대로(앱 `chart_controller.dart:167-170` 과 같음) · 그 탭 [저장]만 결과까지 꺼짐(다시 보내면 409 라서). `write_settled` confirmed → 보낸 뒤 더 고치지 않았으면 그 탭 form · 「최근 저장」만 다시 읽어 바꿈(`GET data-day-chart-read` · `runtime.text`) · 더 고쳤으면 글 그대로(다음 [저장] 은 baseLogId 로 서버가 충돌 판정). failed → 풀기만(글 남음 · 실패 토스트는 기존 `kos_failed`).
- **사진 탭(M6)**: 반영 대기면 그 방문 사진 탭의 파일 칸 · ✕ 를 `disabled`(+ `aria-busy`) · 10초 목록 바꾸기 뒤에도 다시 잠금 · `write_settled`(같은 방문) 때 풀고 `day:photos-load`.
- **공지(M6)**: 반영 대기 = 끼우지 않음 → 쓴 글 · 편집 상태 그대로 · 알림 없음. 확인되면 지금처럼 SSE `reservation` 으로.
- **빈 토스트 거절(M6)**: `conflict` · `staff_login_required` · `blocked` 는 서버가 지금처럼 빈 값(토스트 안 그림) — 대신 화면 다시 읽기: 사진 탭 = `day:photos-load` · 현황판 = `day:board-refresh` · 예약 현황 표 = `resRefresh()`(상세 · 등록 창은 기존 `resWriteRefused` 가 다시 받음). 차트 form 거절은 다시 읽지 않음(쓴 글 보호).
- **503 `kos_unavailable`(M5)**: `day.js` 는 이미 `status >= 400 && X-Day-Error` 를 끼움(503 포함) — 글자만 공용 처리에 등록(이제 「KOS 반영 실패 — 데스크에서 KOS 를 확인하세요」 · 기본값 「요청이 올바르지 않습니다」로 떨어지지 않음).

## 검증(바꾼 것만 1회씩)

- pytest: 새 · 바꾼 2파일 **16 passed** · 영향 화면 6파일(`test_board_page_charts` · `_chart_photos` · `test_reservations_screen` · `test_board_feedback` · `test_web_errors` · `test_board_page_rendering`) **101 passed**.
- node --test: `write-pending` · `chart-save` · `photos-tick` · `res-notice` **25 passed**.
- ruff check · format · mypy(바꾼 8 파이썬 파일) 0 · eslint · stylelint · prettier 통과 · `python -m scripts.devtools.architecture` 통과 · `board.py` 679줄(700 이하).
- 중간에 backend 편집 중(`outbox_persistence.PASSPORT_SEALED` NameError)으로 수집이 한 번 깨졌다가 다시 돌려 통과.

## 계약 · 주의

- 새 응답 머리 3개는 웹 화면 전용(앱 · ext 아님). writeId = `result.event_id` — `write_results.wait(event_id)` 가 같은 행에 `handoff` 를 달고 `write_settle.announce` 가 그 id 를 `writeId` 로 보냄(확인함). backend 가 이 짝을 바꾸면 차트 · 카드 잠금이 안 풀린다.
- 사진 `PhotoActionData` 에 쓰기 id 가 없어 방문으로 묶었다(같은 방문의 다른 쓰기 settled 에도 풀림 — 서버 409 `conflict` 가 뒤를 막음).
- SSE 가 끊겨 `write_settled` 를 놓치면 잠금은 새로 고침까지 남는다(예약 쪽 `resWaits` 와 같은 수준 · 시간 상한은 SPEC 에 없어 넣지 않음).
- 사진 `PHOTO_MESSAGES` 에는 `kos_unavailable` 이 없다(backend `web_errors.py` 몫 — 사진 탭 503 은 빈 토스트). 같은 글자를 쓰려면 backend 가 `PHOTO_MESSAGES` 에 추가.
- 현황판 카드 잠금은 `inert` — 결과 전 그 카드의 차트 열기도 막힌다(버튼 잠금만 · 글자 없음).
