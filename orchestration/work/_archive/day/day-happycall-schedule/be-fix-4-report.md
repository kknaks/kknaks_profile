# day-happycall-schedule — backend 고침 4 결과 보고 (코드 검수 FAIL 1 · WARN)

## 상태: done — 템플릿 · js · styles 안 건드림 · 정형 검증 영수증 묶인 파일 무변경(formal · sync 시험 통과)

| # | 처리 | 근거 · 자리 | 시험 |
|---|---|---|---|
| F1 | 상세 전화 · 보조 전화를 `access_for(view).phone` 거짓이면 비움(이메일 · SNS 그대로) | `presentation/happycall.visible_contacts` · `routers/customer_happycall.visit_detail` 이 서비스 결과에 적용 | `test_happycall_rules::test_방문_상세_전화_권한_없으면_전화_보조_가림_F1` |
| W1 | 머리 주석에 전제 명시(write_confirm 길 = 입구 ① · `pending_guards` 빈 보호 · ① 이 재생보다 먼저 · superseded 확인 틈) | `services/happycall_settle.py` 머리말 | `emr/test_happycall_sync_wiring::test_입구_1_앞_행_비교_귀가_KOS_삭제` — `pending_guards == {}` · savepoint 로 되돌려진 DB 단계(시술) 위에 KOS 귀가 대기 사본 → ① 이 바뀜(시술→귀가 대기 · 단계 시각)을 봄. **주의: `confirm_sent` 전체 길(가짜 KOS 쓰기 · 다시 읽기)을 끝까지 돌리는 시험은 아님** — 전제 두 가지를 실제 `apply_schedules` 로 직접 지킴(그 길이 `_read_visit` → `save_visit_snapshot` → `apply_schedules` 로 ① 을 지남). 끝까지 길은 qa e2e 몫으로 남김 |
| W2 | 입구 ③ = 재생 **앞** 단계를 잡고 재생 **뒤** 단계가 바뀐 방문만 `on_flow`(바뀜 기준) · 지금 상태로 다시 판정 안 함. 훅 = 앞 훅(`before_hook`) → `apply_stages` → 뒤 훅(`settle_hook`) 순서 등록 · `run_schedules` · signal confirm 도 같은 기준 | `emr/sync_happycall.replay` · `services/happycall_settle.before/after` · `emr_sync.py` 등록 · `schedule_signal_confirm` | `test_happycall_db::test_입구_3_재생이_단계를_바꾼_방문만_판정한다` · `test_주기를_더한_뒤_무관한_재생은_이미_귀가한_방문에_새_줄을_안_만든다` · `board/test_happycall_board_wiring` |
| W3 | 단계 시각 없으면 해피콜 줄을 만들지 않음(`on_flow(at=None)`) · `apply_schedules` 는 `row["flow_step_at"]` 그대로 넘김(OQ 는 코디) | `sync_happycall.on_flow` · `sync_schedules._happycall` | `test_happycall_db::test_단계_시각이_없으면_해피콜_줄을_만들지_않는다` |
| W4 | 404 이고 DAY 에 없는 방문 = 1.5초 쉬고 한 번 더(「한 번 더」 표시 재사용 · Redis 없으면 바로 한 번 더) · 그래도 404 면 무시 + info 로그 | `services/schedule_future_visit.refresh_future_visit` · `mark_gone` | `test_happycall_rules::test_미래_한_건_모르는_방문_404_는_짧게_한_번_더_그래도_404_면_무시` |
| W5 | `judge_remind` 첫 질의 = 사용 중 리마인드 유무(`has_active`) · 0 이면 그 뒤 질의 0(취소 · 노쇼 있어도) · reconcile 은 W2 대로 | `sync_happycall.judge_remind` · `has_active` | `test_happycall_db::test_리마인드_사용_중_종류_없으면_판정은_한_질의`(방문 20 · 질의 1 — `apply_schedules` 끝 판정 자리의 query-count) |
| W6 | 처분 없음(같은 transaction = 스펙) | — | — |
| W7 | 목록 · 상세에 `require_active_staff` | `services/happycall_list.list_page` · `visit_detail` | 기존 목록 · 상세 infra 시험(활성 직원으로 통과) |
| W8 | 그 팀이 다시 낸 칸 중 이번 병합에서 충돌 아닌 칸의 열린 충돌 지움 | `policies/schedule.resolved_conflicts` · `services/schedule_writes._merge_into_chief` | `test_schedule_rules::test_팀_재제출로_해소된_열린_충돌은_지운다_고침_4_W8` |
| W9 | dry-run 도 근무 유형 0 인 병원은 「실행 때 기본 행 넣음」 = 확인 필요 아님(종료 0) | `services/schedule_convert.convert` | `test_schedule_db::test_변환_dry_run_은_근무_유형_없는_병원도_실행과_같게` |
| W11 | `cycle_text` · `cycle_tag` · `target_text` · `없음` 을 `presentation/happycall.py` 로 | `policies/happycall.py` 에서 뺌 · 서비스가 presentation 사용 | `test_happycall_rules::test_주기_글자_태그_대상`(presentation 으로) |
| W17 | 배선 시험 — `apply_schedules` → 판정(① · before 비교 · KOS 삭제 → `kos_deleted`) · `home()` · `undo_home()`(실제 API · 서비스가 그 방문으로 부름 + ③ 자리로 줄 생김 · 지움) · `mark_gone`(실제 `deleted_at` · 줄 지움 · 모르는 방문 `unknown_visit` — 앞 시험의 `deleted_at is None` 단언 고침) · `refresh_future_visit`(한 번 더 · 404 재시도 · 가드 켬 = `save_visit_snapshot`(고객 행 포함 길)에 `snapshot_started_at`) · 가드 판정 = `EmrError.name == SNAPSHOT_INCOMPLETE`(글자 비교 아님 — 새 예외 하위 클래스는 Taut 가 고유 `ErrorCode` 를 요구해 영수증 묶인 `error_codes.py` 를 다시 건드리게 되므로 기존 `name` 칸 사용) | `emr/test_happycall_sync_wiring.py`(새) · `board/test_happycall_board_wiring.py`(새) · `test_happycall_db::test_미래_한_건_404_는_KOS_삭제와_같게` · `test_happycall_rules::test_미래_한_건_*` | 왼쪽 |

