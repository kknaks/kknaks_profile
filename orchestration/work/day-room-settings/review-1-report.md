# 리뷰 리포트 — day-room-settings / code (2026-12-07)

- 대상: 워크트리 `CENTURION_DAY/day-room-settings`(`kknaksss/day-room-settings` · base origin/dev `6536b08f` · 미커밋 backend + frontend)
- 기준: Delivery #335 · DAY-SPEC-010(+ 000 ⑨ · 002 ㊲ · 007 고침 13 · 008 ④) · `_RESUME.md` §2 · `be-1-report.md` · `fe-1-report.md` · 레포 `AGENTS.md` · #334 선례 `services/staff_role_management.py`
- 방식: 읽기만(파일 수정 없음 · 로컬 스택 손대지 않음). 관련 시험만 돌림(전체 `check.sh` 안 돌림).

## 판정: WARN (FAIL 0 · WARN 2)

스펙의 쓰기 계약(Z1 ~ R3 · 확인 함수 · 회차 가드 · D1 ~ D4 · 409 · 서버 검사 · 배정 목록 4곳 · 연결 없는 병원)과 migration 0041 은 코드와 맞는다. 데이터가 깨질 경로는 찾지 못했다. 남은 것은 화면 쪽 하나(도면 끌기가 버리기 확인을 거치지 않음 · 코디 미결)와 시험 빈칸 하나다.

### 돌린 시험

| 명령 | 결과 |
|---|---|
| `uv run pytest -m "not infra"` — `test_room_settings_rules` · `emr/test_kos_rooms_management` · `board/test_board_room_type_filter` · `web/test_room_settings_screen` | 37 passed |
| `./scripts/test.sh`(일회용 격리 인프라) — `test_room_settings_db` · `migrations/test_room_type_migration` · `board/test_board_room_type_move` | 14 passed |
| `./scripts/test.sh backend/tests/migrations backend/tests/day/board backend/tests/architecture` | 1088 passed |

## FAIL

없음.

## WARN

### W1 — 도면 끌어 놓기(옮기기 · 크기 · 칩 놓기)가 버리기 확인 없이 저장 안 한 값을 버림 (브리프 5 · fe 미결)

- 곳: `backend/day/static/day.js:11479-11495`(`endDrag`)
- 지금 코드:
  - 순서 끌기(`day:sorted` · `day.js:11660-11690`)는 `guard(() => write("rooms" | "zones", …), restore)` 를 거친다. 저장 안 한 상세 값이 있으면 확인 창 `rs-leave` 가 뜨고, [닫기]를 누르면 원래 순서로 돌아간다.
  - 도면 끌기는 `return write("place", { room_id, x, y, w, h })` 로 **`guard` 없이 바로** 보낸다. 서버는 `View(zone, room=write.room_id)` 로 조각을 다시 그린다(`routers/room_settings.py:468-470`).
  - 그래서 ① 다른 방 상세에 고친 값이 있을 때 ② 저장 전 새 방(`room=new`)이나 새 타입이 있을 때 ③ **고르고 있는 바로 그 방**의 이름 · 타입 · 정원을 고치는 중일 때, 그 방을 끌기만 해도 고친 값이 확인 없이 사라진다.
- 근거: SPEC-010 S11g · S12c 「지키는 때」 목록에 도면 끌기는 없다. 다만 코디 기본값은 「순서 끌기처럼 버리기 확인을 거친다」이다(브리프 5). fe 리포트 이슈 2 와 같은 내용이다.
- 고칠 방향: `endDrag` 끝을 `return guard(() => write("place", {…}), () => clearDrag(d));` 로 바꾼다. 칩 놓기(`mode === "place"`)도 같은 길로 지나가므로 한 곳만 고치면 된다. JS 시험(`scripts/frontend/tests/room-settings.test.mjs`)에 「상세 값이 있으면 끌어 놓기가 확인 창을 연다 · [닫기] = 미리보기 지우고 보내지 않음」을 하나 넣는다.

### W2 — Z2 · Z3 · R3 확인 함수 시험 없음

