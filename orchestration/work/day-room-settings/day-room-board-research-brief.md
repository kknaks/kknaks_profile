
# [researcher] 방 · 구역 DB 구조 조사 (read-only)

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 너는 맥락이 없다. 이 브리프가 전부다. 코디 워크트리에 탄다 — 리포트 파일 1개 말고는 아무것도 만들거나 고치지 마라.

## 1. SSOT — 먼저 읽을 것

- 코드: CENTURION_DAY — canonical `/Users/kknaks/git/CENTURION_DAY` 에서 **`git fetch origin dev` 만**(pull · checkout 금지 · 사용자 체크아웃이다). 읽기는 `git show origin/dev:<경로>` · `git grep ... origin/dev` 로. 그 sha 를 리포트 머리에.
- 기획: mediness `/Users/kknaks/git/harness_works/mediness-mediness` — `git show origin/main:"products/day/00-baseline/planning/데이(CC)-기획안-·-설정.md"`(방 · 구역 대목, 500 ~ 570줄 근처 · 559 · 565줄 「방 이름 = KOS 방 이름 그대로」).
- 설정 시안 re1: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/reference/2026-12-03-day-design/pages/settings/settings-rooms*.html` · 같은 폴더 `README.md` · 기준판 `README.md` 의 설정 절 · `data/natural/room.json` · `zone.json`.
- 원내 현황 v2 시안(참고): `orchestration/work/day-room-board/design/hospital-board-v2.html` · `design-2-report.md` ⑤(평면도 이름 ↔ DB 이름 대응).

**기대는 개념** — 해당 없음.

## 2. 배경 (사용자 결정 2026-12-07)

- 원내 현황 v2 시안을 평면도 이미지의 방 이름(관리실 01~16 · 데스크 · 인포 …)으로 그렸는데, DB 방과 이름이 맞는 칸이 0개였다.
- **우리 DAY DB 테이블 구조(zone · room)가 정본이다.** 평면도 이미지는 배치 참고로만 쓴다.
- 순서는 **설정 「구역 · 방」 페이지를 먼저** 만들고, 원내 현황은 **설정에서 만든 방 · 배치를 그대로 보여 준다.**
- 설정에서 정할 방 정보는 셋: 방 이름 · 방 순서(다른 현황판 정렬에 씀) · CAD 처럼 격자 평면도 위의 위치 · 크기.
- 시안 · 스펙 전에 **DB 구조 조사부터** 한다 — 이 발주.

## 3. 조사할 것 — 질문마다 답 + 근거(파일:줄 · sha · SQL)

1. **테이블** — `backend/day/models/room.py` 의 Zone · Room: 칸 · 제약 · 인덱스 · alembic 이력(언제 어떤 칸이 생겼나). room 에 위치 · 크기 칸이 있나, 없으면 비슷한 선례(다른 테이블의 sort_order · 레이아웃 칸)가 있나.
2. **KOS 동기화** — `emr/sync_master.py` · `sync_tables.py` · `sync_references.py` · `external_ref`: zone · room 의 어느 칸을 KOS 가 덮어쓰나(지금 보이는 것: title · sort_order · zone_id · deleted_at · is_default). DAY 가 방을 새로 만들거나 고치면 다음 동기화 때 무슨 일이 생기나. KOS 에 없는 DAY 전용 방이 살아남나.
3. **방을 쓰는 곳 전수** — 목록 말고 **grep 으로 전부**(Room · Zone · room_id · zone_id · sort_order). 이미 아는 곳: visit.room_id · visit_task.room_id / started_room_id · queries/board.py 정렬 · reservation_treatments · ext_catalog · ext_availability. 곳마다 정렬 기준 · 「방 순서」가 바뀌면 어느 화면이 바뀌는지 표로. grep 명령과 건수를 리포트에.
4. **실제 값** — dev DB, 볼 수 있으면 prod. **읽기 전용 SELECT 만**(`SET default_transaction_read_only = on`). 접속은 ssh `day-db` 터널(로컬 15432). 비밀번호 등 비밀값은 리포트 · 명령 기록에 넣지 않는다. 병원별 zone · room 개수 · 이름 · sort_order 분포 · 삭제된 행. 참고: 기준판 스냅샷 dev 4층은 28개 · sort_order 전부 0. 접속이 안 되면 「확인 안 됨」+ 사유.
5. **고객 위치** — 내원 상태(접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행 · 귀가 대기)마다 visit.room_id · task.room_id 가 채워지는지(코드 + 실제 값). 방이 없는 상태의 고객은 지금 데이터로 어디에 있다고 알 수 있나.
6. **기존 기획 · 시안** — 설정 시안 re1(편집 기본 + `-kos` 배너 두 상태 · `-zone` · `-edit`)과 기획 방 · 구역 대목이 DB 와 어긋나는 점.

## 4. 먼저 읽을 핵심 파일

- `origin/dev:backend/day/models/room.py` · `backend/day/emr/` 아래 sync 파일 · `backend/alembic/versions/`(room · zone grep).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `orchestration/work/day-room-board/survey-room-db-report.md` (리포트 1개만 생성)
- 코드 · DB · 문서 수정 금지 · 커밋 금지 · DB 는 SELECT 만 · CENTURION_DAY 는 fetch 만.

## 6. 진행

1. fetch → sha 기록 → 3-1 ~ 3-6 순서로. 2. 리포트 작성.

## 7. 범위 제약 — 하지 말 것

- **결정하지 않는다.** 판단이 필요한 것은 리포트 끝 「사용자가 정할 것」에 선택지 + 각 영향 범위로 모은다. 추측으로 메우지 않는다.
- 꼭 담을 「정할 것」: ① 격자 위치 · 크기를 어디에 저장하나(room 에 칸 추가 / 별도 테이블 / 구역마다 격자 크기) ② 설정에서 고친 이름 · 순서 · 구역이 KOS 동기화를 이기게 하려면 무엇을 바꿔야 하나(동기화 칸 빼기 등) + 영향 범위 ③ 데스크 · 접수대기실처럼 KOS 방이 아닌 칸을 둘 수 있나 ④ 「미사용」 구역을 평면도에서 어떻게 다루나.
- 실제 고객 이름 · 전화 등 개인정보를 리포트에 옮기지 않는다(개수 · 분포만).

## 8. 검증

```
질문 1 ~ 6 마다 답 + 근거(파일:줄 · sha · SQL) · 확인 못 한 것은 「확인 안 됨」 · grep 명령과 건수 · 비밀값 0 · 개인정보 0 · git status 에 리포트 1개만
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_8f73cdd0-275b-4746-b5dc-e2562d2f0471 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: 방 · 구역 DB 구조 조사" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] researcher 완료 — 방 · 구역 DB 구조 조사. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
