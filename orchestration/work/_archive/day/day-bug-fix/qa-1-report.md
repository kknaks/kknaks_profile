# qa-1 — 로컬 headless · Delivery #358 수납 · #359 카드 · 바운스 · 예약자명

- 대상: 로컬 스택 `http://127.0.0.1:11040`(워크트리 `day-bug-fix` 미커밋 코드 · `--migrate --scheduler --kos-demo` + seed-demo · 코디가 13:5x 에 다시 띄움 · `/health/ready` ok 확인 뒤 시작)
- 브라우저: Playwright 1.65.3 · headless Chromium(chrome-headless-shell v1255) · 1440×900 · 스크래치 venv(레포 밖)
- 로그인: `deploy/kos-demo.env` 데모 지점 시스템 계정(값 출력 · 기록 안 함). 쓰기 차단: 모든 페이지에 route guard — **GET 이 아닌 요청은 전부 abort**(가로챈 건 0 · 아래 「쓴 것」)
- DB: `deploy/local.env` `day_dev` · `default_transaction_read_only=on` SELECT 만
- 로컬 시계 2026-12-10(목) 13:5x KST → 버그 방문(12-10)은 **오늘** = 수납 버튼 판정 대상
- 스크린샷: `qa-1/` (아래 표 이름) · `qa-1/stack.out` 은 내가 만든 파일이 아님(코디 쪽 산출물로 보임 · 안 건드림)

## 결과 표

