# 리뷰 리포트 — day-accept-autostart / doc (2026-12-01)

대상: mediness 워크트리 `day-accept-autostart-spec` 미커밋 변경 5 파일 — `products/day/20-spec/spec-002-procedure-board.md`(개정 ㉝) · `spec-001-login-session.md`(개정 ⑰) · `spec-003-mobile-app.md`(개정 ㉔) · `spec-005-notifications.md`(2026-12-01 개정) · `log.md`(1행).
SSOT: CENTURION_DAY `8f13d7ba`(읽기 워크트리 HEAD `4a9db72a` — `git diff 8f13d7ba` 비어 있음 = 트리 같음) · spec-brief §2 · §3 · `_RESUME.md` §2 · `review-1-report.md` · `be-1-report.md`.
리뷰어가 고친 파일 0. lint 1회만 돌렸다.

## 판정: FAIL

FAIL 1건. 귀가 대기 카드에서 DAY [수락]을 누르면 성공한다고 적었는데, 코드는 409 `visit_home` 으로 막는다. 고칠 곳은 문장 3곳으로 좁다.
그 밖의 코드 대조(이벤트 이름 · 토큰 · actor · 순서 · 반영 중 막기 · 집계 · 푸시 category · 담당자 순서)는 모두 코드와 같다.
낡은 문장은 WARN 6건이다(정책 오류는 아니고 한정어 누락이거나 표가 서로 어긋난 것).
lint `--strict` 결과는 0 error · 263 warning이다. products/day 범위는 ERROR 0 · WARN 0이고, warning 263건은 모두 타 제품의 기존 경고라 이번 변경과 무관하다.

---

## 코드 대조표 (같음)

| 스펙 문장 | 스펙 파일:줄 | 코드 근거 | 판정 |
|---|---|---|---|
| DAY 수락 → 수락 행 · `call.accept`(actor = 수락한 의사) · KOS 수락 쓰기 + 시술 전 의사차트 → 받은 줄 시작 | spec-002:1307 규칙 8 | `services/board_calls.py:253-292`, `:295-309` | 같음 |
| 줄마다 `task.start` · payload `taskId` · `flowStepChanged` · `callId` | spec-002:1307 · :1541(event_log 종류) | `board_calls.py:306` · `services/board_tasks.py:103` | 같음 |
| 첫 시작은 묶음 첫 줄에서 1번(PROCEDURE + `visit_flow_log` + KOS `change-flow-step`) · 순서 = 수락 → 의사차트 → 고객 단계 | spec-002:1307 · :1192 KOS 쓰기 표 | `board_calls.py:292`(`_queue` accept_doctor + 메모) → `:310-319`(`_queue_simple` flow_step) · `first and i == 0` `:305` | 같음 |
| 시작 기록 actor = 수락한 의사 · DAY 경로 KOS 토큰 = 누른 사람 | spec-002:1308 규칙 9 | `board_calls.py:301`(doctor_staff_id) · `:311`(`_queue_simple(session, current, …)`) · `board_tasks.py:100-104`(`_flow_as` · `_event_as` actor) | 같음 |
| 실패 토스트 동작 = `task.start` | spec-002:1308 | `begun[0]`(task.start event)에 op 이 붙음 `board_calls.py:315` | 같음(코드 사실로만 적었고 새 글자 없음) |
| KOS 경로 = 같은 tx · `task.auto_start` · actor = 그 원장 · payload `source: "kos"` · 회차 안 방문당 첫 시작 1번 · `change-tasks-doctors` 안 보냄 · 일정 id 없음/미지원 → `payload.kos` | spec-002:1366 규칙 40 ⑤ · :1193 KOS 쓰기 표 새 행 | `services/kos_calls.py:315-357`(accept) · `:359-387`(`_start` · `begun`) · `:389-418`(`_queue_flow`) · `:170`(`source`) | 같음 |
| KOS 경로 토큰 = 시스템 계정(op 출처 `task.auto_start` ∈ `SYSTEM_ORIGIN_EVENTS`) · 발신 칸 = 시스템 계정 직원 | spec-001:555 규칙 4 · spec-002:1332 규칙 24 | `dtos/emr_writes.py:31` · `:35` · `emr/outbox_delivery.py:87-96` · `kos_calls.py:414` | 같음 |
| SPEC-001 「위 셋」 = `room_assign.auto_complete` · `task.auto_room` · `task.auto_start` | spec-001:555 | `dtos/emr_writes.py:26-35` | 같음 |
| 「시작 취소」 반영 중 막기 = `task.start` · `task.auto_start` | spec-002:1312 규칙 13 | `queries/board.py:59` `START_EVENTS` | 같음 |
| 「방 배정」 실패 건너뜀 = 방 배정 종류만(`ROOM_ASSIGN_ORIGIN_EVENTS`) | spec-002:1372 규칙 41 ③ | `dtos/emr_writes.py:33` · `services/board_room_assign.py:174` | 같음 |
| KOS 경로 실패 = 자기 토스트 없음 · 막힌 직원 조작만 알림 | spec-002:1366 | `services/board_events.py:234` | 같음 |
| 「시작 대기」 = 「수락」 상태 줄의 담당 원장 | spec-002:282 · :1327 · :813 | `policies/board_rules.py:153-166` | 같음 |
| 수락 → 끝남이 곧바로 이어져 `calls[]` 에서 빠짐 | spec-002:667 | `presentation/board.py:283-295` `calls_view`(아직 시작 안 된 줄이 남은 호출만) | 같음 |
| 푸시 `aps.category` 없음 · `push_log.category` = None · 판정 조회(`board.accept` edit · 관리자) 삭제 · 본문 · `/accept` 권한 그대로 | spec-005:55 · :342-343 · spec-003:97 · :912 | `services/notifications.py` 8f13d7ba diff(`_accept_staff` 삭제 · `category=` 삭제 · docstring `:16-18`) | 같음 |
| 간호관리 담당자 순서: 관리 태그만 = 관리 → 간호 → 그 외 · 그 밖 = 간호 → 관리 → 그 외 · 두 태그 = 앞 그룹 · 그룹 안 이름 순 · 의사 이름 순 · 목록 범위 그대로 | spec-002:415 U-14 | `presentation/board.py:114-154`(`skincare_first` · `team()` · `(group, name)`) | 같음 |
| 앱 수락 토스트 글자 그대로 · 시나리오 「수락 · 2건」 | spec-003:473 · :706 | 기존 글자(HEAD spec-003 U-6 「수락 · N건」) | 같음 · 새 글자 0 |

