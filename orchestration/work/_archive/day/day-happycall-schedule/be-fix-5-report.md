# day-happycall-schedule — backend 고침 5 결과 보고 (재검수 WARN R1 ~ R5)

## 상태: done — 템플릿 · js · styles 안 건드림 · 영수증 묶인 파일 무변경(formal · sync 시험 통과)

| # | 처리 | 시험(이름) · 깨지는지 확인 |
|---|---|---|
| R1 | 현황판 배선 시험을 엿보기 없이 실제 경로로 다시 씀. ② = **연결 없는 병원**(연결 행 지움 → savepoint · KOS 쓰기 · 재생 없음 · 쓰기 큐 0 단언)으로 [귀가 대기] → 줄 1 · [귀가 대기 취소] → 줄 0. 운영 ③ 자리 = 확인 훅 등록 순서(앞 훅 → `apply_stages` → 뒤 훅) · `run_schedules` · `_confirm_once` 의 재생 앞 · 뒤 호출 순서 | `board/test_happycall_board_wiring::test_연결_없는_병원_귀가_대기는_입구_2_가_줄을_만들고_취소가_지운다` · `test_happycall_rules::test_운영_입구_3_자리_훅_순서와_재생_앞뒤_고침_5_R1` · **변이 확인**: `board_tasks.home` 의 `on_discharge` 줄 지움 → 실패 · `board_home.undo_home` 의 `drop_unsent` 줄 지움 → 실패 |
| R2 | 연결 병원 **실제 worker 회차** 시험 — `KOS_WORKER` 가짜 KOS(`HomeKos`: `change-flow-step` 2xx · 다시 읽기 = 귀가 대기 · 시술 끝 사본) → 가짜 kick 이 `kos_worker` → `run_outbox` → `confirm_sent` → `_read_visit` → `save_visit_snapshot` → `apply_schedules`(입구 ①) → 확인 → 재생. 단언: 쓰기 `confirmed` · DAY 단계 `procedure_done` · 줄 1 | `board/test_happycall_board_wiring::test_연결_병원_귀가_대기는_실제_확인_길에서_줄이_생긴다` · **변이 확인**: `apply_schedules` 의 `_happycall` 호출 지움 → 실패 |
| R3 | 라우트가 템플릿 컨텍스트에 **`can_view_phone`**(bool · 기존 고객 화면과 같은 이름) · `detail_json.canViewPhone` 를 넘김(가림 `visible_contacts` 는 그대로). 템플릿 줄 빼기는 frontend 워커 몫 | `web/test_happycall_detail_phone::test_간호_직무는_상세_어디에도_전화_번호가_없다`(실제 라우트 · 템플릿 · 응답 어디에도 번호 없음 · `data-hc-detail-data` `canViewPhone=false` · `phone`/`additionalPhone` null) · `test_상담_직무는_전화가_보인다` |
| R4 | query-count 시험을 실제 `apply_schedules` 에 — 사용 중 종류 0 · 단계 그대로인 두 번째 회차에서 해피콜 표에 닿는 질의 ≤ 1(방문 여럿) | `emr/test_happycall_sync_wiring::test_apply_schedules_사용_중_리마인드_없으면_해피콜_질의는_하나_이하_고침_5_R4` |
| R5 | `flow_step_at=None` 인 귀가 사본을 실제 `apply_schedules` 로 넣고 판정 함수가 `at=None` 으로 불렸음을 단언 | `emr/test_happycall_sync_wiring::test_단계_시각_없는_귀가_사본은_시각_없이_넘긴다_고침_5_R5` · **변이 확인**: `sync_schedules._happycall` 에 `or now` 다시 넣음 → 실패 |

- 변이 확인은 코드를 잠깐 바꿔 한 번 돌리고 즉시 되돌림(되돌린 뒤 grep 으로 확인).
- R2 의 `confirm_sent` 길은 `_read_visit` → 입구 ① 로 줄을 만든다(운영 ③ 훅은 그 길에 없음 — 그 자리는 R1 순서 시험이 지킴).

## 변경 파일
- 코드: `backend/day/routers/customer_happycall.py` · `backend/day/presentation/happycall.py`(`detail_payload(..., can_view_phone=)`)
- 시험: `backend/tests/day/board/test_happycall_board_wiring.py`(다시 씀) · `backend/tests/day/emr/test_happycall_sync_wiring.py`(+2) · `backend/tests/day/web/test_happycall_detail_phone.py`(새) · `backend/tests/day/test_happycall_rules.py`(+1)

## 검증
- `scripts/test.sh --workers 1` — 해피콜 규칙 · ① 배선 · 현황판 배선 · 상세 전화 · frontend 화면 시험 · 해피콜 DB · formal · sync → **96 passed**
- ruff · ruff format --check · mypy(1095 files) 통과
