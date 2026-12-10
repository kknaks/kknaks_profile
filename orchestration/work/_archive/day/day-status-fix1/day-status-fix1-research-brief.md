# [researcher] DAY 예약 상세 · 원내 현황 · 시술실 관리 버그 7건 원인 조사

너는 **day `researcher` 워커**다. 너에게는 이전 대화 맥락이 **하나도 없다.** 아래 파일이 전부다.
먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 규약: `/Users/kknaks/git/CENTURION_DAY` 의 `origin/dev` 에 있는 `AGENTS.md` (`git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:AGENTS.md`)

작업 워크트리(리포트만 쓴다): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

- 코드: `/Users/kknaks/git/CENTURION_DAY` **`origin/dev` = `4a507d0c`** 기준. canonical 은 사용자 체크아웃이다 —
  **pull · checkout · 워크트리 생성 금지.** `git fetch` 와 `git show origin/dev:<path>` · `git grep … origin/dev` 로만 읽는다.
- 스펙: `/Users/kknaks/git/harness_works/mediness-mediness` 의 `origin/main` `products/day/`
  (canonical 은 더티 — `git show origin/main:<path>` 로 읽는다). 예약 상세 = SPEC-007, 시술실 관리 = SPEC-010, 원내 현황 = SPEC-011.
  스펙에 없는 동작은 발명하지 말고 「스펙에 없음」으로 적는다.
- 사용자 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/shots/01.png` ~ `08.png` (Read 로 열어 봐라).
- 기대는 개념: 해당 없음.

## 2. 배경

사용자가 dev(`https://day-dev.medisolveai.com`, KOS 데모 지점)를 쓰다가 버그 7건을 냈다. 이번 조사는 **원인과 고칠 자리**를 찾는 것이다.
고침은 사용자가 결과를 보고 정한 뒤 다른 워커가 한다.

