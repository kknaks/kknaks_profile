# 리뷰 리포트 — day-happycall-schedule / code 재검수 (2026-12-11)

- 대상: `CENTURION_DAY/day-happycall-schedule` 미커밋 변경(base `e10ee459`) — backend 고침 4 · frontend 고침 1
- 기준: `review-code-1-report.md`(F1 · W1~W17) · 처분 `be-fix-4-instructions.md` · `fe-fix-1-instructions.md`(W6 · W10 · W16 처분 없음) · 워커 보고 2 · SPEC-014 §2 · §3
- 방법: 읽기 전용. 시험은 직렬로 다섯 파일만 돌렸다.
  - `scripts/test.sh --pure --workers 1`: `test_happycall_rules.py` · `web/test_happycall_screen.py` → **35 passed** · `architecture/test_web_rules.py` · `test_screen_copy.py` → **30 passed**
  - `scripts/test.sh --workers 1`(infra): `emr/test_happycall_sync_wiring.py` · `board/test_happycall_board_wiring.py` · `test_happycall_db.py` → **14 passed**
  - 영수증 hash: 1차 때 쓴 독립 스크립트(`/private/tmp/claude-501/fv-audit/recompute.py` · 저장소 import 없음)로 다시 계산했다.
  - 배선 시험은 「배선 한 줄을 지우면 깨지나」를 코드를 읽어 따져 봤다(코드는 고치지 않았다).

## 판정: **WARN** (FAIL 0 · WARN 6)

- **F1 은 풀렸다.** 상세 JSON 과 템플릿이 같은 가린 DTO 하나를 쓴다.
- 처분 14건 가운데 그대로 된 것이 10건이다. 처분과 다르게 됐지만 받아들일 만한 것이 1건(W17 가드 판정 = 이름 칸)이다.
  일부만 된 것이 3건(W1 시험 · W5 시험 · W17 ② 배선)이고, 모두 **시험 쪽**이다.
- 고치며 새로 생긴 문제 중 막을 것은 없다.
  - 공용 `inhouse_card` 를 바꿨지만 원내 현황 · 예약 현황 출력은 같다.
  - 영수증에 묶인 파일은 하나도 바뀌지 않았다(hash 79 항목 일치 · bad 0).

---

## FAIL

없음.

---

## WARN

**R1. W17 — 현황판 배선 시험은 입구 ② 줄을 지워도 초록이다(처분 「`home()` · `undo_home()` 배선」 미달)**
- 자리: `backend/tests/day/board/test_happycall_board_wiring.py:79-98`
  - 이 시험은 `sync_happycall.on_discharge` · `drop_unsent` 를 **모듈 속성째** 엿보기로 바꾼다.
  - 그리고 fixture 가짜 확인(`conftest.py:323-324 kos_accepts` → `write_settle.apply_stages`)을 입구 ③ 자리(`happycall_settle.before/after`)로 감싼다.
- 생각 실험 ①: `board_tasks.py:257`(`await sync_happycall.on_discharge(...)`)을 지운다.
  - fixture 병원은 KOS 연결이라 savepoint 가 되돌려진다.
  - 그 뒤 ③ 이 `before`(되돌려진 단계) → `after`(`procedure_done`) 바뀜을 본다.
  - 그래서 `replay` → `on_flow` → `on_discharge` 가 **같은 엿보기**를 부른다(`sync_happycall.py:249-250` · 같은 모듈 전역 이름).
  - `("discharge", visit)` 가 기록되고 줄도 1 이 된다. **시험은 초록이다.**
- 생각 실험 ②: `board_home.py:57`(`drop_unsent`)을 지운다.
  - ③ 이 `procedure_done → 앞 단계` 바뀜을 보고 `on_flow` → `drop_unsent(session, [vid], HAPPYCALL, now)` 를 부른다.
  - 같은 튜플이 기록되고 줄은 0 이 된다. **초록이다.**
- 생각 실험 ③: 운영 ③ 자리를 지운다(`emr_sync.py:67-69` 훅 등록 · `:407-412` · `schedule_signal_confirm.py:294-297`).
  - 이 시험은 자기 손으로 ③ 을 둘러 붙이므로 운영 배선을 지나지 않는다.
  - 다른 시험은 `happycall_settle.before/after` 를 직접 부른다(`test_happycall_db.py:186-225`).
  - **세 자리 모두 지워도 초록이다.** 훅 등록 순서(앞 훅 → 재생 → 뒤 훅)를 바꿔도 초록이다.
