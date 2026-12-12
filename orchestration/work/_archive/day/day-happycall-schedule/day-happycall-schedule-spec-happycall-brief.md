# [planner] 해피콜/리마인드(관리 › 설정 · 고객 › 고객관리 · 생성 트리거) 스펙

너는 **day `planner` 워커**다. **앞 맥락이 없다** — 아래가 전부다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec` (브랜치 `kknaksss/day-happycall-schedule-spec` · PR 대상 `main` · PR 은 코디가 올린다). **같은 브랜치에 직원 스케줄 스펙이 커밋 `eb82f4e9` 로 먼저 들어가 있다**(spec-013 · 000 ㉕ · 011 고침 7 · 010 ⑦ · 002 ㊺ — 개정 번호는 그 다음부터) — 그 변경은 지우거나 되돌리지 마라. 레일 「관리」는 스케줄 스펙이 세웠다 — 해피콜은 그 레일에 탭을 붙인다.

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2 결정 표 중 **[해피콜] · [공통] 행**(사용자 2026-12-11). 취소선 = 뒤집힌 것. 여기 없는 정책은 발명하지 마라.
- **화면 · 동작 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/HAPPYCALL.md`(§2 정해진 것은 닫힘 · §4 남은 결정은 위 _RESUME 행이 답) + 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/manage-happycall.html` · `pages/customer/happycall.html`(+ 같은 폴더 js) · 상세 마크업 사본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/code-ref/`. 결정 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/_RESUME.md` §2. **시안에 없는 문구는 짓지 말고 비워 둬라.**
- **구현 전 조사**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/research.md`(동기화 행 수명 · 귀가 입구 셋 · 진료항목 원천 · 목록 칸 원천) + `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/happycall-research.md`(dev `e10ee459` · Q2 예약 입구 전수 · 2-4 날짜 바뀜 = 사라짐 → 되살림 · 2-5 예약 시점 진료항목 · Q3 발송 없음 · Q4 화면 자리).
- 지금 스펙: `products/day/20-spec/spec-000-data-model.md` · `spec-011-hospital-board.md`(원내 현황 상세 사이드) · `spec-006-reservation-board.md`(예약 현황 사이드 틀) · `spec-012-kos-schedule-socket.md`(소켓 = 신호 · R3 · B7 payload 빈 칸 · 쓰기 확인) · 고객 목록 스펙(grep) · 새로 들어온 `spec-013`(레일 「관리」).

## 2. 정해진 것 (요약 — _RESUME 원문 우선)