| # | 시나리오 | 판정 | 스크린샷 | 비고 |
|---|---|---|---|---|
| 1 | 홍길삼(차트 573) 12-10 예약 상세 `e320ab91` 수납 | **PASS** | `01-hong-detail.png` · `01-hong-detail-pay.png` | 경고 「수납되지 않은 금액이 있습니다」 · 순서 상품 합계 382,800 → **선불 차감 273,900** → 할인 0 · 총 수납 금액 108,900(= R51 수납 0 + 미수 · SPEC-007 L388) · 수납 완료 0 · 수납 필요 **108,900** · 바닥 **[108,900원 수납]** + [귀가 처리](단계 = 시술 대기). 등식 382,800 − 273,900 − 0 = 108,900 성립. 두 번째 블랙필 = 「시술 종료」(DB `visit_task` 둘 다 `done` 과 같음) |
| 2 | 같은 방문 금액 — 원내 현황 탭 · `/hospital-board` · 고객 차트 | **PASS** | `02a-inhouse-tab.png` · `02b-hospital-board-customers.png` · `02c-customer-chart.png` | 탭 카드: 총 합계 108,900 · 수납 필요 108,900 · 수납 완료 0 · 「수납 필요」 배지. `/hospital-board` 고객 탭 같은 값. 고객 차트 「수납 요약」 **수납 필요 · 2026-12-10 · 108,900원** 줄 보임(WARN-1 고침 확인) · 방문 줄 머리 「수납 필요 · 수납 금액 273,900원」 |
| 3 | 선불 거래 없는 오늘 방문 「선불 차감 0 원」 | **PASS** | `03-no-prepaid-procedure-done.png` · `03-no-prepaid-preq-procedure-waiting.png` | `810c4c4b`(귀가 대기 · 수납 완료 217,800) · `eca0adc9`(시술 대기 · 수납필요 · 선불 없음 · 미수 108,900) 둘 다 「선불 차감 0 원」 줄이 상품 합계와 할인 사이에 있음. `bacb1cfc` · `b8deeda0` · `f2265a30` 도 0 원 줄 있음. 재무 권한 없는 계정 숨김은 못 봄(계정 하나) |
| 4 | Q2 단계 × 수납필요 | **PASS(있는 것만) · 일부 실물 없음** | `03-no-prepaid-preq-procedure-waiting.png` · `04-reception-no-preq.png` · `04-canceled-no-preq.png` · `04-completed-no-preq.png` | SELECT(오늘 방문 16건): 수납필요 줄 있는 방문 = `e320ab91` · `eca0adc9` · `fb7a3005` — **셋 다 시술 대기**. (예약 · 접수 · 상담 대기 · 상담 진행 · 귀가 ∧ 수납필요) = **0건** · (취소 · 노쇼 ∧ 수납필요) = **0건**(취소 `b8deeda0` 은 수납필요 없음 · 노쇼 없음). → **실물 없음 — 시험(`test_reservation_detail_rules` · `test_reservation_care_rules`)으로 대신**. 본 것: `eca0adc9` 경고 + 「**KOS에서 수납 중**」(수납 건 진행 중 · SPEC 대로) · 접수 `bacb1cfc`(수납필요 없음) = 경고 · 수납 버튼 없음 · 바닥 [상담 대기] · 취소 `b8deeda0` = 경고 · 바닥 줄 없음 · 귀가 `f2265a30` = 「수납 완료」 · 수납 버튼 없음. 미수 0 + 수납필요 「수납하기」 꼴도 실물 없음. DB 에 12-10 말고 다른 날 방문 없음(동기화 범위) |
| 5 | 예약 현황 카드 배치 | **PASS(있는 데이터) · 일부 데이터 없음** | `05-board-full.png` · `05-card-*.png`(예약 · 접수 · 상담 대기 · 상담 진행 · 시술 대기 · 귀가 대기 · 귀가 · 취소 각 1) | 16장 모두 1줄 「이름 \| 국적」 + 초진(파랑)/재진(회색) 뱃지. 2줄 영어 이름 = `810c4c4b`(왕첸 / CH WANG)만 · 나머지는 이름과 같아 없음. 3줄: 담당자 왼쪽(카드 왼쪽 14px) · [수납 필요] 오른쪽(오른쪽 7px · 같은 줄) — `e320ab91` · `eca0adc9` · `fb7a3005`. 긴 이름 말줄임(`fb7a3005` 10자 「LINKY …」 · `0a6ea453` 「JANG …」 · `f2265a30` · 취소 `b8deeda0`) — 이름만 줄고 국적 · 뱃지 보임. 취소 카드 [수납 필요] 없음(수납필요 줄도 없어 판정 약함). 귀가 카드 뱃지 회색(초진 · 귀가 재진 카드는 없음). **데이터 없음**: `is_new` 모름(null) 카드 0건 · 노쇼 0건 · 15분 짧은 카드 0건(모두 30분 · OQ-R56 캡처 못 함) |
| 6 | 끌기 유령 · 등록 미리보기 | **PASS · 모름 고객 데이터 없음** | `06a-drag-ghost.png` · `06b-book-preview-nopick.png` · `06c-book-preview-picked.png` | 끌기: 우클릭 [예약 변경] → 카드 끌기 → 유령 = 원래 카드 복제(「한국인 \| 대한민국 [초진]」) · 제자리로 돌려놓고 놓음(요청 0). 등록: 국내 17:00 빈 칸 → 등록 창 · 고객 안 고름 = 「새 예약」 + **[초진]** · 국적 · 영어 줄 숨김 → 홍길삼 고름 = 「홍길삼 \| 대한민국 [재진]」 · 영어 줄 숨김(이름과 같음). **등록 안 누르고 Esc 로 닫음** · 유령 사라짐. `is_new` 모름 고객은 검색에서 못 찾음(데이터 없음 — 시험으로 대신) |
| 7 | 예약자명 → 고객 차트 | **PASS** | `07-name-opens-chart.png` · `07-after-close.png` | 이름 클릭 → `GET /customers/{id}/chart` → `#customer-chart-root` 에 `dialog#customer-chart`(`:modal`) 열림 · 열린 dialog 순서 [reservation-detail, customer-chart] = 차트가 top layer 위 · 화면 가운데 `elementFromPoint` = 차트. 「준비중입니다」 없음(토스트 · 본문). Esc → 차트 비워짐 · 상세 그대로 열림 · 포커스 = `.day-res-dt__name`(이름 버튼) 복귀 |
| 8 | 바운스 계산 스타일 | **PASS(계산 스타일) · 맥 실기는 사용자 확인** | `08-*.png` | 셸 화면 `/reservations` · `/board` · `/hospital-board` · `/customers` · `/customers/{id}/chart` · `/settings/staff|roles|rooms`: `html` · `body` `overscroll-behavior-y = none` · 바탕 `rgb(0,10,20)` = `--day-secondary #000a14` = `.day-app` 색(흰색 아님 · medikit `body` 규칙에 안 짐). 셸 없는 `/login` · `/q` · `/privacy` · `/support` · `/agency`: `auto` · 흰색 `rgb(255,255,255)`(셸 없는 화면은 규칙 대상 아님 = 그대로). `.day-card__scroll`(현황판 4개) `overscroll-behavior = auto`(CSS diff 가 안 건드림 · 판으로 넘김 체인 유지). 1440 폭에서 현황판이 넘치지 않아 휠 넘김 실동작은 못 봄. 설정 3쪽은 시스템 계정 **403**(권한 · 셸은 그려짐 · 스타일 같음) |
| 9 | 콘솔 오류 · 네트워크 4xx/5xx | **PASS** | — | 전 시나리오 콘솔 error · pageerror 0 · 4xx/5xx = 설정 3쪽 403(권한 · 의도) 뿐. `.run/api.log` traceback · 5xx 0 · 403 3건(같은 것) |

