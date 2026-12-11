# day-happycall 시안 결과 보고 — 2판(설정 모달 등록 · 수정)

## 상태: done

## 만든 곳 — 로컬 정적 HTML (Claude Design 아님)

- `reference/2026-12-03-day-design/pages/settings/settings-happycall-*.html` 덮어씀 + 새 파일 2장(`-add-selected.html` · `-add-remind.html`)
- `settings-happycall.css` 의 모달 부분 다시 씀(목록 열 폭 부분은 그대로)
- `settings-happycall.html`(A1 목록) — 모달 없음. 주기 칸 글자만 바꿈(아래 코디 확인 1)
- `settings-happycall-empty.html`(A6) — 손대지 않음(모달 · 주기 글자 없음)
- `pages/settings/README.md` 7행에 A2r · A3b 링크 추가 + 보고 경로에 이 리포트
- 스크린샷: `orchestration/work/day-happycall/design/settings-happycall*.png` (file:// · headless Chrome · 직렬 · 전부 열어 봄)
- 추가 지시 1(`design-2-instructions-1.md` · 구분 리마인드 / 해피콜) 반영 — A2r 추가

## 모달 폭 = **720px** (모든 장면 같은 값)

`.hcs-modal { width: 720px }` — 안쪽 672px. 결과 표 6칸이 줄바꿈 없이 들어가는 최소 폭:
체크 44 · 표기명/진료항목명 34% · 시술 22% · 기기 8% · 약물 14% · 용량 및 단위 나머지(≈104px — 「용량 및 단위」 머리 글자가 한 줄로 들어가는 최소).
모달 몸은 `max-height: calc(100vh - 160px)` 넘으면 몸 안에서 스크롤. 결과 표는 **고정 높이 264px** 안에서 스크롤(「선택한 것만」 2행일 때도 같은 높이 → 모달 높이가 안 뛴다).

## 장면 표

| # | 파일 | 스크린샷 | 장면 | 쓴 부품 클래스 |
|---|---|---|---|---|
| A2 | `settings-happycall-add.html` | `design/settings-happycall-add.png` (1440×900) | 구분 해피콜 · 이름 · 설명 빈칸 · 주기 한 줄 `방문 후 [ ]일` · 진료항목 라디오 둘 다 안 고름 · 사용 켬 | `ms-modal day-modal` · `ms-modal__head/body/foot` · `day-modal__close` · `day-res-bk__row/fld/lb/req/input` · `day-combo` · `day-textarea` · `day-switch` · `ms-radio` · `ms-btn--gray ms-btn--ss` |
| A2r | `settings-happycall-add-remind.html` (새) | `design/settings-happycall-add-remind.png` (900) | A2 와 같고 구분 「리마인드」 · 주기 `방문 [ ]일 전` | A2 와 같음 |
| A3 | `settings-happycall-add-search.html` | `design/settings-happycall-add-search.png` (1100) | 「선택」 · 검색 「필러」 · 칩 「시술」 눌림 · 결과 12행 · 체크 2(눈썹뼈 · 눈꺼풀 필러 쥬비덤) · 머리 전체 체크 indeterminate · `2개 선택` · 「선택한 것만」 꺼짐 | + `ms-input ms-input--m` · `day-input__clear` · `ms-chip[aria-pressed]` · `ms-table-wrap` · `ms-table` · `ms-checkbox`(`data-day-check-all` / `data-day-check` — day.js 가 indeterminate 계산) |
| A3b | `settings-happycall-add-selected.html` (새) | `design/settings-happycall-add-selected.png` (1100) | A3 에서 「선택한 것만」 켬 → 표에 고른 2행만 · 검색어 · 칩 그대로 · 전체 체크 = 체크(보이는 행 전부 고름) | A3 와 같음 |
| A4 | `settings-happycall-edit.html` | `design/settings-happycall-edit.png` (1100) | 해피콜 수정 · 필러 해피콜 · 설명 한 줄 · 주기 `방문 후 1일` · `방문 후 7일`(줄마다 ×) · 선택 · 필러 · 시술 · 체크 11(녹이는 주사만 뺌) · indeterminate · `11개 선택` · 왼쪽 아래 [삭제] | A3 + `ms-btn--danger` · `day-res-bk__x` |
| A5 | `settings-happycall-add-all.html` | `design/settings-happycall-add-all.png` (900) | 「모든 시술」 고름 · 찾기 없음 | A2 와 같음 |
| A1 · A6 | `settings-happycall.html` · `-empty.html` | `design/settings-happycall.png` · `-empty.png` (다시 찍음) | 모달 없음. A1 주기 글자만 | — |

모달 위아래 순서: 구분 → 이름(+ 오른쪽 사용 여부 스위치) → 설명 → 주기 → 진료항목. 라벨은 전부 칸 왼쪽 위(`day-res-bk__lb`) · 줄 사이 간격 = `ms-modal__body` gap 16px 하나.
주기 줄 입력 = `day-res-bk__input` 36px(폭 72px · 오른쪽 정렬) · 줄 높이 36px · 줄 사이 8px · [추가] 는 마지막 줄 바로 아래 왼쪽 끝.
찾기 = 검색창(넓게 한 줄) → 칩 줄 → 개수 줄(왼쪽 `n개 선택` · 오른쪽 「선택한 것만」 스위치) → 결과 표, 간격 8px.

1판에서 뺀 것: `day-seg` 전부(주기 · 대상) · 「한 번 / 매일」 · `D+` 글자 · 검색 항목 콤보 · 진료항목 코드 칸 · 따로 줄이던 「사용 여부」 줄 · 「선택한 진료항목 n」 줄.

## 검증

- `grep -c 'style="'` — 고친 html 8장 모두 0 · `grep -c 'day-seg'` 모두 0 · `grep -c 'D+'` 모두 0
- 새 CSS 는 `settings-happycall.css` 에만 · 새 색 0(기존 토큰 `--day-text-*` · `--ms-primary` 만)
- 진료항목 12행 값 = 1판과 같음(진료항목 코드 칸만 뺌)
- 스크린샷 900 높이에서 A3 · A3b · A4 는 모달 몸이 스크롤된다(모달은 화면 안). 1100 에서는 한 번에 다 보인다
- headless 캡처 타이밍에 따라 전체 체크의 indeterminate 색이 전환 중(옅은 색)으로 찍힐 수 있어 A4 는 다시 찍어 확인함

## 결정과 다르게 그린 곳

없음.

## 코디 확인 — 브리프 밖 글자 · 고른 것

1. **A1 목록 주기 글자**: `방문 후 1일` · `방문 후 1일 · 7일` · 쥬비덤 이슈 = `방문 후 1일 · 2일 · 3일 · 4일 · 5일 · 6일 · 7일`(일곱 줄을 그대로 나열 — 줄이지 않음) · `방문 후 3일`. 일곱 줄 표기를 줄일지(예 범위 표기)는 코디 결정
2. **구분이 둘이 되면 제목을 무엇으로** — 모달 제목 「해피콜 등록」 · 「해피콜 수정」, 설정 탭 「해피콜」 은 그대로 둠(A2r 리마인드도 제목은 「해피콜 등록」)
3. **목록(A1)에 「구분」 칸**을 넣을지 — 손대지 않음
4. 주기 [추가] 버튼 글자 「추가」(지어 넣음)
5. 주기 줄 × 의 aria-label 「주기 n 삭제」 · 줄이 하나면 × 없음(1판 규칙 유지)
6. 개수 표기 `n개 선택` (숫자만 primary 색)
7. 보기 전환 글자 「선택한 것만」 + `day-switch` (칩은 바로 위 「검색할 칸」 칩과 섞일까 봐 스위치로 함)
8. 검색창 placeholder 「검색」 (A3 · A3b · A4 는 값 「필러」 가 있어 안 보임)
9. 머리 전체 선택 체크 aria-label 「전체 선택」 · 칩 묶음 aria-label 「검색할 칸」 · 결과 표 aria-label 「진료항목 결과」(화면에 안 보이는 글자)
10. 「사용 여부」 글자를 스위치 왼쪽에 작게(12px) 둠 — 글자 없이 스위치만 두면 뜻이 안 보여서
11. A2 · A2r 진료항목 라디오는 둘 다 안 고른 상태(브리프 「아무것도 안 고름」). 기본값을 「모든 시술」로 하면 A2 = A5
12. A3 · A3b 는 이름 · 설명 · 주기를 A2 처럼 비워 둠(찾기만 달라지게). 체크 2개는 1판 A3 과 같은 쥬비덤 2개
13. A4 설명 샘플 값 「필러 시술 뒤 붓기 · 멍 확인」 (가짜 값 — 지어 넣음)
14. A4 표 = 검색 「필러」 · 칩 「시술」 상태로 12행 중 11 체크. 수정 모달을 열었을 때 찾기의 처음 상태(빈 검색 / 「선택한 것만」 켬 등)는 정하지 않았다
15. 「선택한 것만」 켰을 때 전체 체크 = 보이는 행 기준(A3b 에서 체크됨). 검색 결과 전체 기준으로 할지
16. 검색어를 비웠을 때 표에 무엇이 나오는지는 1판처럼 미정
17. 모달을 열면 닫기(×) 버튼에 포커스 링이 보인다(dialog 기본 포커스 — 1판 · 시술실 관리 모달과 같음)
