# 리뷰 리포트 — day-happycall-schedule / code (2026-12-11)

- 검수 대상: `CENTURION_DAY/day-happycall-schedule` 미커밋 변경 전부(base `e10ee459` · 수정 64 · 새 파일 60)
- 기준: Delivery #370(A1~A7) · DAY-SPEC-013 · DAY-SPEC-014(고침 1 · 2) · `_RESUME.md` §2 · 워커 보고 6 + be-fix-3
- 방법: 읽기 전용. 시험은 다시 돌리지 않았다. 코디의 `scripts/check.sh` 결과(4537 pass · interpret 타이밍 1건 = 무관)를 인용한다.
  영수증 hash 는 독립 스크립트(저장소 import 없음)로 다시 계산했다. 화면 글자는 시안 html/js 와 문자열을 대조했다.

## 판정: **FAIL** (FAIL 1 · WARN 17)

FAIL 은 하나다. 고객관리 상세가 기존 연락처 권한을 우회한다. 나머지 계약(병합 4줄 · 확정 → 근무일 · 입구 셋 · 멱등 · 리마인드 앞뒤 비교 · 소켓 미래 한 건 · 메뉴 · 은퇴 · 변환 · #369 · 영수증)은 SPEC 대로다.
다만 **시험이 실제 배선(`apply_schedules` · `home()` · `confirm_sent` · `mark_gone` · `refresh_future_visit`)을 지나지 않는다.** 그래서 QA e2e 가 그 자리를 직접 봐야 한다(아래 「조용히 통과하는 자리」).

---

## FAIL

### F1. 고객관리 「방문 상세」가 전화 · 보조 전화를 권한 없이 보인다 — 기존 `customer.phone` 계약 우회
- 자리: `backend/day/services/happycall_list.py:329-331`(`phone` · `additional_phone` 늘 채움) · `templates/partials/customer_happycall_detail.html:37-40`(조건 없이 `kv("전화")` · `kv("보조")` · `kv("이메일")`) · 라우트 `routers/customer_happycall.py:112-125`(로그인만 검사)
- 근거: 기존 고객 화면은 모두 `access_for(view).phone`(`policies/customer_permissions.py:62,99` · `policies/permissions.py:68-75 may_view_customer_phone`)으로 연락처를 가린다. 간호 · 피부관리 직무는 못 본다.
  - `customer_info.html:64` · `customer_chart_header.html:5` · `customers_list.html:57,70` · `customer_registration.html:44` · `services/customers.py:92-94`
  - 고객관리 상세는 같은 고객의 전화번호를 그 직무에게도 보인다.
  - SPEC-014 §2 「연락 카드 = 전화 · 보조 …」 는 권한을 말하지 않는다. 또 OQ-HC-1 은 「고객 메뉴에 들어갈 수 있는 직원」, 곧 고객 화면과 같은 권한을 기본값으로 정했다.
- 실패 장면: 간호 직무 직원이 고객관리 → 고객 이름 → 상세를 열면, 고객 차트에서는 가려진 휴대폰 · 보조 번호가 보인다.
- 고침 제안: `visit_detail` 에서 `access_for(view).phone` 이 거짓이면 `phone` · `additional_phone` 을 None 으로 둔다(이메일 · SNS 는 기존 화면 기준을 따른다). 시험은 순수 presentation 쪽에 둔다.
  만약 사용자가 「고객관리는 연락이 일이니 다 보인다」로 정하면 WARN 으로 내리고 SPEC-014 OQ 에 적는다.

---

## WARN

### 해피콜 · 리마인드

**W1. 입구 ③ 이 주 확인 길 두 곳에 붙지 않는다 — 귀가를 잡는 것은 그 앞의 입구 ① 이다**
- 붙은 곳 셋:
  - `outbox_delivery._confirm_now` → `settle_hook`(`emr_sync.py:65-67` · 등록 순서 = `apply_stages` 다음)
  - `emr_sync.run_schedules`(`:405-410`)
  - `schedule_signal_confirm._confirm_once`(`:294-295`)
- 안 붙은 곳 둘:
  - **`write_confirm._settle_in`**(`write_confirm.py:344`). 2xx 뒤 `confirm_sent` 와 `settle_unknown` 이 지나는 **주 경로**다.
  - `write_confirm.finish_round`(`:498`)
- 지금은 맞게 돈다. 이유는 둘이다.
  - `_read_visit`(`write_confirm.py:124-127`)가 확인 **전에** `save_visit_snapshot` → `apply_schedules` 를 돈다.
  - `pending_guards` 가 `{}`(`emr/sync_tasks.py:175-180`)다. 그래서 `hold_step` 이 거짓이고, KOS 의 `procedure_done` 이 savepoint 로 되돌려진 DB 값을 덮는다. 입구 ① 이 그 바뀜을 본다.
- 이 전제(가드 없음 · ① 이 재생보다 먼저)는 코드에도 시험에도 적혀 있지 않다. 가드가 돌아오거나 순서가 바뀌면 연결 병원의 [귀가 대기] 줄이 **조용히** 안 생긴다.
  - `schedule is None` 인 「superseded」 확인(`write_confirm.py:144`)은 사본을 읽지 않고 재생한다. 이 자리는 지금도 ① · ③ 어느 쪽도 지나지 않는다.
  - 근거: SPEC-014 §3 입구 표 ③ · FR1(고침 2 N3).
- 권장:
  - `happycall_settle.py` 머리 주석과 be-fix-3 보고에 「`write_confirm` 길은 ① 이 맡는다 · 전제 = `pending_guards` 빈 보호」를 적는다.
  - `confirm_sent` 로 `home()` 뒤 줄이 생기는 infra 시험 하나를 둔다.

**W2. 입구 ③ `reconcile` 이 「바뀜」이 아니라 「지금 상태」로 맞춘다 — 설정을 바꾼 뒤 이미 귀가한 방문에 줄이 생긴다**
- 자리: `emr/sync_happycall.py:414-426`(귀가 단계인 방문마다 `on_discharge`) · `_types` 는 종류의 `active_since` 만 거르고 주기 · 진료항목은 시각을 보지 않는다(`:99-111`).
- 부르는 자리: `settle_hook` 은 확인된 쓰기마다(차트 저장 등 귀가와 무관한 것 포함) 그 방문에 대해 부른다. `run_schedules` 의 `after_stages` 는 재생이 하나라도 있으면 **그 회차 방문 전부**에 대해 부른다(`emr_sync.py:408`).
- 실패 장면: 해피콜 「방문 후 1일」을 쓰던 중 오전에 「7일」 주기를 더한다. 오후에 어떤 쓰기든 확인되면, 아침에 이미 귀가한 오늘 방문들에 7일 줄이 새로 생긴다. 「선택」 진료항목을 더해도 같다.
  - 입구 ① · ② 는 바뀜 기준이라 이렇게 하지 않는다. 그래서 입구마다 결과가 다르다.
- 근거: SPEC-014 §3 「설정이 바뀔 때 — 더한 주기 · 대상 = 다음 판정부터」 · 앞 결정 「설정 변경 = 다음 귀가부터」.
- 권장: `after_stages` 는 재생 결과 `applied` 에 `flow_step` 바뀜이 있는 방문만 맞춘다. 또는 주기 · 진료항목 행의 `created_at ≤ 귀가 시각` 으로 거른다.

**W3. 단계 시각이 없으면 「지금」을 귀가 시각으로 쓴다 — 적용 시작 가드가 무력해진다**
- 자리: `emr/sync_schedules.py:667`(`row["flow_step_at"] or now`) · `sync_happycall.py:426`(`at or now`). `flow_step_at` 은 KOS `flowStepUpdatedDateTimeUtc`(`emr/kos/mapper.py:613`)라 비어 올 수 있다.
- 실패 장면: DAY 에 처음 들어오는 지난 방문(`before` 없음 · 이미 `completed`)을 날짜 열기나 백필로 읽는다. 단계 시각이 비어 있으면 `active_since ≤ now` 가 참이 되어 지난 방문에 해피콜 줄이 생긴다. 연락 날짜가 지난 줄이라 기간 필터에서 「기한 지남」으로 쌓인다.
- 근거: SPEC-014 케이스 매트릭스 「해피콜 켠 뒤 지난 방문을 날짜 열기로 다시 읽음 → … 귀가 시각 < 적용 시작이면 없음」.
- 권장: 시각이 없으면 `reserved_start_at` 같은 방문 날짜를 쓰거나 만들지 않는다. 판단은 기획(OQ 추가).

**W4. 미래 한 건 다시 읽기의 404 = 새 예약 직후 잠깐 보이지 않는 404 와 구별이 안 된다**
- 자리: `services/schedule_future_visit.py:135-137` → `mark_gone`(`:165-185`)
- 근거: `write_confirm.py:385-386` 가 「새 예약은 2xx 직후 잠깐 404」라고 적어 두고 다시 읽는다. 소켓 `updated` 가 KOS 데스크의 **새 미래 예약** 직후에 오면 한 건 읽기가 404 를 받는다.
  - DAY 에 없는 방문이라 `unknown_visit` 로 끝난다. 다시 읽지 않아 그 예약과 리마인드 줄이 들어오지 않는다.
  - 로그는 info 한 줄뿐이다. 그 날짜를 누가 열어야 들어온다.
- 권장: 404 이고 DAY 에 없는 방문이면 짧게 한 번 더 읽는다(`AGAIN` 표시 재사용). 또는 OQ-HC-24 에 「모르는 방문 404 = 무시」를 명시한다.

**W5. 리마인드 판정이 회차마다 질의를 더한다 — 「사용 중 리마인드 0 이면 질의 0」이 아니다**
- 자리: `emr/sync_happycall.py:322-335`
  - 취소 · 노쇼 · KOS 삭제 방문이 창에 하나라도 있으면 사용 중 리마인드가 없어도 `drop_unsent` UPDATE 가 1번 돈다.
  - 살아 있는 `reserved` 방문이 하나라도 있으면 `_types` SELECT 가 1번 돈다.
  - 오늘 회차(10초)마다 늘 1~2 질의다.
- 사용 중일 때: `_visit_items` 3 + 기존 줄 1 + 줄마다 UPDATE · INSERT.
- 입구 ③(W2)이 붙는 회차: 귀가한 방문마다 `on_discharge` 4~5 질의가 N+1 로 돈다(`sync_happycall.py:421-426`). 하루 귀가 50건이면 재생 있는 회차마다 약 200 질의다.
- `apply_schedules` · `run_schedules` 에 query-count 시험이 없다. 근거: AGENTS.md 「N+1 위험 경로는 query-count 테스트로」.
- 권장:
  - `drop_unsent` 앞에 사용 중 리마인드 종류 유무를 먼저 본다(한 질의).
  - `reconcile` 은 W2 대로 바뀐 방문만 본다.
  - query-count 시험 하나를 둔다.

**W6. 해피콜 판정 예외가 쓰기 확인 · 동기화를 같이 되돌린다**
- 자리: 세 정착 자리 모두 확인 transaction 안이다(`emr_sync.py:408-411` · `schedule_signal_confirm.py:295-296` · `outbox_delivery._confirm_now`).
- SPEC 「같은 transaction」 그대로라 계약 위반은 아니다. 다만 해피콜 버그 하나가 KOS 쓰기 `confirmed` 전이와 오늘 회차 반영을 함께 막는다. 격리가 없다.
- 권장: 남겨 두되 실물 로그 감시 항목으로 둔다(아래 「실물」 8).

**W7. 고객관리 목록 · 상세에 활성 직원 검사가 없다**
- 자리: `services/happycall_list.py:65`(`list_page`) · `:246`(`visit_detail`) — `require_active_staff` 없음. 체크(`:209`)와 기존 고객 목록(`services/customers.py:91`)에는 있다.
- 근거: OQ-HC-1 「고객 메뉴에 들어갈 수 있는 직원」 = 기존 고객 화면 규칙.

### 스케줄

**W8. 팀 재제출로 해소된 앞 충돌이 열린 채 남아 [확정]을 막는다**
- 자리: `services/schedule_writes.py:209-230` — 새 병합에 충돌이 **있는 칸만** 앞 행을 지운다.
- 실패 장면: 팀 v2 와 총괄이 칸 X 에서 충돌한다. 팀이 v3 에서 총괄 값과 같게 다시 낸다. 병합 결과는 「둘이 같음 → 그대로」인데 v2 충돌 행은 `picked = NULL` 로 남는다.
  그래서 [확정]이 409 `schedule_conflicts_open` 이 되고, 화면에는 이미 맞는 칸에 빨간 테두리가 남는다.
- 근거: SPEC-013 §3 병합 표 3줄(「B X X → 그대로」) · OQ-SC-13(지우는 때는 [확정]이 기본값이지만 해소된 칸은 다루지 않음).
- 권장: 그 팀이 다시 낸 칸 중 충돌이 아닌 칸의 열린 충돌 행을 지운다. 순수 시험을 하나 둔다.

**W9. 변환 `--dry-run` 이 근무 유형 없는 병원을 「확인 필요」로 본다 — 실제 실행은 통과한다**
- 자리: `services/schedule_convert.py:69-74`(`ensure_shift_types` 는 실행 때만 돈다)
- 영향: 기본 행이 없는 새 병원에서 dry-run 은 종료 2, 실행은 0 이다. dev · prod 는 유형이 있어 영향이 없다. 수 보고 절차에서 헷갈릴 수 있다.

**W10. 직원 설정 팀 · 직급 칸 이름 · 값 글자가 시안에 없다**
- 자리: `templates/partials/staff_settings_detail.html:36,39`(`팀` · `직급`) · `presentation/staff_settings.py:81-94`(원장 … · 팀원 … 대표)
- 근거:
  - SPEC-013 §2 는 「칸 이름 · 값 글자 = 결정 표 단어 · OQ-SC-29」로 허용한다.
  - Delivery #370 「검토할 부분」은 「직원 설정 팀 · 직급 칸(결정 단어)」을 **사용자 확인 대상**으로 적었다.
  - 시험(`test_screen_copy._strings()` — `tests/architecture/test_screen_copy.py:496-509`)은 템플릿과 `static/day.js` 만 본다. 그래서 `TEAM_OPTIONS` · `RANK_OPTIONS` · `presentation/schedule.py:24-31` 뱃지 · `policies/happycall.py:74-85` 글자를 보지 못한다.
- 권장: 최종 보고에서 사용자에게 글자를 확인받는다. copy 시험 범위에 presentation · policies 글자를 넣는다.

**W11. 화면용 글자가 `policies/` 에 있다 — 계층 규칙**
- 자리: `policies/happycall.py:74-85`(`방문 후 …` · `선택한 진료항목 n개`) · `services/happycall_list.py:49`(`NONE_TEXT = "없음"`)
- 근거: AGENTS.md 「`policies` 는 화면 표현 … 을 모른다. `presentation` 이 정책과 값을 사용한다」.

### 화면

**W12. 방문 상세는 원내 현황 상세의 클래스만 재사용하고 마크업은 복사본이다**
- 자리: `templates/partials/customer_happycall_detail.html:23-34`
  - 고객 카드를 손으로 썼다. 원내 현황은 `reservations_parts.inhouse_card` 를 부른다(`hospital_board_detail.html:18`).
  - `dash()` 가 `없음` 이고, 원내 현황은 `—` 다.
  - `day-hb-*` · `day-res-*` 클래스 22개를 재사용하고 새 CSS 는 없다.
- 근거: SPEC-014 §2 「원내 현황 사이드 「상세」와 같은 마크업 · 클래스」. 시안도 손 복사라 정본과는 맞다. 두 사본이 갈라질 위험이 있다.

**W13. 상세 링크를 새 탭(⌘ · 가운데 클릭)으로 열면 껍데기 없는 조각이 뜬다**
- 자리: `routers/customer_happycall.py:112-125`(늘 조각) · `js/happycall.js:103`(수정 키 클릭은 링크를 그대로 따름)

**W14. 고객 이름을 빨리 두 번 누르면 상세가 두 번 붙는다**
- 자리: `js/happycall.js:56-61`(비운 뒤 `beforeend` · 앞 요청을 취소하지 않음)

**W15. `happycall.css:337-451` 이 공용 기간 달력(`.cc-calendar-*`)을 이 화면에서만 다시 칠한다**
- 영향: 같은 `date_range` 매크로가 고객 화면과 다르게 보인다. 팀 라벨 표도 세 곳에 있다(`work_settings.html:6-9` · `presentation/staff_settings.py:81` · JS `SC_TEAM`).

### 형식 검증 영수증

**W16. 영수증 재동기화는 맞다. 다만 절차상 독립 리뷰가 빠졌다(이 리뷰가 대신함) · 감사(`maintenance formal`)는 돌지 않았다**
- 독립 재계산 결과(`/private/tmp/claude-501/fv-audit/recompute.py` — `scripts/devtools/verification_binding.py:111-157` 논리를 옮긴 것 · 저장소 import 없음):
  - 저장 범위 파일 hash 10 · 함수 hash 20 · staged 함수 6 · spec · model · runner hash 가 **지금 트리 = base `e10ee459`** 로 모두 같다.
  - `write_stage.py` 는 base 와 diff 0 이다.
- `source-map.json` 이 base 와 다른 곳은 넷뿐이다.
  - 기준 commit `bdcab46f → e10ee459`(머리 · 영수증 둘)
  - `error_codes.py` hash(디스크 값 `330f4cf6…` 과 같음)
  - overlay 목록에서 `mapper_kos_keys.py`(이제 `e10ee459` 에 커밋됨) 대신 `error_codes.py`
  - 두 실행의 증거 hash · 평가 hash
  - be-fix-3 §B 주장과 같다. 영수증 79 항목의 현재 hash 가 모두 맞고, 바뀐 파일은 `error_codes.py` 하나다.
- 실행 증거:
  - `chart-sync-fix3/source-map.json` 은 커밋할 source-map 과 바이트가 같다.
  - formal 로그는 exit 0 으로 끝난다. 정상 조합은 exit 0, 잠금 제거 조합은 exit 12(TLC 위반 = 기대)다.
  - proof 는 정상이 kernel_checked(공리 `propext` 만)이고, 비교 반전은 세 정리 모두 실패(`sorryAx`)한다. 기대한 음성 대조다.
  - 시각 순서가 맞다: 코드 마지막 변경 21:10:28 → formal 21:10:29 → proof 21:13:38 → source-map 21:14:04.
- 남는 것:
  - `bdcab46f` 가 HEAD 조상이 아니라서 감사 단계를 건너뛰었다. 이번 변경 전부터 있던 문제다.
  - `runs.json` 의 `product_verdict: "not-assessed"`.
- 의미 판정: `error_codes.py` 는 enum 멤버 4개를 덧붙인 것이다. 저장 프로토콜 · 잠금 · 기준 비교와 무관하다(in sync) — **동의**.
- 입구 ③ 을 옮긴 것의 SPEC 정합: 「되돌려진 조작 뒤 재생에서 다시 · 멱등」의 뜻은 지킨다.
  - 멱등: 부분 유일 `0051:127-131` + `on_conflict_do_nothing` 같은 `index_where`(`sync_happycall.py:118-141`).
  - 빠진 재생 길과 그 대가는 W1 · W2 에 적었다.

### 시험

**W17. A3 · A2 의 「입구 · 배선」 시험이 함수 단위에서 멈춘다**
- 해피콜(`tests/day/test_happycall_db.py`)은 `on_flow` · `on_discharge` · `judge_remind` · `drop_unsent` · `after_stages` 를 **직접** 부른다. 아래 자리를 지나는 시험은 없다.
  - `apply_schedules` → `_happycall`(① 배선 · `before` 비교 · `kos_deleted` 판정)
  - `board_tasks.home()` · `board_home.undo_home()`(② · savepoint 되돌림 뒤 ③)
  - `write_confirm.confirm_sent`(주 확인 길)
  - `mark_gone`(404 시험 `:332-345` 는 `drop_unsent` 만 부르고 `deleted_at is None` 을 단언한다)
  - `refresh_future_visit`(가드 켬 · 한 번 더 · 새 고객)
  - 이 배선이 빠지거나 순서가 바뀌어도 시험은 초록이다.
- 스케줄은 병합 4줄 · 확정 → 근무일 · 권한 · stale 이 순수 + infra 로 덮여 있다(`test_schedule_rules.py` · `test_schedule_db.py`). 원내 현황 = 확정본은 규칙 6 그대로(`queries/hospital_board.py:105-109` `kind = work`)라 회귀가 없다.

---

## PASS (항목별 대조)

**스케줄**
- 병합 4줄(빈 칸 = None 도 값 · 새 직원 칸 더함): `policies/schedule.py:298-322`
- 충돌 남음 → [확정] 409: `schedule_writes.py:436-438`
- 확정 = 빈 칸 → 「종일」(없으면 409 `schedule_no_full_day`): `schedule_confirm.py:76-82` · `policies/schedule.py:340-342`
- `staff_work_day`: 첫 확정 = 전부 교체 · 그 뒤 = 다른 행만 · kind = 유형 kind · source schedule — `schedule_confirm.py:155-180` · `policies/schedule.py:345-359` · 살아 있는 (병원, 직원, 날짜) 유일(`models/staff.py:184`)
- 편집 판정(팀장 · 부팀장 = 자기 팀 · 원장 팀 제출 없음 · 총괄 · DAY_ADMIN = 총괄 — OQ-SC-30): `policies/schedule.py:101-140`
- revision · 기준 번호 · 확정 번호 409 `schedule_stale`: `schedule_writes.py:107,264,302,345,479`
- 병원 × 달 advisory 잠금: `schedule_confirm.py:38-41`
- 총괄 몸통에 없는 팀 유지(be-fix-1): `policies/schedule.py:253-272` · `schedule_writes.py:306-350`
- team · rank 를 KOS 동기화 · 로그인이 덮지 않음 · 처음 값 = 새 행과 직무가 처음 붙는 행(OQ-SC-27) · `team IS NULL` 판정 아님: `emr/sync_staff_placement.py` · `sync_master.py:239-269` · `auth_membership.py:72-98`
- 12월 변환(대상 = 근무표 대상 · 행 없음 = 휴무 · 직접 입력 → 종일 + 시각 스냅샷 · 이미 있음 · 못 찾은 유형 → 종료 2 · dry-run = 수만 · 이름 · id 출력 없음): `services/schedule_convert.py` · `runtime/schedule_convert.py`
- 메뉴(prod 분기 제거 · 「관리」 = 탭 하나라도 · 링크 = 보이는 첫 탭 · 설정 탭 줄 끝 근무 설정): `menu.py` · `routers/login.py:77` · `test_schedule_menu.py:95`
- 넣기 명령 은퇴(`runtime/staff_roster.py` 삭제) · seed 남음(`scripts/seed_demo_roster.py` → `services/demo_roster.py`)

**해피콜**
- 입구 ①: `apply_schedules` 의 작업까지 다 쓴 뒤 · `reconcile_absent=False` 가 돌아가는 자리 앞 — `sync_schedules.py:393-395`
- 입구 ②: `_flow` 뒤 같은 transaction — `board_tasks.py:255-257` · `board_home.py:56-57`
- `happycall_*` 는 `VISIT_TABLES` 밖 · `write_stage.py` 무변경
- 줄 → 작업 = `visit_task` FK 만(composition FK 없음): `0051`
- 되돌림 = 체크 안 된 해피콜 줄 지움 · 끔 · 삭제 · 구분 바꿈 = 체크 안 된 연락 날짜 ≥ 오늘(오늘 포함 · OQ-HC-25): `sync_happycall.py:383-399`
- 리마인드 앞뒤 비교
  - 생성: 지난 날짜면 안 만듦 · OQ-HC-20
  - 안 보낸 줄 날짜 다시 계산 · 보낸 줄 그대로
  - 취소 · 노쇼 · KOS 삭제 = 안 보낸 줄만 지움
  - 창 밖 사라짐은 판정 뒤라 건드리지 않음 — FR3
  - 자리: `sync_happycall.py:311-377`
- 소켓 미래 한 건
  - 리스너는 DB 를 쓰지 않고 worker 태스크를 낸다. 발행에 실패하면 회차로 떨어진다(`schedule_listener.py:239-256`).
  - `save_visit_snapshot(snapshot_started_at=…)` = 가드 켬 · 고객 행 포함(`ext_sync.py:617-637`)
  - 404 = 잠금 · 열린 쓰기 보호 · `deleted_at` + 지움 한 transaction
  - 「한 번 더」 Redis 묶기(경합 순서를 따라가 봤다. 잃는 이벤트 없음): `schedule_future_visit.py:84-120`
- 체크: 행 잠금 · 이미 체크된 줄 안 덮음 · 끔 = 지움 · 동시 `drop_unsent` 와 직렬화 — `happycall_list.py:200-231`

**화면 · #369**
- 시안 글자는 그대로다. W10 의 칸 이름 말고 지은 글자는 0 이다(시안 html · js 문자열 대조).
- 인라인 스크립트 · `onclick` · `eval` · CDN 0 · 색 = 토큰만.
- `names.js` 끝 4줄(`:38-41`) · 모듈은 `names.js` 에서만 import · `app.css` @import 끝 2줄(`:42-43`).
- 생성물 `static/day.js` · `day.css` 의 source · output 지문을 다시 계산하니 일치했다(빌드 결과와 같음).
- HX 조각 / 전체 분기 · 모든 쓰기에 `X-CSRF-Token`.

---

## 조용히 통과하는 자리 (시험이 못 보는 곳)

1. **연결 병원 [귀가 대기] → 해피콜 줄**은 `confirm_sent` 의 사본 반영(①)이 만든다. 전제는 `pending_guards = {}` 다. 가드가 돌아오면 시험은 초록인데 줄이 안 생긴다(W1 · W17).
2. `apply_schedules` → `_happycall` 배선을 지나는 시험이 없다. 호출 한 줄이 빠져도 초록이다(W17).
3. 404 시험이 `mark_gone` 을 부르지 않는다. 오히려 `deleted_at is None` 을 단언한다(`test_happycall_db.py:345`).
4. `refresh_future_visit`(가드 · 한 번 더 · 새 고객 · `guarded` 판정이 `str(exc) == INCOMPLETE` 글자 비교 `:159`)는 DB · Redis 시험이 없다. 오류 글자가 바뀌면 가드 결과가 예외로 바뀌어 태스크가 `error` 를 낸다.
5. 새 예약 직후 404 → `unknown_visit` 는 info 로그 한 줄뿐이다(W4).
6. `reconcile` 이 설정 변경 뒤 지난 귀가에 줄을 더한다(W2). 이것을 보는 시험이 없다.
7. 회차 질의 수 · 시간(W5) — query-count 시험이 없다.
8. 화면 글자 시험이 presentation · policies 글자를 보지 않는다(W10).
9. `after_stages(visits=None)` → `recent_visits` 는 운영에서 안 쓰는 길이다(모든 호출이 방문 목록을 준다). 시험만 그 길을 지난다.

## 직원이 실물에서 만날 자리 (QA 로컬 e2e 가 볼 것)

1. **연결 병원(데모 지점)** 현황판 [귀가 대기] → 6초 안 확인 → 고객관리 오늘 목록에 그 방문의 해피콜 줄이 있는가.
   - [귀가 대기 취소] 뒤 줄이 사라지는가.
   - 다시 [귀가 대기] 하면 새 줄이 생기는가(W1).
2. 해피콜 종류에 주기를 더한 뒤 아무 쓰기(차트 저장 등)를 하면, 이미 귀가한 오늘 방문에 새 주기 줄이 생기는가(W2 — 생기면 SPEC 과 다름).
3. **간호 · 피부관리 직무 계정**으로 고객관리 → 상세를 열면 전화번호가 보이는가(F1 — 보이면 FAIL 재현).
4. KOS 데스크에서 **새 미래 예약**을 만들 때 소켓 → 한 건 읽기 결과 로그가 `saved` 인가 `unknown_visit` 인가. 리마인드 줄이 생기는가(W4).
5. 미래 예약의 날짜 변경 · 취소 · KOS 삭제 → 줄 날짜 다시 계산 · 지움(`gone`) · 체크된 줄은 남음.
6. 팀장 v2 충돌 → 같은 칸을 v3 에서 총괄 값과 같게 다시 냄 → 총괄 [확정]이 막히는가(W8).
7. 확정된 달 원내 현황:
   - 휴무 칸 직원이 빠지는가.
   - 팀 없는 직원이 빠지는가 — 사용자 확인 사항(OQ-SC-23).
   - 모두 휴무인 날은 「전원 출근」으로 돌아가는가(규칙 6 그대로).
8. 오늘 회차 로그에 해피콜 판정 예외가 섞여 확인 · 동기화가 실패하지 않는가(W6). 회차 시간이 늘었는가(W5).
9. 저장 · 제출 · 확정 실패(400 · 409)에 안내 글자가 없어 아무 반응이 없다(OQ-SC-17 · OQ-HC-22 — 결정대로지만 직원 체감 큼).
   - stale 409 는 새로고침으로 칠하던 것을 잃는다.
   - 근무 설정 시각 고침은 저장 표시가 없다.
10. 확정본 없는 달로 조회 이동 = 회색 빈 판(OQ-SC-6 · 글자 없음).
11. 해피콜 삭제 확인 창은 제목이 없다(OQ-HC-6). 발송 체크가 실패하면 체크만 되돌아간다.
12. 직원 설정 팀 · 직급 콤보: 빈 값 줄에 글자가 없다. 「팀」 · 「직급」 · 값 글자는 사용자 확인이 필요하다(W10).
13. 고객 이름을 ⌘ 클릭하면 껍데기 없는 조각이 뜬다(W13). 빨리 두 번 누르면 상세가 두 번 붙는다(W14).
14. 12월 변환 dry-run 수:
    - 지금 살아 있는 행 = W + X 인가.
    - 「직접 입력 → 종일」 = 1(dev 기준)인가.
    - 두 번째 실행이 종료 2 인가.

## 참고 (기존 부채)

- 영수증 기준 commit `bdcab46f` 가 HEAD 조상이 아니다(스쿼시 머지 흔적). `verification_maintenance formal` 감사가 시작 단계에서 멈춘다. 이번 변경 전부터 있던 문제다.
- 새 CSS 의 raw px(파일마다 약 98)는 `hospital-board.css` 선례를 따른 것이다(`app.css:8` 은 토큰을 권함).
