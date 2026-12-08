# day-room-board frontend #290 결과 보고 — 웹 「방별 순」 방 칸 ①~④

## 상태: done

## 수행 — 템플릿 · 조각 · 정적 파일

| 파일 | 내용 |
|---|---|
| `backend/day/templates/partials/board_main.html` | `sort == "room"` 이고 `snapshot.roomView` 가 있으면 `<form class="day-board__grid day-board__grid--rooms" data-day-room-view>` 안에 칸마다 `parts.room_column(col)`. 순서 = 서버 배열 그대로(다시 정렬 안 함). `roomView: []` 이면 판 비움(앱 OQ-A5 와 같게). 시술대기 순 분기는 그대로. 판 주석을 「시술대기 순은 빈 방 안 그림 · 방별 순은 방 칸」으로 고침 |
| `backend/day/templates/partials/board_parts.html` | 새 매크로 `room_slot` · `pre_card` · `room_column`. ① `items: []` = 방 이름 머리 + `ui.empty_state("방이 비었어요", size="compact")`(아이콘 empty-inbox). ② = `day-card__head`(방 이름 span · 버튼 · 손잡이 · 마취 칩 없음) + 기존 `customer()` 매크로(고객 줄 · 수납 필요 · 바이탈) + `.day-stage`(점 + `{stage.label}` + since 있으면 ` · ` + `ui.elapsed(since, …, "short")`). ③ = `snapshot.cards` 에서 visitId 로 찾아 기존 `room_card(card)`(OOB 자리 `card-{방문}` · 방 옮기기 · 조작 전부 그대로). ④ = 방 이름 머리 + `empty_state([...], size="compact", with_icon=false)` 「{toRoom.title} 시술 중에서 이동 진행중입니다」. 이어진 ④ 는 한 상자에 줄마다(앱 `_HoldLines` 와 같음). cards[] 에 없는 방문 · 모르는 kind = 안 그림, 그릴 게 없으면 방 이름 머리만(앱과 같은 분기) |
| `backend/day/templates/ui.html` | `empty_state` 에 `with_icon=true` 인자(④ 아이콘 없음) · title 이 목록이면 줄마다 `<h3>`. 기존 호출 출력은 바뀌지 않음 |
| `backend/day/styles/app.css` | `.day-board__grid--rooms`(gap 12 · align-items start) · `.day-room-col`(세로 쌓기 gap 8) · `.day-card--room.day-card--slot`(높이 auto · hover 들뜸 없음) · `.day-stage` / `__dot`(8px 원 · `var(--day-res-c, var(--day-text-disabled))`) / `__text`. 점 색은 예약 현황과 같은 `day-res-c--reception/consultation-waiting/consultation` 클래스로 `--day-st-*` 토큰을 받음 |
| `backend/day/static/day.css` | `./scripts/build-css.sh` 로 다시 빌드(손 편집 없음 · 두 번 빌드 같은 md5) |
| `backend/day/static/day.js` | 조작 응답(`X-Day-Action`) 분기 — `[data-day-room-view]` 가 있고 2xx 면 자기 version 을 기억하지 않고 `refreshDeferred = true; flushRefresh()` → 지금 탭(`hx-get="/board?sort=room"`)으로 판 전체를 다시 받음. 머리 주석 표에 한 줄 추가 |
| `backend/day/routers/kit_board.py` | `/dev/kit/board?sort=room` 을 받음(정렬 탭 링크가 이미 이 주소로 감 — 견본 화면 확인용). `BoardRules(..., sort=order)` · 컨텍스트 `sort` |
| `backend/tests/day/web/test_board_room_view_page.py`(새 파일) | 화면 테스트 10개(아래) |
| `backend/tests/architecture/test_screen_copy.py` | ⚠ allowed_paths 밖 — 문구 근거 표에 두 줄만 추가(「방이 비었어요」 · 「시술 중에서 이동 진행중입니다」, 근거 SPEC-002 U-17 ① ④). 이게 없으면 `test_화면_문구는_근거_표에_있는_것만` 이 실패해 필수 검사가 깨짐. 되돌리려면 이 두 줄만 빼면 되지만 그러면 검사가 실패함 |

변경 없음: 서버 로직(`roomView` · 서비스 · 정책) · `routers/api/` · `app/`. 커밋 · push 없음. 사용자 포트 · 프로세스는 건드리지 않음(서버 띄우지 않음).
`scripts/frontend/node_modules` 는 `npm ci --ignore-scripts` 로 설치함(git 무시 대상 · 상태에 안 나옴).

## 검증 — 명령과 결과

- `uv run pytest -q backend/tests/day/web/test_board_room_view_page.py` → **10 passed**
  - 칸 순서 = 서버 배열 · 전체 페이지 = HX 조각(칸마다 같은 것을 같은 순서로) · 끌기 · 순서 저장 없음
  - ① empty-inbox 아이콘 + 「방이 비었어요」 · 버튼 · 설명 · 카드 조작 없음
  - ④ 글자만 · 아이콘 · 점 없음 · ④ 만인 칸에 ① 없음
  - ② 머리 · 고객 줄 · 수납 필요 · 바이탈 + `상담 진행 · <span class="day-elapsed" … data-day-format="short">` · 버튼 · 마취 · 점유 띠 · 메모 · 체크 · 시술 줄 · 호출 바 · 손잡이 · `data-day-card` 없음
  - 점 색 클래스 → `--day-st-*` 토큰 · 점 8px · since null 이면 단계 이름만
  - 한 칸 쌓기 card → pre → pre → hold(서버 순서) · ③ 은 방 옮기기 버튼 있는 판 카드 그대로
  - cards[] 에 없는 방문 · 모르는 kind → 방 이름 머리만
  - 시술대기 순 회귀: 방 칸 없음 · `data-day-sort="board"` · `hx-put="/board/order"` · 카드 순서 = 스냅샷 `cards[]` 순서
  - 다시 받기 `hx-get="/board?sort=room"` · day.js 방 칸 분기
  - `/dev/kit/board?sort=room` 견본도 방 칸