## 변경 파일
- `backend/day/emr/sync_happycall.py` · `backend/day/emr/sync_schedules.py` · `backend/day/services/happycall_settle.py` · `backend/day/services/emr_sync.py` · `backend/day/services/schedule_signal_confirm.py` · `backend/day/services/schedule_future_visit.py` · `backend/day/services/ext_sync.py` · `backend/day/services/happycall_list.py` · `backend/day/services/happycall_settings.py` · `backend/day/services/schedule_writes.py` · `backend/day/services/schedule_convert.py` · `backend/day/policies/happycall.py` · `backend/day/policies/schedule.py` · `backend/day/presentation/happycall.py` · `backend/day/routers/customer_happycall.py`
- 시험: `test_happycall_rules.py` · `test_schedule_rules.py` · `test_happycall_db.py` · `test_schedule_db.py` · `emr/test_happycall_sync_wiring.py`(새) · `board/test_happycall_board_wiring.py`(새)

## 검증
- `scripts/test.sh --workers 1` 직렬 — 해피콜 · 스케줄 규칙 · DB · 배선 두 파일 · formal · sync · 리스너 · 스냅샷 가드 · signal confirm → **135 passed**
- `uv run pytest -q backend/tests/day`(순수) → 2329 passed · 1238 skipped
- ruff · ruff format --check · mypy(1094 files) · taut 0 통과 · 정형 검증 영수증 묶인 파일(`write_stage.py` · `write_confirm.py` · `error_codes.py` 등) 이번 무변경(formal · sync 시험 통과)

## 주의 · 코디 확인
- W1 시험은 전제를 지키는 시험이지 `confirm_sent` 끝까지 길이 아님(위) — qa e2e 에서 연결 병원 [귀가 대기] → 확인 → 줄 생김을 실물로 보기를 권함.
- 현황판 시험 fixture 의 가짜 확인(`kos_accepts`)은 재생만 불러 운영 입구 ① · ③ 을 지나지 않는다 — 배선 시험은 ③ 자리를 둘러 운영과 같게 함.
- W3 로 KOS 가 단계 시각을 안 주는 귀가는 해피콜 줄이 안 생긴다 — SPEC-014 OQ 추가는 코디.
