# [researcher] 시술실 관리 · 원내 현황 구현 전 조사 + KOS 쓰기 방식 (read-only)

너는 day `researcher` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/researcher/role.md`(+ 같은 폴더 문서).
작업 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`(코디 워크트리 · 리포트 1개만 만든다). ⚠ 너는 맥락이 없다 — 아래가 전부.

## 0. 먼저 읽을 것
- `orchestration/work/day-room-board/_RESUME.md` §1 · §2 결정 표 — **정해진 것은 다시 판정하지 않는다.** 특히: 룸 타입 구조(room_type · room_type_job_role · room += room_type_id · capacity · grid_x/y/w/h · zone += grid_cols/rows · 새 칸은 sync_contracts 밖) · 설정에서 고친 방(이름 · 순서 · 구역 · 추가 · 삭제)은 KOS 에 쓴다 · 도면 위치 · 크기는 DAY 만 · assignable 칸 없음(혼합 = 배정 가능).
- 앞 조사 리포트 두 개: `survey-room-db-report.md` · `survey-room-type-report.md`(같은 폴더). **이미 확인한 것은 다시 캐지 말고 인용**한다. 이번엔 「구현할 자리」를 판다.
- 시안: `design/settings-rooms-v4.html`(설정 「시술실 관리」) · `design/hospital-board-v2.html`(원내 현황) · `design/rooms-data.js`. 장면 = 주소 해시 `#S1` ~ `#S12c`.
- 코드: CENTURION_DAY canonical `/Users/kknaks/git/CENTURION_DAY` — `git fetch origin dev` 만(pull · checkout 금지). 읽기는 `git show origin/dev:<경로>` · `git grep … origin/dev`. **sha 를 리포트 머리에.** 레포 루트 `AGENTS.md` 먼저.
- KOS HAR: 메인 로컬 `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/` — INDEX 의 「KOS 경로 → HAR」 먼저.
- DB(필요할 때만): dev — ssh `day-db` 터널(로컬 15432) · `SET default_transaction_read_only = on` · SELECT 만 · 비밀값 · 개인정보 리포트 금지(개수만).

## 1. 이번에 정해진 것(사용자 12-07)
KOS 에 없는 방(데스크 · 대기실 · 의국 …)은 **`room.external_ref` 유무로 가른다**(새 칸 없음).
- KOS 방(external_ref 있음): 동기화가 이름 · 순서 · 구역을 덮음 · 설정에서 고치면 KOS 에 씀
- DAY 전용(external_ref 없음): 동기화가 안 건드림 · KOS 쓰기 건너뜀
- 걸리는 곳: reorder 는 KOS 방만 1..N 으로 다시 번호 · 혼합 타입은 KOS 방만(배정 = KOS assign_room) · 방 추가 = 혼합이면 KOS create-room + 연결 기록, 직원/고객이면 DAY 만 · 삭제 = HAR 없음 → DAY 전용만

