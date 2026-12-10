# delivery-1 결과 보고 — 검수 1 고침 · 큰 묶음 2개 Delivery Issue 발행 · 승인 receipt 적용

## 상태: done

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#987**(draft · → main · 미머지) · head `fd907a67` |
| 검수 1 고침 커밋 | `e31a2381` — W1 ~ W4 · OQ-D95 닫음 |
| Delivery 발행 커밋 | `fd907a67` — 30-work Spec Coverage 5행 · log 한 줄 |
| pre-commit | 두 커밋 다 통과(`--no-verify` 안 씀) |
| lint `--strict` | 0 error · products/day 0줄(263 warning = 타 제품 기존 · 무관) |
| request baseline | origin/main `667bc49525fb85f9900e09c9f36c2effc243b5ce` + target_delta · review_surface 첫 줄 = 계약 원천 #987 `e31a2381`(미머지 · 머지 뒤 같은 key · v2 재결속) |
| Delivery Issue | **CENTURION_DAY#352**(A) · **#353**(B) |
| 코드 | 수정 없음(`/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` `4a507d0c` 읽기만) |

## 검수 1 고침 (review-doc-1 W1 ~ W4 · 코디 결정 · 사용자 위임)

| # | 고친 곳 |
|---|---|
| W1 | spec-011 방 상세 「시술」 섹션 [원장] → **[{그 원장 직원 직무 이름}]**(B1 같은 원천 · 배지 모양 · 직무 없으면 이름만) · 「상담」 「실장」 · 「원장」 글자 그대로 · OQ-HB-15 닫음(근거 사용자 12-09 「그 사람 롤을 따라야지 · 뱃지 야매로 그리냐」) |
| W2 | spec-010 「화면 다시 그리기」 · OQ-RS-28 닫음 — 「사이드만」 = 방 누르기 · 사이드바 탭 · 구역 탭 = 도면도 바꾸되 자리 놓기 끼운 직후 · 사이드 스크롤 유지 |
| W3 | spec-007 「뒤따르는 것」 · 케이스 — ~~성명(여권) 줄이 바뀐다~~ → 줄 이름 「이름/발음」 ↔ 「성명(여권)/발음」이 바뀜 |
| W4 | spec-011 붙은 직원 B1 줄 끝 — 직무 없는 직원 = 배지 없이 이름만(간호 · 관리 지금 동작) |
| OQ-D95 | 닫음(기본값 · A3 · A4 결과 · 범위 안) |
| 미러 | 20-spec.md 열린 OQ 줄 · log.md 한 행 |

## CLI 결과

| Issue | 위험 | `--plan` | `--apply` | 승인 receipt 적용 | 라벨(적용 뒤) | next_action |
|---|---|---|---|---|---|---|
| #352 A | L3 | planned · review-delivery-plan | created | **plan-approved** | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready` | `implement-and-open-code-pr` |
| #353 B | L2 | planned · review-delivery-plan | created | **plan-approved** | `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:pending` | `prepare-spec-baseline`(#987 머지 뒤 재결속) |

digest(v1 · receipt = 이 값):
- #352 `sha256:83d5d0a0566b35c9dd6e201f85bca15b2ea0ed9ad60ae29c7fdc1a94cea394c5`
- #353 `sha256:aab08cdeba81fd77ee1aff496e2f967ac807afec031e17144cc3ef8ecc7f34ca`

receipt = `{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":…}`(사용자 12-09 위임). `.err` 전부 빈 파일.

json · 생성기 = `delivery/` — `gen.py`(인자 origin/main SHA · SPEC 커밋 SHA · 버전) · `{a-customer-info,b-hospital-board}-{request,plan,apply}-v1.json` · `-approval-v1.json` · `-apply-v1-approved.json` · `.err`.

## WP 표 (큰 묶음 2개 · 한 Issue 안에 BE · 웹 · 앱)

| WP | Issue | 범위 표 # | SPEC 절 | 의존 |
|---|---|---|---|---|
| A 고객 정보 모달 셋 · 예약 일시 | #352 | A1 ~ A6(① 예약 상세 전 단계 · ② 등록 창 새 고객 · ③ 고객 차트 기본 정보 · A2 공용 콤보 · 앱 A4 · A5) | 007 §3 「고객 정보 모달 셋 · 예약 일시 — 고침 21」 A1 ~ A6 · U-3 · U-4 · D5 · API 「고객 정보 저장」 · 앱 JSON 짝 · Rule 21 · 003 개정 ㉗ · 000 개정 ⑲ | 없음(B 와 `day.js` · `app.css` 같은 파일 = rebase) |
| B 원내 현황 · 시술실 관리 | #353 | B1 · B2(확인만) · B3 ① ~ ④ · B4 | 011 고침 5 「붙은 직원」 · 방 상세 「시술」 · 직원 탭 묶음 · 「실시간 갱신」 · Rule 4 · 10 / 010 개정 ⑥ 「화면 다시 그리기」 · Rule 13 | 없음 |

