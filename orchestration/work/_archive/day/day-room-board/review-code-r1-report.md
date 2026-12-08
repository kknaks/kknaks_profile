# 리뷰 리포트 — day-room-board / code r1 (2026-11-25 · #289 BE · #290 웹 · #291 앱)

대상 = 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-board` 미커밋 변경 전체(`git diff origin/dev` `de0d0dab` + untracked) · 읽기만. 리포 파일 수정 0.

## 판정: FAIL (F1 하나 — 고치면 WARN)

- FAIL 1 · WARN 9 · LOW 18 (사용자 지시대로 작은 것도 전부 적음 — 심각도만 매김)
- 계약(roomView 이름 · 모양 · 순서) 세 곳 대조 = **같음**. 규칙 41 대상 · 자리 · 건너뜀 · 잠금 · 사본 done · event_log · 늦은 관측 · DAY 경로 = **같음**. X1 ~ X19 = 코드로 하나씩 확인 — **어긋남 없음**(아래 표). 깨지는 곳은 시스템 토큰 「두 번째 401」 한 가지.

### 검증(직접 실행)

- `./scripts/test.sh -q`(격리 인프라 · infra 포함) — 새 시험 파일 5개 + `test_board_rules_rooms` · `test_board_feedback_rules` · `test_board_api_snapshot` · `test_kos_client` · `emr/test_outbox` · `tests/architecture` 전체 → **441 passed (46.5s)**.
- 파일 크기: `schemas/board_responses.py` **700**(상한 정확히) · `policies/board_rules.py` **693** · 나머지 여유. 바꾼 템플릿에 `<script` · `style=` 0.
- 앱 `flutter test` · `check.sh --static` 은 브리프 §7(시험 = `test.sh` 만)에 따라 다시 돌리지 않음 — 워커 보고 수치를 믿음(mobile 428 pass · 1 무관 실패 / frontend static 통과).

---

## FAIL

### F1 · 높음 · 시스템 토큰이 두 번째도 401 이면 쓰기가 **끝없이 pending** — 상한 없음 · 10초마다 강제 재로그인 · 그 방문 뒤 쓰기 전부 막힘
- 담당: **backend**
- 자리: `backend/day/emr/outbox_delivery.py:104-117`(`_deliver`) · `:260-268`(`except StaffTokenRejected` → `PENDING` 되돌림) · 시험이 이 동작을 고정함 `backend/tests/day/emr/test_outbox_system_token.py:136`(`test_새로_받은_시스템_토큰도_401_이면_쓰기는_기다린다`)
- 근거:
  - SPEC-002 규칙 41 ④ 「실패 = 기존 쓰기 큐 규칙(재전송 · `failed` · 같은 방문 뒤 쓰기)」. 직원 토큰 길은 401 → `_end_session` → 다음 회차 토큰 None → `decide_token_wait`(1800초) → failed 로 끝난다(review-doc r2 W2 「영영 pending 아님」 닫힘의 근거). 시스템 길은 `session_id is None` 이라 세션을 끝내지 않고, 다음 회차에도 `_system_token` 이 토큰을 주므로 `token is None` 분기(상한)에 **영영 들어가지 않는다**. `attempts` 도 안 올라 `decide_after_send` 상한에도 안 걸린다.
  - 결과: ① 이 op 은 failed 도 confirmed 도 안 됨 ② `send_pending` 이 이 방문에서 `break` → 같은 방문의 뒤 쓰기([귀가 대기] `PROCEDURE_DONE` · [종료] 등) **영영 안 나감** ③ `room_return_block` 이 반영 대기를 보고 [복귀하기]를 **영영 숨김**(규칙 29) ④ 회차마다 `system_write_token(force=True)` 로 KOS 시스템 계정 재로그인 → 공유 Redis 토큰(C35)을 10초마다 갈아 그 병원 동기화 읽기까지 흔듦.
  - 언제 나나: 시스템 계정에 그 명령 권한이 없어 KOS 가 401 로 답하는 경우 등 — 실물(OQ-110 ⓔ) 미확인이라 배제할 수 없음.
- 고칠 방향: 시스템 출처 op 의 **두 번째 401 은 보내기 오류로 본다**(`decide_after_send(op, supported=True, error="system token rejected")` → attempts++ → 재전송 · 상한 뒤 `failed` + 기존 뒤 쓰기 규칙) — 또는 시스템 출처는 첫 401 시각부터 `token_wait_seconds` 상한을 같이 건다. 어느 쪽이든 「force 재발급은 한 op · 한 회차에 한 번」. 시험 `:136` 을 「상한 뒤 failed · 뒤 쓰기 막힘 규칙과 같다」로 바꾸고, 「두 번째 401 이 이어져도 재발급은 회차당 1번」 시험 1건 추가.

---

## WARN

### W1 · 중간 · 자동 완료가 예외를 내면 **10초 일정 회차 전체가 되돌아간다**(격리 없음)
- 담당: backend · 자리: `backend/day/services/emr_sync.py:295-303`(`complete_room_assigns` 직접 호출)
- 근거: 같은 transaction 의 공지(`apply_notices_isolated`) · 동행 정리(`prune_window`)는 savepoint 로 격리돼 있다(같은 파일 `:276-289`). 자동 완료는 보조 쓰기인데 여기서 예상 밖 예외(`planner.plan` 의 `WriteNotSupportedError` 밖 오류 · DB 오류)가 나면 일정 반영 · 쓰기 큐 확인 · 호출(규칙 40)까지 그 회차가 통째로 rollback → 판이 멈춘다. 자리 고정(규칙 41 ②)은 「같은 transaction 안 · commit 직전」이지 「실패 공유」가 아니다.
- 고칠 방향: `session.begin_nested()` 로 감싸 실패 시 savepoint 만 되돌리고 `logger.warning`(type 이름만) · 회차는 계속. 시험 1건(자동 완료 예외 → 일정 반영은 commit).

### W2 · 중간 · 웹 `day.js` 방 칸 다시 받기 시험이 **소스 글자 단언**(동어반복)
- 담당: frontend · 자리: `backend/tests/day/web/test_board_room_view_page.py:279-294`
- 근거: `day.js` 를 읽어 `'document.querySelector("[data-day-room-view]") && xhr.status < 300'` 문자열이 있는지만 본다 — 동작(조작 응답 뒤 판 전체 다시 받기 · 창 열림이면 미룸 · 4xx 면 안 받음)을 지키지 않는다. 같은 리포에 실제 판단 함수를 node 로 돌리는 선례가 있다(`test_board_page_board_controller.py:237` 「문자열 단언 아님」 · `scripts/frontend/tests/*.test.mjs`).
- 고칠 방향: `scripts/frontend/tests/` 에 `.test.mjs` 1개 — 방 칸 DOM + `X-Day-Action` 2xx → `sse:board` 1번 · 409 → 안 받음 · `dialog[open]` 이면 닫힐 때 1번.

### W3 · 중간 · 방 칸에서 조작 1번에 판 전체를 **두 번** 받을 수 있다
- 담당: frontend · 자리: `backend/day/static/day.js:1237-1242`
- 근거: 방 칸이면 `rememberOwnVersion(own)` 을 건너뛴다 → 그 조작이 낸 SSE `board`(version = own)가 `flushRefresh`(50ms 뒤)의 응답보다 먼저 오면 `signalDecision` 이 `fetch` → 다시 받기 2번(둘째는 `version <= have` 로 못 거름 — 첫째가 아직 안 끝났으므로). 화면은 맞지만 요청 · 다시 그리기(FLIP · 스크롤 복원) 2번.
- 고칠 방향: 방 칸에서도 `rememberOwnVersion(own)` 은 하고(자기 신호 건너뜀) `flushRefresh()` 만 더한다 — 다시 받기는 1번. W2 시험에 「신호 + 응답 겹침 → 1번」 포함.

### W4 · 중간 · 복귀하기(X4)에서 **완료된** 「방 배정」 삭제 순서를 지키는 서비스 시험이 없다
- 담당: backend · 자리: `backend/day/services/board_rooms.py:209-255` · 시험 `backend/tests/day/board/test_board_room_view.py:228`(정책만 — `room_return_block`)
- 근거: X4 「지울 「방 배정」이 완료여도 `complete=false` → `DELETE`」가 이번 변경의 핵심 충돌 자리인데, op 순서 · 본문을 보는 시험은 열린 「방 배정」 기준 기존 것뿐. 사용자가 특히 걱정한 자리(복귀하기)다.
- 고칠 방향: infra 1건 — 자동 완료로 `done` 된 「방 배정」 + 점유 카드 → `POST …/room-return` → op = `change-tasks-complete{complete:false}` → `cancel-flow-tasks DELETE` → `change-tasks-room` · 사본 `canceled` · 그 회차 자동 완료 0건(반영 대기 건너뜀).

### W5 · 중간 · `schemas/board_responses.py` 700줄 정확히 · `from_internal` 5곳을 `model_validate` 로 축소(backend 이슈 1 판정)
- 담당: backend · 자리: `backend/day/schemas/board_responses.py:167-357`
- 판정: 지금 계약은 깨지지 않는다(`exclude_unset` 로 `roomView` 키 있음/없음 맞음 — `test_board_room_view_api.py:127` 확인 · 441 통과). 다만 ① 상한에 딱 붙어 다음 칸 하나로 필수 검사가 깨진다 ② 명시 매퍼 → `model_validate` 는 「TypedDict 키 ↔ 모델 칸」을 타입 검사가 아닌 런타임 검증에 맡겨 mypy 가 잡던 칸 빠짐을 놓친다. 「파일 크기 상한 맞추려 표현을 줄였다」는 AGENTS.md 「진단 회피로 통과시키지 않는다」 취지에 가깝다.
- 고칠 방향: 생성기 `scripts/devtools/contracts.py` 가 다른 파일 이름을 받게 고쳐 `roomView` 스키마 다섯을 `schemas/board_room_view.py` 로 나누고 축소한 5곳을 명시 매퍼로 되돌린다. 같이 `policies/board_rules.py`(693)도 여유 확인.

### W6 · 중간 · 웹 「allowed_paths 밖」 수정 1파일(frontend 이슈 2 판정)
- 담당: frontend(코디 승인) · 자리: `backend/tests/architecture/test_screen_copy.py:130-134`
- 판정: 내용은 맞다 — 두 글자 모두 SPEC-002 U-17 ①④ 글자 그대로 · 근거 표기 정확 · 없으면 필수 검사가 깨진다. 그러나 frontend 브리프 §5 는 `backend/tests/day/` 화면 테스트만 허용. reviewer 규칙상 이탈은 FAIL 이므로 **코디가 이 두 줄을 사후 승인**하면 닫힘(승인 안 하면 FAIL 로 올림). 다음 브리프부터 「화면 글자 추가 시 `test_screen_copy.py` 근거 표」를 allowed 에 넣을 것.

### W7 · 낮음~중간 · 앱이 D-7 「서버 머지 전엔 정렬 탭을 그리지 않음」을 따르지 않음(mobile 이슈 2 판정)
- 담당: mobile(결정 = 코디/사용자) · 자리: `app/lib/ui/board_screen.dart:134-140`
- 판정: 옛 서버 + 새 앱 = 「방별 순」 빈 화면(깨지지는 않음 · 시험 고정). 배포 순서 「서버 먼저」(OQ-A66)를 지키면 실물엔 안 나온다. SPEC-003 D-7 문장과는 다름 → 둘 중 하나: ⓐ SPEC D-7 을 「배포 순서로 지킨다」로 바꾼다(권장 — 서버 판별 칸이 없음) ⓑ 앱이 첫 스냅샷에 `roomView` 키 지원 표시를 보고 탭을 그린다(서버 칸 추가 필요).

### W8 · 낮음~중간 · 웹 · 앱 ①/④ 머리 모양이 다르다
- 담당: frontend · mobile(같게 맞출지 코디 결정) · 자리: 웹 `board_parts.html:164-170` + `app.css:1293-1318`(회색 머리 띠 `--day-surface-head` · 12/500) / 앱 `app/lib/ui/board_rooms.dart:155-168`(흰 바탕 · `Typo.headingMd600`)
- 근거: SPEC-002 U-17 「웹 · 앱 같게」 · 브리프 §6-4. 각자 자기 판 카드 머리를 따른 것이라 플랫폼 안에서는 일관 — 그러나 ①(빈 방) · ④(점유 칸)는 새 화면이라 두 플랫폼 스크린샷을 나란히 두면 다르게 보인다. ② 의 「수납 필요」 자리도 웹 = 이름 옆 · 앱 = 방 이름 줄(기존 카드 차이 그대로).
- 고칠 방향: 코디가 「플랫폼 카드 머리를 따른다」로 확정하면 닫힘(SPEC-003 OQ-A65 에 한 줄). 아니면 앱 ①/④ 에 머리 띠를 맞춘다.

### W9 · 낮음~중간 · 자동 완료 로그가 10초마다 같은 줄을 되풀이할 수 있다
- 담당: backend · 자리: `backend/day/services/board_room_assign.py:149-157`
- 근거: 외부 id 없음 · 업체 미지원 방문은 쓰기를 안 쌓고 `continue` → 다음 회차 또 후보 → `logger.info` 가 방문마다 10초에 한 줄(하루 수천 줄). Vegas 연결 · 외부 id 빠진 방문이면 바로 난다.
- 고칠 방향: 업체 미지원은 후보 조회 전에 `planner` 지원 여부로 한 번 거르고(로그 1회/회차), 외부 id 없음은 `debug` 또는 회차 요약 1줄(`skipped=n`).

---

## LOW (전부 고침 대상 — 크기만 작음)

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| L1 | backend | `services/board_rooms.py:204` | `room_return` docstring 「[귀가 대기]의 「방 배정」 취소는 `CANCEL` 그대로」 — 개정 ㉛ 뒤 틀린 설명 | 「[귀가 대기]는 완료(규칙 17)」로 |
| L2 | backend | `services/board_room_assign.py:131-132` | 후보를 id 순으로 하나씩 `_lock_visit` — `lock_visits` 의 「정한 순서(해시 정렬)」와 다른 순서로 추가 잠금. 판 조작은 방문 하나만 잡아 지금은 교착 없음 · 앞으로 여러 방문을 잡는 경로가 생기면 위험 | `lock_visits(session, candidates)` 한 번(같은 키 · 같은 순서 · 재진입) |
| L3 | backend | `services/board_room_assign.py:128` · `:168` · `:185` | 시스템 계정 직원이 없으면 `actor_staff_id` · `sender_staff_id` = None 으로 그대로 쌓음 — 규칙 41 ④ 「actor = 시스템 계정 직원」과 다르고 시험 없음 | None 이면 로그 1줄 + 그대로 쌓을지/건너뛸지 정하고 시험 1건 |
| L4 | backend | `services/board_room_assign.py:153-163` | `planner.plan` 보다 사본 `done` update 가 뒤에 있어 순서는 맞음 — 다만 `targets` 정렬 후 `sequences` 만 쓰고 `failed` 로 빠진 sequence 는 로그가 없음 | 빠진 sequence 수를 회차 요약 로그에 |
| L5 | backend | `schemas/board_responses.py:417 · 427 · 454` · `dtos/board_views.py` | `kind` · `stage.key` 가 `str`(backend 이슈 2) — OpenAPI 에 값 목록 · 판별자가 없어 앱 · 외부가 계약을 문서로 못 봄 | 생성기의 `Literal` 따옴표 문제를 고쳐 `Literal["card"]` 등 · `Field(discriminator="kind")` |
| L6 | backend | `presentation/board_room_view.py:93-112` | 점유로 잡은 방이 **지운 방**이고 그 방에 앉은 방문이 없으면 ④ 가 조용히 사라짐(`gone` 은 seated 만 봄) | `gone` 에 holds 의 방도 넣거나 OQ-113 에 「④ 는 지운 방에 안 그림」 명시 |
| L7 | backend | `presentation/board_room_view.py:59-66` | `since = None` 인 ② 를 같은 단계 맨 뒤로 — SPEC U-17 이 정하지 않은 값 | OQ-112 기본값에 한 줄(문서) |
| L8 | backend | `queries/board.py:301` | ② `since` 를 오늘(`changed_at >= start`)로 거름 — 규칙 42 문장엔 없는 거름(결과는 같음 · 오늘 방문) | 주석에 「오늘 방문이라 같음」 또는 거름 제거 |
| L9 | frontend | `routers/kit_board.py:358` | `"room" if sort == "room" else "procedure"` — 같은 판단 `policies.board_rule_values.board_sort()` 가 있는데 복제 | `board_sort(sort)` 사용 |
| L10 | frontend | `templates/partials/board_parts.html:167-168 · 174-175 · 192` | `title` · `toRoom.title` 이 null 이면 화면에 글자 「None」(`{{ title }}` · `~` 연결) — 지운 방 칸(`titles[rid]` = 카드의 `room_title`)에서 가능 | `title or ""` · `(h.toRoom.title or "")` |
| L11 | frontend | `templates/partials/board_main.html:50-60` | `snapshot.roomView` 가 정의된 뒤엔 옛 「방별 순 = 카드 줄」 분기(`elif … if sort == "room"`)가 kit 이외엔 안 타는 죽은 길 | 분기 정리(카드 줄 방별 순 제거) 또는 주석에 「roomView 없는 견본만」 |
| L12 | frontend | `styles/app.css`(`.day-board__grid--rooms` gap 12) | 시술대기 순 판 격자 8 · 방별 순 12 — 탭을 바꾸면 칸 간격이 튄다(frontend 이슈 4) | 코디 확정(앱 12 에 맞춤 유지 권장) — 확정 시 SPEC OQ 한 줄 |
| L13 | frontend | `styles/app.css` `.day-card--room`(고정 높이) + `.day-card--slot` | 한 칸에 ③ 은 화면 절반 높이 · ②①④ 는 내용 높이 — 옆 칸끼리 높이가 들쭉날쭉(frontend 이슈 5) | 방 칸 안 ③ 은 `height: auto` 로 할지 코디 결정 · 스크린샷으로 확인 |
| L14 | frontend / mobile | 웹 `.day-empty--compact`(gap 0) / 앱 `board_rooms.dart:209`(줄 사이 4) | ④ 여러 줄 간격 웹 0 · 앱 4 | 한쪽으로 맞춤(웹 `.day-empty__title + .day-empty__title { margin-top: 4px }` 등 토큰 · 빌드) |
| L15 | mobile | `app/lib/state/board_controller.dart:126` · `board_screen.dart:170` | 「방별 순 → 시술대기 순」 전환 직후 첫 `board` 전까지 `snap.cards`(서버가 방 목록 순으로 준 것)를 시술대기 목록으로 그림 → 잠깐 순서가 방 순으로 보였다가 바뀜 | 「방별 순」과 같게 `_snapshotSort != sort` 이면 돌기(또는 지난 시술대기 순 스냅샷 유지) |
| L16 | mobile | `app/lib/model/board.dart:185` | `RoomRef.parse` 가 title null 을 `''` 로 → ④ 글자가 「 시술 중에서 이동 진행중입니다」(앞 공백) | 웹과 같은 처리로 맞춤(L10 과 같이 결정) |
| L17 | backend | `services/board_room_assign.py`(모듈) | `board_transactions` 의 밑줄 함수(`_ext` · `_lock_visit`)를 다른 모듈이 import — 기존 관례(`board_listing` 의 `_world`)와 같지만 공개 이름이 아님 | 이번엔 그대로 · 다음 정리 때 공개 이름으로 |
| L18 | 공통 | `.agents` A9(BE) · A4(웹 · 앱) | 실물(KOS DEMO · 스크린샷)이 전부 pending — OQ-110 ⓐ ~ ⓔ(완료된 기타 작업 `change-tasks-room` · 완료 때 방/배정시각 변화 · 시스템 토큰 쓰기)이 아직 닫히지 않음 | 코디 E2E 에서 닫음 — 특히 ⓔ 는 F1 의 실제 발생 여부를 정함 |

---

## 계약 대조

### roomView 세 곳(서버 · 웹 · 앱)

| 칸 | 서버 `presentation/board_room_view.py` | 웹 `board_parts.html` | 앱 `model/board.dart` · `board_rooms.dart` |
|---|---|---|---|
| `room{id,title}` | 같음 | `col.room.id/title` | `RoomRef.parse` |
| `card{visitId}` → `cards[]` | 같음 | `selectattr("visitId")` · 없으면 안 그림 | `snap.card(visitId)` · 없으면 안 그림 |
| `pre{customer, paymentRequired, stage{key,label}, since}` | 같음(`customer_view` 공용) | 같음 · `isNew` 안 씀 | 같음 · `isNew` 안 씀(mobile 이슈 4 = 맞음) |
| `hold{visitId, toRoom}` | 같음 · 판 카드만(귀가 대기 아님) | 줄마다 · 한 상자 | 줄마다 · 한 상자 |
| 칸 순서 · 칸 안 순서 | sort_order → title → id · 지운 방 뒤 / card → pre(상담 진행 → 상담 대기 → 접수 · since · id) → hold | 서버 그대로 | 서버 그대로 |
| `items: []` → ① · ④ 만 → ① 없음 | 같음 | 같음 | `empty` = 서버 빈 배열일 때만 |
| `sort` 없으면 키 없음 | 같음(`exclude_unset` · 시험) | `snapshot.roomView is defined` | null |
| 세 경로 같은 값 | `GET /board?sort=room` · `/api/board?sort=room` · 스트림 — 시험 `test_board_room_view_api.py:115` | — | 스트림만 씀(D-7 · OQ-A64) |

→ **같음.** 화면 글자 = 「방이 비었어요」 · 「{toRoom.title} 시술 중에서 이동 진행중입니다」 · STAGES 단계 이름 · 탭 둘 — 새 글자 발명 없음(웹 · 앱 모두).

### 규칙 41 · 42 · U-17 · U-23 · SPEC-001 ⑭ · SPEC-007 고침 5

| 항목 | 결과 |
|---|---|
| 41 ① 대상(오늘 · 설정 id · PW/P/PD · done/canceled 아님 · 지운 행 아님) | 같음 `board_room_assign.py:41-67` |
| 41 ② 자리(confirm · follow 뒤 commit 직전) · 즉시 연쇄 경로도 | 같음 — 일정 회차 `emr_sync.py:292-303` · 즉시 연쇄는 `confirm_room_assign_added` + `follow_room_assign` 이 한 transaction(`emr_sync.py:~474-476`) → ①② 가 반영 대기로 먼저 보임 |
| 41 ③ 건너뜀(반영 대기 · 그 sequence 오늘 failed) | 같음 · sequence 단위 |
| 41 ④ 한 요청 · 사본 done · 잠금 안 · event_log 1행 · sender 기록용 · 시스템 토큰 = op 출처 | 같음 — **401 재시도의 끝만 틀림(F1)** |
| 41 ⑤ 신호 없음 · ⑥ [귀가 대기] 같은 쓰기(직원 토큰) | 같음 `board_tasks.py:240-257` |
| 늦은 관측 · DAY 경로(시작 취소 · 귀가 대기 취소 · 시술만 진행) | 같음 — 상태 판정 하나 · 시술만 진행 순서 묶음은 반영 대기 동안 건너뜀 |
| SPEC-001 ⑭ 예외 범위 | 같음 — `system_origin` 은 `event_log.type == room_assign.auto_complete` 만 · 시스템 계정으로 로그인해 누른 조작 = 세션 토큰(시험 `test_outbox_system_token.py:148`) · 다른 쓰기로 안 번짐 |
| 시스템 토큰: 세션 끝내기 안 함 · 비밀값 출력 | 같음 — `session_id is None` 이면 `_end_session` 안 부름 · 로그는 병원 id + `EmrError` 글자뿐(토큰 없음) |
| 규칙 42 · OQ-111(귀가 대기 점유 안 셈) · `ROOM_TAKEN_STEPS` | 같음 `board_rule_values.py` · `board_rules.py:535-536` |
| SPEC-007 고침 5 ① W11 완료 포함 ② 「사용 중」 방문 단계 거름 | 같음 `reservation_care_writes.py:405` · `reservation_treatments.py:130-131` · W12(상담 중 귀가) `OPEN_TASK` 그대로 |
| U-23 탭 · 칩 숨김 · 재연결(끊김 줄 없음) · 첫 board 전 돌기 | 같음 — D-7 만 W7 |

### X1 ~ X19 — 코드로 하나씩

| # | 코드 확인 | 결과 |
|---|---|---|
| X1 이동 | `move_plan("all")` 이 완료 「방 배정」 포함(시험 `test_board_room_view.py:241`) | 지금대로 · 실물 OQ-110 |
| X2 점유 이동(있음) | `room_assigns(live)` = canceled 만 뺌 → 완료 남김 · 쓰기 없음 | 없음 |
| X3 점유 이동(만듦 · 연쇄) | 연쇄 ①② 쌓은 회차 건너뜀 — 일정 회차 · 즉시 연쇄 둘 다 같은 transaction(시험 `test_board_room_assign_auto.py:305`) | 없음 · 연쇄 뒤 한 회차 [복귀하기] 숨음(실물 자리) |
| X4 복귀 | 완료 포함 `canceling` → `complete=false` → `DELETE` · 사본 canceled · 반영 대기라 자동 완료 끼지 않음 · DELETE 실패해 KOS 에 열림으로 남으면 다음 회차 자동 완료가 다시 완료(점유 복원 — 실제 상태와 맞음) | 없음 · 시험 없음(W4) |
| X5 hold 판정 | 완료 = 살아 있음 | 없음 |
| X6 귀가 대기 점유 | `hold_room` PD → None | 없음 |
| X7 · X17 상담 단계 「배정됨」 | `ROOM_TAKEN_STEPS` + pre 단계 · 판정 함수는 안 봄 | 없음 |
| X8 ② 방 옮기기 막음 | 웹 ② 에 버튼 없음 · 서버 `visit_not_on_board` | 없음 |
| X9 카드 방 | 계산 그대로 | 실물 OQ-110 |
| X10 칸 = 카드 방 · ④ | 같음 | 없음 |
| X11 시작 취소 | 상태 판정 — 이미 완료 · 새 쓰기 없음 | 없음 |
| X12 KOS 에서 상담 대기로 되돌림 | W11 완료 포함 → 새로 안 만듦(시험 `test_board_room_view_api.py:201`) | 없음 |
| X13 귀가 대기 취소 | 완료 「방 배정」 → 점유 띠 다시(시험 `:278`) | 없음(의도) |
| X14 [귀가 대기] | 완료 → PROCEDURE_DONE · 이미 완료면 생략(시험) | 없음 · F1 이면 PROCEDURE_DONE 영영 막힘 |
| X15 원래 방 | `room_assigns(live=False)` 그대로 | 없음 |
| X16 만드는 중 · 설정 없음 | 반영 대기 건너뜀 · id 없으면 0 | 없음 |
| X18 관리실 「사용 중」 | 단계 거름 + 취소 아님(시험 `:236`) | 없음 |
| X19 동시 두 번 쓰기 | 잠금 → 다시 읽기 → 사본 done · 쓰기 큐 guard 가 반영 대기 동안 `status` 를 덮지 않음(`sync_tasks.guard_of` · expect `tasks.status`) · gather × 3 시험 | 없음 |
| hold × 시작 취소 × 귀가 대기 취소가 같은 방문 큐에서 엇갈림 | 모두 반영 대기 → 자동 완료는 그 사이 끼지 않음 · 순서는 쓰기 큐 순서 | 없음(단 F1 이면 그 큐가 멈춤) |

### 워커 「이슈 · 코디가 확인할 것」 판정

| 워커 · 번호 | 판정 |
|---|---|
| backend 1(700줄 · model_validate) | W5 |
| backend 2(`kind` str) | L5 |
| backend 3(자동 완료 실패 → 뒤 쓰기 failed 가능) | SPEC OQ-109 기본값 그대로 — 실물 자리 S3 |
| backend 4(토큰 받기 실패 = 대기 · 두 번째 401 = pending) | 앞 절반 맞음 · 뒤 절반 **F1** |
| backend 5(웹 · 앱 경로) | 맞음 |
| backend 6(check.sh frontend 단계) | frontend 워커가 node_modules 설치 뒤 static 통과 보고 — 닫힘 |
| backend 「load_world 대신 load_room_view」 | 결과 값 같음 · 정형 검증 보호 이유 타당 — 받아들임 |
| frontend 1(조작 뒤 다시 받기) | 방향 맞음 · W2(시험) · W3(두 번 받기) |
| frontend 2(allowed 밖) | W6 |
| frontend 3(kit sort) | 맞음 · L9 |
| frontend 4(gap 12) | L12 |
| frontend 5(높이 차이) | L13 |
| mobile 1(A4 실물) | L18 |
| mobile 2(D-7) | W7 |
| mobile 3(구현값) | 웹과 대조 — 점 8 · 글자 14/600 gray-800 · 빈 상태 160/24/12 · 모르는 단계 회색 = 웹과 같음 · ④ 줄 간격만 L14 · 머리 W8 |
| mobile 4(isNew 안 읽음) | 맞음(웹도 안 그림) |
| mobile 5(board_messages_contract_test 실패) | 기존 부채(아래) — 이번 범위 밖 |
| mobile 6(빌드 · 심사) | 사람 gate |

### 시험 — Acceptance 가 실제로 지켜지나

- A1 · A2 · A4(BE) · A6 · A7: 실제 DB · 실제 `run_schedules` 회차로 지킴 — 동어반복 아님.
- A3: 시스템 토큰 6건 — 좋음. 단 「두 번째 401 = 대기」 시험이 **잘못된 동작을 고정**(F1).
- A5: 정책 단위 시험(DB 없음 — AGENTS.md 「도메인 규칙은 DB 없이」 맞음) · 복귀 op 순서 서비스 시험 없음(W4).
- 웹 화면 10건: 렌더 HTML 기준이라 좋음 · `day.js` 1건만 글자 단언(W2).
- 앱 13건: 가짜 JSON 기준 — 서버 실제 모양과 이름 대조는 위 표로 확인했고 실물은 A4(L18).

### 아키텍처 규약

- router 가 DB 안 만짐 · repository 없음 · 모델 감추기 · 같은 파일 이름 — 지킴. `queries → policies` import 는 기존 관례와 같음.
- 인라인 스크립트 · `style=` · CDN 0 · `day.css` 는 빌드 산출(frontend 두 번 빌드 같은 md5 보고) · 손 CSS 없음.
- 파일 크기: W5(700) · `board_rules.py` 693 주의.
- 외부 쓰기 = outbox · 새 KOS 명령 없음 · migration 없음 — 지킴.

---

## 직원이 실물에서 만날 자리

- **S1(F1 이 실제로 나면)** — 시술 대기가 된 카드 하나가 [귀가 대기]를 눌러도 KOS 에 「귀가 대기」가 영영 안 가고, 점유 카드면 [복귀하기]가 영영 안 보인다. 누른 사람에게 토스트도 없다.
- **S2** — 점유 이동 직후(연쇄 끝난 뒤) 다음 한 회차(약 10 ~ 20초) [복귀하기]가 사라졌다 다시 나온다(새 「방 배정」 자동 완료가 반영 대기 · X3 감수). 시술 대기에 막 들어온 점유 카드도 같음.
- **S3** — 자동 완료가 실패하면(OQ-109) 그 방문에서 직원이 뒤에 누른 [종료] · [귀가 대기]가 「KOS 반영 실패」로 떨어질 수 있다 — 본인이 한 적 없는 자동 쓰기 때문이라 원인을 알기 어렵다.
- **S4** — 배포 직후 첫 회차에 오늘 시술 중 방문 전부가 한꺼번에 자동 완료 쓰기를 쌓는다(OQ-116) — 그 동안 그 카드들 [복귀하기] 잠깐 숨음 · KOS 카드에서 「방 배정 준비중」이 한꺼번에 사라짐.
- **S5** — 웹 방별 순: ③ 카드는 화면 절반 높이, 옆 ①/②/④ 상자는 짧아 칸 높이가 들쭉날쭉(L13). 탭 전환 때 칸 간격 8 ↔ 12(L12).
- **S6** — 웹 방별 순에서 조작 하나 누를 때마다 판 전체가 다시 그려져(한두 번 — W3) 잠깐 깜빡일 수 있다.
- **S7** — 앱: 「방별 순 → 시술대기 순」 돌아올 때 카드 순서가 잠깐 방 순서였다가 바뀐다(L15). 「방별 순」 들어갈 때 첫 값 전까지 돌기.
- **S8** — 웹 · 앱 스크린샷을 나란히 보면 ①/④ 머리 모양이 다르다(W8) · ④ 여러 줄 간격도 다름(L14).
- **S9** — 같은 방이 「방 옮기기」 목록에서는 상담 단계 방문 때문에 「배정됨」인데 방별 순에선 ② 로 보임 — 일치(X7 닫힘). 그러나 상담 단계 방문의 방도 이제 「배정됨」이라 현장에서 「빈 방이 줄었다」고 느낄 수 있음(의도 · 사용자 결정 2).

## 참고(기존 부채)

- 앱 `test/core/board_messages_contract_test.dart` — base `de0d0dab` 에서 이미 실패(웹 차트 글자 `chart_*` 가 앱 표에 없음 · #279). 이번 범위 밖 · 별도 작업 필요.
- `room_card` 를 `<form>` 격자 안에 두는 구조(카드 안 form 중첩 가능성)는 기존 시술대기 순 격자와 같음.
- `board_transactions` 밑줄 함수 외부 import 관례(L17).
