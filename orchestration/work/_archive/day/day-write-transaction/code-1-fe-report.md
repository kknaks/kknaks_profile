# code 1 — frontend(웹) 보고 · Delivery #315 A (B · C 웹 화면 없음)

계약 = `code-1-contract-web.md`(코디 확정) 그대로. 커밋 · push 안 함.

## 바꾼 파일
| 파일 | 내용 |
|---|---|
| `backend/day/routers/board_photos.py` | `POST …/photos/{pid}/kos-retry` 경로 없앰 · `kos_error`(200 + KOS 실패 토스트) 갈래 없앰 — 6초 안 실패 = 도메인 예외(X-Day-Error) · `rejected`(C36 빠진 장 요약)만 남김 |
| `backend/day/templates/partials/board_photos.html` | 「KOS 미반영」 아이콘 · `is-unsynced` · [다시 시도] 버튼 없앰 · `kos_synced` 안 읽음 |
| `backend/day/styles/app.css` → `static/day.css`(빌드) | `.day-photos__unsynced` · `.day-photos__retry` · `is-unsynced` · `.day-res-fail__retry` 규칙 없앰 |
| `backend/day/routers/board_messages.py` | `kos_rejected` → 기존 글자 `KOS_FAILED_MESSAGE` 재사용 · `conflict` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` = UNSET(빈 토스트 · OQ-W-5) |
| `backend/day/routers/reservation_detail.py` | `POST /reservations/visits/{id}/retry` · `POST /reservations/retry` 없앰 · `day:res-queued` 에 `writeStatus`(outcome `write_status` · 없으면 `pending`) |
| `backend/day/routers/reservation_request_actions.py` | `POST /reservations/requests/{id}/retry` 없앰 · `writeStatus` 실음 |
| `backend/day/templates/partials/reservations_request_window.html` | 실패 줄 [다시 시도] 없앰([접음] = 「KOS 등록 실패」 그대로) |
| `backend/day/templates/partials/reservations_dialogs.html` | 실패 토스트(`kos_failed`) [다시 시도] 버튼 3갈래 없앰 |
| `backend/day/routers/reservations_streams.py` · `templates/reservations.html` | SSE `write_settled{visitId, writeId, action, status}` 전달(웹만 · 앱 스트림 제외) · `write_confirmed` 는 전환 기간 그대로 |
| `backend/day/routers/reservations.py` | 공지 저장 — `write_status == confirmed` 일 때만 성공 알림(pending · unknown = 알림 없음 · 글자 OQ-W-5) |
| `backend/day/static/day.js` | `writeStatus confirmed` = SSE 없이 바로 마무리(예약 요청 창 등록 뒤 defer) · `write_settled` status confirmed/failed 마무리 · 실패 토스트 합치기 예외(`.day-res-fail__retry`) 없앰 |
| `backend/day/templates/partials/reservations_detail.html` | 주석만 |
| 테스트 | `tests/day/web/test_board_page_chart_photos.py` · `test_reservation_book_screen.py`(writeStatus 3값 · retry 경로 404/405 새로) · `test_reservation_detail_screen.py`(retry monkeypatch 뺌) · `test_reservation_detail_stages_screen.py` · `test_reservation_requests_screen.py` · `tests/day/test_reservation_stream.py`(write_settled 새로) · `scripts/frontend/tests/res-companion.test.mjs`(writeStatus confirmed · unknown→write_settled 2개 새로) · `fixtures/reservations-page.html`(sse-swap) |

## 검증(건드린 것만 1회씩)
- 워크트리는 backend 가 고치는 중이라 import 가 깨져 있음(`outbox_rules.decide_token_wait`) → **깨끗한 `dbd930fb`(git archive) + 내 파일만 덮은 사본**에서: pytest 6 파일 **85 passed** · mypy(내 py 12) **0** 
- ruff check · format · eslint · stylelint · prettier(npm lint · format:check) 통과 · CSS 빌드(day.css 재생성 · 손 수정 없음)
- node --test res-companion · res-detail-refresh · res-notice · photos-tick **28 passed**(새 2 포함). `scripts/frontend/node_modules` 없어서 `npm ci`(lockfile · gitignore 됨) 함
- 인라인 스크립트 0 · 손 CSS 0(app.css 만 고치고 빌드)
- 새 화면 글자 0(기존 글자 재사용: `KOS_FAILED_MESSAGE` · C27)

## 계약 준수
네 값 `writeStatus` · `write_settled` · 오류 코드 이름 = §2 그대로. 없앤 경로 4개 = 계약 ③.

## backend 쪽에 넘길 것(내 경로 밖)
1. `day/web_errors.py`: 지금 `KosRejected → notice_error_handler`(본문 없는 409) — 현황판 · 예약 상세 · 사진의 6초 안 `kos_rejected` 는 board/photo 토스트 처리로 가야 함. 새 예외(`staff_login_required` · `blocked` · `conflict`)도 등록. 사진 `PHOTO_MESSAGES` 에 `kos_rejected` → `PHOTO_KOS_FAILED_MESSAGE`(C27).
2. `tests/day/board/test_board_photos.py:441` · `test_board_loop2.py:132` 가 없앤 `kos-retry` 웹 경로를 씀 — 서비스(`visit_photos.retry`) 테스트와 같이 정리.
3. `routers/reservations.py` 공지: DTO 에 `write_status` 가 생기면 `getattr` → `saved.write_status` 로.
4. `PhotoActionData.kos_error` · 사진 뷰 `kos_synced` 는 더 안 읽음 — 지워도 됨.
5. 현황판 스트림은 `write_settled` 를 전달하지 않음(판은 `board` 신호로 다시 그림) — 계약 ②와 다르면 말해 달라.

## 사용자가 실물에서 만날 자리
- 예약 상세 · 예약 요청 창 · 실패 토스트에 [다시 시도] 없음 — 실패면 같은 버튼을 다시 누름(요청 창은 [KOS 등록 실패] 뒤).
- 사진 탭: 「KOS 미반영」 빨간 테두리 · 다시 시도 버튼 없음 · 실패면 토스트만(사진 안 남음).
- 6초 안 확인되면 예약 쓰기 알림이 바로 뜸 · 넘으면 SSE 마무리 때.
- 반영 대기 409 `conflict` · 직원 로그인 필요 · blocked 토스트는 **빈 글자**(OQ-W-5).

## 미결
- 고객 차트 방문 메모(N-4 ~ N-6) 화면은 `memo.delivery`(pending · failed · conflict) 그대로 — `unknown` 을 pending 으로 넘기는지는 backend presentation 몫.
- 전체 `scripts/check.sh` 는 코디 몫(PR 전).
