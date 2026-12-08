# day-reservations-fix3 planner-1 결과 보고 — SPEC 개정 1

## 상태: done

- 작성: day planner · 2026-12-08
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec` · base `origin/main` `45a2e7e3` · **커밋 · push · PR 안 함**(변경만 남김)
- 근거: `_RESUME.md` §2(피드백 표 · 「조사 뒤 최종 판단」 · 결정 표) · `research-1-report.md`(§13 = 추천값 · §13-1 · 13-5 · 13-14 는 최종 판단 행 우선) · 승인 시안 `design/fix3-review.html` · `shots/*-after.png` · `design-1-report.md` 「고침 2」 · 코드 `ec663a8b` 는 `git show` 로만(`policies/reservations.py` gray_spans · `schemas/reservations.py` · `services/customer_personal.py` queue)

## 수행 내용 (변경 파일 8 · `products/day/` 만)

| 파일 | 개정 | 요약 |
|---|---|---|
| `20-spec/spec-007-reservation-detail.md` | **고침 19** | 머리 노트 · sources · 1차 범위 · 화면 구성(RB-06 · 08 · 09 · RD-02 · 04 · RC-01) · U-1 · U-3 · U-4 · U-5 · U-9 · U-11 · 경계 표 취소선 + 가리킴 · 읽는 칸 · API(`POST /reservations` 새 칸 · D5 경로 2개 · 권한) · 앱 JSON 짝 · KOS W3(`desiredDischargeDateTimeUtc`) · 「KOS 에 쓰지 않는 것」 · **새 절 §3 「dev 실사용 피드백 — 고침 19」**(R1 · B1 / R2 · D3 / R3 / D1 / D4 / D5 / D6 / D7 · T3 · T5 / T4 / B2) · 케이스 28행 · Rule 17 ~ 20 · 시안 · 기획안과 다른 곳 · DB · OQ-D48 닫음 · §5 「고침 19 — 정할 것」(OQ-D77 ~ D85) · 「고침 19 — 결정 ↔ 바꾼 곳」 |
| `20-spec/spec-006-reservation-board.md` | **개정 ㉑** | B1 — 열 `gray_spans` = 닫힘만 · 새 `past_spans`(오늘 지난 시간 면 · 배경 `--ms-gray-200`) · 지난 시간 면 위 [+] · 누름 = 빈 곳과 같음 · 지난 날짜 그대로 · 왼쪽 시간 칸 그대로 · 앱 `pastSpans` · 에이전시 영향 없음 · RV-15 · RV-47(B2) · U-3 · U-10 · 읽는 칸 · API 보기 값 · 앱 JSON · 케이스 6행 · Rule 18 · OQ-R50 ~ R52 |
| `20-spec/spec-000-data-model.md` | **개정 ⑬** | 새 표 `interpreter_language`(공통 · `code` PK · `name` · `sort_order` · 시드 en · ja · zh · yue) · `customer.interpreter_language_code`(FK · null = 불필요 · 기존 null) · `customer.language` 설명(다른 칸) · `visit.desired_procedure_note` · `visit.desired_discharge_at` 쓰기 방향 · 03 끝 「보냄 / 안 보냄」 표 · §2.2.4 순서 키 · §2.2.6 「웹 예약 상세 [고객 정보 수정]」 행 · OQ-13-1 ~ 13-3 |
| `20-spec/spec-003-mobile-app.md` | **개정 ㉖** | 앱 D7 · T3(`customer.interpreterLanguage`) · D4 자리 · D6 날짜 + 시각(진행 줄 = ISO → KST) · D3 「지정원장」 · B1 `pastSpans` · 「없는 것」에 [고객 정보 수정] · OQ-A96 · A97 |
| `20-spec/spec-008-reservation-request.md` | **개정 ⑤** | /agency 「지정 원장」 → 「지정원장」(3곳) · 확정([예약 생성] · [예약 수정] 확인) 때 희망시술 → `visit.desired_procedure_note` · 통역 → 고객 FK(표에 있는 코드만 · 없는 코드 = 비움) · 메모 합치기 · ext 계약 그대로 · 에이전시 시간 표 영향 없음 · Rule 15 · OQ-Q44 |
| `20-spec.md` | — | 기능 줄 1 · 열린 것 줄 1 |
| `10-decision.md` | — | 「현재 결론」 한 줄(새 escalation 없음 · DAY-ESC-001 범위 안 넓힘) · last_updated |
| `log.md` | — | spec-change 1행(PR 칸 = 「PR 미정 — 코디가 올림」) |

## 검증

- `python3 scripts/lint-pipeline.py --strict` → **exit 0 · 0 error · 263 warning**
- **`products/day/` 범위: ERROR 0 · WARN 0**(기준판 `45a2e7e3` 도 day 0 — 임시 worktree 로 같은 lint 를 돌려 비교 · 지운 뒤 확인)
- 무관: 263 WARN 은 전부 타 제품(charty · selly 등 `doc_no` 누락 · Touching Domains 꼴) — 기준판과 같은 수(263)
- 근거 없는 정책 0 — 결정 표 · research §13 · 시안 밖은 OQ 로만 둠(아래)

## _RESUME §2 번호 ↔ SPEC 문장 대조표 (누락 0)

| # | SPEC 문장 자리 |
|---|---|
| R1 | 007 §3 고침 19 「R1 · B1」 · U-1 예약 시간 · RB-06 · 케이스 · 006 ㉑ ⑦ |
| R2 | 007 고침 19 「R2 · D3」 표 첫 줄 · U-1 · RB-06 · 1차 범위 |
| R3 | 007 고침 19 「R3」(순서 · 세 칸 · 담는 곳 · KOS 보냄 표 · 붙는 때 · 바꾸기 모드 · 상세 줄 없음) · U-1 · RB-06 · 08 · 09 · API · W3 · Rule 18 · 케이스 · 000 ⑬ ③ ④ · 매핑 표 |
| B1 | 006 ㉑(머리 ① ~ ⑤ · U-3 · U-10 · 읽는 칸 · API · Rule 18 · 케이스 · OQ-R50 ~ R52) · 007 고침 19 「R1 · B1」 · 003 ㉖ ⑤ · 008 ⑤ ③ |
| B2 | 007 고침 19 「B2」 · U-11 · RC-01 · 케이스 · OQ-D84 · 006 ㉑ ⑥ · RV-47 |
| D1 | 007 고침 19 「D1」 · U-5 · U-9 표 · 경계 표 · 케이스 · OQ-D82 |
| D2(안 함) | 007 고침 19 머리 · D1 절 끝 · 머리 노트 · 10-decision |
| D3 | 007 고침 19 「R2 · D3」 표 · U-4 · RD-04 · 경계 표 · 003 ㉖ ④ · 008 ⑤ ① |
| D4 | 007 고침 19 「D4」 · U-3 · RD-02 · 003 ㉖ ② · U-26 |
| D5 | 007 고침 19 「D5」(버튼 · 칸 표 · 안 고치는 줄 · 28px · 저장 = 한 행 · 통역 DAY 만 · 뒤따르는 것) · U-3 · 경계 표 · API 2줄 · 권한 · Rule 19 · 케이스 · 000 ⑬ ⑤ · §2.2.6 행 · 003 「없는 것」 |
| D6 | 007 고침 19 「D6」 · U-3 · F4 표 · OQ-D48 닫음 · 앱 JSON 짝 · Rule 20 · 케이스 · 003 ㉖ ③ |
| D7 | 007 고침 19 「D7 · T3 · T5」 · U-3 · 읽는 칸 · 앱 JSON · Rule 17 · 케이스 · 003 ㉖ ① |
| T1 | 000 ⑬ ① · `interpreter_language` 표 · OQ-13-1 |
| T2 | 000 ⑬ ② · customer 행 · 표 `code` = 대행사 같은 값 |
| T3 | 007 「D7 · T3 · T5」 · 003 ㉖ ① |
| T4 | 007 고침 19 「T4」 · R3 · D5 목록 |
| T5 | 000 ⑬ ② · 007 「D7 · T3 · T5」 |
| 최종 판단 ① | 007 R3 표 · W3 · 000 ⑬ ④ · 매핑 표 · OQ-D85 |
| 최종 판단 ② | 007 R3 · D5 · D7 · Rule 17 · 000 customer · 매핑 표 |
| 최종 판단 ③ | 006 ㉑ ① ③ · OQ-R51 · 007 R1 달력 |
| research §13-1 ~ 20 | 13-1 → 최종 판단 ① · 13-2 · 13-3 → R3 붙는 때 · 13-4 · 13-8 → 008 ⑤ · 13-5 → 최종 판단 ② · 13-6 · 13-7 → 000 ⑬ · OQ-13-2 · 13-9 ~ 13-12 → D5 · 13-13 → 006 ㉑ · 13-14 → 최종 판단 ③(OQ-R51) · 13-15 · 13-16 → 지난 날짜 안 엶이라 해당 없음(달력 · 우클릭 그대로) · 13-17 → 003 ㉖ · 13-18 → D6 진행 줄 · 13-19 · 13-20 → R2 · D3 |

## 미결 · 주의점

### 남긴 OQ (모두 팀 권한 안 · 비차단 · 시안 · 결정에 없는 것만)

- **007**: D77 통역 처음 값(기본값 planner 제안 = 고객 지금 값 · 새 고객 「통역 불필요」) · D78 희망시술 한도 · D79 [예약 변경]에서 세 칸(보기만) · D80 상세에 희망시술 · 귀가희망시각 보일 자리(시안에 줄 없음 — research §13-4 「상세에 보이게」와 어긋남 · 확인 권장) · D81 귀가희망시각 < 예약 시작 검사 · D82 앞날 예약 빈 바닥 줄 모양 · D83 내국인 이름 고칠 자리(성명(여권) 줄이 외국인만) · D84 「‹ 동행 추가」 누름 동작 · **D85 KOS 실물 확인 = 완료 조건**(W3 `desiredDischargeDateTimeUtc` · `BANNED_TOP` 이유 · D5 한 행 쓰기)
- **006**: **R50 KOS 몇 시간 전 `reserve` = 완료 조건** · R51 지난 날짜 열기(범위 밖 한 줄) · R52 옮기기 놓을 자리(지금 = 지난 시간 면에 못 놓음 유지)
- **003**: A96 앱 지난 시간 면 색 · A97 폰 한 열에서 줄 오른쪽 버튼 폭
- **008**: Q44 확정 복사 때 요청 통역 null · 희망시술 빈 글이면 고객 · 예약 값을 지울지
- **000**: 13-1 언어 행 추가 입구 · 13-2 직원 `interpreting_languages` enum 그대로 · 13-3 대행사 7코드 중 표 밖 코드

### SPEC 에서 정한 것(근거 있는 선택 — 검수 때 확인 권장)

1. **D5 [저장] = 쓰기 큐 한 행**(`profile` + `passport`) — research §13-10 「SPEC 에서 정한다」 → `customer_personal.queue()`(ec663a8b `:42-85`)가 둘을 한 호출에 받고 KOS 경로가 하나라 한 행으로 정함.
2. **B1 지난 시간 면 끝 = 지금 규칙(지금 든 30분 칸 시작 · 개정 ⑰ · 코드 `_slot_floor`)** — 시안 B1 은 12:10 에 12:30 까지 칠했지만 **시안 「기존」 캡처도 같은 12:30** 이라(기준판 가짜 값 · design-1 12 「서버 규칙 그대로」라고 적었으나 코드는 12:00) 계약을 바꾸지 않았다. 시안과 같은 끝(칸 끝)을 원하면 개정 ⑰ 을 뒤집는 결정 필요.
3. **B1 지난 날짜 = `gray_spans`(닫힘)에 그대로 운영 끝까지** — 「지난 날짜는 그대로 막힘」을 가장 적게 바꾸는 쪽. `past_spans` 는 오늘만.
4. **왼쪽 시간 칸 `time_gray_spans` 그대로** — 시안 B1 기존 · 바뀐 것 왼쪽 칸이 같아서.
5. **008 확정 복사 = [예약 생성] · [예약 수정] 확인 둘 다**(「확정할 때」 — 두 버튼 모두 스레드를 확정으로 만듦).
6. **D6 앱 JSON** = 칸 이름 `questionnaire.time` 그대로 · 값 꼴만 `YYYY.MM.DD HH:MM` · 진행 줄은 앱이 ISO 를 같은 꼴로. **D7** = 새 `customer.interpreterLanguage{code, name}`. 이름 제안.

### 지킨 제약

- 결정 다시 열기 없음 · 화면 글자 짓지 않음(시안 글자만 · 없는 글자 = 비움/OQ) · 공개(open) KOS 경로 없음 · KOS 경로 · 키 = HAR · 코드 근거만(`desiredDischargeDateTimeUtc` = `예약등록.har` · `update-visitor-personal-information` = 기존 코드)
- 지난 날짜 예약 열기 = OQ 한 줄(OQ-R51) · WORK · Delivery 안 만듦 · 커밋 · push · PR 안 함

## 고침 1 (2026-12-08 · 검수 `review-doc-1-report.md` WARN W1 ~ W5 · 사용자 결정 OQ-D80 · 코디 기본값 — `planner-fix-1-instructions.md`)

같은 8 파일 범위 · 커밋 안 함. 검증: `lint-pipeline.py --strict` exit 0 · 0 error · **products/day ERROR 0 · WARN 0** · 전체 263 WARN = 타 제품(무관 · 기준판과 같음).

| 지적 · 결정 | 고친 줄 | 근거 |
|---|---|---|
| **OQ-D80 닫음** — 상세 유입채널 아래 보기 전용 두 줄 | 007: 머리 「고침 19 보충」 ① · RD-04 · U-4(유입채널 다음 문장) · 화면이 읽는 칸 새 행 · 앱 JSON 짝(`reservation.desiredDischargeAt` `HH:MM` · `reservation.desiredProcedureNote` — 「싣지 않음」 취소선) · §3 R3 「상세 줄 없음」 → 취소선 + 두 줄 · 케이스 1행 · OQ-D80 닫음 · **새 OQ-D86**(고치는 길 = [예약 변경] 창에 넣을지) · 결정↔바꾼 곳 행 / 003: 개정 ㉖ 보충 · U-26 예약 정보 목록 / 000: `desired_procedure_note` 행 「보이는 곳」 · 매핑 표 귀가희망시각 줄 | 사용자 결정 12-08 · 검수 W5 |
| **W1** `customer_not_linked` 「지금 코드 이름」 | 007 API 「고객 정보 저장」 줄 · 케이스 행 · §3 D5 새 하위 줄 · Rule 19 → 「고객 차트 편집 `customer_profile.save()` 와 같은 409 · 코드 이름 없음 · 「연결된 고객 정보를 확인할 수 없어요.」」 | 검수 W1 · 코드 `ec663a8b` `services/customer_profile.py` `save()` |
| **W2** 연결 없는 병원 D5 = 503 | 007 API 줄(503 취소선) · 케이스 행(200 · confirmed) · §3 D5 하위 줄 · Rule 19 → DAY 바로 저장 · confirmed | 검수 W2 · `save()` `connection is None` 갈래 |
| **W3 + OQ-Q44 닫음** 확정 복사 | 008: 개정 ⑤ 보충 노트 · ② · Rule 15 · OQ-Q44 닫음 / 000: OQ-13-3 닫음 · customer 행 → 「요청 값이 있을 때만 덮음 · null · 표 밖 코드 · 빈 글 = 건드리지 않음」 | 검수 W3 · 코디 기본값 |
| **W4** 등록 창 기존 고객 통역 저장 때 | 007 §3 R3 표(통역 · 기존 고객) · 케이스 1행(400 · 409 = 저장 안 함) | 검수 W4 · 코디 기본값 |
| **OQ-D84 닫음** | 007 §3 B2 · U-11 · 케이스 1행 · OQ 표 · 결정↔바꾼 곳 → 머리 누름 = 세 줄 메뉴로(시안 `data-day-res-ctx-back`) | 코디 기본값 · 검수 OQ 의견 |
| **D83** 열어 둠 | 007 OQ-D83 「지금」 칸 · §3 D5 「내국인 이름」 줄 → 지금 = 고객 차트 「기본 정보」 편집 | 코디 · 검수 OQ 의견 |
| 참고 1 RB-06 두 이름 | 007 RB-06 오른쪽 → 「지정원장(옛 「지정 의사」 · D10 뒤집음 · D17 · 고침 19 R2)」 | 검수 참고 1 |
| 참고 2 `상담대기2.har` | 고치지 않음 — 이 머신에서 HAR 폴더(`reference/2026-12-02-kos-har/`)를 찾지 못해 직접 확인 못 함 · 검수가 폴더에 `상담대기2.har` 가 있음을 확인했고 research 도 같은 이름 → 그대로 | 검수 참고 2 |
| 참고 3 Rule 20 | 그대로(지시) | — |
| 색인 | `20-spec.md` 기능 줄(상세 보기 줄) · 열린 것 줄(D77 ~ D86 · D80 · D84 · Q44 · 13-3 닫음) · `log.md` 1행 | — |

## 고침 2 (2026-12-08 · 검수 `review-doc-2-report.md` · `planner-fix-2-instructions.md`)

검증: `lint-pipeline.py --strict` exit 0 · 0 error · **products/day ERROR 0 · WARN 0** · 263 WARN = 타 제품(무관).

| 지적 | 고친 줄 |
|---|---|
| **N1** | 000 §2.2.0 「DAY 전용 쓰기」 목록 끝에 「(2026-12-08 개정 ⑬) 예약 상세 [고객 정보 수정] — 고객 차트 「기본 정보」 편집과 같은 갈래(DAY-SPEC-007 고침 19 D5 · Rule 19 — 연결 없는 병원 = DAY 만 · 바로 confirmed)」 한 줄 · 「연결 없는 병원 — 이번 범위」의 「예약 상세 쓰기 = 503」 괄호에 「[고객 정보 수정] 은 빼고 — 2026-12-08 개정 ⑬」 |
| 참고 1 | 007 머리 고침 19 노트 「남은 열린 것」 → OQ-D77 · D78 · D79(상세 두 줄 고치는 길 포함) · D81 · D82 · D83 · D85 · D80 · D84 = 고침 19 보충에서 닫음 |
| 참고 2 | 007 OQ-D79 문장에 상세 두 보기 줄을 고치는 길 포함(옛 D86 합침) · OQ-D86 행 = 취소선 「OQ-D79 에 합침」 · 표 순서 D77 → D86 로 정리 · D86 을 가리키던 곳(머리 보충 노트 · U-4 · §3 R3 · 결정↔바꾼 곳) → OQ-D79 · `20-spec.md` 열린 것 줄(D77 ~ D85 · D86 → D79 합침) |
| 참고 3 | 007 Rule 18 머리에 「(기존 고객 통역 저장 때 = §3 R3 표 — 서버 검사 통과 · 큐 넣는 같은 트랜잭션 · 400 / 409 = 저장 안 함 · 고침 2)」 |
| 색인 | `log.md` 1행 |

## 고침 3 (사용자 12-08 추가 수정 E1 ~ E5 · 시안 승인)

- 커밋 `9f2bd581`(mediness #981 에 push · 머지 안 함 · pre-commit 통과 · `--no-verify` 안 씀)
- lint `--strict` 0 error · 263 WARN(기준판과 같음 · products/day 0줄)
- 이름: 007 **고침 19 보충 2** · 000 **개정 ⑬ 보충 2** · 003 **개정 ㉖ 보충 2** · 008 **개정 ⑤ 보충 2** · 007 §3 새 절 「추가 수정 — 고침 19 보충 2」

### 결정 ↔ 고친 줄

| 결정(결정 행 「추가 수정」 · 지시서) | 고친 곳 |
|---|---|
| E5 통역 = 방문 칸 `visit.interpreter_language_code` · 고객 칸 없앰(0045 안) | 007 머리 · RD-03 · RD-04 · 기획안 #7 · U-3 · U-4 · 화면이 읽는 칸 · API `POST /reservations` · `PUT …/customer` · 앱 JSON 짝 · 「KOS 에 쓰지 않는 것」 · §3 R3(표 · RB-11 · 처음 값) · D5 표 · D7 머리 주석 · T4 · 새 절 E5 · Rule 17 · 18 · 19 · DB · 케이스(옛 W4 · R3 행 취소선 + 새 행 6) · 000 머리 · 03 고객 표(취소선) · 방문 표(새 행) · 언어 표 설명 · §2.2.6 행 · 「보냄 / 안 보냄」 표 · 008 머리 · ② · Rule 15 · 003 머리 · U-26 · 표 5 · 9 |
| E5 등록 창 처음 값 = 「통역 불필요」(RB-11 도) | 007 §3 R3 · OQ-D77 닫음 · 케이스 |
| E5 「국적/통역」 → 「국적」 · 귀가희망시각 아래 「통역」 줄 | 007 U-3 · U-4 · 새 절 E5 · 케이스 · 003 U-26 |
| OQ-D79 닫음 — [예약 변경] 세 칸 · 귀가희망시각 = `update-reservation` `desiredDischargeDateTimeUtc` · 실물 = 완료 조건 | 007 U-1 바꾸기 모드 · U-4 · 화면이 읽는 칸(처음 값 행) · API `PUT …/schedule` form · KOS 쓰기 표 새 행 「W4 + 귀가희망시각」 · §3 R3 · 새 절 OQ-D79 · 케이스 4 · OQ 표 · 000 `desired_discharge_at` · 「보냄 / 안 보냄」 표 · 20-spec.md 완료 조건 줄 |
| E3 SNS 한 줄(종류 7 글자 · KOS `snsInfo` · `profile`) · 보기 「SNS」 줄 · 줄 맞춤 반반 | 007 RD-03 · U-3 · 화면이 읽는 칸 · API `PUT …/customer` form `sns_type` · `sns_id` · D5 표 새 행 · 모양(7줄 · 반반) · KOS 칸 목록 · 새 절 E3 · Rule 19 · 케이스 4 · 000 §2.2.6 행 · 「보냄 / 안 보냄」 표 |
| E1 동행 후보 국적 한글 | 007 U-4 동행 · 새 절 E1 · 케이스 |
| E2 「유입 경로」 | 007 RD-04 · 기획안 #16 · U-4 · 화면이 읽는 칸 · 새 절 E2 · 케이스 · 003 U-26 · 표 9 |
| E4 입력 중 = 초진 문진 줄 · 진행 줄에서 뺌 · QR 그대로 | 007 앱 JSON 짝 · §3 D6 · 새 절 E4 · Rule 20 · 케이스 2 · 003 머리 · 글자 줄 · 진행 줄 |

**코드 근거(`d855df18` 읽기만)**:
- SNS:
  - `enums/customer.py:4` `SnsType`
  - `emr/kos/mapper_personal.py:16` `SNS`
  - `mapper_personal.py:28` 계정 없으면 종류 null
  - `merge()` `:50-57` 계정 비면 `snsInfo` 뺌
- E1:
  - `services/reservation_detail.py:297` 후보 `nationality` = ISO 코드
  - 고객 줄은 `:211` `nation_name`
  - `policies/reservation_detail.py:153` `NATION_NAMES` · `:178` `nation_name()`
- OQ-D79:
  - `writes.py:109` `BANNED_TOP`
  - `update-reservation` 귀가희망시각 근거 없음 — HAR 은 `reserve` 만, be 보고도 「update 는 막힘 그대로」

### planner 정리 · 기본값 (결정 표에 없음 — 사람 확인)

1. **연락처 줄 「없으면 SNS」 대체 뺌** — SNS 가 자기 줄을 갖기 때문이다. 연락처는 휴대폰만 보이고, 비면 「미입력」이다. 근거는 시안 E2 설명 「비었으면 연락처처럼 「미입력」」.
2. **[예약 변경] DAY 칸(통역 · 희망시술) 저장 시점** — 서버 검사를 통과하면 그 요청 안에서 그 방문에 바로 저장한다. 400 / 409 면 저장하지 않는다. DAY 칸만 바뀌면 쓰기 큐 없이 지금 알림 「예약을 바꿨어요」를 띄우고 창을 닫는다. D5 「DAY 칸 바로」 꼴을 따랐다.
3. **새 OQ-D87** — SNS 계정만 있고 종류가 「선택」이면 400(기본값)이다. 종류만 있고 계정이 비면 SNS 없음으로 본다(코드 근거).
4. **새 OQ-A98** — 앱 상세 「SNS」 줄. 결정 행 E3 은 웹만 말한다. U-26 「웹 그대로」로 넣었고, 새 JSON 칸 `customer.sns` 는 이름 제안이다. `customer.contact` 는 휴대폰만 싣는다.
5. **E4 범위** — 진행 줄에서는 「입력 중」만 뺐다. 「제출됨 · …」 등 다른 상태 줄은 그대로다. 「입력 중」은 「작성 필요」 · 「6개월 경과」 자리를 대신한다. 시각 = 요청 `opened_at`.
6. **[예약 변경]에서 귀가희망시각을 「선택」으로 비우는 KOS 꼴** — 짓지 않았다. 실물 확인에 같이 넣었다.

### 막힌 것 · 알아 둘 것

- **Delivery #340(A) · #342(C) 결과 계약이 낡았다.** 이번 고침에서 바뀐 것:
  - migration 0045 칸: 고객 → 방문
  - W4 갈래 뒤집힘
  - [예약 변경] 세 칸 · KOS `update-reservation` 새 칸
  - D5 SNS 추가 · 통역 빠짐
  - 위험 등급은 그대로 L3 · L3 이지만, target delta · acceptance 가 바뀌어 승인 digest 가 stale 이다.
  - #341(B)은 E2 글자 정도만 영향이 있다.
  - Issue 갱신은 지시에 없어서 하지 않았다(코디 판단).
- **코드 워크트리에 code-1 구현이 미커밋으로 있다.** `customer.interpreter_language_code` · 앱 `customer.interpreterLanguage` 기준이라 코드 고침 3 대상이다.
- 30-work.md 는 고치지 않았다(Spec Coverage 행 그대로).

## 고침 4 (검수 3 WARN · 코디 기본값)

- 커밋 `f7cc09ce`(mediness #981 push · 머지 안 함 · pre-commit 통과)
- lint `--strict` 0 error · 263 WARN(기준판과 같음 · products/day 0줄)
- 이름: 007 **고침 19 보충 3** · 003 **개정 ㉖ 보충 3**

| 지적 | 고친 곳 |
|---|---|
| W1 (a) 「입력 중」 = 서버 값 | 앱 JSON 짝 보충 2 줄에서 옛 「앱이 `displays[]`」 지움 → **`questionnaire.inputAt`**(이름 제안 · 서버 글 `YYYY.MM.DD HH:MM` · 문진 행이 없어도 열린 요청이 있으면 `questionnaire` 를 싣고 이 칸만 채움) · 새 절 E4 마지막 줄 · Rule 20 · 003 머리 ㉖ 보충 2 ③ · ㉖ 보충 3 머리 · U-26 값 원천 `questionnaire{… inputAt}` · 글자 줄 |
| W2 옮기기 키 없음 | API `PUT …/schedule` 행: 세 칸 키 없음 = 그대로(옮기기) · 빈 값 = 비움(창 — 통역 · 희망시술) · 귀가희망시각 비움 꼴 = 실물 · 케이스 「옮기기 · 통역 · 희망시술 · 귀가희망시각 있는 방문 → 그대로」 |
| W3 W4 실패 반쪽 | 기본값 2 그대로 · 케이스 「세 칸 + 예약일 · W4 `failed` → 통역 · 희망시술 남음 · 일정 · 귀가희망시각 그대로 · 공용 실패 토스트」 |
| W4 통역 옛 글 | 20-spec.md 묶음 줄(「국적」 · 「통역」 줄 · 방문 칸) · 003 U-26 개정 ㉖ 괄호 취소선 · 007 케이스(보충 2 문진 답 행) · §3 고침 10 ⑥ 끝 줄 · D7 첫 줄 |
| W5 「유입채널」 | 007 U-4 「유입 경로 아래」 · 앱 API 행 예약 정보 목록(지정원장 · 유입 경로 · 귀가희망시각 · 통역 · 희망시술) |
| W6 상태 줄 | 007 태블릿 띄우기 규칙 7의 [문진 QR] 상태 줄 · OQ-D43 닫음 줄에서 「고객이 입력 중 · HH:MM」에 취소선 + D6 꼴 · E4 가리킴 |
| 기본값 6 보충 | 007 KOS 쓰기 「W4 + 귀가희망시각」 행 · 새 절 OQ-D79 · 20-spec.md 완료 조건 줄에 「W4 가 키를 빼고 보낼 때 KOS 가 기존 `desiredDischargeDateTimeUtc` 를 유지하는지」 실물 확인 |

**grep 0 확인**(머리 이력 노트 · 취소선 밖 기준):
- 「국적/통역」 · 「유입채널」 · 「고객이 입력 중」 · `customer.interpreter_language_code` · `customer.interpreterLanguage` 가 남은 곳은 아래뿐이다.
  - 새 절(바꾼 내용 설명)
  - 기획안 비교 표(#7 · #16 — 가리킴 붙음)
  - OQ-D57 · D80 닫음 글 · 결정 표(이력)
  - 케이스 E4 행 「(고객이 입력 중)」(상태 설명)
- 000 ⑬ 머리 ② · 003 ㉖ 머리 ① · 007 보충 머리 ④ 는 검수 의견대로 그대로 뒀다.

## 고침 5 — 남은 시술권 + 상담 (사용자 버그 12-08 · 1단계 = 결정 · 범위)

- 커밋 `ff98d7fa`(#981 · push · 머지 안 함) · lint `--strict` 0 error · products/day 0줄.
- **상태: 1단계 완료 · 순서 · 작업 상태는 backend 실물 대기.** `code-1-be-report.md` 「## 고침 5 실물」이 아직 없다. 그래서 「실물 대기」 + 완료 조건(KOS DEMO 실물)으로 두었다. 실물이 나오면 같은 절의 순서 · 상태 줄을 채운다.
- 코드 근거(`d855df18` 읽기만):
  - `services/reservation_care_writes.py:305` `consultation_waiting` 은 W8 → W9 → W10 → W7 만 보낸다. 「오늘」 ✓ 를 받지 않는다(버그).
  - [시술 대기] form 이름은 `line_ids` 다(`routers/reservation_detail.py:569`). SPEC 의 이름 제안 `ticket_ids[]` 를 코드 이름으로 정정했다.
  - 중복 방지 꼴은 `care_rows.chain_made` 와 `_remaining` 이다.

| 결정 · 지시 | 바꾼 곳 |
|---|---|
| [상담 대기] + 「오늘」 ✓(시술만 끔) = 시술권 작업 같이 넣음(W13 ① 꼴 · `procedure_task_bodies`) | 007 머리 보충 4 · 새 절 「남은 시술권 + 상담 — 고침 19 보충 4」 · API 상담 대기 줄(`line_ids` · 400 줄 검사) · KOS 쓰기 [상담 대기] 순서 묶음 · Rule 3 |
| 체크 없음 = 그대로 · 시술만 켬 = [시술 대기] 그대로 | 새 절 「언제」 · 케이스 |
| 순서 = backend 실물 | 새 절 「순서 = 실물 대기」 · 20-spec.md 완료 조건 줄 |
| 작업 상태 · 회차 · 방문 스냅샷(Rule 14) | 새 절 · Rule 14 · 케이스 |
| 실패(일부 성공) | 새 절 · 케이스(단계만 실패 → 접수 그대로 · 다시 누르면 남은 op 만) |
| 앱 · spec-003 짝 | 003 개정 ㉖ 보충 4 — 해당 없음(앱에 [상담 대기] 없음) |

**planner 기본값(결정 · 지시에 없는 것)**
- 시술 작업 방은 고른 관리실로 한다(W13 ④ 와 같음).
- 오더 메모 · `PROCEDURE_WAITING` 은 보내지 않는다.
- 보내는 중 시술 목록은 [시술 대기]와 같다.
- **OQ-D88:** [귀가 처리] 를 상담 대기 · 상담 진행에서 누를 때, 시술 작업이 있으면 안 끝난 작업을 전부 취소한다(W14 ① 과 같음). 「방 배정」만 취소하면 열린 시술 작업 때문에 `COMPLETED` 가 400 이 나기 때문이다. 이것도 실물 확인 대상이다.

**Delivery #342(C) 결과 계약 — v2 범위 밖 추가(사용자 결정 12-08)**
- Issue 갱신 없이 여기에만 적는다(사용자 지시). 재승인은 코디가 받는다.
- 추가 범위:
  - [상담 대기] form `line_ids` · 시술권 작업 묶음 · 일부 성공 · 다시 누름
  - OQ-D88 귀가 취소 대상
  - 완료 조건 = KOS DEMO 실물: 순서 · 작업 상태 · 시술권 사용 표시 · 상담 진행 → 시술 대기 때 중복 없음 · 귀가 전부 취소

### 고침 5 — 2단계(실물 반영)
- 커밋 `b2076b5f`(#981 · push · 머지 안 함) · lint 0 error · products/day 0줄.
- 근거: backend `code-1-be-report.md` 「## 고침 5 실물」 · 코디 지시 「순서 = A」.
- **순서 = A:** W8 「방 배정」 → W13 ① 시술권 작업들 → (상세 조회로 새 seq) 방 지정(같은 방) → W10 `CONSULTATION_WAITING` → W7a / W7b.
  - 실물 B(단계 · 상담 먼저 → 작업)도 2xx 였다는 근거를 같이 적었다.
- **작업 상태 · 시술권:** 작업은 추가 직후 `not_started`, 방 지정 뒤 `ready` 다. 시술권은 작업을 추가하는 즉시 `IN_USE`, 작업을 취소하는 즉시 `AVAILABLE` 로 돌아간다.
- **상담 → 시술 대기:** 중복 없음. 넣은 작업이 그대로 쓰인다(실물 A6 · A7).
- **OQ-D88 닫음:** 상담 대기에서는 「방 배정」 완료가 400 `complete:NotAvailable` 이다. 그래서 [귀가 처리] 는 작업을 전부 취소한 뒤 `COMPLETED` 로 닫는다. 「방 배정」 자동 완료는 시술 대기 때 그대로다.
- **실패:** 시술권 작업 추가가 4xx 면 뒤 쓰기는 막히고 시술권도 `IN_USE` 가 아니다. 작업 추가가 2xx 이고 단계가 4xx 면 작업과 `IN_USE` 가 남는다. 이때 다시 누르면 남은 op 만 보낸다.
- 20-spec.md 완료 조건 줄은 「실물 확인됨 · 구현 뒤 e2e 1회」로 바꿨다.
- form 은 `line_ids` 다.