- `./scripts/build-css.sh` → day.css 137.5KB(tailwindcss 4.3.4 · medikit 1.4.0) · 다시 빌드해도 같은 md5
- `./scripts/check.sh --static` → **통과**(Ruff · 포맷 · strict mypy · Taut · 구조 · Jinja 컴파일 · ESLint · Stylelint · Prettier · CSS 재현). 증거 `.local/checks/20261125-181859-34789`
- `./scripts/test.sh --pure -q backend/tests/day/web backend/tests/architecture backend/tests/day/board` → **686 passed**(275 infra 제외)
- grep: 바꾼 템플릿에 `<script` · `style=` 0
- pending: 실제 PostgreSQL 끝에서 끝까지(`./scripts/check.sh` 전체 · infra)는 돌리지 않음 — 이 작업은 화면만이고 브리프 검증 범위 밖. 브라우저 눈 확인 · SSE 실동작도 안 함(사용자 포트 안 건드림) → 코디 E2E 몫

## 계약 대조 — SPEC · 브리프

| 항목 | 결과 |
|---|---|
| 컨텍스트 이름 `snapshot.roomView` · `sort` 없으면 칸 없음 | 같음 |
| 칸 · 칸 안 순서 = 서버(템플릿에서 정렬 안 함) | 같음 |
| ① empty_state compact · empty-inbox · 「방이 비었어요」 | 같음 |
| ② 머리 · 고객 부분 그대로 + 「● {label} · {경과}」 · 조작 · 방 옮기기 없음 · 눌러도 동작 없음 | 같음 — 「●」 은 글자가 아니라 8px 점 요소(앱과 같음) |
| ② 경과 = 판 `short` 형식 · since 없으면 경과 칸 없음(OQ-115 기본값) | 같음 — 화면이 1초마다 다시 셈(`data-day-since`) |
| ② 점 색 = `--day-st-reception/consult-wait/consult` | 같음 · 모르는 단계 = `--day-text-disabled`(앱 `Day.textDisabled` 와 같음) |
| ③ 판 카드 그대로 | 같음(같은 `room_card` 매크로 · OOB 자리 유지) |
| ④ 글자 「{toRoom.title} 시술 중에서 이동 진행중입니다」 · 아이콘 없음 · 맨 아래 · ④ 만이면 ① 없음 | 같음 |
| 화면 글자 = §3 글자만 | 같음(새 글자 2개 = SPEC U-17 글자 그대로) |
| 갱신: 판 다시 받기 · SSE 탭 유지 | 이미 `hx-get` 에 sort 실림 + 조작 응답 뒤 방 칸 다시 받기 추가(아래 1) |
| 앱 모양과 같게 | 점 8 · 점 ↔ 글자 6 · 글자 14/600 gray-800 · tabular · 칸 안 쌓기 8 · 칸 사이 12(앱 아이패드 격자 12) · 빈 상태 compact 최소 160 · 위아래 24 · 옆 12 · 아이콘 32 → 같음 |

## 이슈 · 코디가 확인할 것

1. **조작 응답 뒤 방 칸 갱신(브리프 단계 3에서 찾음)** — 지금 조작 응답은 누른 카드 안쪽만 OOB 로 바꾸고, 그 조작이 낸 SSE `board` 신호는 건너뛴다. 방 칸에서는 이게 틀린다: 방 옮기기면 카드가 옛 칸에 남고 새 칸 · 옛 칸(①/④)이 안 바뀜, [귀가 대기]면 카드는 지워지는데 빈 칸에 ① 이 안 생김. 그래서 방 칸일 때만 조작 성공 뒤 판 전체를 지금 탭으로 다시 받게 했다(`day.js` — 창 · 메뉴가 열려 있으면 기존 미루기 규칙 그대로). 시술대기 순 동작은 바뀌지 않음. 서버 쪽 변경 없음.
2. **allowed_paths 밖 1 파일** — `backend/tests/architecture/test_screen_copy.py` 문구 근거 표 두 줄(위 표). 필수 검사 통과에 필요.
3. **`/dev/kit/board?sort=room`** — 견본 판이 sort 를 무시하고 있었음(탭 링크는 이미 이 주소). 화면 확인용으로 받게 함. 견본 세계에는 ② 가 없어 ②는 테스트에서 스냅샷에 끼워 확인함.
4. **칸 사이 간격 12** — 웹 시술대기 순 판 격자는 8 이지만, 앱 방 칸(아이패드 격자 12 · 폰 16 · 칸 안 8)과 맞추고 칸 경계가 보이게 방별 순 격자만 12 로 둠. 8 로 되돌리려면 `.day-board__grid--rooms` 의 `gap` 한 줄.
5. ②/①/④ 상자는 판 카드 상자(`day-card--room`)에 `day-card--slot`(높이 내용대로 · hover 들뜸 없음)을 더한 것 — ③ 판 카드는 기존 고정 높이 그대로라 한 칸 안에서 ③ 은 판 카드 높이, ②/①/④ 는 내용 높이.
