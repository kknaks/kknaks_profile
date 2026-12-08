# [reviewer_doc] DAY-SPEC-010 「설정 — 시술실 관리」 + 닿는 스펙 개정 검수

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec`(브랜치 `kknaksss/day-room-settings-spec` · base `origin/main` `b87a2e6a`). planner 가 미커밋 변경을 남겼다(products/day/ 9개 파일 · 새 `20-spec/spec-010-room-settings.md`). **읽기만** — 고치지 마라. ⚠ 너는 맥락이 없다 — 아래가 전부.

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/_RESUME.md` §2(사용자 2026-12-07 · 취소선 = 뒤집힌 것). 검수 기준. 여기 없는 정책이 스펙에 「정한 것」으로 들어갔으면 FAIL(OQ 로 열어 둔 건 OK).
- planner 브리프: 같은 폴더 `day-room-board-spec-brief.md` §2 1 ~ 8 · §3.
- 조사: 같은 폴더 `survey-impl-report.md`(CENTURION_DAY dev `6536b08f` · 파일:줄 · HAR) — 스펙이 코드 사실과 어긋나는지 대조용.
- 시안: 같은 폴더 `design/settings-rooms-v4.html` · `design/rooms-data.js`(장면 `#S1` ~ `#S12c`). 화면 문구가 시안 글자 그대로인지 · 지은 문구가 없는지.
- 코드(읽기 전용): CENTURION_DAY canonical `/Users/kknaks/git/CENTURION_DAY` — `git show origin/dev:<경로>` · `git grep … origin/dev`(fetch 만 · checkout 금지). 특히 `services/staff_role_management.py`(#334 선례) · `services/emr_sync.py:256-266` · `emr/sync_persistence.py` · `scripts/devtools/sync_contracts.py`.
- KOS HAR: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/방구역생성수정순서조정.har` · `INDEX.md`(경로 · 본문 키 확인용 · 값 옮기지 마라).

## 2. 무엇을 보나

1. **결정 대조 표**: `_RESUME.md` §2 의 12-07 행 중 설정 범위(모든 방 KOS · 새 방 끝 · B2 쓰기 · 섞인 저장 한 번에 · 막는 동작 · 룸 타입 칸 · 혼합 = 직무 + 상태 둘 다 · assignable 없음 · 정원 = 방 · 새 칸 sync 밖 + NULL/default · 배정 목록 룸 타입 거름 + 타입 없음 = 혼합처럼 · 원내 현황 범위 밖) → 스펙 자리(있음 · 어긋남 · 빠짐).
2. **전수 grep**: products/day/ 전체에서 바뀐 사실이 옛 뜻으로 남은 문장 — 방 목록 「그 병원 방 전부」 · 관리실 대상 · 방 옮기기 · 방별 순 · ext `/rooms` · zone/room `sort_order` · 「KOS 원장」 · `external_ref` 없는 방(DAY 전용 방 — 뒤집혔으니 남아 있으면 FAIL) · 쓰기 종류 표 · 순서 키 · `confirmed_since`.
3. **코드로 구현 가능한가**: 쓰기 Z1 ~ Z3 · R1 ~ R3 이 기존 쓰기 큐 · 확인 함수 · `Refs.link` · `KIND_SENDERS`(create 응답 dict 반환) 구조로 되는가 · create → reorder 를 「한 쓰기」로 묶은 것이 큐 구조(행 하나 = 요청 하나?)와 맞는가 · 섞인 저장(이름 + 타입 · 정원) 한 번 반영이 확인 함수로 되는가 · 새 칸 NULL/default 가 동기화 INSERT 와 맞는가.
4. **planner 가 결정 없이 정한 것**(보고에 적힘): 순서 키 `zone:{zone_id}` · `zones:{hospital_id}` · enum staff/customer/mixed · 경로 `/settings/rooms` · 구역 「기본」 체크 보이기만 · 헤더 탭 둘 + 하나 — 결정과 충돌하는지 · 정책인지 이름인지 판정.
5. **OQ-RS-1 ~ 16**: 결정 표로 이미 닫힌 것을 OQ 로 열어 뒀는지(예: 막는 동작 · 혼합 두 줄) · 반대로 정책을 OQ 없이 단정했는지.
6. 화면 문구: 시안에 없는 글자 0 인지.

## 3. allowed_paths

- 읽기 전용. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/review-doc-1-report.md`

## 4. 하지 말 것

- 파일 수정 · 커밋 · push 금지.
- 결정 §2 를 다시 논의하지 마라 — 결정과 스펙의 일치만 본다.

## 5. 검증

```
lint-pipeline --strict(products/day/ ERROR 0) · 지적마다 파일:줄 + 근거 + 고칠 문장 제안 · 판정 PASS / WARN / FAIL
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.**

```bash
# (1) 인박스 적재
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_7338914b-1e82-47bc-b28f-ba6abc69f61a \
  --type worker_done \
  --task-id <preamble 의 taskId> \
  --dispatch-id <preamble 의 dispatchId> \
  --subject "reviewer_doc 완료: SPEC-010 검수 <판정>" \
  --body "판정 / 지적 수(FAIL·WARN) / 핵심 지적 / 리포트 경로"

# (2) 직접 주입 — 코디네이터를 깨운다
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] reviewer_doc 완료 — SPEC-010 검수 <판정>. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] reviewer_doc: <질문>" --enter`