---

## FAIL

### F1. 귀가 대기 카드의 DAY [수락]을 「수락은 성공 · 시작만 건너뜀」으로 적음 → 코드는 409 `visit_home`
- **스펙**
  - `spec-002-procedure-board.md:1307` 규칙 8: 「귀가 대기 카드면 시작하지 않고, 진행중 · 완료 줄은 건너뛴다 — 수락은 그대로 성공.」
  - `:301` U-3: 「귀가 대기 카드 · 진행중 · 완료 줄은 시작하지 않고 수락만 남는다.」
  - `:53` 개정 ㉝: 「귀가 대기 카드 · 진행중 · 완료 줄은 건너뛴다(수락은 성공).」
  - `log.md:17` 요약도 같은 말이다.
- **코드**
  - DAY 경로는 `board_calls.py:249` `_check(rules.accept_block(c))`에서 `policies/board_rules.py:255-256` `is_home → VISIT_HOME`이 먼저 막는다. 귀가 대기 카드의 DAY 수락은 수락 행도 시작도 없는 409다.
  - `start_on_accept` 의 귀가 대기 분기(`board_rules.py:295-296`)가 실제로 타는 곳은 KOS 경로(`kos_calls.py:363-365` — `_Round.accept` 는 귀가 대기를 거르지 않는다)뿐이다.
  - DAY 경로의 「진행중 · 완료 줄」도 `receivable`(`board_rules.py:220-233` — `called` 만)이 앞에서 걸러서 오지 않는다. 그래서 「건너뛴다」는 거짓은 아니지만 방어 코드에 해당한다(review-1 W3).
- **스펙 안 충돌**: 케이스 매트릭스 `spec-002:860`(「409 안에서는 `visit_home` 이 먼저」)과 `:870`(귀가 대기 방문 조작 → 409 `visit_home`)이 규칙 8의 새 문장과 어긋난다.
- **원인**: 브리프 §2 「귀가 대기 · 진행중 · 완료 줄은 건너뜀(수락은 성공)」과 `start_on_accept` docstring을 DAY 경로에도 그대로 옮겼다.
- **고침(제안)**: 세 곳 모두 「귀가 대기 카드는 건너뜀(수락 성공)」을 **KOS 수락 동기화(규칙 40 ⑤)에만** 붙인다. DAY [수락]은 「귀가 대기면 409 `visit_home`(기존 매트릭스)」로 적는다. `spec-002:1366` 「(귀가 대기 카드 · 진행중 · 완료 줄 건너뜀 — 규칙 8 과 같음)」의 「규칙 8 과 같음」도 함께 맞춘다. log.md 요약 1구절도 같이 고친다.

