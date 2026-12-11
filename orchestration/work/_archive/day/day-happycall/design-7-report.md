# day-happycall 시안 7판 결과 보고 — 고객 요약 팝업

## 상태: done

## 파일 (로컬 HTML + JS · Claude Design 아님)

- `reference/2026-12-03-day-design/pages/customer/happycall.html` — `<dialog id="hc-cs" class="ms-modal day-modal day-modal--chart hc-cs">` 하나 추가(`#modal-root` 뒤)
- `happycall.js` — 고객 요약 그리기 · 열기/닫기 · 더보기(파일 끝 `render()` 앞) · 목록 이름 링크 · 사이드 카드 이름에 `data-hc-cs`
- `happycall.css` — 파일 끝 「고객 요약 팝업(7판)」 묶음
- `happycall-data.js` — `HC_AGENCIES` · `HC_DOCTORS` · `HC_CUSTOMERS`(16명 전부) 추가, 방문에 `interp`(통역) 4건
- 스크린샷 `orchestration/work/day-happycall/design/happycall-7-R1.png` · `-R2.png` · `-R3.png` · `-R3-more.png`(1440×900)

## 화면 대조 — 브리프 §3 순서

| 칸 | 있음 | 원천 · 비고 |
|---|---|---|
| 머리: 이름 │ 국적 · 영문 | ○ | 목록과 같은 `day-cust hc-cust` 꼴(영문 없으면 줄 없음) |
| day-vital: 성별 · 만 나이 · 차트 n · 초진/재진 | ○ | 값 없으면 「—」 |
| 연락: 전화(+ 보조) · SNS · 이메일 · 언어(· 통역 X(이번 방문)) · 수신 동의 · 유입 · 담당 | ○ | 줄은 항상 7개, 값 없으면 「—」 |
| 유입 = 방문 유입 → 없으면 고객 유입 → 에이전시 funnel 이면 에이전시 이름 | ○ | `[에이전시]` 회색 배지 + 에이전시 이름 |
| 직원 메모 (n) — 최신 위 · 중요 별 · 작성자 │ 시각 · 3개 넘으면 [더보기] | ○ | 고객 차트 `cc-memo-record` 꼴 · 0건이면 「—」 |
| 시술 내역 (방문 n) — 방문별 날짜 · 상품 + 옵션 트리 · 최신 위 · 이번 방문 강조 · 4방문 넘으면 안에서 스크롤 | ○ | 트리 = 목록 시술명 칸 `hc-prod`/`hc-opt` 그대로 |
| 바닥: [고객 차트 열기](chart-visit.html) · [닫기] | ○ | |

## 동작 · 확인 (headless chromium · 실제 클릭 · 직렬 · 1440×900)

| # | 상태 | 결과 | 스크린샷 |
|---|---|---|---|
| R1 | 다카하시 미오 — 에이전시(사쿠라 트래블) · LINE · 메모 2 · 방문 3 | 열림 · 메모 2 · 방문 3 · 강조 1(12.05) · 통역 일본어 | `happycall-7-R1.png` |
| R2 | 이서연 — 한국 · 영문 없음 · SNS 없음 · 메모 0 | 열림 · 영문 줄 없음 · SNS/이메일 「—」 · 메모 「—」 · 상담실장 「—」 | `happycall-7-R2.png` |
| R3 | 린 유팅 — 메모 5 · 방문 6 | 처음 3개 + [더보기] → 누르면 5개 · 버튼 사라짐 · 시술 내역 scrollHeight 449 > clientHeight 204(안에서 스크롤) · 몸 전체는 스크롤 없음 | `happycall-7-R3.png` · `-R3-more.png` |

닫기 확인: × → 닫힘 · [닫기] → 닫힘 · 바깥(backdrop) 누름 → 닫힘 · Esc → 닫힘 (모두 `dialog.open === false` 확인)
사이드 카드 이름(`<b>`) 누름 → 같은 팝업(박지우) · 카드 다른 곳 누름 → 기존대로 목록 줄 강조(`tr.is-on` 1) · 팝업 안 뜸
기존 동작: 목록 8줄 그대로 · 발송 체크 동작 · 기간 요약 그대로 · [고객 차트 열기] → `chart-visit.html` 이동

