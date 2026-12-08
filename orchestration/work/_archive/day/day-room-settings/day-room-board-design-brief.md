
# [designer] DAY 원내 현황 — 평면도 시안 v1

너는 **day `designer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 너는 맥락이 없다. 이 브리프와 아래 「읽을 것」이 전부다. 코디 워크트리에 지금 너 혼자 탄다.

⚠ **시안은 Claude Design 이 아니라 claude.ai Artifact 캔버스(Migrated Design)에 있다.** DesignSync 가 아니라 **Artifact 도구**(`action: read` · `publish` with `url` + `root` + `files`)로 읽고 쓴다. 캔버스 형식 규칙은 그 캔버스를 `action: read`(path 없이) 하면 나오는 타입 지침과 `artifact-type/reference/format.md` 를 따른다. 역할 문서의 DesignSync 절차는 이 점만 바꿔 읽어라 — 나머지 규칙(새 파일만 · 기존 파일 무수정 · 기준 테마 · DS 컴포넌트만 · 가짜 값)은 그대로.


## 1. SSOT — 먼저 읽을 것

- **기준 캔버스**: `https://claude.ai/artifact/YQ3oMTg2hn3emSoV6Ga7zE` (Migrated Design · 제목 「Medikit 디자인 시스템 수정」)
  - 페이지 목록 `project/compat.json`
  - **기준 페이지 `project/Ceramique 전체현황판.dc.html`** — 사용자가 「전체 현황판」이라 부르는 것. 현황 > **원내 현황** 탭(`isClinic` 블록 · 약 716~765줄)과 그 데이터 `clinicVals()`(약 1805줄)에 **빈 평면도가 이미 있다**: 8열 그리드 · 방 28개 · 복도 2줄 · 직무 범례(색 점) · 상태 범례 · 오른쪽 `aside`(탭 예약/현황/직원/고객).
