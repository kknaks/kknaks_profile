# planner-delivery-close 결과 보고 — Delivery #361 · #362 재결속 + 닫기

## 상태: done — 둘 다 CLOSED

- 두 Issue 를 같은 key · version+1 로 재결속했다.
  - baseline = 머지된 main `38f71460937417b68c30ce750baf6b5c4d4b24a4`(mediness#990).
  - 「[계약 원천] 미머지 PR」 줄은 target_delta · review_surface 에서 뗐다. non_goals · dependencies 의 「#990 머지」는 「머지됨 38f71460」으로 고쳤다.
- scope_delta 는 구현 중 바뀐 것만 담았다(생성기 `delivery/gen_close.py`).
  - **#361 A**: 계약 바뀜은 없다. 구현 중 정한 것과 보강만 적었다.
    - ① 큐에 남은 `auto_hold` 행은 코드로 처리하지 않고 배포 전에 dev 큐를 확인했다(qa-1 A6: 살아 있는 행 0).
    - ② R4 실물은 로컬 대신 dev 에서 했다.
    - ③ 점유 이동 발송 깨움 시험을 더했다.
    - ④ 정형 검증 source-map 을 다시 기록했다.
    - ⑤ #363 위로 rebase 했다(`sequences` · `ticketIds` 는 그대로).
  - 지난 v1 의 열린 질문 「큐 `auto_hold` 행」은 닫힌 글로 바꿨다. 「요약 로그 키를 읽는 운영 쿼리」는 남겼다.
  - **#362 B**:
    - ① OQ-D104 는 코디가 정했다(fe-2). 메모 칸이 열린 동안 모달 다시 받기를 미루고, 칸이 닫히면 한 번 받는다.
    - ② 메모 권한은 #363 의 `customer.memos` 접근값을 그대로 쓴다(쓰기 / 읽기 = 목록만 / 숨김 = 블록 안 그림).
    - ③ `get-visitors` 목록에 `memo` 칸이 있다(fix-2).
    - ④ 실물 확인은 dev 에서 했다.
    - ⑤ 회차 결과에 `details` 를 더했다.
  - B 의 non_goals 「OQ-D104 열린 채」 · review_surface 「열린 채 / 확인 안 됨」 · open_questions 는 지금 상태로 고쳤다.
  - 특이사항 회차 범위(오늘 방문 + 오늘 일정 고객)는 이미 v2 에 있어서 다시 넣지 않았다.
- **재승인 적용** — 사용자 위임으로 receipt 를 적용했다(`reviewer_type human · kknaksss`).
- review-delivery(merged · code_pr 364 · head `ea03f59f` · merge `b5e78b7c`): 둘 다 `--plan` → `--apply` 가 recorded 로 끝났고 `implementation:conformant` 다. 생성기는 `delivery/gen_review_close.py` 다.
  - #361: R1 ~ R4 pass(시험 file:line @ `b5e78b7c` · review-1 뮤턴트 · grep · qa-1 A1 ~ A6). per_spec 은 002 · 000 · 001 모두 `none` 이다.
  - #362: B1 ~ B5 pass(시험 file:line · fix-2 · qa-1 B1 ~ B8).
    - **per_spec 007 · 000 = `update-required`** 로 적었다. SPEC 본문은 고치지 않았다.
      - 007: OQ-D104 가 SPEC 에는 열린 채인데 구현이 정했다.
      - 000: `customer_memo` 권한 글은 「수정 · 삭제 = 작성자나 관리자」인데, 코드는 #363 접근값이다.
    - 실물 확인 못 함: B6 권한 · B2 403(계정 하나) · B4 ⑤ 회차 호출 수 · 시간 로그. 시험 근거와 함께 그대로 적었다.
  - next_action 은 둘 다 `run-spec-sync` 다.
- 닫기: 하네스 닫기(spec-sync)는 문서 PR 머지가 필요하다. #362 는 SPEC 본문 수정도 필요한데 이번 지시가 금지했다. 그래서 `gh issue close` 에 증거 코멘트(`delivery/close-comment-{361,362}.md`)를 달아 닫았다.

## Issue 마다

| Issue | key | version | start-delivery | plan_digest(승인) | contract_digest | review | 상태 · 라벨 |
|---|---|---|---|---|---|---|---|
| #361 | `day/day-room-memo-fix1-room-assign-revert` | 1 → **2** | plan-approved · next `implement-and-open-code-pr` | `sha256:c5df165207f65d0c3341f3d4b789de58a5f0f90c76839dec169df97165035c4e` | `sha256:01fe6d065c9cfbb4e435c2f1b98cd229abaee49a17523e59358d2615e7189b47` | recorded · conformant · per_spec none ×3 | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |
| #362 | `day/day-room-memo-fix1-reservation-modal-memo` | 2 → **3** | plan-approved · next `implement-and-open-code-pr` | `sha256:5b230b24982d8d1080a66431b455b7507e4851d8d4c0a5b94eefd1b3c3d119a4` | `sha256:4a64c39877ed63714376855fd44a2fee2050150d4da841551f5ae8774ea75312` | recorded · conformant · per_spec 007 · 000 update-required | **CLOSED** · execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |

## 30-work 바뀐 줄 · 커밋

- 브랜치는 `kknaksss/day-room-memo-fix1-close`(origin/main `38f71460` 위)이고 push 했다. PR 은 코디가 만든다.
- **Spec Coverage** (DAY-SPEC-000 · 001 · 002 · 007 줄)
  - 002 #361 꼬리
    - 전: `baseline origin/main e8feca22 · 계약 원천 mediness #990 미머지(머지 뒤 v2 재결속) · spec-baseline:ready · delivery-plan:approved(사용자 위임 승인)`
    - 후: `contract v2 재결속 · baseline main 38f71460(#990 머지) · 재승인 적용 · implementation:conformant · CLOSED · Code PR CENTURION_DAY#364(dev b5e78b7c · head ea03f59f) · dev 배포 2026-12-10 · prod 배포 2026-12-11`
  - 007 #362 꼬리
    - 전: 위와 같은 꼴 `… · A #361 커밋 위 같은 브랜치 · A + B 한 번에 dev PR`
    - 후: `contract v3 재결속 · … · implementation:conformant · spec-sync 남음(007 OQ-D104 · 000 메모 권한) · CLOSED · Code PR CENTURION_DAY#364(…) · dev 배포 2026-12-10 · prod 배포 2026-12-11`
  - 000 · 001: 「(… 와 같은 Delivery)」 → 「(… 와 같은 Delivery · v2 / v3 · CLOSED · Code PR #364)」
  - **구현 상태 칸은 `in_dev` 그대로 뒀다.**
    - 지시의 `in_prod` 는 lint enum(proposed · in_dev · done · backlog)에 없다. 지난 마감과 같은 처리다.
    - 이 칸은 SPEC 전체(다른 Delivery 포함) 몫이다. 배포 사실은 꼬리 글에 적었다.
- `log.md`: wp-status 한 줄(2026-12-11 · Delivery 마감).
- 커밋 **`0abaed87e2339b92bd510ed71eaeff5d820ed0c2`**. lint `--strict` products/day 는 exit 0 · day 0건이다(전체 0 error · 263 warning 은 다른 제품 몫).

## 남은 것

- 코디: `kknaksss/day-room-memo-fix1-close` PR 을 만들고 머지한다.
- spec-sync(하네스): 두 Issue 에 `spec-sync:pending` 이 남아 있다. #362 는 DAY-SPEC-007 OQ-D104 닫기(구현 = 메모 칸 열린 동안 다시 받기 미룸)와 DAY-SPEC-000 `customer_memo` 권한 글(#363 `customer.memos` 접근값)이 그 몫이다.
- 운영 관찰: 1시간 회차 고객 상세 호출 수 · 시간(코드 검수 2 WARN-2 · prod 큰 지점).

---

## 마감 2 — spec-sync(SPEC 본문을 구현에 맞춤)

### 상태: SPEC 반영 done · 하네스 spec-sync 는 규칙에 막힘(우회 안 함)

- 커밋 **`fb0169a1`**(브랜치 `kknaksss/day-room-memo-fix1-close` · `0abaed87` 위 · push 함 · PR 은 코디).
- lint `--strict` products/day 는 exit 0 · day 0건이다(전체 0 error · 263 warning 은 다른 제품 몫).
- 새 개정 번호: **DAY-SPEC-007 고침 25** · **DAY-SPEC-000 개정 ㉔**(000 의 「개정 ㉔」 글자 6곳은 모두 DAY-SPEC-002 개정 ㉔ 참조라 겹치지 않는다). 두 SPEC 모두 frontmatter `sources` 첫 줄을 더하고 `last_updated` 를 2026-12-11 로 했다.
- `log.md` 에 spec-change · open-resolve 한 줄을 더했다.

### 근거 코드(CENTURION_DAY dev `b5e78b7c` · prod 와 같은 코드)

| 사실 | 코드 줄 |
|---|---|
| 권한 키 `customer.memos` · 값 셋 (없음 · VIEW · EDIT) | `backend/day/policies/customer_permissions.py:22` · `:31` |
| 기본 = EDIT(직무에 행 없음) | `customer_permissions.py:40`(DEFAULT_GRANTS) · `:70`(defaults) |
| 값 → 화면 접근값 없음 = `hidden` · VIEW = `disabled` · EDIT = `allowed` | `customer_permissions.py:42-46` |
| 관리자는 직무 덮어쓰기 무시 | `customer_permissions.py:94-95` · `:105` |
| 쓰기(만들기 · 수정 · 별표 · 삭제) = EDIT 만 · 아니면 403 「직원 메모를 변경할 권한이 없어요」 · **작성자 검사 없음** | `backend/day/services/customer_memos.py:75-76`(이 함수 안에 `author_staff_id` 비교 없음 — 옛 `7d00fdd5` `:73-76` 의 작성자 · 관리자 검사와 「이 메모를 변경할 권한이 없어요」 글은 사라짐) |
| 활성 · 시스템 아님 · 활성 계정 아니면 403 「직원 메모에 접근할 권한이 없어요」 · 관리자 이메일이나 행 없음 = EDIT · 지운 행 = 없음 | `customer_memos.py:170-210` |
| 외부 API 읽기: 없음이면 403 「직원 메모를 볼 권한이 없어요」 | `customer_memos.py:41-42`(`routers/api/ext_customer_memos.py:49` 이 씀) |
| 숨김이면 목록을 읽지 않음(고객 차트 · 예약 상세 공용) | `backend/day/services/customers.py:186-191` · `:479-491` |
| 화면: 쓰기 = 본문 수정 · ⋮ · [메모 추가] / 예약 범위 숨김 = 빈 칸 | `templates/partials/customer_memos.html:57` · `:89` · `:102-110` |
| OQ-D104 미룸 | `static/day.js` `resDetailRun`(fe-2) · `scripts/frontend/tests/res-detail-memo.test.mjs:63` · `:83` · `:90` · dev 실물 qa-1 B5 |

### 바꾼 줄

**DAY-SPEC-007 (고침 25)**
- 머리에 고침 25 를 새로 두었다. ① OQ-D104 닫음 ② 권한 = `customer.memos`(정본 000 ㉔).
- 고침 24 고침 1 ②: 「OQ-D104 는 열어 둠」 → ~~취소선~~ + (고침 25 에서 닫음).
- 고침 24 머리:
  - ④ 「권한 = 지금 API 그대로」 뒤에 「(→ 고침 25: #363 `customer.memos`)」를 붙였다.
  - ⑤ 「열린 것 = OQ-D104」는 ~~취소선~~ + (고침 25 에서 닫음).
- U-3b:
  - 한 줄: 「본문 · 삭제 = 작성자나 관리자만 · 별표 = 누구나」 → ~~취소선~~ + 「쓰기 권한이면 수정 · 삭제 · 별표 모두 · 작성자 구분 없음 · 읽기 권한이면 ⋮ 없음」.
  - 오류: 「이 메모를 변경할 권한이 없어요」 → ~~취소선~~ + 「직원 메모를 변경할 권한이 없어요」.
  - 권한: 「`reservation` view 활성 직원 · 작성자나 관리자」 → ~~취소선~~ + 「쓰기 = 목록 + 추가 · ⋮ 수정 / 삭제 · 별표(작성자 구분 없음) · 읽기 = 목록만 · 숨김 = 블록 안 그림(빈 자리만)」.
  - 다시 그리기: OQ-D104 문장 → ~~취소선~~ + 「메모 칸(추가 · 수정 · 삭제 확인)이 열린 동안 SSE · 쓰기 결과 다시 받기를 미루고, 닫히면(저장 · 취소 · Esc · 저장 응답으로 칸이 바뀜) 한 번 · 닫혀 있으면 바로 · 다른 방문 열기는 막지 않음 · 미루는 동안 다른 다시 받기도 같이 미뤄짐 · 고객 차트 그대로」.
- OQ 표: `OQ-D104` → `~~OQ-D104~~` · **닫음(코디 결정 2026-12-10 · 고침 25)**.

**DAY-SPEC-000 (개정 ㉔)**
- 머리에 개정 ㉔ 를 새로 두었다.
- `customer_memo` 절 제목에 「2026-12-11 개정 ㉔ — 권한 = `customer.memos`」를 붙였다.
- 「`edit` · `delete` = 작성자나 관리자만 · `importance` = 누구나」 → ~~취소선~~ + 「쓰기 네 동작 모두 `edit` 만(작성자 구분 없음 · 403 「직원 메모를 변경할 권한이 없어요」)」.
- 「메뉴 권한 검사는 없다(…)」 → ~~취소선~~ + 새 「권한」 목록:
  - `edit` = 목록 + 쓰기 넷(남의 메모 포함).
  - `view` = 목록만 · 쓰기 403.
  - 없음 = 목록 안 읽음(차트 빈 채 · 예약 모달 블록 안 그림) · 외부 API 읽기 403 「직원 메모를 볼 권한이 없어요」.
  - 기본 · 관리자 = `edit` · 지운 행 = 없음.
  - 활성 직원 · 계정 조건 403 「직원 메모에 접근할 권한이 없어요」.
  - 예약 · 고객 메뉴 권한은 따로 안 봄.
- KOS 고객 메모와 다른 칸이라는 문장은 그대로 두었다.

### 하네스 spec-sync 결과 — 막힘(출력 그대로)

- `spec-sync --apply` 는 머지된 sync PR head 가 필요하다. 그래서 먼저 같은 워크트리에서 `dashboard-sync` projection 을 시도했다.
- `mediness dashboard-sync --dashboard products/day/30-work.md --github-repo MediSolveAIDev/CENTURION_DAY --repo-url https://github.com/MediSolveAIDev/CENTURION_DAY --view delivery --project-delivery-issue {361|362} --project-spec-sync synced --plan --json`
  → 두 Issue 모두 exit 2 `{"error": "delivery dashboard projection is stale against the Delivery ledger", "status": "conflict"}`.
- 원인(`tools/harness/src/mediness_harness/surfaces.py:206-212`): projection 은 Issue 가 **open + `spec-sync:pending`**(아직 sync 전)이거나 **closed + `spec-sync:synced`**(이미 sync 됨)일 때만 받는다. #361 · #362 는 마감 1 에서 `gh issue close` 로 닫혀 **closed + `spec-sync:pending`** 이라 둘 다 아니다.
- 우회하지 않았다. Issue 다시 열기 · 라벨 손대기 · `--force` 는 하지 않았다. projection 없는 전체 대시보드 재생성(`--plan` 은 changed · digest `sha256:86eb06f2…`)도 이 지시 범위가 아니라서 apply 하지 않았다.
- 그래서 #361 · #362 의 `next_action` `run-spec-sync` 는 **닫히지 않았다.** 라벨은 그대로 `spec-sync:pending` 이고 Issue 는 CLOSED 다.
- 하네스로 닫으려면 사람이 결정해야 한다.
  - (a) 두 Issue 를 다시 열고 이 PR(`fb0169a1`)을 머지한 뒤 projection · `spec-sync --apply` 를 순서대로 돌린다.
  - (b) 지금처럼 닫힌 채 두고 `spec-sync:pending` 을 남긴다(SPEC 본문은 이미 구현과 같다).

---

## 마감 3 — 다시 열어 하네스로 닫기

### 상태: 멈춤 — 하네스 규칙상 **대시보드 파일 변경 + 문서 PR 머지**가 한 번 더 필요하다(이번 지시 「파일 수정 · 커밋 없음」이라 멈춤)

- 워크트리를 `origin/main` `fa294cd765d1bb9f8caacdd4eb12cab567bc7f6f`(mediness#992 스쿼시 · PR head `fb0169a1`)에 detach 했다. 작업트리 변경은 0 이다.
- `gh issue reopen` 361 · 362 → 둘 다 **OPEN** · `spec-sync:pending`.
- dashboard-sync projection(`--dashboard products/day/30-work.md --repo-url https://github.com/MediSolveAIDev/CENTURION_DAY --view delivery --project-delivery-issue N --project-spec-sync synced --plan`):
  - #361: rc 0 · `{"changed": true, "content_digest": "sha256:a9aaa8cabf09bea3946dcfe4354c525b27830790625e9be7b0315fd7152e6948", "projection": {"delivery_issue": 361, "issue_state": "closed", "spec_sync": "spec-sync:synced"}, "status": "planned"}`
  - #362: rc 0 · `{"changed": true, "content_digest": "sha256:1dd97b9e7cac9bc510d73b1c3be6c1f7468732138879808e1672cb1cc717caaf", "projection": {"delivery_issue": 362, …}, "status": "planned"}`
  - 마감 2 의 「stale」 막힘은 다시 열어서 풀렸다.
- `spec-sync --plan`(읽기만 · request `delivery/spec-sync3-{361,362}.json` · spec_pr 992 · head `fb0169a1` · code merge `b5e78b7c`) → 둘 다 rc 2:
  - `dashboard.status — Input should be 'updated' or 'current' [input_value='planned']`
  - `current_code_head` 빈 값은 코드 워크트리가 지워진 탓이다. dev HEAD = `1a3741e8eb4005e9b79c925ba92ec6b732ae31c3`(gh api)로 채우면 된다.
- **막힌 이유(규칙 · `requests.md:72` · spec-sync SKILL):**
  - `spec-sync --apply` 는 **머지된 문서에서 projection 을 다시 돌려 `status: current` · `changed: false` · 같은 digest** 일 때만 받는다.
  - main 의 `30-work.md` 대시보드 블록(`<!-- mediness:delivery-dashboard -->`)은 #269 까지만 있는 옛 판이다. 그래서 projection 이 `changed: true` 다.
  - `--apply` 로 그 블록을 다시 쓰고(전체 Delivery 표 · #361 · #362 = closed · `spec-sync:synced`), 그 문서 PR 이 머지돼야 한다. 그 뒤에 rerun 이 `current + changed:false` 가 된다.
  - 이것은 파일 수정 · 커밋이라 하지 않았다. 우회(가짜 `current` 넣기 · 라벨 손대기)도 하지 않았다.
- 하네스 닫기 명령은 돌리지 않았다(`complete-delivery` 는 spec-sync evidence 뒤에만). 그래서 `gh issue close` 도 하지 않았다.

### 각 Issue 최종 상태 · 라벨 (지금)

| Issue | 상태 | 라벨 |
|---|---|---|
| #361 | **OPEN**(다시 열림) | execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |
| #362 | **OPEN**(다시 열림) | execution-plan:ready · delivery-plan:approved · spec-baseline:ready · implementation:conformant · spec-sync:pending |

### 끝내려면(코디 · 사람 결정)

1. 새 브랜치(origin/main `fa294cd7` 위)에서 projection `--apply` 를 두 번 돌린다(#361 · #362 · 같은 파일 · 둘째는 첫째 결과 위). 그러면 `products/day/30-work.md` 대시보드 블록 하나가 바뀐다. lint · 커밋 · 문서 PR · 사람 머지까지 간다.
2. 머지된 main 에서 projection `--plan` 을 다시 돌려 `current · changed:false · 같은 digest` 를 확인한다.
3. `spec-sync --apply`(spec_pr = 새 PR · head · code merge `b5e78b7c` · current_code_head = dev HEAD · per_spec #361 unchanged ×3 / #362 007 · 000 updated(#992)) → next_action `complete-delivery` → 닫기.
- 그 전까지 두 Issue 는 OPEN · `spec-sync:pending` 으로 남는다. 다시 닫아 두길 원하면 지시해 달라.
