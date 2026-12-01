# code-1 frontend(웹) 결과 보고 — Delivery #306 ~ #309

## 상태: done (커밋 · push · PR 없음 · 워크트리 변경만)

## 바꾼 파일(내 층만)
- `backend/day/static/day.js` · `backend/day/styles/app.css` · `backend/day/static/day.css`(빌드 산출 · 재빌드 1회 · `--check` 같음)
- `backend/day/templates/partials/` — `reservations_parts.html` · `reservations_detail.html` · `reservations_display.html` · `reservations_book.html` · `customer_chart.html` · `customer_info.html`
- 화면 테스트: `backend/tests/day/web/test_reservation_fix2_screen.py`(새 4) · 고침 `test_reservation_detail_screen.py`(이전 방문 fixture 새 키) · `test_reservation_detail_display_screen.py`(health 뱃지) · `test_reservation_detail_stages_screen.py`(round · 표 아래 [시술만 진행])
- 라우터 변경 없음

## 묶음별
### A 현황판(#306)
- day.js: 행 단위 `RES_ROW_MIN = 30`(대체식 · 옛 조각 대체 행 · 줄 띠 = 분/30 × 기본 높이) · `--day-res-slot` 140 → **70**(app.css · 폴백 값도 70) · `reservations_parts.html` 옛 조각 `ROW` 30.
- 미리보기(새 예약 · 옮기기 같은 함수) = Rule 15 ⓑ: 새 `resGhostSeat` — 시작 행 첫 줄부터 겹친 카드 뒤 가장 앞 빈 자리(0~4) · 5 자리 차면 그 행 다음 줄(아래 줄은 시작 행 카드만 셈 · 첫 줄은 ⓖ 처럼 행 넘어 이어진 카드 포함). ⓒ ⓔ: `resLayout` 을 `resGeom(sched, ghost)`(픽셀 배치) + 스크롤로 나눠, 미리보기가 들면 그 행 `lines` 를 늘리고 그 열 폭을 미리보기 자리 수로 다시 셈 · 미리보기가 사라지면(`resGhostOff`) 서버 값으로 다시 그림(스크롤 위치 안 건드림).
- `[+]` 칸(resFreeLane)은 그대로.
### D 문진 /q(#309)
- 국가번호 = 고르기 칸(`<select class="ms-input">` · 첫 빈 option · 목록 = 응답 `dialOptions[{code,label}]`) · 처음 값 = 미리 채움이 목록 안일 때만(아니면 선택 안 됨) · 번호 칸 phoneFormat 그대로(select 값으로 `-`).
- 번호 있고 국가번호 빈 값 = [다음] 꺼짐(꺼진 이유 글자 없음) · 보낼 때 `countryCode` · `phoneNumber` 숫자만.
- 메신저 질문 = 저장된 한국어 제목 전체 `사용 중인 메신저 (복수 선택 가능)` 비교 · 「없음」 아닌 선택지 켜면 아이디 글 칸(자리 글 비움) → 그 답 `subText`(isSubText 선택지는 지금 그대로).
- 쪽 제목 = `>>` 앞부분(번역 포함) · 맨 위로 = 쪽 · 화면이 바뀔 때만(선택 · 체크 다시 그림은 위치 그대로) · 모든 복수 질문 「없음」 ↔ 다른 답 배타.
### C 상세(#308) — 코디 확정 키 `code-1-contract-c-web.md` 그대로
- 건강정보 = `d.health` list[str] → `ul.cc-risk` + `ui.badge('warning','sm')`(고객 차트 뱃지와 같은 꼴 · 값만) · 비면 빈 자리. 고객 차트 · 고객 정보 `risks` = `{% for value in risks %}`.
- 이전 방문 카드: 날짜 옆 작은 `reception_at` · 「시술」 = `procedure_doctors|join(" · ") ~ " 원장"`(없으면 빈칸) · 받은 시술 아래 `skipped` = 흐리게 + 배지 `미진행`(content_badge neutral xs) · 「수납」 = `paid` 0 이면 줄 숨김(` 원` 꼴 = 지금 상세 `won()`) · 「귀가 사유」 있을 때만.
- 회차 = `t.round`: `used` 있음 → `<em data-day-res-round=used><b>used</b>/total</em>`(「오늘」 ✓ 면 day.js 가 `used+1` 파랑 `is-today`) · `used` null → `current/total` 검은색 · 「회」 없음 · 숫자 색 tertiary → primary(검은색).
- ⑭: 「오늘」 체크 늘 켜짐(서버 `ed.today_check` · wait 때만 잠김) · ✓ 하나라도 → 표 바로 아래 [시술만 진행](바닥 줄 체크 꼴 그대로 옮김 · 바닥 줄에서 없앰) · ✓ 다 풀면 숨고 꺼짐 · 켜면 오더 메모 · 초진 RP-05 그대로.
- ⑬: [문진 QR] · [여권 스캔](같은 매크로) · [예약 변경] · [예약 취소] = `ui.btn('outline','ss')` · `.day-res-dt__ss2` CSS 지움.
- 신분 = 템플릿 그대로(`id_checked` · `ed.scan` — 서버 판정만 바뀜).
### B 쓰기(#307)
- ⑧ 먼저 넘김: 템플릿이 `d.pending.action` ∈ {reception · consultation_waiting · procedure_waiting · discharge} 면 머리 = 다음 단계 모양(discharge → 귀가 완료) · 바닥 단계 버튼 자리 = `보내는 중…`(꺼짐 · `data-day-res-sending`) · 나머지 쓰기는 지금 잠금 그대로. day.js: 단계 쓰기 `day:res-queued` 받으면 상세를 바로 다시 받음 → 반영 대기 모양 · kos_failed / write_confirmed 때 지금처럼 다시 그림(반영 대기 풀리면 앞 단계로).
- ⑪ 등록 창: [예약 등록] · [저장 후 예약 등록] 빠진 칸 = `aria-disabled` + 툴팁 `{빠진 칸} 남음`(칸 이름 = 이름 · 국적 · 연락처 · SNS · 고객 · 예약일 · 예약 시간) · 누르면 빠진 칸 깜빡임 · 결과 기다림은 지금처럼 `disabled` · htmx:confirm 로도 막음. 국가번호 고르면 국적이 빈 때만 채움 — 짝 = 템플릿이 `b.dials`·`b.nationalities` 로 번호 하나에 나라 하나인 것만 싣는 `data-day-res-dial-nation`(「1」 = 미국 · 캐나다 → 짝 없음).
- ⑱ 토스트: `showToasts` 안 `toastDedupe` — `#day-toasts` 에 들어온 뒤(입구 무관 · MutationObserver 포함) 같은 글자 앞 장 지움 → 새 장이 맨 앞 · 시간 다시 셈 · `.day-res-fail__retry` 달린 토스트는 합치지 않음.
- ① 409 `reservation_overlap` = 화면 새 처리 없음(지금 `resWriteRefused` — 창 · 모드 그대로 · 잠금 풂 · 글자 비움).