- 곳: `backend/day/services/room_settings_writes.py:168-204`(`check_zone_rename` · `check_zone_reorder`) · `:265-279`(`check_room_reorder`)
- 근거: `backend/tests/day/test_room_settings_db.py` 가 확인 함수 중 R1 · R2 · Z1 만 부른다(`:245-400`). `orders_match` 순수 시험(`test_room_settings_rules.py:87`)은 있지만, 확인이 맞을 때 DB 에 쓰는 몫은 시험하지 않는다. 그 몫은 Z2 의 `title` 과 섞인 `grid_cols` · `grid_rows`, Z3 · R3 에서 다시 읽은 KOS 순서로 구역 · 방 전부를 덮는 `_write_zones` · `_write_rooms` 다. 섞인 저장의 Z2 쪽(이름 + 가로 × 세로를 한 번에)은 사용자 결정 「KOS 확인 때 한 번에」의 절반인데 시험으로 지켜지지 않는다. 레포 `AGENTS.md` 「테스트」에 따르면 upsert 는 실제 DB 로 확인할 대상이다.
- 고칠 방향: R2 시험(`:351`)과 같은 꼴로 시험 셋을 더한다. ① Z2 = 이름 + 가로 × 세로를 한 번에 쓰고, 이름이 안 맞으면 아무것도 쓰지 않음 ② Z3 = 보낸 순서가 맞으면 이은 구역 전부의 `sort_order` 를 씀 ③ R3 = 그 구역 방 전부의 `sort_order` 를 씀. 409 시험(`:442-447`)은 R3 · D1 만 보므로 D2(`update_zone` 이름 같음) · D3(`update_room` 이름 같음)의 409 도 한 줄씩 더하면 좋다.

## 항목별 대조 (같음)