- 그래서 지켜지지 않는 것: ② 는 **연결 안 된 병원**(savepoint 없음)에서는 줄을 만드는 유일한 입구다. 그런데 그 배선이 시험으로 지켜지지 않는다.
- 권장(둘 중 하나 이상):
  - 엿보기 기록을 `kos_accepts` 전 · 후로 나눈다. `kos_hold` fixture 로 확인을 멈춘 상태에서 ② 호출을 단언하거나, 기록 수 = 2(② + ③)를 단언한다.
  - 연결 안 된 병원으로 `home()` → 줄 1 · `undo_home()` → 줄 0 을 본다.
  - 운영 ③ 은 아래 R2 의 `kos_worker` 길로 덮는다.

**R2. W1 — 처분 「`confirm_sent` 로 `home()` 뒤 줄이 생기는 infra 시험」은 없다**
- 자리: `backend/tests/day/emr/test_happycall_sync_wiring.py:66-75`
  - 이 시험은 전제 두 가지를 확인한다: `pending_guards == {}` 단언, 그리고 되돌려진 DB 단계 위에 KOS 귀가 사본을 `apply_schedules` 로 넣으면 ① 이 바뀜을 본다.
  - `write_confirm.confirm_sent` → `_read_visit` → `save_visit_snapshot` 길은 지나지 않는다. 워커도 보고에서 그렇게 밝혔다.
- 이 시험은 할 수 있었다. 현황판 fixture 에 이미 진짜 worker 회차 길이 있다.
  - `conftest.py:333-335 KOS_WORKER` · `kos_worker` 는 「보내기 · 2xx 뒤 다시 읽기 · 확인 · DAY 쪽 반영까지」를 업체 경계 가짜로 돈다.
  - 이 길로 [귀가 대기]를 누르고 줄 1 을 단언하면 R1 ③ 과 W1 을 함께 덮는다.
- 전제 주석(`happycall_settle.py:11-22`)은 처분대로 들어갔다. 다만 주석이 가리키는 시험 파일 이름 `test_happycall_wiring.py`(`:13`)는 없는 파일이다. 실제 파일은 `emr/test_happycall_sync_wiring.py` 다.
- 지금 코드에서 그 길은 맞게 돈다(1차 W1 분석 그대로). 이 지적은 회귀를 막는 그물에 관한 것이다. 실물 확인은 QA 1번에 남긴다.

**R3. F1 — 가린 전화가 「없음」으로 보인다 · 라우터 배선은 시험이 없다**
- 가림 자체는 맞다.
  - `routers/customer_happycall.py:116-119` 에서 서비스 결과를 `visible_contacts(…, access_for(view).phone)` 로 한 번 가린다.
  - 그 결과(`detail`) 하나를 템플릿(`DETAIL`)과 `detail_json=display.detail_payload(detail)`(`:127-128`)이 함께 쓴다. **상세 JSON · 템플릿 둘 다 가려진다.**
  - 이메일 · SNS 는 그대로다. 기존 `customer_info.html:65-66` 과 같다.
  - 목록 조각과 목록 JSON 에는 전화 칸이 없다(`grep phone` 결과 0).
  - 새 탭 `?detail=` 길(W13)도 같은 라우트를 지난다.
- 다른 점: 기존 고객 화면은 권한이 없으면 **줄 자체를 뺀다**(`customer_info.html:64` `{% if can_view_phone %}`). 상세는 `kv("전화", None)` 이라 **「전화 없음」 · 「보조 없음」**으로 보인다(`customer_happycall_detail.html:35-36` · `:10`).
  - 간호 직무 직원은 「이 고객은 번호가 없다」로 읽게 된다. 연락이 일인 화면이라 잘못 읽을 여지가 크다.
  - 권장: 권한 여부를 템플릿에 넘겨서 줄을 빼거나 「권한 없음」을 보인다. 글자를 새로 지어야 하면 사용자 확인 대상이다.
- 시험: `test_happycall_rules.py:201-217` 은 순수 `visible_contacts` 만 본다. `:116-119` 호출을 지워도 초록이다.
  - 권장: 간호 직무 세션으로 `GET /customers/happycall/visits/{id}` 를 부르고 전화 글자 · `data-hc-detail-data` 에 번호가 없음을 단언한다(화면 시험 하나).

