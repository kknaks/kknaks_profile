# 리뷰 리포트 — day-agency-request / 코드 검수 3 · 고침 9 (생년월일 연 · 월 · 일 콤보 · 판정 뱃지) + SPEC 고침 9 (2026-11-29)

- 역할: day `reviewer` · read-only. 코드 워크트리는 고치지 않았다. 검수 전후 `git status` 는 61줄로 같다.
- 정본: SPEC-008 `1c9deed9`(008:58 머리 · :304 AG-F1 · :434-436 · 케이스 5줄), `planner-fix-9-instructions.md`, `fe-fix-6-instructions.md`, FE 보고 `frontend-wp3-report.md` 「고침 9」.
- 줄 번호는 지금 워크트리 파일 기준이다(day.js = `backend/day/static/day.js`).

## 판정: **WARN** (FAIL 0 · WARN 3 — 모두 가벼움)

| # | 파일:줄 | 무엇이 | 근거 | 제안 |
|---|---|---|---|---|
| W1 | SPEC 008:382(「에이전시 임시 글자 목록」 폼 줄) | **SPEC 에 지운 글자가 남아 있다.** 자리표시 목록에 「YYYY-MM-DD」가 아직 있다. 코드는 `phBirth` 키를 지웠다(`agency_text.py` · day.js · 고정본 grep 0). 생년월일 칸에 직접 입력이 없어졌으니 이 자리표시도 없다 | grep · FE 보고 「phBirth 키 지움」 | 008:382 에서 「YYYY-MM-DD」를 지우거나 줄을 긋는다(고침 9 표시) |
| W2 | `scripts/frontend/tests/agency-form.test.mjs:310-334` | **「보내기에서 빠짐」을 시험이 직접 보지 않는다.** 시험 이름은 「판정 · 보내기에서 빠짐」이다. 하지만 단언은 A3 본문(`w.__a3`)과 판정 상태만 본다. E1 · E2 본문의 `birthDate` 는 보지 않는다. 연 · 월만 고르고 다른 식별값이 없을 때 보내기가 `errIdent` 로 막히는지도 보지 않는다. 코드는 맞다: `idents`(:6940)와 `customerOf`(:6988)가 둘 다 `v.birth` 를 쓰고, `fitBirth`(:6902-6905)가 셋이 다 차야 `v.birth` 를 채운다 | 시험 본문 | 시험 한 줄: 이름 + 연 · 월만 → [보내기] → E1 안 부름 · 식별값 오류. 셋 다 고르면 E1 `customer.birthDate` = `YYYY-MM-DD` |
| W3 | `agency-form.test.mjs:312` `new Date().getFullYear()` ↔ day.js :7379 `today().slice(0, 4)` | **시험의 「올해」와 코드의 「올해」가 다른 시계를 쓴다.** 코드는 병원 날짜(`today()`)를 쓰고, 시험은 돌리는 기계의 현지 시각을 쓴다. 12월 31일 15:00 UTC 뒤 몇 시간 동안은 둘이 한 해 차이가 나서 시험이 깨질 수 있다. 제품 동작 문제는 아니다 | 두 줄 대조 | 시험에서 `today()` 와 같은 원천(고정본의 병원 시간대 · 또는 첫 연 옵션)으로 셈 |

## 축별 결과

