# 리뷰 리포트 — day-room-hold-stg / code 2차 (2026-12-05)

대상: 같은 워크트리 미커밋 변경(수정 17 + 새 파일 4) · 앞 리포트 `review-1-report.md` · 지시 `be-2-instructions.md`(F1 = (a) · W3 = 문서만 · W4 = 코드 그대로).

## 판정: FAIL (1 · 새로 생김) — 한 줄 옮기면 PASS

앞 지적 F1 · W1 · W2 · W3 은 모두 고쳐졌다. 다만 W1 을 고치면서 시험 파일이 줄 수 상한을 넘었고, 아키텍처 검사가 실패한다. 그대로 stg 에 머지하면 stg 관문이 빨간색이 된다.

## 직접 돌린 것

| 무엇 | 결과 |
|---|---|
| `PYTHONPATH=. uv run pytest -m "not infra"` deploy 전체 · board 관련 3개 · `backend/tests/architecture` | **515 passed · 1 failed**(아래 F2) · 43 deselected(infra — 로컬 DB 금지라 안 돌림) |
| `ruff check` backend/day · 시험 폴더 / `ruff format --check` 고친 3개 / `mypy board_room_assign.py` | 통과 |
| `shellcheck scripts/deploy/*.sh` · `actionlint`(전체 워크플로) | 0 · 0 |
| `git diff origin/prod -- migrate-prod.yaml rollback.yaml deploy-dev.yaml` | 0줄(무변경) |

## FAIL

### F2(새로 생김). `test_board_room_assign_auto.py` 가 701줄 — 아키텍처 검사 실패
- `backend/tests/day/board/test_board_room_assign_auto.py` = **701줄**(base `origin/prod` 689줄). W1 에서 X19 시험을 늘리면서 넘었다.
- 실패: `backend/tests/architecture/test_role_structure.py::test_owned_sources_and_jinja_follow_structure_rules` → `ValueError: … file exceeds 700 lines; split by responsibility`(`scripts/devtools/architecture.py:83`).
- 근거: AGENTS.md 「활성 Python 파일은 700줄 이하로 나눈다」 · 「진단 baseline 을 추가하거나 파일을 제외해 통과시키지 않는다」. stg 관문(`checks.yaml` → `scripts/check.sh`)이 이 검사를 돌린다.
- 고칠 방향: X19 시험(`:536` `test_귀가_대기와_동기화가_겹쳐도_완료_op_은_1건`)은 이제 ⑦ 만들기 vs [귀가 대기](X29) 경쟁이므로 `test_board_room_hold.py`(412줄)로 옮긴다. 필요한 도우미(`home` · `known_room_assign_title` · `finish_all` · `auto_round`)는 그 파일이 이미 import 한다. 파일 머리의 A4 「X19」 문장도 같이 옮긴다. 제외 목록이나 baseline 으로 통과시키면 안 된다.

## 고침 확인

| 앞 지적 | 확인 | 판정 |
|---|---|---|
| F1 — `check-promotion` = origin/dev · migrate-prod 무변경 | `day-deploy.sh` `promotion_from <branch>` 하나에 `check_promotion() = dev` · `check_stg_promotion() = stg`(`:224-240`) · `main` 에 `check-stg-promotion` · `deploy-prod.yaml:53` 만 새 명령 · `migrate-prod.yaml` 무변경(`:66` 그대로 `check-promotion` → origin/dev) | PASS |
| F1 — 두 기준 시험 | `test_deploy_promotion.py`: stg 기준(dev 에만 있는 commit 거절 `sha-not-on-stg-branch`) · dev 기준(stg 에만 있는 commit 거절 `sha-not-on-dev-branch` · `before=""` 통과) · 워크플로가 자기 기준만 부르는지 문자열로 확인 | PASS |
| F1 — 문서 | `deployment.md:23 · :27 · :46-49 · :152-155 · :239` — migrate-prod = origin/dev · deploy-prod = origin/stg 로 코드 사실과 같음 | PASS |
| W1 — X19 시험이 실제로 겨루나 | 카드 방 「방 배정」 없음 + 이름 앎 + 시술 전부 완료(= `hold_board` 와 같은 준비라 회차 혼자면 ⑦ 1건) · `gather(home, auto_round)` × 6 · 200 이면 「만들기 0 ∧ 쓰기 = change-flow-step 하나」 · 아니면 「409 conflict ∧ 만들기 1 ∧ 다른 쓰기 없음」. 둘 다 생기면 어느 분기에서든 실패한다. home 이 먼저면 단계는 확인 전까지 시술 진행 그대로라서(원칙 ④) 회차가 ⓑ 로 들어가지만, `_reflecting` 에 걸려 0건이 된다 — 분기 단언과 맞다 | PASS(참고 1) |
| W2 — 업체 미지원 info 한 번 · 요약 칸 | `_tell_hold_unsupported`(병원마다 info 한 번 → debug · `:90-98`) · 요약 줄에 `failed_hold=` · `hold_unsupported=` · `hold_unsupported` 만 있어도 요약이 찍힘 · 시험 `test_board_room_hold.py:235-240` | PASS(참고 2) |
| W3 — 문서 문장 | `deployment.md:102` 「배포 identity(dev · prod 같은 앱 등록 — OIDC subject 만 environment 둘) = AcrPush(dev push · prod push 둘 다 빌드 · push 함) · VM identity = AcrPull」 | PASS |
| W4 | 코드 그대로(지시대로) — e2e 거리로 남김 | — |

## 고치면서 새로 생긴 것 · 조용히 통과하는 자리

- `check_promotion` 의 성공 출력이 `DAY_PROMOTION_OK git_sha=… base=dev` 로 칸이 하나 늘었다. 이 줄을 읽는 곳은 저장소 어디에도 없다(grep 0). migrate-prod 동작에는 영향 없음 — PASS.
- ⓑ 분기 안 순서가 바뀌었다(카드 방 열린 것 확인 → failed.hold → 지원 여부). 결과는 앞과 같다 — PASS.
- `board_room_assign.py` 693줄 — 상한 700에 7줄 남았다. 지금은 통과하지만 다음 수정 때 같은 실패가 난다(정보 · 이번 판정과 무관).

## 참고

1. X19 시험의 `assert seen` 은 「적어도 한 분기」만 요구한다. 실행 순서에 따라 409 분기는 한 번도 안 돌 수 있다. 각 분기의 단언은 맞으므로 「조용히 통과」는 아니다. 409 분기를 늘 보이고 싶으면 「회차 먼저 → home」 순서를 고정한 시험 하나를 따로 둔다(선택).
2. `failed_hold` 칸은 잠근 사이 실패한 경우만 센다. 오늘 실패한 방문은 `_candidates` 가 잠그기 전에 이미 뺀다(code-r7 L5 관례 — 10초마다 되풀이 안 함). 그래서 보통은 0 이다. 기존 완료 실패 집계와 같은 관례라 지적하지 않는다.

## 직원이 실물에서 만날 자리

앞 리포트 1 ~ 8 그대로(특히 X29 — 마지막 [종료] 직후 [귀가 대기] 409 · W4 KOS 모달 틈 · KOS 에서 「방 배정」만 취소하면 다시 생김 · 첫 prod push 의 이미지 빌드).