---

## WARN

### W1. 「「수락」 줄 상태는 이제 「시작 취소」로만 생긴다」 — KOS 경로 예외가 하나 있다
- 스펙: `spec-002:53`, `:1312` 규칙 13(「이 길로만 생긴다」), `:642` 상태표, `spec-003:97`, `:282` · `:1327`(「시작 대기」는 그때만).
- 코드: KOS 수락 동기화는 귀가 대기 방문에도 수락 행 · `call.accept` 를 먼저 쓰고(`kos_calls.py:331-347`), `_start` 가 `start_on_accept → []` 로 돌아간다(`:363-365`). 그래서 KOS에서 수락한 귀가 대기 카드의 줄은 「수락」으로 남는다. 드문 경우다(귀가 대기는 모든 시술 완료가 조건이다 — `board_rules.py:327-330`).
- 고침(제안): F1을 고칠 때 「…로만 생긴다(KOS 수락이 귀가 대기 카드에 들어온 경우 제외)」처럼 한정어 하나를 붙이면 된다. 판에 보이지 않는 카드라 화면 영향은 없다.

### W2. 같은 표 안에서 한 행만 고쳐 범위 행이 어긋남 — 알림 [수락]
- `spec-005-notifications.md:86`(§1 「넣음」 표): 「알림에서 바로 수락(앱 쪽은 DAY-SPEC-003 U-14 그대로)」이 개정 표시 없이 남았다. 같은 표 `:90`(FCM 행)에는 취소선과 「두 플랫폼 모두 버튼 없음」이 붙었다.
- `spec-003-mobile-app.md:125`(§1 「넣음」 1차 행) 「원장 호출 푸시 · 알림에서 바로 수락(원장 본인)」과 `:130`(0.2.0 행) 「Android 푸시(FCM — … · 알림 [수락])」도 표시가 없다. planner가 「출시 이력이라 그대로 둠」으로 보고했으나, SPEC-005는 같은 성격의 행을 고쳐서 두 스펙의 처리가 다르다.
- `spec-003-mobile-app.md:925`(§3 「푸시」 FCM 표 「네이티브 채널」 행): 「알림 [수락]은 iOS `AcceptLogic` 과 같은 동작」이 현재형 계약 문장으로 남았다(같은 표 `:924` 「메시지 모양」 행은 고쳤다).
- 고침(제안): 세 행 끝에 「(개정 ㉔ — 서버가 `category` 를 안 보내 버튼 없음)」 한 구절을 붙인다. 이력으로 두기로 했다면 SPEC-005 `:90` 처리와 맞춘다.

### W3. U-3 줄 버튼 · 시나리오 제목의 「수락 → [시작]」
- `spec-002:264` U-3 줄 버튼 목록 「… / 수락 → [시작] / 진행중 → [종료]」: 개정 ㉝ 한정어(「수락 뒤 「시작 취소」한 줄만」)가 없다. 같은 절 `:265` · `:306` 에는 붙였다.
- `spec-002:501` S-2 제목 「마취 → 호출 → 수락 → 시작 → 종료」: 본문 4단계([시작])는 취소선 처리했는데 제목은 그대로다.
- 둘 다 거짓은 아니다(「수락」 줄의 버튼은 여전히 [시작]). 브리프 §2-2가 지정한 전수 검색 문구라 기록한다.

### W4. 규칙 41 ④ 「…만 아래 토큰으로 보낸다」
- `spec-002:1372` 규칙 41 ④: 「자동 완료 op(…) · 회차마다 방 넣기 op(`task.auto_room`)**만** 아래 토큰으로 보낸다」. 규칙 41 문맥 안에서는 맞지만, 시스템 토큰 op 는 이제 셋이다(`dtos/emr_writes.py:35`). 같은 규칙의 ③ 은 고쳤는데 ④ 의 「만」은 남았다.
- 고침(제안): 「(그 밖 = KOS 수락 바로 시작 `task.auto_start` · 규칙 24 예외)」 한 구절을 붙인다. 규칙 24 · SPEC-001 규칙 4는 이미 셋으로 적혀 있어 정책 혼선은 없다.