## 2. 조사할 것 — 질문마다 답 + 근거(파일:줄 · sha · HAR 파일 · 개수)
1. **DB 현황**: `zone` · `room` 모델 · 마이그레이션 · 지금 alembic head. 결정된 새 칸(§0)을 넣을 때 기존 칸 · 제약 · 인덱스와 겹치거나 부딪히는 곳. `job_role` 테이블 모양(room_type_job_role 이 FK 로 걸 자리).
2. **KOS 동기화 경계**: `sync_contracts.py` 가 덮는 room · zone 칸 목록 전부. external_ref 없는 방 · 구역을 정말 건드리지 않는지(삭제 · soft delete 포함) 코드 줄로. 새 칸이 동기화 upsert(`sync_persistence.py`)에 지워지지 않는지.
3. **KOS 쓰기 — 있는 것 / 없는 것**: zone · room 의 create · update(이름) · reorder 를 부르는 KOS 클라이언트 함수가 이미 있나. 없으면 HAR 마다 경로 · 메서드 · 본문 · 응답(새 방 KOS id 가 응답에 오는지) 표. reorder-rooms 본문 모양(구역 안 1..N 전부?).
4. **KOS 쓰기 방식 — 지금 DAY 의 쓰기 원칙**: 다른 KOS 쓰기(방 배정 · 상담사 · 호출 수락 · 작업 시작 · 펜차트 등)가 **어떤 방식으로** 쓰는지 전수 grep 으로 분류하라 — 요청 안에서 바로 KOS 호출 / DAY 커밋 뒤 이벤트(event_log · outbox · 큐 · 백그라운드 워커 · `held_roles` · `Skipped(...)`)로 쓰기 / 기타. 각각 실패 · 재시도 · 동기화와 부딪힘(쓰기 반영 전 동기화가 덮는 문제) 처리를 파일:줄로. `board_transactions.py` · 「쓰기 원칙」 관련 문서(레포 안 · mediness `products/day/` 스펙)도 본다.
   그리고 **설정 「시술실 관리」 쓰기(방 이름 · 순서 · 구역 · 추가)에 맞는 방식**을 두 갈래로 비교하라: (A) 요청 안 동기 KOS 쓰기 (B) 이벤트 기반 쓰기(DAY 먼저 커밋 → 이벤트로 KOS 쓰기). 기준 = 기존 원칙과 같은 꼴인가 · 동기화가 쓰기 전에 덮을 위험 · 실패 때 화면이 보는 상태 · 방 추가처럼 **KOS id 를 받아 external_ref 에 적어야 하는 쓰기**를 어떻게 처리하나 · 구현량. 끝에 근거와 함께 **추천 하나**.
5. **설정 화면 · API 표면**: 지금 설정의 구역 · 방 관련 라우터 · 서비스 · 템플릿 · JS 진입점 전부(grep 으로 센다). 시안이 바꿀 화면 위치(설정 탭 · 경로).
6. **원내 현황이 읽을 값**: 원내 현황(예약 현황 오른쪽 탭 등) 지금 쿼리 진입점. 룸 타입 규칙대로 칸을 채우는 데 필요한 값 — 혼합 = `visit.room_id` + 응대 관계 · 고객 = 내원 상태(flow_step) · 직원 = 배치 직무(`staff.job_role_id`) + 오늘 출근(지금은 가짜 `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json` — **붙일 자리만**) — 각각 이미 있는 쿼리로 되나 / 새로 필요한가.
7. **「room is not linked」**: 이 거부와 `Skipped("assign_room")` 가 나는 곳 전부. 혼합 = KOS 방만 규칙을 넣을 때 바뀌어야 할 곳.
8. **구현 표면 목록**: 위를 모아 「바뀌는 파일 · 새 파일 · 마이그레이션」 표(백 · 웹 · 앱 여부).

## 3. 범위 제약
- **결정하지 않는다**(4 의 추천은 근거 붙여서 허용). 판단이 필요한 것은 리포트 끝 「사용자가 정할 것」에 선택지 + 영향.
- 코드 · DB · 문서 · 시안 수정 금지 · 커밋 금지.

## 4. allowed_paths
- `orchestration/work/day-room-board/survey-impl-report.md` (리포트 1개만 생성)

## 5. 검증
```
질문 1 ~ 8 답 + 근거(파일:줄 · sha · HAR 파일 · 개수) · 확인 못 한 것 「확인 안 됨」 · 비밀값 0 · 개인정보 0 · git status 에 리포트 1개만
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 브리프 작성 시점 값이다. preamble 의 코디네이터 핸들과 다르면 **preamble 이 맞다.**

- **커밋·push·PR 하지 마라.**
- 끝나면 **아래 두 명령을 모두** 실행한다.

```bash
# (1) 인박스 적재
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_b8c099a9-0dda-4b39-b340-76af3764dd2e \
  --type worker_done \
  --task-id <preamble 의 taskId> \
  --dispatch-id <preamble 의 dispatchId> \
  --subject "researcher 완료: 구현 전 조사 + KOS 쓰기 방식" \
  --body "변경 파일 목록 / 요약 / 검증 결과 / 미결·주의점"

# (2) 직접 주입 — 코디네이터를 깨운다
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] researcher 완료 — 구현 전 조사 + KOS 쓰기 방식. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고:
  `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] researcher: <질문>" --enter`