콘솔 에러: **새 에러 0.** 찍힌 2건은 `file:///api/notifications/stream` CORS(본문 `data-day-notify` → day.js SSE, file:// 에서 원래 나는 것 · 이번 변경 전부터)

grep: `style="` (html) 0 · 추가한 JS 줄의 `.style.` 0 · 추가한 JS `style=` 0 · 추가 CSS 의 새 색(#hex · rgb) 0 — 색은 `--ms-primary` · `--ms-primary-100` · `--ms-gray-200` · `--day-text-*` 기존 토큰만

## 쓴 기존 클래스

- 틀: `ms-modal` · `day-modal` · `day-modal--chart`(폭 `--day-chart-w` 410px = kit-modal 고객 모달) · `day-chart__head` · `day-chart__body` · `day-chart__sec` · `day-chart__sec-title` · `day-modal__close` · `ms-modal__foot` · `grow` · `ms-btn ms-btn--outline ms-btn--s` · `ms-btn ms-btn--gray ms-btn--s` · `ms-btn ms-btn--text ms-btn--ss`(더보기)
- 머리: `day-cust` · `day-cust__name` · `day-cust__local` · `day-divider-v day-divider-v--sm` · `day-vital` · (목록과 같은 `hc-cust` · `hc-cust__l1` · `hc-cust__nat`)
- 연락: `cc-info-grid` · `cc-info-field` · `day-empty-value` · `cc-consent-status cc-consent-status-checked`(체크 아이콘) · `day-badge day-badge--gray day-badge--solid`
- 메모: `cc-memo-record` · `cc-memo-text` · `cc-memo-star` · `cc-memo-star-on` · `cc-notetext` · `cc-memo-meta` · `day-divider-v`
- 시술: `cc-visit-date` · `hc-items` · `hc-prod` · `hc-opt`
- 새 클래스(배치만): `hc-cs` · `hc-cs__who` · `hc-cs__title` · `hc-cs__sub` · `hc-cs__agree` · `hc-cs__memos` · `hc-cs__memo` · `hc-cs__more` · `hc-cs__vsec(.is-long)` · `hc-cs__visits(.is-scroll)` · `hc-cs__visit(.is-now)`

## 결정과 다르게 그린 곳 · 코디 확인

1. **목록 이름 링크 href** `chart-visit.html` → `chart-visit.html?row=<id>`. 정적 도우미(`static-dialogs.js`)가 `href$='.html'` 링크를 window 캡처에서 먼저 가로채 이동시켜, 팝업을 띄우려면 끝이 `.html` 이 아니어야 했다. 시안 한정 사정이고 코드에선 그냥 링크 + 클릭 가로채기면 된다. ⌘/Ctrl/Shift 클릭은 차트로 감.
2. **데이터 바꿈**: 에이전시 고객을 만들려고 목록 「유입 경로」 값 3개를 바꿨다 — 다카하시 미오 `인스타그램→에이전시_사쿠라` · 야마모토 레나 `라인→에이전시_사쿠라` · 응우옌 안 `페이스북→에이전시_하노이`. 목록 유입 경로 칸에 funnel 이름(`에이전시_사쿠라`)이 그대로 보인다(목록은 안 건드림).
3. **모달 높이**: `day-modal--chart` 최대 높이(640px)를 `100dvh - 48px` 로 늘렸다(폭은 그대로). 640 이면 R1(방문 3)도 몸 전체가 스크롤돼 「시술 내역만 안에서 스크롤」과 겹쳤다. 화면이 낮으면 3방문 이상일 때 시술 내역 칸이 줄어들며(최소 160px) 그 안에서 스크롤 — 1440×900 에서 R3 는 4방문을 다 못 보여 주고 약 2방문 높이(204px)에서 스크롤된다. R1 은 1px 차이로 스크롤바가 생길 수 있음.
4. **이름 크기**: 머리 이름 `day-cust__name` 을 모달 안에서만 18px/500(= `day-chart__title` 크기)으로 키움. 목록 14px 그대로면 모달 제목으로 약했다.
5. **메모 순서**: 브리프대로 「최신 위」만. 고객 차트 직원 메모는 「중요 먼저 → 최신」 순서라 다르다 — 어느 쪽인지 확인.
6. **수신 동의 미동의 표시**: 동의 = 차트 동의 표의 체크 아이콘, 미동의 = 「—」. 차트 동의 표는 미동의를 빈칸으로 둔다.
7. SNS 는 `sns_type · sns_account_id` 만 그렸다. `customer_line_account`(LINE 연동)는 따로 칸을 만들지 않았다(보여 줄 글자가 SPEC 에 없음).

### 새로 쓴 화면 글자 (§3 그림 · 표 · 기존 고객 차트 화면에 없던 것)

- 「에이전시」 배지 글자 — §3 그림의 「에이전시 「OO 에이전시」」를 배지 + 이름으로 나눔
- 날짜 꼴 `26.12.05 (토)` — 고객 차트 방문기록과 같은 꼴(새 글자 아님)
- 메모 시각 `2026.12.06 10:08` — 차트는 날짜만, 브리프 「시각」이라 시:분을 붙임
- 그 밖 라벨(연락 · 전화 · 보조 · SNS · 이메일 · 언어 · 통역 · 이번 방문 · 수신 동의 · 마케팅 · 정보성 · 유입 · 담당 · 원장 · 상담실장 · 직원 메모 · 시술 내역 · 방문 n · 더보기 · 고객 차트 열기 · 닫기 · 차트 n · 만 n세 · 초진/재진)는 전부 §3 그림 · 표 글자

### 가짜 데이터

- 이름 · 전화 · 이메일 · SNS 아이디 · 메모 본문 · 에이전시 이름(사쿠라 트래블 · 하노이 뷰티투어)은 가짜. 전화 국가번호는 국적에 맞춤(+81 · +86 · +886 · +84 · +82)
- 원장 = 기준판 원장 이름(황윤다 · 곽준한 · 나나지), 메모 작성자 = 기준판 코디 · 상담실장 이름
- 지난 방문 시술 = 지금 데이터의 KOS 상품 · 옵션 이름만
- SNS 섞음: LINE 6 · WeChat 4 · KakaoTalk 2 · 없음 4 / 값 없는 칸: 이메일 · 보조 전화 · 상담실장(이서연) · 원장 · 언어(박지우)
- 특이사항(`customer_notes`) · 주민번호 · 여권번호 없음