1. **설정**(관리 레일 › 헤더 탭 「해피콜/리마인드」): HAPPYCALL §2 그대로 — 구분(해피콜 방문 후 n일 · 리마인드 방문 n일 전) · 이름 · 설명 · 사용 여부 · 주기 태그 · 대상(모든 시술 / 선택 진료항목 · `treatment_item` FK · 한 종류 안 중복 금지). **리마인드도 같은 모달 · 같은 대상 선택.** 사용 중인 리마인드가 없으면 아무것도 안 만든다.
2. **해피콜 생성**: 귀가 대기(`procedure_done`) 때 그날 한 시술(`visit_task.kind='procedure' ∧ status='done' ∧ treatment_item_id`)의 진료항목이 걸린 해피콜마다 주기별로 줄을 **미리** 만든다 · 줄 → 그날 작업 행 **FK**(`*_composition` 은 FK 금지 — id 가 바뀜) · 적용일 이후 귀가부터 · 귀가 입구 셋(research.md)에 모두 걸리게 · **멱등**(같은 방문이 두 번 들어옴). 설정 바꿔도 이미 만든 줄 그대로 · 해피콜 끄면 체크 안 된 앞날 줄 지움 · 귀가 되돌리면 체크 안 된 줄 지움.
3. **리마인드 생성 = 트리거**: 예약이 DB 에 반영되는 곳 `apply_schedules` **한 곳**(모든 입구 — KOS 데스크 · DAY 등록 · 변경 · 취소 · 에이전시 요청 · 노쇼 — 가 여기로 모임)에서 앞 행과 비교해: 새 예약 → 줄 생성(방문일 − n) · 날짜 변경 → **안 보낸 줄** 날짜 다시 계산 · 취소 · 노쇼 · 삭제 → **보낸(체크된) 줄은 기록으로 남김 · 안 보낸 줄은 소프트 딜리트**. 선택 진료항목 판정 = 예약의 희망 시술 · 미리 만든 작업 · 예약이 다시 반영될 때마다 다시 판정(나중에 붙으면 그때 생성). 멱등 (방문, 리마인드 주기). 주의: 다른 날로 옮긴 예약은 「사라짐 → 되살림」을 거친다(조사 2-4) — 그 사이 줄이 지워졌다 다시 생기지 않게 규칙을 정하라.
4. **미래 예약 = 소켓 이벤트**: KOS 소켓 `updated` 의 일정 날짜가 **오늘이 아니면 그 예약 한 건을 KOS 상세로 다시 읽어** 사본 반영(payload 직접 저장 안 함 — B7 빈 칸 · 쓰기 확인 `schedule_signal_confirm` 과 같은 길 `stage_visit_snapshot`). **주기 미래 조회 없음 · 재연결 때 미래 읽기 없음** · 끊긴 동안 놓친 건 사람이 그 날짜를 열 때(기존 경로). 오늘 예약은 지금 그대로. → spec-012 개정.
5. **발송 = 직원이 수동으로 보냄.** DAY 는 체크(누가 · 언제)만 기록 · 문자 · LINE 발송 기능 없음.
6. **고객관리 목록**(고객 레일 › 헤더 탭 「고객관리」 — 지금 고객 레일 탭이 `web.py:428` 에서 고정 · 조사 Q4): HAPPYCALL §2 그대로 + §4-2 추천(칩에 주기 · 날짜 안 온 줄 숨김 · 타입 필터 = 해피콜/리마인드) · 「기한 지남」 · 「오늘」 = 조회 때 계산. 사이드 = 기간 요약 · 방문 상세(원내 현황 상세 마크업 · 데이터는 고객 · 방문 기준 새 조회). 상담실장 빈 칸 = 「없음」.
7. 테이블 초안(HAPPYCALL §5): 종류 · 종류-주기 · 종류-진료항목 · 줄(방문 · 날짜 · 체크한 사람 · 시각 · deleted_at) · 사유(줄 ↔ 종류) · 항목(줄 ↔ 그날 작업 FK) — 리마인드 줄에 맞게 다듬어라.
8. 프론트는 #369 모듈 구조(_RESUME [공통]) — 스펙엔 한 줄만.

## 3. 계약

- **새 스펙 파일** `products/day/20-spec/spec-014-happycall.md`(번호 관례 확인). spec-000(새 표 · 소켓 경로) · spec-012(미래 날짜 이벤트 = 한 건 다시 읽기) · 고객 목록 · 귀가 스펙에 **개정 항목 한 줄씩**(날짜 2026-12-11 · 근거 = `_RESUME.md` §2 · 조사 리포트) + 본문 갱신. 옛 문장은 그 스펙 관례(취소선)대로.
- 화면 장면마다 동작 · 막힘 조건(주기 0개면 저장 안 됨 등)을 시안에서 읽어 규칙으로. 시안과 결정이 다르면 **결정 우선** + 차이를 보고에 목록으로.
- 테이블은 칸 · 타입 · 제약 · 유일 키까지. migration 번호 금지.
- WORK: `30-work.md` 관례대로 **WP 나누기 제안만** 보고에(Issue · work 파일 생성 금지).

## 4. 먼저 읽을 핵심 파일

- 위 §1. 코드 근거는 `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` 로만(checkout · pull 금지).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. 바뀌는 사실이 스펙 어디에 적혀 있는지 **전부 grep** 해서 표 — 귀가 · `procedure_done` · `apply_schedules` · 소켓 · 신호 · `stage_visit_snapshot` · 예약 상태 · 고객 목록 · 고객 레일 탭 · 관리 레일 · `treatment_item` · `visit_task`. 목록 밖에 낡은 문장이 남지 않게.
2. spec-014 작성 + 닿는 스펙 개정.
3. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 7. 범위 제약 — 하지 말 것

- products/day/ 밖 · 코드 레포 수정 금지. 커밋 · push · PR 금지. 스케줄 스펙 내용 바꾸지 마라.
- 결정에 없는 빈칸은 OQ(기본값 표시)로 남기고 보고. 실명 금지.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ ERROR 0 (무관한 기존 실패는 분리 보고) · 근거 없는 정책 0 · 지은 화면 문구 0 · 열린 것은 OQ
```

- 보고에: 바뀐 파일 · 개정 목록 · grep 표 · 시안 ↔ 결정 차이 · OQ 목록 · WP 나누기 제안.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_b293b0e0-c661-404f-931d-44022c8df6b9 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
