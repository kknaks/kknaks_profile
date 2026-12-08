# [planner] 설정 「시술실 관리」(구역 · 방 · 룸 타입) 스펙

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec`(브랜치 `kknaksss/day-room-settings-spec` · base `origin/main` `b87a2e6a` → PR 대상 `main` · PR 은 코디가 올린다). 너 혼자 쓴다. ⚠ 너는 맥락이 없다 — 아래가 전부.

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/_RESUME.md` §2 결정 표(사용자 2026-12-07). **취소선 행은 뒤집힌 것.** 여기 없는 정책은 발명하지 마라. 모호하면 질문.
- **구현 전 조사**: 같은 폴더 `survey-impl-report.md`(CENTURION_DAY dev `6536b08f` 기준 · 파일:줄 · HAR) — 특히 §1-3(새 칸 NULL/default) · §2(동기화 경계) · §3-2(KOS HAR 6종 · 없는 경로) · §4(쓰기 원칙 · B2 · #334 `check_create` 선례) · §5(설정 표면) · §7(배정 목록 4곳) · §8(구현 표면). 앞 조사 `survey-room-db-report.md` · `survey-room-type-report.md` 는 필요할 때 인용.
- **시안(화면 정본)**: 같은 폴더 `design/settings-rooms-v4.html` + `design/rooms-data.js` · 장면 주소 해시 `#S1` ~ `#S12c`. 화면 구조 · 문구는 시안 그대로. **시안에 없는 문구는 짓지 말고 비워 둬라.**
- 지금 스펙: `products/day/20-spec/spec-000-data-model.md`(§2.2 쓰기 원칙 · zone · room · job_role) · 다른 spec-00x 의 방 목록 · 배정 규칙(관리실 고르기 · 방 옮기기 · 방별 순 · ext `/rooms`). 설정(직원 계정 · 직무 권한 #334)이 어느 스펙에 있는지 grep 해서 자리를 정하라.

## 2. 이번 범위 — 설정 「시술실 관리」만

**원내 현황(방 칸에 고객 · 직원 채우기 · 출근)은 범위 밖**(스케줄 기능 뒤). 스펙에 「다음 판」 한 줄만.

정해진 것(`_RESUME.md` §2 요약 — 원문이 우선):
1. **모든 방을 KOS 방으로 만든다**(의국 · 데스크 · 상담대기 포함 · DAY 전용 방 없음). DAY 는 룸 타입 · 정원 · 도면 위치/크기만 붙인다.
2. 설정에서 고친 방 · 구역(이름 · 순서 · 추가)은 KOS 에 쓴다. **새 방은 구역 순서 맨 끝**(KOS create-room 응답 order=0 → 그 구역 방 전부 reorder 1..N).
3. **KOS 쓰기 = 기존 쓰기 원칙(spec-000 §2.2 · 쓰기 큐 · 6초 · 확인 때 반영)** — #334 직무 생성처럼 큐 종류 쓰기 · 확인 함수가 `refs.link` 로 새 KOS id 를 잇는다 · zone · room 에도 기준 정보 회차 `confirmed_since` 가드. 한 저장에 KOS 칸(이름) + DAY 칸(타입 · 정원)이 섞이면 **KOS 확인 때 한 번에 반영**(KOS 실패 = 전체 실패). 도면 위치 · 크기만 바꾸는 저장은 DAY 전용 쓰기(바로 confirmed).
4. **KOS 경로 없는 동작은 막는다**: 방 삭제 · 방의 구역 옮기기 · 구역 「기본」 바꾸기.
5. 룸 타입(DAY DB · 병원 단위): 이름 · 종류(직원 / 고객 / 혼합) · 배치 직무(KOS `job_role` · `room_type_job_role`) · 내원 상태 목록(`flow_step[]`). **직원 = 직무 · 고객 = 내원 상태 · 혼합 = 둘 다 고른다**(시안 v4 엔 혼합에 두 줄이 없지만 스펙 · 구현엔 넣는다). `assignable` 칸 없음 — 고객 배정 가능 = 혼합. 정원 = 방 칸.
6. DB: `room += room_type_id · capacity · grid_x/y/w/h` · `zone += grid_cols/rows` · 새 칸은 sync_contracts 밖 · **동기화 INSERT 가 모르는 칸이라 NULL 허용 또는 server_default**(조사 §1-3).
7. **기존 배정 목록은 룸 타입으로 거른다**: 접수 관리실 고르기 · 방 옮기기 · 방별 순 · ext `/rooms` = 혼합 타입 방만, **타입 없는 방(기존 방 전부)은 혼합처럼**.
8. 기준 지점 = KOS 데모 지점(dev 가 붙는 테넌트). 확인 안 된 것(KOS 방 편집 권한 직무 · `update-room` 의 `roomCategoryIds` 생략 동작 · reorder 일부 전송)은 **OQ 로** 두고 「구현 뒤 데모 지점 실물 e2e 에서 확인」. `update-room` 은 지금 `roomCategoryIds` 를 읽어 그대로 싣는다(조사 §3-2).

## 3. 계약

- 스펙 위치는 기존 관례를 따라 정하라(새 spec 파일이면 다음 번호). spec-000 데이터 모델 · 쓰기 종류 표 · 닿는 다른 스펙(배정 목록 거름)에 **개정 항목 한 줄씩**(날짜 2026-12-07 · 근거 = `_RESUME.md` §2 · 조사 리포트 · HAR 이름 `방구역생성수정순서조정.har`) + 본문 갱신. 옛 문장은 그 스펙 관례(취소선)대로.
- 장면(#S1 ~ #S12c)마다 화면 동작 · 막힘 조건(겹침 · 구역 크기 줄이기 · 타입 삭제 막힘 등)을 시안에서 읽어 규칙으로. 시안과 결정이 다르면(혼합 두 줄 · 방 삭제 등) **결정이 우선** + 차이를 보고에 목록으로.
- KOS 경로 · 본문 키 · 응답 키만. HAR 값(테넌트 · 토큰 · 개인정보) 옮기지 마라.
- WORK: `30-work.md` 관례(Delivery Issue 가 신규 SoT)를 읽고 **실행 단위 정리를 어디에 둘지 보고만**(Issue 생성 · 새 work 파일 생성 금지).

## 5. allowed_paths

- `products/day/`

## 6. 구현 단계

1. 바뀌는 사실이 스펙 어디에 적혀 있는지 **전부 grep** 해서 표(파일 · 규칙 · 줄) — zone · room · `sort_order` · 방 목록 · 관리실 · 방 옮기기 · 「방별」 · ext rooms · 쓰기 종류 · `confirmed_since` · 설정 탭. 목록 밖에 낡은 문장이 남지 않게.
2. 스펙 작성 · 갱신 + 개정 항목.
3. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 7. 하지 말 것

- products/day/ 밖 · 코드 레포 수정 금지. 커밋 · push · PR 금지.
- 원내 현황 화면 규칙을 쓰지 마라. 결정에 없는 빈칸은 OQ(기본값 표시)로 남기고 보고.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ ERROR 0 (무관한 기존 실패는 분리 보고) · 근거 없는 정책 0 · 지은 화면 문구 0 · 열린 것은 OQ
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.**

- **커밋·push·PR 하지 마라.**
- 끝나면 **아래 두 명령을 모두** 실행한다.

```bash
# (1) 인박스 적재
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_70ca2321-c692-42c3-900d-4302fc587f3c \
  --type worker_done \
  --task-id <preamble 의 taskId> \
  --dispatch-id <preamble 의 dispatchId> \
  --subject "planner 완료: 시술실 관리 스펙" \
  --body "변경 파일 목록 / grep 표 / 요약 / 검증 결과 / 시안 ↔ 결정 차이 / OQ / WORK 자리 제안"

# (2) 직접 주입 — 코디네이터를 깨운다
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] planner 완료 — 시술실 관리 스펙. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고:
  `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] planner: <질문>" --enter`
