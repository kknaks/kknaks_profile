# [code 고침 1] 코드 검수 1 FAIL 2 · WARN 반영 — backend · frontend

같은 터미널이면 앞 맥락 그대로. 새 터미널이면 `code-1-instructions.md` 부터(같은 폴더). 워크트리 그대로(미커밋 · **커밋 금지**). 검수: `review-code-1-report.md`. 네 층 몫만 한다.

## 코디 결정 (11-30 · 다시 열지 마라)

| # | 결정 | backend | frontend |
|---|---|---|---|
| F1 | 필수 검사 초록으로 | — | ① `backend/tests/day/web/test_reservation_detail_screen.py` 700줄 이하로 **책임별 분리** ② `backend/tests/architecture/test_screen_copy.py` 근거 표에 두 글자 근거 추가 — `보내는 중…` = SPEC-007 ⑧ ② · 보충 2 ③(OQ-D63) / `사용 중인 메신저 (복수 선택 가능)` = 007 ⑤ ① · 데모 양식 제목(be-probe 5-R3). **이번만 frontend allowed_paths 에 `backend/tests/architecture/test_screen_copy.py` 를 더한다.** baseline 추가 금지 |
| F2 | **표 카드도 먼저 넘김**(SPEC 007 ⑧ ② · U-10 그대로 — 범위 안 좁힘) | 예약 현황 표 조회(카드 상태)에 그 방문의 **열린 단계 쓰기(반영 대기 · 확인 전)의 action** 을 실어라 — 모달 `detail.pending {write_id, action}` 와 같은 원천 · 이름 제안 `pending_action`(앱 JSON 은 `pendingAction` · 앱은 이번에 안 씀). 카드 상태 셈은 지금 그대로 두고 값만 더함 | 카드가 `pending_action` 이 있으면 모달과 같은 `NEXT` 표로 **다음 단계 모양** + `보내는 중…`(모달과 같은 글자) · 확인 / 실패 SSE 오면 다시 그림(지금 표 다시 받기 경로) |
| W1 | 409 공용 처리 | `day/web_errors.py` `handlers()` 에 `ReservationOverlap` 등록(`ReservationPastDate` 처럼 `board_error_handler`) | `routers/board_messages.py` `UNSET_MESSAGES` 에 `reservation_overlap`(글자 비움 · SPEC) · 옮기기(끌어 놓기) 409 때 카드 되돌림 확인 |
| W2 | ① 일부 성공 뒤 복구 길 = **[다시 시도] 하나**(받아들임 · 웹 재누름 길 안 만듦) ② 「이미 있는 작업」 판정을 **이 방문의 앞 [시술 대기] 이벤트가 만든 작업**으로 좁힘(방 지정 실패 · 다른 방이어도 다시 만들지 않게) | ② | — |
| W3 | 체인 표시를 요청 때 쌓고 op 은 확인 뒤 — **받아들임**(효과 같음 · 규칙 41 ③ 걸림). `chain_complete` False 면 **경고 로그 한 줄**(이유: 업체 미지원 / 시스템 계정 없음 / 대상 방 배정 못 찾음) | 로그 + 그 단위 테스트 1 | — |
| W4 | 겹침 막기 = DAY 사본 사전 조회 · **UX 가드로 받아들임**(동시 등록 두 건은 막지 못함 — SPEC 「DAY 사본 판정」) | 코드 주석 한 줄 | — |
| W5 | 국가번호 → 국적 짝은 **서버가 쌍으로** | 등록 창 view 에 `DIALS`(nation, dial) 쌍 · 이름 제안 `dial_nations` | 라벨 글자 비교 지우고 그 쌍으로 |
| W6 | [여권 스캔] 도 outline — **받아들임** | — | — |

## 검증 — 건드린 부분만
- backend: 바꾼 · 새 테스트 파일만 pure 1회 · ruff. infra(DB)는 **로컬 Docker 무응답이라 돌리지 마라**(코디가 복구 뒤).
- frontend: 바꾼 · 나눈 화면 테스트만 1회 · `PYTHONPATH=.:backend uv run pytest -q backend/tests/architecture` 1회(초록이어야 함).

## 보고
`code-fix-1-<층>-report.md`(be · fe) — 결정별 바꾼 파일 · 테스트 수치. 완료 보고 두 명령(subject 「<층> 완료: code 고침 1」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