**R4. W5 — query-count 시험이 `apply_schedules` 가 아니라 `judge_remind` 를 잰다**
- 자리: `backend/tests/day/test_happycall_db.py:240-251`. 사용 중 리마인드 0 · 방문 20(예약 · 취소 섞음) → `judge_remind` 1 질의.
- 처분은 「`apply_schedules` query-count 시험 하나」였다.
  - 지금 시험으로는 `apply_schedules` → `_happycall` 의 방문별 `on_flow`(바뀜 없으면 0 질의 — `sync_happycall.py:248-252` 를 읽어 확인)가 지켜지지 않는다.
  - ① 의 귀가 N 건 N+1(`on_discharge` 4~5 질의 × 귀가 수)도 회차 기준으로 지켜지지 않는다.
- 코드 쪽 고침은 맞다: `has_active` 한 질의가 앞에 서고(`sync_happycall.py:327-328`), 0 이면 `drop_unsent` · `_types` 를 하지 않는다.

**R5. W3 — 「`or now` 를 다시 넣어도」 잡는 시험이 없다**
- 코드는 처분대로다: `sync_schedules.py:667` 은 `row["flow_step_at"]` 를 그대로 넘기고, `on_flow` 는 `at is None` 이면 만들지 않는다(`sync_happycall.py:249`).
- 시험(`test_happycall_db.py:229-237`)은 `on_flow(at=None)` 을 직접 부른다.
  - 배선 시험(`test_happycall_sync_wiring.py:69-75`)은 `flow_step_at = home_at = now` 라서 둘을 가르지 못한다.
  - 그래서 `:667` 에 `or now` 가 돌아와도 초록이다.
- 권장: 배선 시험에서 `flow_step_at=None` 인 귀가 사본으로 줄 0 을 단언하거나, `now` 와 다른 단계 시각을 넣는다.

**R6. 상세를 닫지 않고 거르기를 바꾼 뒤 체크하면 앞 상세가 다시 열린다(작음 · 이전부터 있던 흐름이 W13 으로 커짐)**
- 자리: `js/happycall.js:9,67,86-94`
  - 거르기 폼 · 「지우기」는 `#hc-main` 을 통째로 바꾸고 주소를 push 한다(`customer_happycall_list.html:19,44`). 이때 `hcDetailUrl` 은 비워지지 않는다.
  - 그 뒤 발송 체크 → `hcReload` 가 `keep = hcDetailUrl` 로 **닫힌 앞 상세를 다시 연다.**
  - 그리고 이제는 주소에 `?detail=` 까지 다시 넣는다(`:81`).
- 권장: htmx 교체 뒤(`htmx:afterSwap` 대상 `#hc-main`) 또는 `hcReload` 밖 교체에서 `hcDetailUrl = null` 로 둔다.

---

## 처분별 대조

| # | 처분 | 결과 | 근거 |
|---|---|---|---|
| F1 | 전화 · 보조 가림 · 시험 | **있음**(R3: 글자 · 라우터 시험) | `routers/customer_happycall.py:116-119` · `presentation/happycall.py:195-199` · JSON · 템플릿 같은 DTO |
| W1 | 머리 주석 + `confirm_sent` infra 시험 | 주석 있음 · **시험 어긋남**(R2) | `happycall_settle.py:11-22` |
| W2 | 재생 앞/뒤 · 바뀐 방문만 · settle_hook 도 | **있음** | 아래 |
| W3 | 단계 시각 없음 = 안 만듦 | **있음**(R5 시험 틈) | `sync_happycall.py:249` · `sync_schedules.py:667` |
| W4 | 모르는 방문 404 = 짧게 한 번 더 · 그래도면 무시 | **있음** | `schedule_future_visit.py:97-100,112-117` · `:183-186` info · 시험 `test_happycall_rules.py:267-282`(재시도를 빼면 `calls == ["read"]` 로 깨짐) |
| W5 | 사용 중 종류 한 질의 · apply_schedules query-count | 코드 있음 · **시험 어긋남**(R4) | `sync_happycall.py:327-328,444-456` |
| W7 | 목록 · 상세 `require_active_staff` | **있음** | `happycall_list.py:69,254` |
| W8 | 해소된 열린 충돌 지움 · 순수 시험 | **있음** | `policies/schedule.py:325-330` · `schedule_writes.py:209-216` |
| W9 | dry-run 도 유형 없는 병원 = 종료 0 | **있음** | `schedule_convert.py:106` |
| W11 | 화면 글자 → presentation | **있음** | `presentation/happycall.py` · `happycall_list.py:50,135` · `happycall_settings.py:82-83`(Taut `use_case → presentation` 허용 · `taut.toml:53`) |
| W12 | 고객 카드 = `inhouse_card` · 「없음」 유지 · 회귀 0 | **있음** | `customer_happycall_detail.html:24-32` · 아래 「공용 부품」 |
| W13 | 새 탭 = 껍데기 + 상세 열림 · 라우트 바꿈 없음 | **있음**(R6) | `customer_happycall_list.html:13,57,60` · `happycall.js:155-162` |
| W14 | 두 번 붙지 않음 | **있음** | `happycall.js:64-84` — `runtime.text` 같은 주인 · 열쇠 = 앞 요청 Abort(`runtime.js` `own → dispose`) + `hcDetailUrl` 비교 + `replaceChildren` |
| W15 | `.cc-calendar-*` 덮어쓰기 제거 | **있음** | `styles/happycall.css` 에서 `cc-calendar` 0건 · 시안 차이 5건은 fe 보고에 목록으로 있음 |
| W17 | 배선 시험(① · ② · mark_gone · refresh_future_visit · 가드 = 종류) | ① · mark_gone · refresh 있음 · **② 어긋남**(R1) · 가드 = 이름 칸(받아들임) | 아래 |

