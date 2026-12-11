# day-happycall 시안 8판 결과 보고 — 고객 상세 = 원내 현황 사이드 「상세」

## 상태: done

## 파일 (로컬 HTML + JS · Claude Design 아님)

- `reference/2026-12-03-day-design/pages/customer/happycall.html` — 7판 `<dialog id="hc-cs">` 삭제 · 사이드 안에 빈 패널 `data-day-tab-panel="hc-side:detail"`(hidden) 하나 추가
- `happycall.js` — 7판 팝업 코드(openCs · csHtml · 더보기 · backdrop 닫기) 삭제 → `detailHtml` · `openDetail` · `closeDetail`. 사이드 카드 이름 `data-hc-cs` 되돌림(6판대로 카드 누름 = 줄 강조만)
- `happycall.css` — 7판 「고객 요약 팝업」 묶음 33줄 전부 삭제 · 새 규칙 1줄(아래)
- `happycall-data.js` — 값 그대로(7판 `HC_CUSTOMERS` · `HC_AGENCIES` 재사용) · 주석 한 줄만 「8판은 사이드 상세 탭」
- 스크린샷 `orchestration/work/day-happycall/design/happycall-8-S1.png` · `-S2.png` · `-S3.png` · `-S4-compare.png`

## 동작

- 목록 고객 이름 누름(Enter · Space 도) → 사이드 탭 줄에 「상세」 생기고 골라짐 · 패널 = 그 고객 (day.js G2 탭이 패널을 바꿈 — 원내 현황과 같은 `day-tabs` · `day-tab`)
- 다른 고객 누름 → 상세가 그 고객으로(탭은 하나)
- [닫기] 또는 탭 「기간 요약」 → 「상세」 탭 사라지고 기간 요약으로(`day:tab` 이벤트에서 지움)
- 넘치면 사이드 안 `day-res-req__list` 가 스크롤(원내 현황 상세와 같은 구조) — 린 유팅(메모 5 · 방문 6) scrollHeight 968 > clientHeight 753

## 확인 (headless chromium · 실제 클릭 · 직렬 · 1440×900)

| # | 상태 | 결과 | 스크린샷 |
|---|---|---|---|
| S1 | 다카하시 미오 상세 | 탭 `기간 요약:false · 상세:true` · 소제목 고객/연락/직원 메모/시술 내역 · 「—」 0 · 메모 2(★ 먼저) · 방문 3 · 12.05 「이번 방문」 · dialog 0 | `happycall-8-S1.png` |
| S2 | 박지우(한국 · SNS 없음 · 메모 0) | 영문 줄 없음 · 보조/SNS/이메일/언어 「—」 · 담당 = 「실장 황연진」 · 직원 메모 카드 「—」 · 「—」 5 | `happycall-8-S2.png` |
| S3 | [닫기] → 기간 요약 | 탭 `기간 요약:true` 하나 · 상세 패널 hidden · 기간 요약 · 미발송 카드 그대로 | `happycall-8-S3.png` |
| S4 | 비교(둘 다 2x · 같은 높이로 자름) | 왼쪽 = dev 원내 현황 상세 · 오른쪽 = 8판 S1 사이드 | `happycall-8-S4-compare.png` |
| + | 탭 「기간 요약」으로 닫기 | 「상세」 탭 사라짐 · 패널 hidden | — |
| + | 기간 요약 카드 누름 | 목록 줄 강조 `tr.is-on` 1 · 상세 안 뜸 | — |

S4 직접 열어 봄: 탭(14px · 밑줄) · 머리(이름 + 회색 [닫기]) · 소제목(카드 밖 · 14px/500) · 카드 테두리 · 그림자 · 라벨 회색 왼쪽/값 오른쪽 · 12px 글자 · 패널 바탕(gray-100) 같음. 다른 곳은 아래 「다른 점」.

S1 ~ S3 은 기간을 12.01 ~ 12.09 로 넣고 찍었다(박지우 · 다카하시 미오가 목록에 보이게). 스크립트로 값만 넣어 기간 칸 글자는 「시작일 선택 ~」으로 보인다 — 시험 방식 탓, 화면 동작 아님.