각 Issue: target_delta(범위 표 # · SPEC 절 · 코드 자리) · BE ↔ 웹 · 앱 계약 · acceptance · non_goals · execution(code surface · phases · verification · predeploy · rollback · open_questions).

**완료 조건**
- A: 바꾼 파일 · 그 테스트만 + **KOS DEMO 실물 1회** — 발음 쓰기(`phoneticName` 값 일치) · 빈 값 지우기(OQ-D96) + **A2 공용 콤보 쓰는 화면 전부 렌더 확인**(예약 등록 · [예약 변경] · 예약 상세 수정 · 시술실 관리 사이드 · 고객 목록 · 고객 필터 · 고객 차트 편집 · 직원 설정 · 구매 창 · kit · 에이전시 폼 — 한 줄 · 폭 ≥ 트리거 · 오른쪽 넘침 없음).
- B: 바꾼 파일 · 그 테스트만 + **신호 수 vs 실제 교체 수**(같은 판 · 연결 직후 · 재연결 · 다른 날짜 신호 = 교체 0 · 한 방 = 그 칸만 · n분만 = 0) · **도면 번쩍임 없음**(끼운 직후 자리 놓기 — 캡처 · 녹화).

## BE ↔ 웹 · 앱 계약 (SPEC 절 이름 그대로)

- A:
  - 웹 저장 form `name_pronunciation`(`PUT /reservations/visits/{visit_id}/customer` · `CUSTOMER_FIELDS` 에 더함) · KOS `visitor_personal` `profile` `phoneticName`(기존 경로)
  - 앱 `GET /api/reservations/visits/{visit_id}` `customer.phoneticName`(문자열 | null) · `reservation.end` 그대로 실음 · 앱 「예약 일시」 = `{date} {start}`
  - ② form `name` · `phonetic_name` 그대로(배치만) · ③ `name` · `name_pronunciation` 그대로
- B:
  - 붙은 직원 `badge` = 직무 이름(빈 글 = 직무 없음) · 방 상세 시술 원장 배지 = 같은 원천
  - 원내 현황 조각 판 번호 · 방 칸 서명(n분 뺌) · 시술실 관리 사이드 조각 — 이름 = 구현 · 앱 해당 없음

## migration · 되돌리기

- migration 없음(둘 다 기존 칸만 — 생기면 멈추고 보고가 non_goals 에 있음).
- A: Code PR revert · KOS 에 쓴 발음 · 이름은 되돌리지 않음 · 앱 = 서버 먼저(새 칸 null 허용) · `reservation.end` 계속 실음.
- B: Code PR revert(화면 · 조각 응답만 · 외부 쓰기 없음).

## 막힌 것 · 알아 둘 것

1. **A baseline 이 pending 이 아니라 ready 로 찍힘** — CLI 가 `spec_baseline_state` 를 정한다. main 판 target(007 · 003 · 000)이 stable 이라 ready 다. request 에 pending 을 정하는 칸이 없다(fix3 #340 ~ #342 와 같음). 「계약 원천 = 미머지 #987 · 머지 뒤 v2 재결속」은 target_delta · review_surface 첫 줄 · 30-work 에 적었다. B 는 010 · 011 이 main 에서 draft 라 `spec-baseline:pending`(next = `prepare-spec-baseline`).
2. **위험 등급(내 판단)**:
   - A = L3 — 새 웹 입구가 KOS 고객 개인정보(`phoneticName` · 내국인 이름)를 씀 · 공용 부품이 15곳 이상에 닿음
   - B = L2 — 외부 쓰기 · migration 없음 · 넓은 화면 갱신 변경
3. B 의 「다른 날짜 `reservation` 신호」 구분 값이 지금 이벤트 data 에 없다(research §7-3 H4) — open_questions 「구현에서 정하고 Issue 에 적음」.
4. SPEC-010 · 011 은 Delivery #335(spec-baseline:pending)와 같은 SPEC — 30-work 010 · 011 행에 #353 을 덧붙였고 구현 상태 `proposed` 그대로.
5. Task projection(MCP) 안 함 · PR 머지 안 함 · 이슈 2개 그대로.