- **평면도 원본(사용자 제공 이미지)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/design/floorplan-ref.png` — 방 배치 · 이름 · 크기의 정본. 기준 페이지의 `rooms` 배열과 다르면 **이 이미지가 맞다**(다른 점은 리포트에).
- **기획(무엇을 보여 주나)** — mediness `origin/main`(읽기 전용, `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:<경로>`):
  - `products/day/00-baseline/planning/데이(CC)-개요.md` 141줄(원내 현황 = 평면도 한 장에서 고객이 어느 방에 **어떤 내원 상태**로 있고 그 방에서 **누가 무엇을** 하는지) · 88줄 · 281줄(고객 정보는 지금 항목 그대로) · **361~370줄(내원 상태 값 표 — 접수 · 상담 대기 · 상담 진행 · 시술 대기 · 시술 진행 · 귀가 대기)**
  - `products/day/00-baseline/planning/데이(CC)-기획안-·-설정.md` 207줄 · 405~430줄(**단계 경과** — 내원 상태마다 기준 분을 넘기면 다른 색 · **오래 기다린 고객 수**. 귀가 대기는 기준 분 없음 · 비운 단계는 색 안 바뀜) · 559 · 565줄(방 이름 = KOS 방 이름 그대로)
  - 여기 없는 기능은 **발명하지 마라.**

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY CRM 「현황 > 원내 현황」 화면을 새로 짓는다. 기준 페이지에는 평면도 틀만 있고 방은 비어 있다. 이번 판은 **평면도 위에 원내 상황을 채운 시안**이다:
방마다 그 방에 있는 고객 · 내원 상태 · 단계 경과(그 상태로 몇 분째인지, 기준 분 넘으면 색) · 그 방의 직원(직무 색 점)을 보이고, 빈 방은 빈 방으로 보인다. 머리에는 범례와 오래 기다린 고객 수.

**오른쪽 사이드(`aside`)는 이번에 그리지 않는다** — 사용자가 따로 설명해 줄 예정이다. 자리(폭 340)만 두고 **빈 패널**로 남겨라(기존 탭 내용도 채우지 않는다).

## 3. 계약 — 시안에 있어야 할 것

| # | 항목 | 내용 |
|---|---|---|
| 1 | 평면도 | `floorplan-ref.png` 와 같은 배치 · 방 이름 · 복도 2줄 |
| 2 | 방 칸 | 고객(한국어 이름 · 가짜) · 내원 상태 · 단계 경과(분) · 직원(직무 색 점 + 이름). 한 방에 고객 0 · 1 · 2명(2인관리실) 모두 보인다 |
| 3 | 내원 상태 | 기획 361~370줄 **값 이름 그대로**. 기준 페이지 상태 범례(대기 · 상담 · 시술 · 확인 필요)는 옛것이다 — 기획 값으로 바꾸고 바뀐 점을 리포트에 |
| 4 | 단계 경과 | 기준 분 안 / 넘김 두 모양. 귀가 대기는 색 안 바뀜 |
| 5 | 머리 | 「원내 현황」 · 직무 범례 · 상태 범례 · 오래 기다린 고객 수 |
| 6 | 비는 방 | 데스크 · 접수대기실 · 상담실 · 인포 · 수면시술실 · 관리실이 다 섞이게(접수대기실엔 여러 명, 빈 관리실 몇 개) |
| 7 | 오른쪽 사이드 | 빈 패널(자리만) |

## 4. 먼저 읽을 핵심 파일

- 기준 페이지의 `isClinic` 블록 · `clinicVals()` — 그리드 좌표 방식(`R(name, col, row, cs)`) · 범례 · 색 클래스. **이어 쓴다.**
- 같은 페이지 `isProc`(시술 현황) 블록 — 고객 카드 · 상태 배지 모양. 방 칸 안 고객 표시는 이것과 같은 말 · 같은 부품으로.
- `artifact-type/reference/format.md` — `.dc.html` 규칙.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 기준 캔버스의 **새 페이지 하나**: `project/DAY 원내현황 v1.dc.html` + `project/compat.json` 의 `pages` 에 그 한 줄 추가(다른 키 · 다른 페이지 · 공유 css/js 수정 금지)
- 로컬 사본: `orchestration/work/day-room-board/design/DAY 원내현황 v1.dc.html` · 스크린샷 `orchestration/work/day-room-board/design/room-v1-*.png`
- 리포트: `orchestration/work/day-room-board/design-1-report.md`

## 6. 구현 단계

1. 기준 페이지를 읽고 새 페이지로 복사한다. 첫 화면이 **현황 > 원내 현황 탭**으로 열리게 상태 기본값을 바꾼다(다른 탭 블록은 남겨도 되고 지워도 된다 — 리포트에 적기).
2. `rooms` 를 평면도 이미지에 맞춘다 → 가짜 데이터(방별 고객 · 상태 · 경과 · 직원) → 방 칸 렌더 → 머리 범례 · 오래 기다린 고객 수.
3. 오른쪽 `aside` 는 빈 패널로.
4. 로컬 사본을 저장하고 Artifact 도구로 캔버스에 publish(새 페이지 + compat.json).
5. 로컬 사본을 headless 로 1440 폭 스크린샷 1장 이상(`room-v1-*.png`). 캔버스 렌더가 안 되면 그 사실과 대안을 리포트에.

## 7. 범위 제약 — 하지 말 것

- **기존 페이지 · 공유 파일(`ceramique-theme.css` · `medikit-patches.css` · `_ds/` · `support.js`) 수정 금지.** 새 페이지에서만.
- **새 색 · 새 토큰 금지.** 기준 페이지의 Medikit DS 클래스(`bg-ms-*` · `text-typo-*` 등) · `x-import` 부품 · 기존 직무 색(`RC`)만.
- **화면 문구를 지어 확정하지 않는다.** 기획 · 기준 페이지에 없는 글자는 넣되 전부 리포트 「지은 문구」 표에.
- 오른쪽 사이드 내용 · 클릭 동작 · 상세 창은 그리지 않는다.
- 고객 · 직원 이름은 **지어낸 한국어 이름만**(실명 금지).
- 커밋 · push · PR 금지.

## 8. 검증

```
§3 1~7 전부 시안에 있다(항목별 표) · 방 이름 · 배치가 floorplan-ref.png 와 같다 · 내원 상태 이름이 기획 값 그대로 · 새 색 0 · x-import 부품 · 손 CSS 목록 · 기존 페이지 무수정(compat.json diff 는 pages 한 줄뿐) · 로컬 사본 = 캔버스 · 가짜 값만 · git status 에 allowed_paths 만
```

리포트(`design-1-report.md`)에 반드시: ① 캔버스 페이지 링크(`<캔버스 url>#page-DAY-원내현황-v1`) ② §3 항목 표 · 스크린샷 ③ 평면도 이미지와 기준 `rooms` 차이 ④ 지은 문구 표 ⑤ 정하지 못해 기본값으로 그린 곳(질문).

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_bc5e3379-7a33-43a1-ae3f-da87453f1dd4 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "designer 완료: 원내 현황 평면도 시안 v1" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] designer 완료 — 원내 현황 평면도 시안 v1. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
