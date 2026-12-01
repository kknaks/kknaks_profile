# code 고침 1 — frontend(웹) 결과 보고

## 상태: done (미커밋)

## 결정별
- **F1 ①** `backend/tests/day/web/test_reservation_detail_screen.py` 703 → **456줄**(가짜 서비스 값 · 예약 상세 모달) · 새 `test_reservation_book_screen.py` **281줄**(등록 · 변경 창 · 쓰기 응답 · 표 SSE · 우클릭 — 테스트 이동만, 내용 그대로). 다른 파일이 import 하는 이름(V1 · Fake · _detail · _book · _get · _one · screen)은 원래 파일에 그대로.
- **F1 ②** `backend/tests/architecture/test_screen_copy.py` VISIBLE 에 두 줄 — `보내는 중`(「보내는 중…」 · SPEC-007 고침 10 ⑧ ② · 보충 2 ③ OQ-D63) · `사용 중인 메신저 (복수 선택 가능)`(007 ⑤ ① · 데모 양식 제목 be-probe 5-R3). baseline 추가 없음.
- **F2** `templates/partials/reservations_parts.html` 카드: `c.pending_action` 이 모달과 같은 `NEXT` 표에 있으면 모양(색 클래스 · 툴팁) = 다음 단계 · `보내는 중…` 한 줄(`data-day-res-sending`) · 필터 키(`data-day-res-key`) · 우클릭 켜짐 = 서버 상태 그대로(필터 수와 맞춤). `day.js`: 단계 쓰기 큐 응답 때 모달 다시 받기 + **표 다시 받기(`resRefresh`)** · 확인 · 실패는 지금 SSE 다시 받기 경로.
- **W1** `routers/board_messages.py` `UNSET_MESSAGES` 에 `reservation_overlap`(글자 비움 → 공용 처리는 토스트 없음 · `X-Day-Error` · `HX-Reswap none`). 옮기기(끌어 놓기) 409: 카드는 끄는 동안 DOM 에서 움직이지 않고(미리보기 복제본만) 놓을 때 미리보기를 지우므로 **409 면 카드는 제자리** — 코드 변경 없음(`resDragUp` 확인) · 옮기기 모드는 그대로라 다시 끌 수 있음.
- **W5** `templates/partials/reservations_book.html`: 라벨 글자 비교 지우고 서버 `b.dial_nations[{nation, dial}]` 중 번호마다 나라 하나인 쌍만 `data-day-res-dial-nation` 에 실음(「1」 = 짝 없음).
- W2 · W3 · W4 · W6 = frontend 몫 없음.

## 테스트
- 새 · 고침: `test_reservation_fix2_screen.py` — 국가번호 짝 = 서버 쌍 · **표 카드 반영 대기 = 다음 단계 모양 + 보내는 중**(필터 키 그대로 · 한 장만) · **겹침 409 = 공용 처리**(409 · `X-Day-Error: reservation_overlap` · `HX-Reswap: none` · 토스트 없음) — 6건.
- 화면 pytest(fix2 · detail · book · display · stages · reservations_screen) **82 passed** · `PYTHONPATH=.:backend uv run pytest -q backend/tests/architecture` **395 passed**(초록).
- ruff check · format · mypy(바꾼 테스트 4파일) 통과 · Prettier · ESLint · Stylelint 통과 · CSS `build.mjs --check` 같음(도구 = 같은 lock node_modules 잠깐 symlink 후 지움) · 인라인 script/style 0.

## 주의
- 표 카드 먼저 넘김은 backend `pending_action`(표 조회) 값에 달림 — 이미 `presentation/reservations.py` 에 실려 있음을 확인.
