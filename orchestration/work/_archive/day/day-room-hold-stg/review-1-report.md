# 리뷰 리포트 — day-room-hold-stg / code (2026-12-05)

대상: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg` 미커밋 변경(수정 17 + 새 파일 4) · base `03262824`(= origin/prod = origin/stg).
SSOT: spec-002 개정 ㊱ · 규칙 17 · 35 · 41 ⓐ/ⓑ · ⑦ · U-15 · X27 ~ X37 · spec-007 고침 12 · `_RESUME.md` §2.

> 브리프 머리의 「base `origin/dev` → PR `dev`」는 `_RESUME.md`(base `origin/prod` → PR **`stg`**)와 다르다. 워크트리 HEAD = `03262824` 이므로 PR 대상은 `stg` 로 읽었다. `dev` 로 PR 하면 dev 의 21개 커밋과 섞인다.

## 판정: FAIL (1) — 고치면 PASS 수준. 규칙 41 ⑦ 코드는 스펙과 같다

## 직접 돌린 것

| 무엇 | 결과 |
|---|---|
| `PYTHONPATH=. uv run pytest -m "not infra"` deploy 전체 · `test_board_rules_rooms` · `test_board_room_hold` · `test_board_room_assign_auto` | **120 passed** · 42 deselected(infra — 로컬 DB 금지라 안 돌림 · backend 보고 인용) |
| `pytest -m "not infra" backend/tests/architecture` | **394 passed** |
| `ruff check` 바뀐 day 파일 · `mypy` 두 서비스 | 통과 · 통과 |
| `actionlint` stg-gate · deploy-prod · checks | 0 |
| `shellcheck` day-deploy.sh · vm-deploy.sh | 0 |
| `board_room_assign.py` 줄 수 | 659(700 이하) |

## FAIL

### F1. `check-promotion` 의 기준을 바꿔서 **migrate-prod 관문이 같이 바뀌었는데**, 문서에는 「안 바꿈 · origin/dev」로 적혀 있다
- 코드: `scripts/deploy/day-deploy.sh:231` — `check_promotion` 이 `origin/dev` 대신 `origin/stg` 를 본다. 이 함수는 `.github/workflows/migrate-prod.yaml:66`(`check-promotion "$TARGET_SHA" "" false`)도 부른다. 그래서 파일을 안 건드려도 **prod migration 은 이제 「origin/stg 에 있는 SHA」만 받는다**.
- 근거: `_RESUME.md` §2 「migrate-prod 는 이번에 안 바꿈 — DB 변경이 처음 생길 때 정함」. 그런데 `docs/development/deployment.md:235` 는 「지금은 『origin/dev 에 있음 · dev 배포 이력 · …』」, `:45` · `:150` 은 「dev 배포 이력 · 이미지 · DB head 를 본다」라고 쓴다. 이건 사실과 다르다. `migrate-prod.yaml:3` 머리 주석(「SHA 가 origin/dev 에 없음」)도 이제 틀렸다.
- 영향: 결정한 흐름(dev → stg 머지 → migrate-prod(dev SHA) → prod push)에서는 dev SHA 가 stg 의 조상이 되므로 통과는 한다. 다만 stg 머지 **전에** migration 을 돌리면 `sha-not-on-stg-branch` 로 멈춘다. 결정에도 문서에도 없는 동작이다.
- 고칠 방향(둘 중 하나 — 코디 결정):
  (a) **결정대로 migrate-prod 를 그대로 둔다(추천)** — `check_promotion` 에 기준 브랜치 인자를 두거나 deploy-prod 전용 새 명령(예: `check-stg-promotion`)을 만들고, 기존 `check-promotion` 은 `origin/dev` 그대로 둔다. `deploy-prod.yaml:53` 만 새 명령으로 바꾸면 migrate-prod.yaml 은 손대지 않아도 된다. git 시험(`test_deploy_promotion.py`)도 두 기준으로 나눈다.
  (b) 바뀐 동작을 받아들인다 — 결정 표에 한 줄 더하고, `deployment.md:45 · :150 · :235` 를 「origin/stg 조상 ∧ dev 이력 ∧ dev DB head」로 고친다. 이때 `migrate-prod.yaml:3` 주석이 틀린 채 남는다. 금지 파일이라 이번에는 못 고친다.

## WARN

### W1. X19 동시성 시험이 이제 아무것도 겨루지 않는다 (조용히 통과)
- `backend/tests/day/board/test_board_room_assign_auto.py:536` `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건` — 카드 방에 열린 「방 배정」을 두고 시술을 다 끝낸 상태다. 개정 ㊱ 뒤로는 회차가 ⓑ 에서 아무것도 쌓지 않는다(`board_room_assign.py:405` continue). 그래서 `gather(home, auto_round)` 는 잠금 경쟁 없이 늘 초록이다.
- 새로 생긴 경쟁(⑦ 만들기 vs [귀가 대기] — X29)은 아무 시험도 보지 않는다.
- 고칠 방향: 카드 방 「방 배정」이 **없는** 상태에서 `gather(home(b), auto_round(b))` 를 돌린다. 「(home 200 ∧ add-flow-tasks 0건) 또는 (add 1건 ∧ home 409 conflict)」만 허용하고, 둘 다 생기는 경우는 없음을 단언한다.

### W2. ⑦ 을 업체가 지원하지 않으면 로그 없이 건너뛴다
- `board_room_assign.py:405` — `not can_hold` 면 그냥 `continue` 한다. 완료 · 방 넣기는 열고 `add_room_assign` 만 닫은 업체(예: 앞으로의 Vegas)에서는 ⑦ 이 안 도는 이유가 운영 로그 어디에도 없다. `vid in failed.hold` 건너뜀도 회차 요약 칸에 안 잡힌다.
- 근거: AGENTS.md 「업체가 지원하지 않는 쓰기는 지원 여부로 드러낸다. 조용히 건너뛰지 않는다」 · 같은 파일의 `_tell_unsupported` 관례.
- 고칠 방향: `can_hold` 가 거짓인데 ⓑ 대상이 있으면 병원마다 한 번 info(`_tell_unsupported` 꼴) · 회차 요약에 `hold_failed` 칸 하나.

### W3. prod 이미지가 이제 prod 워크플로에서 처음 빌드된다 — 첫 push 의 미확인 두 가지
- `deploy-prod.yaml` `prepare-image` — stg 머지 commit 은 새 SHA 라 ACR 에 늘 없다. 그래서 **매 prod push 가 runner 에서 `docker build` + `docker push`** 를 한다.
  ① prod Environment 의 `AZURE_CLIENT_ID` 가 AcrPush 를 가졌는지는 저장소로 확인할 수 없다. `deployment.md:99` 는 「배포 identity = AcrPush(dev 빌드)」뿐이다. dev · prod 가 같은 identity 면 괜찮고, 다르면 첫 prod push 가 `docker push` 에서 멈춘다.
  ② dev 서버에서 한 번도 안 떠 본 digest 가 prod 에 바로 간다(`require_dev_history` 제거 — 결정 사항이라 다시 논의하지 않음 · 위험만 적음).
- 고칠 방향: 첫 prod push 전에 prod `AZURE_CLIENT_ID` 의 ACR 역할을 확인하고, `deployment.md` 준비 표의 「ACR 권한」 줄을 「배포 identity(dev · prod) = AcrPush」로 사실대로 고친다.

### W4. KOS 모달 [취소 후 단계 변경] 사이의 짧은 틈 — 「방 배정」이 한 번 더 생겼다가 완료될 수 있다
- KOS 는 `cancel-flow-tasks` → `change-flow-step(PROCEDURE_DONE)` 두 요청을 보낸다. 10초 회차가 그 사이(취소 반영 · 단계는 아직 시술 진행)를 읽으면 ⓑ 로 보고 ⑦ 이 새 「방 배정」을 만든다. 다음 회차는 귀가 대기 → ① 이 그것을 완료한다. 결과는 맞게 수렴한다(방 풀림). 다만 KOS 이력에 「방 배정」 만들기 · 완료가 한 번 더 남는다.
- 같은 이유로 KOS 에서 「방 배정」만 취소하면(모달 없이) **다음 회차가 다시 만든다**(취소 1번당 1번 · 10초마다 되풀이는 아님). 스펙 「열린 것이 없으면 만든다」 그대로라 FAIL 은 아니다. 하지만 직원이 KOS 에서 일부러 방을 비우려는 경우와 부딪힌다 → e2e 확인 거리.
- 고칠 방향: 코드는 그대로 둔다. e2e 로 빈도를 보고, 거슬리면 스펙에서 「그 방문에 오늘 KOS 취소된 『방 배정』이 있으면 ⑦ 안 함」 같은 거름을 정한다.

## PASS — 스펙 대조

| 항목 | 근거(코드) | 판정 |
|---|---|---|
| ⓑ 판정 = 시술 대기 · 진행 ∧ 카드 시술(「방 배정」 · KOS 취소 · 지운 행 제외) ≥1 ∧ 전부 `done` | `board_room_hold.py:57-108` · `board_rule_values.py:66` `card_tasks_all_done` = 판 `BoardRules.tasks/all_done`(`board_rules.py:93-125`)과 같은 거름 | PASS |
| ⓑ 는 완료 · 방 넣기 안 함 / ⓐ 그대로 | `_candidates` 가 `finished` 방문을 완료 후보에서 뺌 · 잠근 뒤 `finished()` 다시 확인 → continue(`board_room_assign.py:401-437`) | PASS |
| ⑦ 「카드 방에 열린 것 없으면」 | 앞 거름 `finished_visits` · 잠근 뒤 `any(room == card)` — 둘 다 `status ∉ {done, canceled}` | PASS |
| ⑦ 두 쓰기 · 같은 조작 · 시스템 토큰 | `add-flow-tasks` 하나만 쌓음 → 확인과 **같은 transaction** 에서 `follow_room_assign` 이 `change-tasks-room` 을 같은 `event_id`·같은 보낼 직원으로(`emr_sync.py:322` · `:590` · `write_confirm.py:336`) · `ROOM_ASSIGN_AUTO_HOLD_EVENT` ∈ `ROOM_ASSIGN_ORIGIN_EVENTS` ⊂ `SYSTEM_ORIGIN_EVENTS`(`emr_writes.py`) | PASS |
| 거름: 반영 대기 · 오늘 failed(방문 단위) · 카드 방 없음/외부 id 없음 · 설정 id 없음 · 업체 미지원 · 시스템 계정 없음 · 이름 없음 | `_reflecting` · `failed.hold` · `card_ext is None` · `room_assign_etc_task_id` · `can_hold` · `system_staff` · `hold_intent → None` | PASS(W2 = 로그만) |
| 실패 하루 거름이 다른 실패와 섞이나 | `_failed_today` 가 `EventLog.type == auto_hold` 를 `hold` 에만 넣고 continue · 완료 · 방 넣기 실패는 hold 에 안 들어감. 잇는 `change-tasks-room` 실패도 같은 event 라 hold 로 셈(스펙 「만들기 · 잇는 방 넣기」) | PASS |
| ⑦ 이 만든 것을 같은 · 다음 회차가 닫나 | 같은 회차 = 만들기 뒤 continue · 다음 회차 = 반영 대기면 건너뜀 → 확인 뒤 카드 방에 열린 것 있음 → ⓑ continue(완료 없음). infra 시험 `test_만들기_확인_뒤_카드_방_넣기를_잇고_다음_회차는_닫지_않는다` 가 두 회차를 더 돌림 | PASS |
| 만들기 반영 대기 중 다시 만들기(두 개) | `_reflecting` 가 add · follow 둘 다 덮음 · add 확인과 follow 쌓기가 한 transaction 이라 틈 없음 | PASS |
| `add-flow-tasks` 2xx 뒤 sequence 를 못 읽음 | `emr_sync.py:570-580` `decide_unconfirmed` → unknown(동기화 마무리 · 열린 채라 반영 대기) 또는 failed(→ hold 거름 · 그날 다시 안 만듦 · X35). 두 개 생기는 길 없음. KOS 에 방 없는 「방 배정」이 남을 수 있다 = X35 「빈 방으로 보임」과 같은 결과 | PASS |
| 카드 방이 바뀐 직후(점유 이동 X27 · 이동 X28 · 복귀 X32) | 원래 방 열린 것 ≠ 카드 방 → 새 카드 방에 하나 더(X27 그대로) · 「이동」은 `move_plan("all")` 이 열린 「방 배정」까지 옮김(X28) | PASS |
| 시술 다시 추가(X30) | 같은 infra 시험 끝 — ⓐ 로 돌아가 ⑦ 의 것 완료 `[[4]]` | PASS |
| 귀가 대기 방문 ① 그대로(OQ-123) | `ROOM_HOLD_STEPS = BOARD_STEPS`(`board_rule_values.py:48`) · `PROCEDURE_DONE` 은 ⓐ 경로 | PASS |
| 「배정됨」 · 점유 · 「사용 중」에서 귀가 대기 뺌(U-15 · X37 · spec-007 고침 12) | `ROOM_TAKEN_STEPS = BOARD_STEPS ∪ PRE_BOARD_STEPS` · `hold_room` · `room_takers` · `reservation_treatments.py:117 · :133` 모두 이 값 · 옛 `not_in(RESERVED, COMPLETED)` 와 다른 것은 `PROCEDURE_DONE` 하나뿐(FlowStep 8개) | PASS |
| DAY 점유 판정에 ⑦ 근거 없음(⑤) | 카드 방 「방 배정」은 `hold_room` 에서 `room != card` 로 빠짐 · 시험 `holdRoom is None` | PASS |
| 화면 · 문구 · API · migration | 변화 없음(templates · routers · migrations diff 0) | PASS |
| 계층 · 경계 | 새 서비스는 service 층 · 정책은 순수 · architecture 394 통과 | PASS |
| stg-gate | push stg → `checks.yaml` · 손 실행은 stg 에서만(`stg-only`) · `skip_checks` = Step Summary + run-name · Azure/Environment 없음 · 권한 `contents: read` | PASS |
| `require-stg-gate` 의 다른 브랜치 · 실패 · skip | `branch=stg ∧ status=success ∧ head_sha` — 다른 브랜치 손 실행은 `stg-only` 실패 + branch 거름 · 실패/취소 = 0건 → 중지 · skip 실행 = 성공(결정한 긴급 우회) · 조회 실패 = `stg-gate-lookup-failed`(닫힌 쪽) | PASS |
| `GITHUB_TOKEN` 권한 | job 수준 `actions: read · contents: read · id-token: write`(job 권한이 워크플로 권한을 대신함 — 셋 다 적혀 있음) | PASS |
| 관문 없이 prod 로 가는 길 | deploy-prod 는 `push: prod` 만 · check-promotion(ff ∧ stg 조상) → require-stg-gate → Azure 순. `[skip ci]` commit 은 관문이 없어 prod 가 멈춤(닫힌 쪽 · 문서에 있음) | PASS |
| PR 검사와 관문이 같은 SHA 를 두 번 도나 | PR 검사 = `refs/pull/N/merge` 가상 SHA · 관문 = 머지 commit SHA(스쿼시 금지 · 머지 commit) → 같은 SHA 두 번은 없음. 시간은 PR(선택) + 관문 ~22분 | PASS |
| VM head 검사 | migration 없음 · prod · dev 모두 0040 → 이미지 head = DB head | PASS |
| 첫 push 순서 | stg(= 03262824)에 이 PR 머지 → M · stg-gate(M) 성공 → `git push origin M:prod`(03262824 → M ff) → check-promotion ✓ · require-stg-gate ✓ · prepare-image 빌드(W3) · 배포. 그 뒤 stg → dev 머지: dev 와 겹치는 파일은 AGENTS.md · deployment.md · test_deploy_contract.py 세 곳(서로 다른 줄)이고, dev 에 `ROOM_ASSIGN_TAKEN_STEPS` 를 새로 쓰는 곳 없음 | PASS(W3 확인 필요) |
| vm-deploy `require_dev_history` | deploy prod 에서만 뺌 · migrate(`vm-deploy.sh:335`)는 그대로 | PASS |
| checks.yaml `skip-ci` dev · stg | 조건 `(base != dev ∧ base != stg) ∨ 라벨 없음` · workflow_call 은 event ≠ pull_request 라 늘 돎 | PASS |

## 직원이 실물에서 만날 자리 (e2e 확인 거리)

1. **마지막 시술 [종료] 직후 [귀가 대기]** — 다음 10초 회차가 ⑦ 을 쌓고 확인될 때까지(수 초 ~ 10여 초) [귀가 대기]가 409 `conflict` 다(X29). 가장 흔한 순서라 직원이 「귀가 대기가 안 눌린다」를 만날 수 있다 → 빈도 · 체감 확인.
2. KOS 화면: 시술 전부 완료 뒤 그 방에 「방 배정 준비중」 하나 · 방 「사용 중」 유지(⑥ — 의도). 10초 회차를 두세 번 지나도 안 닫히는지.
3. KOS 모달 [취소 후 단계 변경] — 방이 풀리는지 · 틈에 「방 배정」 만들기 → 완료가 한 번 더 찍히는지(W4).
4. KOS 에서 「방 배정」만 취소 → 다음 회차가 다시 만든다(W4) — 직원이 일부러 방을 비우려 한 경우.
5. DAY [귀가 대기] → ⑦ 의 「방 배정」 완료 → KOS 방 풀림(규칙 17).
6. 방 옮기기 목록 「배정됨」 · 예약 상세 관리실 「사용 중」에서 귀가 대기 고객의 방이 「빈 방」으로 보인다(새 동작 — 고객이 아직 방에 있어도).
7. OQ-122: KOS 가 시술 전부 완료 때 단계를 스스로 귀가 대기로 바꾸면 ⑦ 은 거의 안 돈다 — 데모에서 확인.
8. 배포: 첫 prod push 의 `prepare-image` 빌드 · ACR push 권한(W3) · stg-gate 성공 실행이 Actions 에 `branch=stg` 로 남는지.

## 참고(기존 부채 · 무관)

- `backend/tests/deploy/test_day_vm.py` 는 저장소 루트에서 `PYTHONPATH=.` 없이 돌리면 모아들이기에서 `ModuleNotFoundError: scripts` 가 난다(`scripts/test.sh` 를 거치면 정상). 이 변경과 무관하다.
- ⓑ 판정이 회차마다 쿼리를 하나 더 쓴다(`finished_visits` · 대상 없어도) · 후보 방문마다 `finished()` 하나. 기존 방문당 조회와 같은 꼴이라 지적하지 않음.