## 검증
- `uv run pytest -q` 화면 테스트(fix2 새 4 · detail · display · stages · reservations_screen · public_pages) = **87 passed**(1회 · 그 전 발견 실행에서 의도한 변경 4건 실패 → 테스트 고침).
- CSS 빌드 1회 + `build.mjs --check` 같음 · ESLint · Stylelint · Prettier 통과 · 프런트 JS 스위트 `node --test tests/*.test.mjs` **154/154 pass**(참고 — 도구는 `day-room-board` 워크트리의 같은 lock node_modules 를 잠깐 symlink 해서 쓰고 지움).
- ruff check · format · mypy(바꾼 테스트 4파일) 통과.
- 인라인 `<script>` · `style="` 추가 0(바꾼 템플릿 6) · eval 0.
- 사용자 포트 · 프로세스 안 건드림. 실물 e2e(브라우저 눈 확인)는 안 함 → pending(코디 e2e).

## 계약 대조
- A 서버 값 이름 그대로 · 미리보기만 화면 셈 · 기본 높이 70. /agency 는 서버 rows 그대로 그려 JS 변경 없음.
- D `dialOptions` · `phone.countryCode` 숫자 · `subText` 그대로. 400 `phone.countryCode` 는 화면이 먼저 막음(서버 응답 화면 처리 = 기존 제출 실패 글자).
- C 키 = 코디 확정 표 그대로 · `risks` list[str](추가 절).
- B `보내는 중…` 글자 = SPEC(OQ-D63). op 출처 · last_error 는 화면에 안 보임.

## 사용자가 실물에서 만날 자리 · 미결
1. ⑪ 「연락처 또는 SNS」 하나 필수 → 빠지면 툴팁 `연락처 · SNS 남음`(칸 이름 그대로 둘 다 적음) · 고객 미선택 = `고객 남음`(칸 머리 「고객」) — 「사용자 확인」.
2. ⑯ 취소 작업 회차 = `current − 1` 은 **서버가 셈한 current 를 그대로 그림**(템플릿은 빼지 않음) — backend 가 취소 행에 이미 뺀 값을 주는지 확인 필요.
3. ⑧ 표 카드 「다음 단계 모양」은 서버 표 값(반영 대기 사본)에 달림 — 웹 표는 받은 값으로만 그림. 상세 모달은 위처럼 됨. 「일부 성공」 화면 = 서버 다시 그리기(스냅샷 C) 그대로.
4. ⑬ [여권 스캔] 도 같은 매크로라 outline ss 로 바뀜(SPEC 은 세 버튼 명시).
5. 미리보기 열 폭 다시 셈 = 미리보기가 움직일 때마다 열 폭 · 행 높이가 바뀜(끌기 중 표가 출렁일 수 있음 — 눈 확인 필요).
6. `scripts/frontend/tests`(JS) · `tests/architecture` 는 내 경로 밖이라 고치지 않음 — 현재 JS 154 통과.
