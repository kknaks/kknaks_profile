# day-happycall-schedule — frontend 고침 1(코드 검수 W12 ~ W15) 결과 보고

## 상태: done(커밋 없음 · W10 손대지 않음 · 백엔드 파일 0 · 라우트 바꿈 없음)

- 워커: day frontend · task_0efe1303b020 · 2026-12-11 · 근거 `review-code-1-report.md` W12 ~ W15

## 처분

| # | 처분 | 파일 |
|---|---|---|
| W12 | 방문 상세 고객 카드 = **`reservations_parts.inhouse_card` 매크로 그대로**(`{% call %}`) · 손 복사 마크업 제거. 매크로에 두 가지 더함(뒤 호환): ① `call` 로 부르면 「상담」 줄 묶음 자리에 `caller()` 줄들(`__kvs` 안) ② `c.stage` 없으면 단계 배지 없음. 원내 현황 · 예약 현황 호출은 그대로(`caller` 없음 · stage 있음) → 출력 같음 | `templates/partials/reservations_parts.html`(+7 −4) · `templates/partials/customer_happycall_detail.html` |
| W13 | 이름 링크 href = **껍데기 있는 목록 `/customers/happycall?<지금 거르기>&detail=<visitId>`** · 목록 페이지가 열릴 때 `?detail=` 이면 JS 가 그 상세를 연 채로 · 클릭으로 열면 주소에 `detail` 을 넣고(replaceState) 닫으면 뺌. **라우트 바꿈 불필요** — 목록 라우트는 모르는 쿼리 `detail` 을 무시(시험으로 확인) · 클릭 가로채기 경로(`data-hc-detail` = 조각 경로)는 그대로 | `templates/partials/customer_happycall_list.html` · `js/happycall.js` |
| W14 | 상세 읽기를 `htmx.ajax + beforeend` → **`runtime.text(상세 칸, "hc-detail", …)`** 로: 같은 주인 · 열쇠의 앞 요청은 runtime 이 끊고(Abort) · 늦게 온 앞 응답은 `hcDetailUrl` 비교로 버림 · 끼우기 = `replaceChildren`(DOMParser) → 두 번 붙지 않음 | `js/happycall.js` |
| W15 | `happycall.css` 의 `.hc-date .cc-calendar-*` 덮어쓰기 **20 규칙 제거** — 방문일 달력 = 공용 고객 달력 그대로 | `styles/happycall.css` |

### W12 — 빈 값 글자
- `inhouse_card` 매크로는 `—` 를 내지 않는다(빈 칸 글자는 원내 현황 `hospital_board_detail.html` 의 로컬 `dash()` 몫). 그래서 인자 추가 없이 SPEC-014 `없음` 그대로 — 고객 카드 줄(성별 · 나이 · 차트 · 유입 · 담당)은 이쪽 `kv()` · `dash()`(`없음`)가 `caller` 안에서 그린다.
- 상세 클래스 diff 그대로: 원내 현황 상세 22 + `inhouse_card` 4 + `day-badge--red` 1 · 새 CSS 0.

### W15 — 시안과 달라진 점(공용 달력 그대로라서 · 차이 목록만)
시안 `customer/happycall.css` 는 고객 달력을 예약 달력(`day-res-cal`) 모양으로 덮어 그렸다. 지금은 공용 모양이라 다음이 시안과 다르다:
1. 팝 상자 — 시안 = 안쪽 여백 16 · `--day-shadow-float` · 폭 제한 없음.
2. 머리 — 시안 = 달 글자 가운데 · 이전/다음 = 양 끝 파란 글자 버튼(테두리 · 바탕 없음).
3. 요일 줄 — 시안 = 10px · `--ms-gray-600`.
4. 날짜 칸 — 시안 = 30px 칸 + 8px 간격 · 둥근 8px 네모(hover 회색 · 고른 날 파란 채움 · 오늘 파란 글자 · 다른 달 회색).
5. 기간 띠 — 시안 = 사이 날 `--ms-primary-100` 띠 · 주 끝 둥글게 · (끌기 · 미리 띠는 시안 전용 동작 — 원래도 안 옮김).
- 시안 메모에도 「코드의 고객 달력 부품 교체는 나중(사용자 12-10)」 — 바꾸려면 공용 달력 자체를 고치는 별도 작업.

## 검증(1회씩)

| 명령 | 결과 |
|---|---|
| `scripts/build-js.sh` · `scripts/build-css.sh` | day.js 594.6KB · day.css 260.0KB(생성물 지문 일치) |
| `scripts/test.sh --pure backend/tests/day/web + test_screen_copy + test_web_rules`(원내 현황 · 예약 현황 화면 시험 포함 — `inhouse_card` 회귀) | **575 passed** |
| `npm --prefix scripts/frontend run check` | 통과 · node **285/285** |
| ruff · mypy(시험 파일) | 통과 |
| jsdom(scratchpad · 커밋 안 함) | 빨리 두 번 누름 = 상세 1개 · 요청 `HX-Request` · 주소 `?detail` 넣고/뺌 · `?detail=<id>` 로 열면 상세 열린 채 · 설정 모달 · 체크 · 카드 그대로 |

- 시험 더함(`test_happycall_screen.py`): 링크 href(`?detail=`) · 지금 거르기 유지(`?sent=unsent&product=…&detail=`) · 고객 카드 = `parts.inhouse_card` call · 손 복사 없음 · 단계 배지 · 「상담」 줄 없음.

## 주의 · 코디 확인
1. `reservations_parts.html` 은 원내 현황 · 예약 현황 공용 — 바뀐 곳은 `caller` 갈래 · `c.stage` 없음 갈래뿐이고 기존 호출 출력은 같음(화면 시험 575 통과).
2. W10(팀 · 직급 글자) 손대지 않음 — 사용자 최종 확인 몫.
3. 같은 트리 backend 고침 4 와 겹친 파일 없음(백엔드 · presentation 0).