| 스펙 | 코드 | 판정 |
|---|---|---|
| Z1 · R1 = 큐 한 행 · 호출 둘(create → reorder) · 새 것 맨 끝 | `emr/kos/rooms_management.py:102-166` — create 응답 id 로 `_reorder_after_create` · `reorder_plan([*ids, new_id], …)` · `sentOrder = len` | 같음 |
| reorder 실패 = 예외 없이 `reorderFailed` → 확인 함수가 순서를 보지 않음 | `rooms_management.py:114-120` · `room_settings_writes.py:60-66`(`created_matches`) | 같음 |
| create 4xx = failed · 응답 id 없음 · 5xx = unknown | `_created` → `EmrError`(상태 없음) · create 호출 예외는 그대로 올림 | 같음 |
| R2 `roomCategoryIds` = 보내기 직전 `get-rooms {zoneId}` 값 그대로 · `zoneId` 안 보냄 | `rooms_management.py:168-184` | 같음 |
| reorder 목록 = 보내기 직전 KOS 읽기 전부 · 화면 순서 앞 · 화면에 없던 KOS 것 뒤 · 1..N | `reorder_plan` `:72-78` · `send_*_reorder` `:144-151 · 186-197` | 같음 |
| 확인 함수 `Refs.link` · 회차가 먼저 이었으면 같은 DAY id | `room_settings_writes.py:159 · 232` · 시험 `test_room_settings_db.py:292` | 같음 |
| 섞인 저장 = `expect.day` → 확인 때 한 번에 · KOS 실패 = DAY 칸도 안 씀 | `services/room_settings.py:274 · 313 · 397 · 442` · `room_settings_writes.py:161-163 · 181 · 234-236 · 255` | 같음 |
| 확인은 상태 전이와 같은 transaction · 병원 잠금 | `write_confirm._shared_factory`(기존) — 확인 함수의 `sessions()` 가 `lock_hospital` 뒤 `_NoCommit` 세션 | 같음(#334 와 같은 길) |
| 회차 가드 = 구역 · 방 행 쓰기만 버림 · 정원의 구역 연결 유지 | `emr/sync_master.py:84-91`(`keep_rooms` 면 `refs.lookup` 만) · `services/emr_sync.py:267` · 시험 `:191` | 같음 |
| D1 ~ D4 = 큐 행 없이 바로 confirmed · D4 는 막지 않음 | `services/room_settings.py:489-505 · 298-302 · 420-424 · 511-613` | 같음 |
| 409 = 반영 대기 중 같은 구역 · 구역 목록의 KOS 쓰기 · D1 ~ D3 | `_guard` `:80-85` — 순서 키 잠금 뒤 `open_keys` | 같음(be §5 「더 엄격한 쪽」은 아래 「다르게 한 곳」) |
| 서버 검사 400(이름 빔 · 도면 밖 · 겹침 · 줄이기 · 쓰는 타입 삭제 · 정원 1 ~ 20 · 직무 · 내원 상태) | `services/room_settings.py:88-159 · 293 · 531 · 603` · 라우터 `_kind` · `_steps` | 같음 |
| 막는 동작(방 삭제 · 구역 옮기기 · 기본 바꾸기 · 구역 삭제) 입구 · 경로 없음 | 서비스 · 라우터에 함수 없음 · 「기본」 체크 `disabled`(`room_settings_dialogs.html:18`) · 시험 `test_막는_동작은_입구가_없다` | 같음 |
| 배정 목록 4곳 = 혼합 + 타입 NULL + 지운 타입 | `queries/room_assignable.py:11-21`(살아 있는 비혼합 타입을 가리키지 않음) → `reservation_treatments.rooms`(접수 관리실 · 저장 검사 `_room_ext` 도 같은 목록) · `ext_catalog.rooms` · `board.py`(`assignable`) → `presentation/board.rooms_view` · `board_room_view.room_columns` · `board_rooms.py:108`(목록 밖 400) | 같음 |
| 연결 없는 병원 = DAY 만 · 바로 confirmed | `_vendor` → None 갈래(`create_zone:259` · `create_room:375` · `reorder_*`) | 같음 |
| 권한 = 설정 메뉴 그대로 | GET `Admin` · POST 전부 `WritableAdmin`(쿠키 세션 · CSRF) · 서비스가 병원 id 로 구역 · 방 · 타입 · 직무를 거름 · `read_write` 는 그 직원 · 그 종류만 | 같음 |
| 결과 모달 본문 = 기존 설정 모달 글자 · 제목 「시술실 관리」 | `staff_settings_write_result.html`(제목 인자만 추가) · `RESULT_TITLE` | 같음 |
| 화면 문구 | `presentation/room_settings.py` · `tests/architecture/room_settings_copy.py` — 시안 v4 에 있는 글자(「방 0」 = 「방 {n}」) · 아키 시험 통과 | 같음 · 스펙 밖 글자 0 |

## migration 0041 · 동기화 INSERT

- `20261207_0041_room_type.py` — up = enum `occupant_kind` + 표 둘 + `room` 칸 6(FK 포함) + `zone` 칸 2. **새 칸은 전부 NULL 허용 · server default 없음**이고, down 은 정확히 역순이다.
- `sync_tables.ROOM` · `ZONE` 의 갱신 칸 목록은 바뀌지 않았다(`sync_contracts` 밖). 그래서 동기화 upsert 는 새 칸을 INSERT 때 NULL 로 두고 UPDATE 때 건드리지 않는다. 시험 `test_A1_…`(`test_room_settings_db.py:169`) · `test_0041_up_동기화_INSERT_down_up` 이 이를 지키고, 둘 다 통과했다. migrations 폴더 전체(head = 0041)도 통과했다.

## be · fe 「스펙과 다르게 한 곳」 — 정당성

| 곳 | 판단 |
|---|---|
| be: 409 범위 — DAY 칸을 싣는 KOS 쓰기(Z2 · R1 · R2)도 `zone:` + `zones:` 둘 다 봄 | **정당.** 예를 들어 Z2(가로 × 세로 줄이기)가 반영 대기인데 R1 이 옛 크기로 자리를 검사하면 도면 밖 방이 생긴다. 더 엄격한 쪽이다. 순수 Z1 · Z3 · R3 은 자기 키만 보므로, 다른 구역의 R 이 반영 대기여도 Z3(구역 순서)은 막지 않는다. 스펙 케이스 표 `:242` 「구역 쓰기 = 409」를 「그 구역에 대한 구역 쓰기(Z2)」로 읽은 것이고, 데이터가 덮일 위험은 없다 |
| be: 연결 있는 병원인데 외부 id 없는 구역 · 방 = 400 | 정당 — 기존 `room is not linked to the crm` 과 같은 꼴. 「모든 방 = KOS 방」이라 실제로는 생기지 않는다 |
| be: Vegas = 403 | 정당 — AGENTS 「조용히 건너뛰지 않는다」. DAY 전용(D1 ~ D4)은 Vegas 에서도 된다(`update_*` 는 이름이 같으면 `_vendor` 를 부르지 않는다) |
| be: `room_type_job_role` 시각 3칸 · 소프트 딜리트 · `customer_scope` NOT NULL · 새 칸 NULL · 가로 · 세로 1 미만 400 · DAY 전용은 `event_log` 없음 | 정당 — 레포 관례 · OQ-RS-7 · 11 이 구현에 맡긴 몫 |
| be: 확인이 다른 행 순서까지 KOS 값으로 덮음(`_write_zones` · `_write_rooms`) | 정당 — 동기화와 같은 칸(`title` · `sort_order` · `is_default` · `zone_id`)만 쓰고, 순서 키와 병원 잠금 아래에서 돈다. 시험은 W2 |
| be: R1 · Z1 「순서 = 끝」 = 보낸 `sentOrder` 와 비교 | 정당. 다만 그 사이 KOS 웹에서 순서가 바뀌면 확인이 계속 안 맞아 180초 뒤 `failed(unknown_timeout)` 가 되고 DAY 칸을 잃는다(아래 「직원이 실물에서 만날 자리」 ③) |
| be: ext `/rooms` OpenAPI 설명 글자 | 정당 — 008 개정 ④. 경로 · 응답 모양은 그대로 |
| fe: 다시 보기 경로 `GET /settings/rooms/changes/{id}`(스펙 「기존 `/settings/changes/{id}` 재사용」) | 정당 — 스펙 경로는 「이름 제안」이고, 기존 경로는 직무 쓰기만 읽는다(be §6-1). 본문 · 3초 주기 · 모달은 그대로 |
| fe: 순서 끌기에 버리기 확인 · 새 방 칸은 저장 전 끌기 없음 · `rb-*` → `day-rs-*` · 「기본」 disabled · 혼합 두 줄 | 정당 — 결정 · 레포 규칙 · 저장 전엔 `place` 를 보낼 곳이 없다 |
| fe: 도면 끌어 놓기 = 확인 없이 저장(시안 그대로) | **W1** — 코디 기본값과 다르다 |

## 직원이 실물에서 만날 자리

1. **도면 끌기로 고친 값 사라짐** — W1.
2. **시술실 관리에서 다른 설정 탭 · 메뉴로 나갈 때 확인 없음** — 「직원 계정」 · 「직무 권한」은 `guardSettingsNavigation` · `beforeunload` 로 나가기 전에 묻는다(`day.js:11028-11060`). 시술실 관리의 저장 안 한 방 · 타입 값은 이 가드에 묶이지 않아, 헤더 탭을 누르면 조용히 사라진다. 스펙 S11g 「지키는 때」에 나가기는 없어서 FAIL · WARN 은 아니다. 같은 설정 묶음끼리 동작을 맞출지 코디가 정할 일이다.
3. **방 · 구역 추가 직후 KOS 웹에서 같은 구역 순서를 바꾸면**, 확인이 `sentOrder` 와 맞지 않아 180초 뒤 「변경 결과를 확인하지 못했어요」가 뜬다. KOS 에는 방이 생겼으므로 다음 회차가 「도면에 놓지 않은 방」 · 타입 없음으로 가져오고, 이 저장의 자리 · 타입 · 정원은 반영되지 않는다. 직원이 다시 누르면 같은 이름 방이 KOS 에 하나 더 생긴다(삭제 경로 없음). 드문 경합이라 OQ-RS-5 실물 e2e 때 함께 보면 된다.
4. **반영 대기 중 같은 구역 끌기 · 저장 = 409 토스트** — `RoomSettingsZoneData.busy` 는 계산되지만 템플릿은 쓰지 않는다. 그래서 직원은 미리 알 수 없고, 해 본 뒤에야 막힌 것을 안다. 스펙에 「미리 표시」가 없으므로 참고만 한다.
5. **KOS 에서 사라졌다 되살아난 방 · KOS 웹에서 구역을 옮긴 방**은 옛 `grid_*` 를 그대로 가진다. 그래서 그 사이 다른 방이 차지한 자리와 겹치거나 새 구역 도면 밖에 그려질 수 있다. 서버 겹침 검사는 이 방을 「놓인 방」으로 세므로, 다른 방을 그 자리로 끌면 400 이 난다. 스펙 케이스 표 `:245` 「자리 그대로 되살아남」대로이고, 실물 e2e 때 확인하면 된다.

## 참고(기존 부채 · 이번 범위 밖)

- `routers/room_settings.py` 가 새 방 자리(`first_empty_cell`)를 계산한다(정책 함수 호출 · DB 는 만지지 않음). AGENTS 계층 규칙 위반은 아니고 아키 시험도 통과한다.
- `queries/room_settings.load` 는 쿼리 수가 고정이라 N+1 은 없다. query-count 시험은 없다(위험 경로로 보지 않음).
- 화면 · 브라우저 실렌더와 OQ-RS-1 · 2 · 3 · 5 실물 확인은 QA 몫이다(be · fe pending 그대로).
