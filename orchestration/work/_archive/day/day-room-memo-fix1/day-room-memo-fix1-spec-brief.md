# [planner] 방 배정 규칙 원래 안으로 — SPEC 되돌리기 · draft PR · Delivery Issue · 승인까지(머지 X)

너는 **day `planner` 워커**다. **너는 앞 맥락이 없다** — 이 브리프와 §1 문서가 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec` (branch `kknaksss/day-room-memo-fix1-spec` · base `origin/main` `e8feca22`)
코드 워크트리(읽기만 · Delivery `--code-repo`): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (origin/dev `7d00fdd5`)

## 1. SSOT — 먼저 읽을 것

- **결정표**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2 — 2026-12-10 행들. **여기 없는 건 쓰지 마라.** 취소선 행(귀가 대기 점유 되돌림)은 **취소된 결정**이다.
- **조사 리포트**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` — §1-1 · §1-3 · §1-7(SPEC 줄 위치 · `6d79b2cb` 기준이라 지금 base 에서 줄이 밀렸을 수 있음 — 키워드로 다시 찾아라)
- 앞 작업(되돌릴 결정의 원천 · 읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/_archive/day/day-room-hold-stg/_RESUME.md` §2

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

12-05 day-room-hold-stg 가 규칙 41 을 둘로 나눠 「시술 전부 완료 → 카드 방에 임시 「방 배정」 만들기」(ⓐ DAY [종료] 이어 쓰기 · ⓑ 동기화 회차 ⑦)를 넣었다(SPEC-002 개정 ㊱ · SPEC-000 개정 ⑧). 사용자가 이것을 **되돌린다**(dev 핫픽스).

목표 규칙(사용자 확정):
| 상황 | 「방 배정」 |
|---|---|
| 시술 대기 · 시술 진행 진입 | 「방 배정」 **완료** + 방을 시술 작업으로 — **갈래 하나**(「시술 다 끝났나」 판정 없음) |
| 시술 완료(DAY [종료] · KOS 완료) | **아무것도 안 만든다** |
| [점유 이동] | 새 방에 「방 배정」 만듦 — 시술 단계 이후 「방 배정」을 만드는 곳은 여기 하나 |
| 귀가 대기 | 남은 「방 배정」 완료(규칙 17 · 그대로) |

**바꾸지 않는 것(중요)**:
- **점유 판정은 지금 그대로** — 귀가 대기는 DAY 점유로 안 센다(`ROOM_TAKEN_STEPS` · 개정 ㊱ 의 「배정됨」 귀가 대기 뺌 · SPEC-007 고침 12 「사용 중」 · SPEC-011 원내 현황 N3 전부 유지). 귀가 대기는 사람이 명시적으로 누르고, 누르면 원내 현황 방 설정 매핑으로 「접수/귀가」 방에 간다. 누르기 전엔 시술 진행이라 카드 방 점유.
- 상담 단계의 「방 배정」 만들기(예약 상세 [상담 대기] · 관리실 바꾸기 · [시술 대기] 체인 — 조사 C2)는 원래 규칙 · 그대로.
- 남은 hold 데이터 정리 없음(열린 hold 「방 배정」은 다음 회차 규칙 41 ① 이 완료) · `outbox_wake` 즉시 발송은 규칙 아님 · 그대로.

## 3. 할 것

1. SPEC 고치기(개정 번호는 각 SPEC 다음 번호 · 「개정 ㊱ 되돌림」임을 명시 · 사유 = 사용자 2026-12-10):
   - SPEC-002: 규칙 41 본문(ⓐ/ⓑ · ⑦ 없앰 → 갈래 하나) · 규칙 12 [종료](이어 쓰기 없앰) · KOS 쓰기 표 「방 배정 만들기 — 카드 시술 전부 완료」 행 · 오류·경계 표의 ⑦ 행들 · 「개정 ㊱ — 충돌 검토」 절(X33 · X37 · X38 · X39 등 — 되돌림 뒤 남길 것/지울 것 판단 근거를 보고) · 5번 항목 · OQ-122 · OQ-123 처분. **귀가 대기 점유 문장 · 「배정됨」 표 · OQ-111 · OQ-124 는 그대로**(바꾸지 않는 것).
   - SPEC-000: 개정 ⑧ 자동 조작 목록의 「방 배정 만들기 · `room_assign.auto_hold`」 행 되돌림 · 토큰 표 문구 확인.
   - SPEC-007 · SPEC-011: **바꾸지 않는다**(점유 유지). 다만 개정 ㊱ 의 「만들기」 쪽을 인용하는 문장이 있으면 보고.
   - sources 의 hold-stg 줄은 이력으로 남기고, 이번 작업 근거 한 줄(`orchestration/work/day-room-memo-fix1/_RESUME.md` §2) 추가.
   - 조사 §1-7 키워드(`auto_hold|점유 유지|개정 ㊱|규칙 41 ⑦|임시`)로 **전수** 다시 확인.
2. 커밋 · push · **draft PR**(→ `main`) — 제목 예 `docs(day): 방 배정 임시 만들기 되돌림 — 규칙 41 갈래 하나 (SPEC-002 개정 ㊲ · 000 ⑭)`. **머지하지 마라.** pre-commit 이 다른 제품 드리프트로 막히면 `--no-verify` 하고 보고.
3. WP 1개(backend · 웹 화면 변경 없음 · 앱 변경 없음): 범위 · 걷어낼 것(조사 §1-3 표 그대로 인용 — 파일 단위) · 남길 것(`outbox_wake.note` · `kos_assigned` 교집합 · `_enqueue`) · 완료 조건 = 바꾼 파일 · 그 시험만 + **로컬 KOS 데모 실물 e2e 1회**(① 시술 대기 진입 = 「방 배정」 완료 ② 마지막 시술 [종료] · KOS 완료 = 「방 배정」 안 생김 ③ [점유 이동] = 새 방에 생김 ④ [귀가 대기] = 남은 것 완료) · migration 없음 · 되돌리기.
4. Delivery Issue 발행 — `mediness start-delivery --mediness-repo /Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1 --github-repo MediSolveAIDev/CENTURION_DAY` `--plan` → `--apply`. baseline 은 지난 DAY 작업과 같은 방식(origin/main + target_delta · review_surface 첫 줄 = 이번 draft PR · `spec-baseline:pending`). json 은 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/`. **사용자가 이번엔 승인을 자동으로 하라고 했다** — 승인 receipt 까지 적용해라(절차는 `start-delivery` 스킬 · `rules/delivery-workflow.md`). **PR 머지는 하지 마라**(나중에 사용자가 한 번에).
5. `30-work.md` Spec Coverage 행 · `log.md` 한 줄(PR 번호) → 같은 PR 에 커밋 · push(lint 0 error).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/` (위 워크트리) · Delivery json = `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/` · 리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/planner-1-report.md`

## 7. 범위 제약 — 하지 말 것

- 코드 수정 · PR 머지 · 점유 판정 문장 바꾸기 · 결정표에 없는 정책 · 화면 문구 짓기. 막히면 우회하지 말고 멈추고 (2) 방식으로 물어라.

## 보고

`/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/planner-1-report.md` — 고친 SPEC 절 표(전 → 후 · 파일:줄) · PR 번호 · 커밋 sha · Issue 번호 · 승인 receipt 결과 · lint 결과 · 막힌 것.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_29fdb438-96cb-45e5-a3b6-0edcca89555d \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