콘솔: **새 에러 0.** 찍힌 2건은 `file:///api/notifications/stream` CORS(day.js SSE · file:// 에서 원래 나던 것).
grep: html `style="` 0 · 새 JS 줄 `.style.` 0 · css 새 색 0 · 7판 잔재(`hc-cs__` · `day-modal` · `?row=`) 0.

## 쓴 원내 현황 클래스 (code-ref 템플릿 그대로)

- 탭: `day-res-side__tabs` · `day-tabs` · `day-tab`(role=tab · aria-selected) · `day-tab-panel`
- 틀: `day-res-req day-hb-detail` · `day-res-req__title day-hb-det-title`(첫 span = 이름) · `ms-btn ms-btn--gray ms-btn--ss`(= `ui.btn('gray','ss')` [닫기]) · `day-res-req__list` · `day-hb-det-sub`
- 고객 카드(inhouse_card `filtered=false · room_line=false`): `day-res-in-card` · `day-res-in-card__t` · `day-res-in-card__name` · `day-res-in-card__sub`(국적) · `day-res-in-card__full`(영문) · `day-res-in-card__kvs` · `day-res-in-card__kv`
- 섹션 카드: `day-res-in-card day-hb-sec` · `day-hb-kv0` · `day-hb-right` · `day-badge day-badge--solid day-badge--gray`(= `job()` · 「에이전시」)
- 메모: `day-hb-proc`(줄 사이 선) · `day-hb-memo`(원내 현황 오더 메모) · `day-hb-doc`(작성자 · 시각)
- 시술: `day-hb-proc` · `day-hb-pn`(말줄임 · title) · `day-res-dt__tag is-on`(「이번 방문」)
- 빈 값: `day-hb-none` 「—」

## happycall.css 에 새로 넣은 규칙 — 전부

```css
.hc-table .cc-list-link { cursor: pointer; }
```

목록 이름이 href 없는 링크라 손가락 커서를 되돌리는 것뿐. 상세 모양 규칙은 0.

## 다른 점 · 코디 확인

1. **이름 링크**: `href="chart-visit.html"` → **href 없음 + `role="button" tabindex="0"`**(같은 `cc-list-link` 모양). 정적 도우미 `static-dialogs.js` 가 window 캡처에서 `.html` 링크를 먼저 가로채 이동시켜, 클릭을 받을 수 없었다. 시안 한정 — 코드에선 링크 + 클릭 가로채기(htmx 사이드 바꾸기)면 된다. 7판 `?row=` 꼼수는 지웠다.
2. **고객 카드에 상태 배지 · n분 · 금액 줄 없음** — 해피콜엔 그 값이 없어 inhouse_card 의 `__st` · `__min` · 상담/금액 kv 를 빼고, 그 자리에 브리프 kv 넷(성별 · 나이 / 차트 / 유입 / 담당).
3. **머리 배지 없음**(원내 현황 「사용 중」 자리) — 브리프대로.
4. **시술 내역 방문 줄**: 원내 현황 시술 줄(이름 + n/n회 + 태그 · 줄마다 선)과 달리 방문 하나 = `day-hb-proc` 하나 · 첫 줄 = 날짜(회색 라벨 자리) + 오른쪽 태그, 아래 = 「상품 – 옵션」 굵게(옵션마다 한 줄). 회차(n/n회)는 데이터에 없어 안 그림. 「이번 방문」 아닌 방문은 태그 없음.
5. **직원 메모 줄**: 원내 현황에 메모 목록 꼴이 없어 오더 메모(`day-hb-memo`) + 의사 줄(`day-hb-doc`)을 `day-hb-proc` 로 묶음. ★ 는 글자(색 따로 안 줌 — 강조색이 필요하면 새 규칙 1줄).
6. **담당 빈 값**: 원장 · 실장 중 있는 것만 잇고 둘 다 없으면 「—」(inhouse_card 「상담」 줄과 같은 방식 · 「미정」 대신 브리프 「—」). 박지우 = 「실장 황연진」.
7. **수신 동의**: 「마케팅 ✓ · 정보성 ✓」 · 미동의는 「—」 글자(박지우 「마케팅 — · 정보성 ✓」).
8. **보조 전화 줄은 늘 있음**(없으면 「—」) — 줄 위치가 고객마다 같게.
9. 메모 순서 = 중요 먼저 → 최신(고객 차트와 같은 순서 · 7판 「최신 위」에서 바꿈).
10. 탭 「상세」 = 원내 현황처럼 사이드 맨 끝에 붙는다 · 목록 줄 강조는 하지 않음(브리프에 없음).

## 새로 쓴 화면 글자

- 소제목 「연락」 · 「직원 메모」 · 「시술 내역」, 라벨 「성별 · 나이」 · 「차트」 · 「유입」 · 「담당」 · 「전화」 · 「보조」 · 「SNS」 · 「이메일」 · 「언어」 · 「수신 동의」, 「이번 방문」 · 「상세」 · 「닫기」 — 전부 브리프 §3 그림 글자
- 「에이전시」 배지 · 날짜 꼴 `26.12.05 (토)` · 메모 시각 `2026.12.06 10:08` — 7판과 같음