### W2 — 재생 앞/뒤 훅(맞음)
- `outbox_delivery._confirm_now` 는 등록 순서대로 훅을 돌고(`outbox_delivery.py:293-297`), 모든 훅이 같은 `locked` 를 받는다.
  - 등록 순서는 `before_hook` → `write_settle.apply_stages` → `settle_hook` 이다(`emr_sync.py:67-69`).
  - 앞 단계는 `session.info` 에 담아 넘긴다(`happycall_settle.py:54,62`). 다음 확인 때 앞 훅이 늘 덮어쓰므로 남은 값이 섞이지 않는다.
- `run_schedules`: `outbox.confirm` 뒤, 재생 바로 앞에서 `before` 를 잡는다. `applied` 일 때만 `after` 를 부른다(`emr_sync.py:407-412`).
- signal confirm 도 같은 모양이다(`schedule_signal_confirm.py:294-297`).
- `replay` 는 앞 단계와 뒤 단계가 다른 방문만 `on_flow` 한다(`sync_happycall.py:420-441`). 지금 상태로 다시 판정하지 않는다.
- 시험 `test_happycall_db.py:204-226` 은 **진짜** `write_stage.apply`(단계와 무관한 칸)로 재생한다. 주기를 더한 뒤에도 줄 1 그대로이고 `after == 0` 이다. 1차 W2 실패 장면이 닫혔다.

### W17 — 배선 생각 실험 결과
| 지운 줄 | 깨지는 시험 |
|---|---|
| `sync_schedules.py:395` `_happycall(...)` | `test_happycall_sync_wiring.py:63` ✔ |
| `_happycall` 의 `before.flow_step` → None | `:75` ✔ |
| `kos_deleted` 계산 | `:85` ✔ |
| `mark_gone` 의 `deleted_at` UPDATE · `drop_unsent` | `test_happycall_db.py:418-422` ✔ (1차 `deleted_at is None` 단언은 고쳐졌다) |
| `refresh_future_visit` 의 W4 한 번 더 | `test_happycall_rules.py:282` ✔ |
| `_save` 의 `snapshot_started_at=started` | `test_happycall_rules.py:306` ✔ |
| `board_tasks.py:257` ② | **없음**(R1) |
| `board_home.py:57` ② 되돌림 | **없음**(R1) |
| `emr_sync.py:67-69` · `:407-412` · `schedule_signal_confirm.py:294-297` ③ | **없음**(R1) |
| `sync_schedules.py:667` 에 `or now` 다시 | **없음**(R5) |
| `refresh_once` 의 404 → `mark_gone` 분기(`:147-148`) | 없음(작음) |
| 라우터 `visible_contacts` 호출 | **없음**(R3) |