| # | 화면 | 증상 (사용자 말 + 코디 확인) | 바라는 모양 | 스크린샷 |
|---|---|---|---|---|
| 1 | 예약 상세/접수 모달 · 고객 칸 수정 중 | 성명(여권) 입력칸이 좁아 「L..」로 잘림 | 칸이 제대로 보임(#4 와 함께 한 줄 두 칸) | 01 |
| 2 | 같은 곳 · 연락처 국가번호 드롭다운 | 목록 폭이 좁아 「+82 / 대한민국」「+886 / 대만」이 두 줄로 꺾임(「+81 일본」은 한 줄) | 항목이 한 줄 | 02 |
| 3 | 같은 곳 · 두 칸 줄 | 연락처·SNS 줄 왼쪽 셀렉트 끝(≈458px)이 생년월일 칸 끝(≈492px)보다 짧아 오른쪽 칸 시작선이 안 맞음. 칸 안 글자 시작도 다름(「기타」「여성」은 붙고 「nomadaz」「1990.01.01」은 들여짐) | 생년월일 칸 폭 기준으로 국가번호·SNS 종류 셀렉트를 맞춤 → 오른쪽 칸 시작선 하나 | 03 |
| 4 | 같은 곳 · 보기 + 수정 | 고객 한국어 발음(`Customer.name_pronunciation` = KOS `phoneticName`)이 예약 상세에 아예 없음. 고객 차트(`customer_info.html` 「한국어 발음」)에는 있음 | `성명(여권)/발음` 한 줄 두 칸. 발음은 선택값(비면 보기 `—`, 수정 빈칸 허용). 수정은 KOS `phoneticName` 에 씀 | 01 |
| 5 | 예약 상세 「예약 일시」 | `2026.12.09 16:00-16:30` 처럼 범위로 나옴. 끝 = 시작 + 예약 그룹 `interval_minutes` 라 등록 때 고르는 건 시작 하나 | `2026.12.09 16:00` 시작만 | 04 (등록 화면 05·06 은 정상 — 그룹 간격대로 슬롯) |
| 6 | 원내 현황 | 원장 이건학이 A-룸9 에서 「시술 진행」인데 의국 칸에도 남아 있고, 오른쪽 직원 목록도 `이건학 · 의국` [자리 비움] 활성. 반면 상담 진행 중인 윤아영은 A-룸2 로 옮겨져 상담데스크에 없고 목록 `윤아영 · A-룸2 / 상담 중` | 시술 진행 중인 직원도 방으로 옮겨 보이고 원래 자리에서 빠짐 | 07 |
| 7 | 원내 현황 · 설정>시술실 관리 | 동기화될 때마다 **도면(방 배치 격자)만** 심하게 다시 그려지며 번쩍임. 오른쪽 패널·탭은 괜찮음 | 바뀐 방만 갈아 끼우고, 바뀐 게 없으면 다시 그리지 않음. 시술실 관리는 편집 선택·스크롤 유지 | 07 · 08 |

## 3. 계약

해당 없음(조사).

## 4. 먼저 읽을 핵심 파일 (출발점일 뿐 — 전수조사는 네 몫)

- `backend/day/templates/partials/reservations_detail.html:55-57` — 두 칸 줄(`is-pair`) 매크로
- `backend/day/styles/app.css:7173` — 「수정 중 두 칸 줄 반반 · 왼쪽 · 오른쪽 끝 맞춤」 CSS
- `backend/day/services/reservation_customer.py:128` — 예약 상세 고객 수정(성명 줄 = 외국인만)
- `backend/day/services/reservation_detail.py:289` — `"end": rules.clock(visit.reserved_end_at, zone)`
- `backend/day/services/reservation_book.py:259` — 끝 = 시작 + `group.interval_minutes`
- `backend/day/templates/partials/customer_info.html:47` · `customer_info_editor.html:46` · `services/customer_profile.py` — 고객 차트의 발음 보기·수정(재사용 후보)
- `backend/day/emr/kos/mapper_personal.py:10` — `name_pronunciation` ↔ `phoneticName`
- `backend/day/routers/hospital_board.py` · `templates/partials/hospital_board_*.html` · `policies/reservation_inhouse.py` — 원내 현황
- `backend/day/routers/room_settings.py` · `templates/partials/room_settings_main.html` — 시술실 관리
- `backend/day/static/day.js` — SSE 처리(`EventSource` 172 · `sse:board` 1180 · `htmx:sseBeforeMessage` 2213 · 3438)

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개만 생성: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/research-day-status-fix1.md`
- 그 밖의 파일(코드 레포 포함) 수정·생성 금지.

## 6. 조사 단계 — 버그마다 같은 틀로

각 # 마다: **원인 한 줄(확인됨/추정)** · 근거(`파일:줄` @ `4a507d0c`) · 스펙 근거(SPEC 절 또는 「스펙에 없음」) · **고칠 자리 전수 표**(무엇 · 어디 · 효과 · 위험) · 정할 것.

1. **#1~#3 레이아웃**: `is-pair` 줄의 그리드/폭 규칙을 읽고 왜 생년월일 칸만 넓은지, 국가번호 드롭다운 목록 폭이 어디서 정해지는지, 칸 안 왼쪽 여백 차이(입력 vs 셀렉트 vs 날짜) 출처를 찾는다. 같은 매크로·CSS 를 쓰는 **다른 화면 전부**(예약 등록 · 앱 Flutter `app/` 의 같은 화면 포함 여부)를 grep 으로 세서, 고치면 함께 바뀌는 곳을 적는다.
2. **#4 발음**: 예약 상세 보기·수정·저장·KOS 쓰기 경로에 발음이 없는 자리를 **전부** 센다(템플릿 · day.js 폼 · 라우터/스키마 · `reservation_customer.py` · outbox/KOS writes · 앱). 고객 차트 쪽 구현을 재사용할 수 있는지, KOS `phoneticName` 쓰기가 이미 지원되는지 확인한다. 내국인(성명 줄 없음)일 때 발음 줄을 어떻게 둘지는 「정할 것」으로.
3. **#5 예약 일시**: `reserved_end_at` 을 범위로 보여 주는 **모든 표면**을 grep 으로 센다(웹 예약 상세 각 단계 · 현황판 카드 · 원내 현황 · 앱 · ext 응답). 화면 표시와 API 계약(ext `end`)을 구분해서 적는다 — API 는 바꾸지 않는 게 기본 가정, 다르면 「정할 것」.
4. **#6 직원 위치**: 원내 현황에서 직원의 현재 자리를 정하는 규칙을 찾는다. 상담 진행(실장)은 방으로 옮기는데 시술 진행(원장)은 왜 안 옮기는지 — 직무별 분기인지, 데이터(KOS 일정의 담당 칸)가 다른지. 직원 목록(오른쪽)과 방 칸이 같은 규칙을 쓰는지도.
   - 가능하면 dev 실데이터로 확인: dev 웹을 읽기만 하거나, DB 는 **읽기 전용 SELECT** 만(접속법은 `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_day_vm.md`). 접속 못 하면 「확인 안 됨」으로 두고 코드로만 판단.
5. **#7 도면 깜빡임**: 두 화면이 동기화 신호(SSE · 폴링 · htmx 트리거)를 받을 때 **도면 영역을 어떤 단위로 교체하는지** 경로를 끝까지 따라간다. 몇 초마다 · 어떤 이벤트로 · 무엇을 통째로 바꾸는지, 오른쪽 패널은 왜 안 깜빡이는지 대조. 시술실 관리는 편집 화면인데 왜 동기화 신호를 받는지도.

## 7. 범위 제약 — 하지 말 것

- 코드 · 설정 · DB 고치지 않는다. 고친 코드 조각을 리포트에 「이렇게 고치면 된다」 수준으로 적는 건 괜찮다.
- **로컬 DAY 스택(api · worker)을 띄우지 않는다** — 로컬 worker 가 dev 와 같은 KOS DEMO 를 공유해 dev 상태를 되돌린다. 사용자 포트·프로세스 건드리지 않는다.
- dev 웹에서 데이터를 바꾸는 조작(저장 · 이동 · 수락 등) 금지. 보기만.
- 결정하지 않는다. 갈리는 건 「정할 것」에 선택지와 추천을 함께.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 리포트 머리에 **요약 표**(# · 원인 한 줄 · 확인됨/추정 · 고칠 자리 수 · 크기 S/M/L)를 둔다.
- 「고칠 곳 N개」로 끝내지 말고 grep 명령과 결과로 **전수**임을 보인다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