| # | 축 | 결과 | 근거 |
|---|---|---|---|
| ① | SPEC 고침 9 ↔ 코드 | **PASS**(W1 은 SPEC 쪽 글자) | **셋 다 골라야 값**: `fitBirth`(:6904) `v.birth = by && bm && bd ? "Y-M-D" : ""` · 콤보 change 때마다 부름(:7318). **비면 판정 · 보내기에서 빠짐**: `idents`(:6940)는 `birth` 를 봄 · 보낼 때 `if (v.birth.trim()) c.birthDate = …`(:6988). 비면 `judgeSoon` 이 A3 를 부르지 않고 「판정 전」으로 돌림(:7049-7056). **없는 날 비움(윤년 포함)**: `daysIn(y, m)` = `Date.UTC(y, m, 0)` 의 날(:6900-6901) · 일이 그보다 크면 비움(:6903). 2024 → 2023 이면 2/29 를 비우고, 4/31 · 2/30 도 비움(시험 :336). 연이 비면 2000(윤년)으로 세서 2/29 를 고를 수 있고, 평년을 고르면 비움. 이 동작은 SPEC 케이스와 맞음. **올해 → 1900**: :7378-7380 내림차순 · 시험 :313-315. **불러오기 나눠 채움**: `fromVersion`(:6907-6921) `YYYY-MM-DD` 정규식 → split · 형식이 다르면 셋 다 비움 · 범위 밖 연은 목록에 더해 보임(:7381). **보내는 값** `YYYY-MM-DD`: 월 · 일은 `pad` 2자리 옵션 값 그대로 이어 붙임 · ext 계약 변화 0(서버 코드 안 바뀜). **에이전시 폼만**: 병원 `reservations_book.html` 은 안 바뀜 |
| ② | 콤보 = 고침 6 과 같은 부품 · 새 부품 0 | **PASS** | `birthView`(:7375-7393)가 고침 6 의 `combo_` 를 세 번 부름 · DOM · 동작(`togglePop` · `pickOption`)이 같음 · 시험 :147 「고르기 칸 13개 = day-combo」. 단위 글자 없이 숫자(01 ~ 12 · 01 ~ 31) · 빈 줄 = 기존 `T.choose`. aria-label 은 셋 다 `T.birthDate`(지시대로 있는 글자만 씀). 참고: 화면 읽기에서 셋이 같은 이름 「생년월일」로 읽혀 연 · 월 · 일을 구별하지 못한다. 구별하려면 새 글자가 필요하다(지시 「짓지 마라」와 부딪히므로 지적하지 않음) |
| ③ | `.day-badge--l` 이 필요했나 · 토큰 · 손 CSS · 인라인 | **PASS** | grep 결과: `day-badge` 에 크기 변형이 없다(app.css:1595-1666 · `--day-font-badge: 11px` 하나). 큰 크기가 있는 다른 뱃지 둘은 이렇다. ⓐ `ms-badge`(md/sm)는 색 변형이 neutral · primary · warning · danger · purple 다섯이라 판정 tone(gone · going-wait · gray · red)을 그대로 옮기지 못한다. ⓑ `.day-content-badge--label`(:4168-4176)은 `:not()` 규칙이 회색 바탕을 강제해 tone 색을 덮는다. 그래서 「상태별 색 그대로」를 지키려면 재사용할 수 없고, 한 줄 변형(`.day-badge--l` :1613-1616 · padding · font-size 만 · 색 없음 · 차트 라벨 뱃지와 같은 치수)이 가장 작다. 새 규칙 `.day-ag-sec__h` · `.day-ag-ymd` 은 배치만 다루고 색 값이 없다. 원본 `styles/app.css` 에만 더했고 `day.css` 는 빌드 결과(:1613 확인). day.js 의 뱃지 부분에 `style` · `innerHTML` 0 |
| ④ | 판정 뱃지 상태별 · 새 글자 0 · `phBirth` 잔재 | **PASS** | `judgeView`(:7016-7042) — 판정 전 = 큰 뱃지 `T.judgeBefore`(gone) + `T.judgeHint` · 초진 = `T.judgeNew`(going-wait) · 재진 = `T.judgeReturning`(gray) · 여러 명 = `T.judgeAmbiguous`(red) + `T.judgeCheck` · 실패 = 빈 자리(SPEC 008:435 「실패 글자 비움 · OQ-Q04」와 맞음). 자리 = `.day-ag-sec__h` 안 `h4 T.customer` 옆(:7464-7470). 칸 아래 칩 자리는 없어짐(`[data-day-ag-judge]` 하나 · 시험 :410). 글자 키는 모두 있던 것. `phBirth` grep 0(agency_text · day.js · agency.html · 고정본) — SPEC 쪽만 남음(W1). 검수 2 W4 의 `past` 키도 지워짐 |
| ⑤ | 모바일 390 | **PASS**(CSS 셈 + FE 실측. 내가 다시 재지는 않음) | ≤900 에서 `.day-ag-row--2` 가 한 칸이 되어(app.css:9427-9429) 생년월일이 폼 폭을 다 쓴다. `.day-ag-ymd` = `minmax(0, 1.4fr) repeat(2, minmax(0, 1fr))` · gap 6 · 트리거 안쪽 여백 10(:8585-8593) → 약 357px 안에서 140 / 100 / 100 꼴이다. FE 의 headless Chrome 실측(연 142 · 월 102 · 일 101 · 14 ~ 371px 한 줄)과 맞는다. 머리 줄은 `flex-wrap: wrap`(:8578-8583)이라 「판정 전」 + 안내가 길면 다음 줄로 내려가고 넘치지 않음 |
| ⑥ | 고침 6 회귀 0 | **PASS** | 콤보 수 단언 10 → 13 · 시각 = 그룹 times · 그룹 바꾸면 비움 · closed 회색 시험 그대로 통과. 검수 2 W3(줄 구간 = 다음 줄 시작 :7189-7196 · 30분 첫 줄 시험 :257) · W4(`past` 키 지움) · W5(`ARIA` 표 :7261-7279 · 번호 입력 이름) 반영 확인 |
| — | AG-F1 안내 글 보이는 때(fe-fix-6 ③) | **PASS** | SPEC 008:304 는 안내를 늘 보이는 칸으로 둔다. 코드도 늘 보이고, 보내기 검증 때 식별값이 없으면 그 자리가 `errIdent` 오류로 바뀐다. FE 판단(「맞음 · 그대로」)에 동의한다 |

## 시험 (관련만)

- `node --test scripts/frontend/tests/*.test.mjs` → **154 passed · 0 failed**(agency-form 9 포함).
- `scripts/test.sh -q`(격리 인프라): web/agency_page · agency_flow · agency_rules · agency_day_rules · agency_day_summary · web/reservations_screen · architecture 전체 → **448 passed · 0 failed**.
- 로컬 compose · 사용자 포트 · 공유 DB 는 쓰지 않았다. 전체 `check.sh` 는 코디 몫.

## 실제로 쓸 때 부딪힐 자리

1. 수정 요청을 불러왔을 때 `birthDate` 가 `YYYY-MM-DD` 가 아니면(옛 자료 · 다른 꼴) 셋 다 비어 보인다. 그대로 보내면 생년월일이 빠진다. 다른 식별값이 있으면 막지 않는다.
2. 연을 고르기 전에 2/29 를 고를 수 있다. 그 뒤 평년을 고르면 일이 말없이 비워진다(SPEC 대로 · 글자 없음). 사용자가 알아채지 못하고 보내면 생년월일 없이 간다.
3. 연 목록은 올해 ~ 1900 이라 127줄이다. ↓ 키나 스크롤로 찾아야 하고, 콤보는 글자를 쳐서 찾는 기능이 없다(병원 콤보와 같음).