- 가드 판정은 `str(exc) == …` 글자 비교 대신 `exc.name == ext_sync.SNAPSHOT_INCOMPLETE`(`schedule_future_visit.py:170`)로 바뀌었다. `name` 칸은 `ext_sync.py:69` 상수이고 `:462` 에서만 넣는다.
  - 처분은 「예외 종류」였다. 하지만 새 하위 클래스는 Taut 가 고유 `ErrorCode` 를 요구하고, 그러면 영수증에 묶인 `error_codes.py` 를 다시 바꿔야 한다. 워커의 이 이유는 맞다.
  - 메시지 글자가 바뀌어도 깨지지 않는다는 원래 목적은 지켰다. 시험도 「다른 글자여도」로 확인한다(`test_happycall_rules.py:298`). **받아들인다.**

---

## 고치며 새로 생긴 문제 — 확인 결과

**공용 `reservations_parts.inhouse_card`(원내 현황 · 예약 현황) — 출력 무변경**
- diff 는 세 곳뿐이다(`reservations_parts.html:253-270`).
  1. `st = STATES[c.stage.key] if c.stage else none`
  2. 단계 배지를 `{%- if st %}` 로 감쌈
  3. `{%- if caller %}` 갈래 추가(기존 「상담」 줄은 `elif`)
- 기존 호출 두 곳(`reservations_parts.html:238` · `hospital_board_detail.html:18`)은 `call` 없이 부른다. Jinja 에서 `caller` 를 쓰는 매크로를 `call` 없이 부르면 `caller` 는 undefined(거짓)이므로 기존 갈래를 탄다.
- 두 호출 모두 `c.stage` 가 늘 있다. 없었다면 앞 코드의 `STATES[c.stage.key]` 가 이미 오류를 냈을 것이다.
- 공백: 배지 앞은 이미 `{% endif -%}` 가 줄바꿈을 지웠고, 새 `{%- if st %}` 가 지우는 공백도 같은 자리다. 렌더 결과 글자가 같다.
- 시험 `web/test_happycall_screen.py` 15 · fe 보고 화면 시험 575(원내 현황 · 예약 현황 포함) 통과.

**형식 검증 영수증 — 묶인 파일 무변경**
- 독립 재계산 결과:
  - storage AST · 함수 · staged 함수 · spec · model · runner hash **40 항목 모두 일치**
  - `sync_receipts.formal` · `proof` 의 `source_sha256` 불일치 0 · 없는 파일 0 → **bad 0**
- `source-map.json` 이 base 와 다른 곳은 1차 검수 때와 같다(기준 commit · `error_codes.py` hash · overlay `mapper_kos_keys.py ↔ error_codes.py` · 증거 · 평가 hash). 고침 4 · 1 뒤로 더해진 차이는 없다.
- `write_stage.py` · `write_settle.py` · `write_confirm.py` · `outbox_delivery.py` 는 base 와 diff 0 이다. `error_codes.py` 는 1차와 같은 +5 줄이다.
- 입구 ③ 을 재생 함수 **밖**(부르는 쪽 앞 · 뒤 훅)에 둔 설계라 영수증 범위를 건드리지 않는다.

**그 밖에 살핀 것(문제 없음)**
- `happycall.js` 는 `names.js` 에서만 import 한다(`:5`). 인라인 스크립트 · `eval` 은 없다.
- 상세 조각은 `DOMParser` → `replaceChildren` 으로 넣는다. 조각에 `hx-*` 가 없어 `htmx.process` 가 필요 없다.
- `?detail=` 값은 UUID 정규식으로 거른 뒤 경로에 넣는다(`happycall.js:157`). 서버는 모르는 쿼리를 무시하고, 목록 링크는 `detail` 을 빼고 다시 붙인다(`customer_happycall_list.html:13`).
- W4 재시도 1.5초는 Redis 실행 잠금(TTL 60초) 안에서 `asyncio.sleep` 으로 쉰다. event loop 를 막지 않는다.
- 생성물 `static/day.js` 머리에 source · output 지문이 있다. `test_web_rules` 가 통과한다.

---

## 직원이 실물에서 만날 자리 (QA 로컬 e2e — 1차 목록 갱신)

1. **연결 병원(데모 지점)**: 현황판 [귀가 대기] → 6초 안 확인 → 고객관리 오늘 목록에 해피콜 줄이 생기는가.
   - [귀가 대기 취소] → 줄이 사라지는가.
   - 다시 [귀가 대기] → 새 줄이 생기는가.
   - 이 길(`confirm_sent` → ① · 운영 ③ 훅)은 시험이 끝까지 지나지 않는다(R1 · R2). **가장 먼저 본다.**
