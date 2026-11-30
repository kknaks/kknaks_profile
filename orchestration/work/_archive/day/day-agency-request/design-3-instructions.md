# [designer] 에이전시 요청 페이지 시안 v3 — v2 사용자 피드백 반영

너는 **day `designer` 워커**다. v2 를 만든 워커가 이어서 받는다고 가정하지 마라 — 이 지시서와 아래 「읽을 것」이 전부다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/designer/` (`role.md` · `rules.md` …)
- 작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청` (코디 워크트리 · 혼자 탐)
- ⚠ DesignSync 안 씀. 로컬 HTML 한 파일.

## 1. 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`

- `$W/day-agency-request-design-brief.md` — v2 브리프(계약 · 범위 제약 · 검증 규칙 **전부 그대로 유효**)
- `$W/agency-design-2-report.md` — v2 결과(화면 배치 · 새 CSS · 지은 문구 · 질문)
- `$W/design/20261127_에이전시요청_v2.html` — **v3 의 출발 파일**(약 4.3MB — grep · 줄 범위로)
- `$W/design-v2-feedback.md` — 사용자 피드백 원문 표
- `$W/_RESUME.md` §2 — 결정 표
- DAY 로그인 원본(읽기만 · 코드 레포 체크아웃을 바꾸지 마라 — `git show` 로 읽는다):
  - `cd /Users/kknaks/git/CENTURION_DAY && git show origin/dev:backend/day/templates/partials/login_card.html`
  - `git show origin/dev:backend/day/templates/login.html` · 그 CSS(`day-login__*` 를 `git grep -n "day-login" origin/dev -- backend/day` 로 찾아라)
- 수납 표시 원본: 기준 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/_archive/day/day-reservation3/design/20261126_예약현황_시연_v15.html` 에서 「수납」 grep(56곳) — 시술 · 금액 줄 모양을 빌린다.

## 2. 고칠 것 (피드백 → v3)

| # | 자리 | 바꿀 것 |
|---|---|---|
| 1 | 로그인 | **DAY 로그인 화면과 같게**(`login_card.html` U-1 의 구성 · 바탕 · 카드 · 칸 · 단추 모양). 제목 「DAY」 옆에 **「for agency」**. 칸 이름은 결정대로 「아이디」 · 「비밀번호」(DAY 는 이메일 — 이 페이지는 아이디). 실패 = DAY 처럼 배너 + 비밀번호 비움. 병원 고르기 · 기기 선택 단계는 그리지 않는다 |
| 2 | 왼쪽 아이콘 줄(`nav.rail`) | 유지하고 **「요청」 메뉴 하나만** 넣는다(기준 시안 rail 항목 모양). 통계 · 정산 메뉴는 넣지 않는다(이번 범위 밖) |
| 3 | 페이지 머리 [새 요청] | 페이지 머리 줄 **오른쪽 끝**으로 |
| 4 | 탭 | 「새 요청」 탭 **없앰**(새 요청은 [새 요청] 단추로만 연다 · 폼 화면 배치는 v2 그대로). 탭 = **요청 현황 \| 요청 목록** |
| 4a | 요청 현황 | **아직 확정 안 된 요청**(상태 요청됨). 「답변 대기중」 묶음 맨 위 유지. 왼쪽 목록 + 오른쪽 상세(스레드) = v2 배치 |
| 4b | 요청 목록 | **일자별 요청 내역** — 전부(확정 · 취소됨 · 닫힘 · 요청됨). 날짜 묶음 기준 = **내원 일시**. 카드를 누르면 같은 상세(스레드). 목록 모양(표 / 카드 · 날짜 넘기기 또는 기간)은 네가 정하고 리포트에 적어라 |
| 5 | 요청 현황 카드 | **요청 일시**(보낸 시각) 추가 — 희망 일시가 지났는데 아직 처리 안 된 요청이 눈에 보이게 |
| 6 | 요청 목록 · 상세 | 그 고객이 **실제 받은 시술**을 DAY **수납 내역**에서 보여 준다(사용자: 「수납내역 보면 만들 수 있을거야」 · 목적 = 시술 정산). 범위 = **이 에이전시 요청으로 만들어진 예약의 그 방문 하나만**(다른 방문 · 지난 이력 없음). 줄 = 시술 이름 · 수납 금액(기준 시안 수납 표시 모양). 방문 전 · 수납 전이면 비움(문구는 지은 문구 표로). 예약 없이 끝난 요청엔 없음. **환불 · 수납 취소가 많다(사용자) → 계산을 보이게**: 수납 줄 · 환불/취소 줄(음수 · 날짜)을 따로 보이고 맨 아래 **정산 기준 합계 = 수납 − 환불 · 취소**. 전액 환불이면 합계 0 이 보이게. 합계 규칙 중 정하지 못한 것(부분 환불 · 시술권 · 선불 차감)은 ⑤ 질문으로 |

## 3. 장면 — v2 장면 전부 유지 + 아래 추가 · 고침

| # | 장면 |
|---|---|
| L1 · L2 | DAY 모양 로그인 · 실패 |
| A0 | 요청 현황 = 요청됨만 · 요청 일시 보임 · 희망 일시 지난 요청 하나(가짜) 포함 |
| B0 | [새 요청] (머리 오른쪽 끝) → 폼 |
| R1 | 요청 목록 — 날짜 묶음 · 상태 섞임 |
| R2 | 요청 목록 → 방문 완료 · 수납 있는 요청 상세 → 받은 시술 · 금액 |
| R3 | 확정됐지만 아직 방문 전 → 시술 칸 비움 |
| R4 | 부분 환불(시술 하나 환불) → 환불 줄 · 합계 줄어듦 |
| R5 | 수납 뒤 전액 취소 → 합계 0 |
| M | 모바일 390 으로 L · 요청 현황 · 요청 목록 · R2 |

가짜 값만(시술 이름 · 금액도 기준 시안 v15 가짜 값에서).

## 4. allowed_paths

- `orchestration/work/day-agency-request/design/20261127_에이전시요청_v3.html` (새 파일)
- `orchestration/work/day-agency-request/design/agency-v3-*.png`
- `orchestration/work/day-agency-request/agency-design-3-report.md`

v2 · 기준 시안 · 다른 파일 · 코드 레포 수정 금지. 커밋 · push · PR 금지.

## 5. 검증 · 리포트

v2 브리프 §8 그대로 + 위 장면 전부. 리포트 = v2 와 같은 ① ~ ⑤ 형식(지은 문구 표에 새 문구 전부 — 「for agency」 는 사용자 문구). ⑤ 질문에 6 번(수납 → 받은 시술)의 표시 규칙 중 네가 기본값으로 정한 것을 남겨라.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 코디handle 과 preamble 이 다르면 preamble 이 맞다.

- **커밋·push·PR 하지 마라.**
- 끝나면 preamble 의 `worker_done` 명령(Task · Dispatch ID 그대로)과 아래 (2)를 **모두** 실행한다.

```bash
# (2) 직접 주입 — 코디네이터를 깨운다
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] designer 완료 — 에이전시 요청 페이지 시안 v3. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] designer: <질문>" --enter`
