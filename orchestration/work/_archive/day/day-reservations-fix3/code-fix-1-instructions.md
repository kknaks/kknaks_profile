# [code 고침 1] 코드 검수 1 FAIL 3 · WARN 9 — backend · frontend

근거 = `review-code-1-report.md`(같은 폴더). 같은 워크트리 · 같은 층 나눔 · 같은 금지(커밋 · push · 다른 층). 끝나면 `code-1-<층>-report.md` 끝에 「## 고침 1」(지적 ↔ 고친 파일 · 시험 수치) · 터미널 주입 보고.

## backend

- **F1** `reservation_customer.save_customer` — 비교는 **정규화한 값끼리**(국가번호 `+82` ↔ `82` 등 · 고객 차트 `customer_profile.py:139` 방식). **지금 값이 목록 밖이거나 비어 있으면 form 이 보낸 같은 값 = 안 바뀜**으로 보고 그 칸을 패치하지 않음. 시험 추가: ① 화면 form 그대로(6칸 전부 · 값 그대로) + 아무것도 안 바꿈 → 큐 0 · KOS 0 ② `+82` 고객 · 목록 밖 국적 · 성별 null 고객 각각 통역만 바꿈 → 큐 0 · DAY 통역만.
- **F2 보조** RB-11 [이 고객으로 예약]: form 에 `interpreter_language` 키가 **없으면** 저장된 값을 덮지 않음(W8 과 같은 규칙 — 「키 있을 때만」).
- **W8** `reservation_book.py:315` — 위와 같음(키 없음 = 그대로).
- **W3** 008 확정 순간 `thread.visit_id` 비어 있으면 희망시술을 버리지 말고, 방문이 붙는 순간(attach 경로)에 복사되게. 시험 1.
- **W6** 동기화 회차가 새 칸(`interpreter_language_code` · `desired_procedure_note`)을 지우지 않는 시험 1.
- **W1** 반영 대기 중 = `customer_edit` 은 True 로 두고 **잠김 상태**를 따로 실어라(다른 쓰기의 결과 전 잠금과 같은 꼴 · 이름은 기존 잠금 플래그 관례) — frontend 가 disabled 로 그린다. 저장 시 409 `conflict` 는 그대로.
- W4 인덱스 = 이번엔 안 함(기존 꼴 · 리포트에 한 줄).

## frontend

- **F1** 상세 고객 form `<select>`: 지금 값이 목록 밖이거나 null 이면 **그 값(또는 빈 option)을 선택된 option 으로 넣어** 브라우저가 첫 option 을 고르지 않게. 화면 시험 1.
- **F2** `day.js` dup pick([이 고객으로 예약]) 때 카드의 `interpreter_language` 로 `resBookInterp` 호출. JS 시험 1.
- **F3** `routers/reservation_detail.py` 700줄 이하로 — 고객 정보 수정 GET · PUT 을 `routers/reservation_customer.py`(새)로 옮김 · `tests/architecture/test_screen_copy.py` 700줄 이하로(근거 표 나눔). 기준선 추가 · 제외 금지. `./scripts/test.sh --pure -q backend/tests/architecture` 1회 통과.
- **W1** 반영 대기 중 [고객 정보 수정] = 사라짐 말고 **disabled**(다른 잠금 단추와 같은 꼴).
- **W2** 수정 칸을 연 동안 그 방문 SSE 로 상세를 다시 받으면 입력이 사라진다 → 수정 중엔 다시 받지 않거나(닫을 때 한 번) 입력을 되살림. 더 단순한 쪽. JS 시험 1.
- **W5** `verify-day-web/features/reservations.md` — D5 · B1(오늘 지난 시간 [+]) · R3 등록 창 새 칸 · D6 날짜 꼴 줄 더함.
- **W7** 귀가희망시각 콤보에 빈 값 option 「선택」(기존 빈 글자) 추가 — 고른 뒤 되돌릴 수 있게. 바꾸기 모드 값 없음 = 「—」.
- W9 고정본 재생성 = 코디 확인함(그대로).

## 검증

각 층 브리프 §8 — 바꾼 · 새 시험만 1회 + frontend 는 architecture 1회.