FAIL 없음 → 재현 절차 · 원인 file:line 없음.

## 사용자 피드백별 「고쳐졌나」

1. **스크롤 끝 바운스 흰 바탕** — 셸 화면 `html`/`body` overscroll none + 바탕 셸 색 확인(계산 스타일). 실제 고무줄 · 흰 바탕은 headless 로 못 보니 **맥 Chrome 트랙패드 실기 확인 필요**.
2. **예약 카드 「이름 \| 국적 [초진/재진]」/영어 이름/직원 ↔ 수납필요 · 이름만 말줄임 · 재진 누락** — 고쳐짐(재진 뱃지 · 2줄 · 3줄 좌우 · 말줄임 실물 확인). `is_new` 모름 · 15분 카드는 데이터 없음.
3. **귀가 대기 뒤 KOS 추가 수납 → 수납하기 없음 · 수납 필요 0원(홍길삼 12-10)** — 고쳐짐: 수납 필요 108,900 · 선불 차감 273,900 · [108,900원 수납] 버튼 · 경고 · 원내 현황 · 고객 차트 금액 일치. 블랙필 「시술 전」은 지금 DB 상태가 `done` 이라 「시술 종료」로 보임(동기화 값 그대로).
4. **예약자명 클릭 「준비중입니다」** — 고쳐짐: 고객 차트가 상세 위에 뜨고 닫으면 상세 · 포커스 복귀.

## 쓴 것 · 만든 시험 데이터

- 없음. KOS · DAY 쓰기 0(비-GET 요청 가로채기 기록 0건) · 예약 등록 안 누름 · 단계 · 귀가 · 수납 버튼 안 누름. 로그인 세션 1개 생성(로컬).

## 미결 · 주의

- Q2 의 예약 · 접수 · 상담 · 귀가 × 수납필요, 취소 · 노쇼 × 수납필요, 미수 0 + 수납필요 「수납하기」 = 로컬 DB 에 실물 없음 → 시험으로 대신. KOS 에 새 수납필요 줄을 만들지 않음(지시대로).
- 재무 권한 없는 계정의 수납 칸 숨김 — 계정이 하나라 못 봄.
- 바운스 실기 · `.day-card__scroll` 휠 넘김 실동작 · 15분 카드 잘림(OQ-R56) = 사용자 실기 확인.