2. **연결 안 된 병원**: [귀가 대기] → 줄 생김 · [귀가 대기 취소] → 지움. 입구 ② 만으로 도는 길이고 시험 그물이 없다(R1).
3. 해피콜 종류에 7일 주기를 더한 뒤 차트 저장 등 무관한 쓰기를 한다 → 이미 귀가한 오늘 방문에 **새 줄이 없어야** 한다(W2 고침 확인).
4. **간호 · 피부관리 직무 계정**으로 고객관리 → 상세를 연다.
   - 전화 · 보조 번호가 안 보이는가. 개발자 도구에서 `data-hc-detail-data` 의 `phone` 이 null 인가.
   - 「전화 없음」으로 보이는 것을 직원이 「번호 없음」으로 읽는지(R3)도 본다.
5. KOS 가 단계 시각을 주지 않는 귀가는 해피콜 줄이 **안 생긴다**(W3 처분 · SPEC-014 OQ 는 코디가 추가). 데모 KOS 의 귀가에 `flowStepUpdatedDateTimeUtc` 가 늘 오는지 로그로 본다.
6. KOS 데스크에서 **새 미래 예약**을 만든 직후 소켓 → 한 건 읽기 로그가 `saved` 인가(첫 404 뒤 1.5초 재시도 — W4). 리마인드 줄이 생기는가.
7. 미래 예약의 날짜 변경 · 취소 · KOS 삭제 → 줄 날짜 다시 계산 · 지움(`gone`) · 체크된 줄은 남는가.
8. 팀장 v2 충돌 → 같은 칸을 v3 에서 총괄 값과 같게 다시 냄 → 그 칸 빨간 테두리가 사라지고 총괄 [확정]이 되는가(W8 고침 확인).
9. 고객관리 상세:
   - 이름을 ⌘ · 가운데 클릭 → 새 탭에 **껍데기 있는 목록 + 상세 열림**(W13).
   - 빨리 두 번 누름 → 상세 하나(W14).
   - 상세를 연 채 거르기를 바꾸고 체크 → 앞 상세가 다시 열리지 않는가(R6 — 열리면 재현).
10. 고객관리 방문일 달력이 고객 화면의 공용 달력 모양 그대로다(W15). 시안과 다른 5가지는 fe-fix-1 보고에 목록으로 있다. 사용자가 「나중에 공용 부품 교체」로 정했다.
11. 원내 현황 · 예약 현황 고객 카드(단계 배지 · 「상담」 줄 · 경과 분)가 전과 같은가(공용 `inhouse_card` 변경 회귀).
12. 오늘 회차 로그:
    - 해피콜 판정 예외가 섞여 확인 · 동기화가 실패하지 않는가(W6 — 처분 없음 · 감시).
    - 회차 시간이 늘었는가. 사용 중 리마인드가 없으면 판정은 한 질의다.
13. 1차에서 이어지는 항목(바뀐 것 없음):
    - 저장 · 제출 · 확정 실패(400 · 409)에 안내 글자가 없다(OQ-SC-17 · OQ-HC-22).
    - 확정본 없는 달은 회색 빈 판이다(OQ-SC-6).
    - 해피콜 삭제 확인 창에 제목이 없다(OQ-HC-6).
    - 직원 설정 팀 · 직급 글자는 사용자 확인이 필요하다(W10).
    - 12월 변환 dry-run 수를 본다. 근무 유형이 없는 병원도 이제 종료 0 이다(W9).

## 참고 (기존 부채 · 처분 없음)

- W6(해피콜 예외가 확인 transaction 을 같이 되돌림)는 SPEC 「같은 transaction」 그대로다. 감시 항목으로 남는다.
- W10(팀 · 직급 글자)은 사용자 최종 확인 몫이다.
- W16 · 영수증 기준 commit `bdcab46f` 가 HEAD 조상이 아니라 `verification_maintenance formal` 감사가 시작 단계에서 멈춘다. 이번 변경 전부터 있던 문제다.
- 「superseded」 확인(`write_confirm.py:144` · `schedule is None`)은 ① · ③ 어느 쪽도 지나지 않는다. 이 틈은 `happycall_settle.py:21-22` 에 적혀 있다.
- `happycall_settle.py` · 시험 파일 머리 docstring 의 줄바꿈이 문장 중간에서 끊긴다(포매터 흔적 · 읽기만 불편).