### W5. `spec-002:415` 의 「(~~두 목록 모두 이름 순~~)」 — 원문에 없던 취소선
- 고치기 전 줄(HEAD `:411`)에는 「두 목록 모두 이름 순」이라는 글이 없다. planner가 옛 상태를 요약해 취소선으로 새로 넣은 것이다. 뜻은 맞지만 「옛 문장은 취소선」 관례(원문 보존)와 다르다. 지우거나 「(개정 ㉝ 전 = 두 목록 모두 이름 순)」으로 쓰는 편이 정확하다.

### W6. log.md 행의 PR 칸
- `log.md:17` PR 칸이 PR 번호 없이 「근거 … (PR 전 · 코디가 PR)」이다. 규칙(`rules/document-pipeline.md` §log.md — PR 칸 = `#NNN` 또는 닿는 링크)에 따라, 코디가 PR을 올릴 때 `mediness #NNN` 을 앞에 붙여야 한다. 직전 행들의 관례는 「mediness #973(draft · 같은 PR) · 근거 …」이다.

---

## 형식 · 계약 점검

- **개정 번호 연속**: SPEC-002 ㉜ → ㉝(`:53` — 최신이 위, ㉜ `:55` 앞) · SPEC-001 ⑯ → ⑰(`:55`) · SPEC-003 ㉓ → ㉔(`:97` — 이 스펙은 최신이 아래) · SPEC-005는 날짜 라벨 관례(「2026-12-01 개정」 `:55`). 날짜(2026-12-01)와 근거(사용자 결정 + CENTURION_DAY #313 `8f13d7ba` + `_RESUME.md` §2)가 네 항목 모두에 있다.
- **frontmatter**: 네 스펙 모두 `last_updated: 2026-12-01`이고 `sources`에 8f13d7ba 줄을 더했다. `version` 은 그대로 둬서 규칙에 맞다(문서 개정으로 올리지 않음).
- **새 화면 문구 0**: 새로 나온 「」 글자(「수락 · 2건」 · 「A-룸2 수락」 · 「{원장} · 진행 mm:ss」)는 모두 기존 글자다(HEAD spec-003 U-6 · U-13 · spec-002 U-3).
- **OQ 열고 닫음 0**: diff 의 − / + 쪽 OQ id 집합과 개수가 같다(OQ-36 · 49 · 62 · 63 · 67 · 104 · 107 ~ 110 · 116 · 117 · N14 · N16 · N17 · A17 · A59). 새로 붙은 「닫음」은 없고, 보이는 「닫음」은 모두 원래 있던 문장이다.
- **범위**: products/day 밖 수정 0(`git status` = 5 파일). 30-work.md(derived)는 건드리지 않았다.
- **lint**: `python3 scripts/lint-pipeline.py --strict` → `0 error, 263 warning`, exit 0. `products/day/` 가 들어간 줄 0개 = day ERROR 0 · WARN 0. warning 263건은 모두 타 제품(예: `products/selly/30-work.md` frontmatter 없음)의 기존 경고라 **무관**하다.

## 직원이 실물에서 만날 자리 (문서 관점 · 고치지 말고 목록)
1. 웹 원장 상태 「시작 대기」 · 줄 「{원장} 수락 완료 HH:MM」 · 앱 「{원장} 수락」 상자는 이제 거의 안 보인다(수락 뒤 「시작 취소」했을 때만). 스펙은 이를 그대로 적었다(spec-002:265 · :282 · spec-003:97).
2. 앱 수락 토스트 「{방} 수락」은 실제로 「시작」이다. 사용자 결정으로 글자를 그대로 두었다(spec-003:473).
3. 알림에 [수락] 버튼이 없다. 원장은 알림을 눌러 앱에 들어간 뒤 수락한다(spec-003:706 시나리오).

## 참고(기존 부채 · 무관)
- `spec-000-data-model.md:1303` `push_log.category` 칸 설명 「알림에서 바로 수락하는 푸시」: 칸은 남아 있고 이제 늘 비어 있다. SPEC-000은 이번 개정 범위 밖이고 migration 도 없으니, 다음에 SPEC-000을 손볼 때 한 구절을 붙이면 된다.
- `40-architecture/mobile-deployment.md:292` 「범위 = iOS 와 같음(원장 호출 · 채팅 · 호출 취소 · 알림 [수락])」: architecture 문서라 이번 allowed 범위의 판단 대상은 아니지만 같은 낡은 문장이다.
- `30-work.md:82`(Delivery #263 행 「알림 [수락]」)는 이력 행이라 그대로 둔다.
