# [planner] 시술 다 끝난 방문의 방 점유 유지(규칙 41 개정) + 배포 브랜치 prod · stg · dev

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

이 spec 워크트리는 너 혼자 쓴다.

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/_RESUME.md` §2 (사용자 2026-12-05). **여기 없는 정책은 발명하지 마라.** 모호하면 질문.
- 지금 스펙: `products/day/20-spec/spec-002-procedure-board.md` — 규칙 17([귀가 대기]) · 28 · 41(「방 배정」 자동 완료) · U-15 · 개정 ㉛ · OQ-51 · OQ-111 · 「KOS 쓰기 — 동작별」 표의 규칙 41 행(1222 ~ 1224 줄 근처)
- `products/day/20-spec/spec-000-data-model.md` §2.2(쓰기 원칙 · 시스템 계정 자동 조작 목록)
- `products/day/40-architecture/deployment.md` 「브랜치 → 배포 흐름」(83줄 ~)
- 코드(읽기 전용 · 지금 prod 와 같은 트리): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg`(HEAD `03262824` = origin/prod) — `backend/day/services/board_room_assign.py` · `backend/day/policies/board_rule_values.py`(`ROOM_TAKEN_STEPS` · `ROOM_ASSIGN_TAKEN_STEPS` · `ROOM_ASSIGN_AUTO_COMPLETE_STEPS`) · `backend/day/policies/board_room_rules.py` · `backend/day/policies/board_rules.py`(`tasks` · `all_done` · `home_block`) · `.github/workflows/*.yaml` · `scripts/deploy/day-deploy.sh`(`check-promotion` · `require-image`)
- KOS 근거 HAR 색인: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/INDEX.md` · `API.md` — `시술강제완료.har`(「방 배정」 만들기 `add-flow-tasks` → `change-tasks-room` · KOS [귀가 대기] 모달 [취소 후 단계 변경] = `cancel-flow-tasks reason=CANCEL` → `change-flow-step PROCEDURE_DONE`) · `시술이동.har` · `귀가.har`. HAR 본문은 개인정보 — 스펙에 값 옮기지 말고 경로 · 칸 이름만.

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

**A. 시술 현황 — 시술 다 끝난 방문의 KOS 방 점유**

지금 규칙 41 은 시술 대기 이후 방문의 카드 방 「방 배정」을 자동 완료하고 그 방을 시술 작업에 넣는다. 그래서 시술이 전부 완료되면 KOS 에는 방이 붙은 열린 작업이 없어 **KOS 는 빈 방으로 보인다**(고객은 아직 방에 있음 · 코디가 빈 방으로 착각 — 사용자 피드백 2026-12-05). DAY 는 귀가 대기 방문까지 `visit.room_id` 로 「배정됨」에 센다(KOS 와 어긋남).

바꿀 것(`_RESUME.md` §2 그대로):
1. **규칙 41 을 둘로** — 그 방문에 안 끝난 카드 시술(규칙의 「카드 시술」 = 「방 배정」 · KOS 취소 뺀 작업)이 있으면 지금 그대로. **카드 시술이 전부 완료**(DAY 든 KOS 든 · 10초 일정 회차가 지금 상태로 판정)면 「방 배정」을 완료하지 않고, **카드 방(`visit.room_id`)에 열린 「방 배정」이 없으면 하나 만든다**(KOS `add-flow-tasks` ETCETERA 「방 배정」 → `change-tasks-room` = 카드 방 · 시스템 계정 토큰 · 출처 이름은 규칙 41 관례대로 — 새 이름이 필요하면 코드 워커가 정하도록 「구현 시 정함」으로 둬라). 임시 표시 칸 없음. 시술이 다시 추가되면 윗줄로 돌아가 자연히 완료.
2. **만들기 대상 아님**: 귀가 대기 이후 방문 · 카드 방 없는 방문 · KOS 연결 없는 병원(쓰기 자체가 없음).
3. **[귀가 대기]**: DAY = **규칙 17 그대로**(남은 「방 배정」 완료 → 방 풀림). KOS = 모달 「아직 완료되지 않은 시술이 있습니다 · 방 배정/」 → [취소 후 단계 변경] 시 KOS 가 취소 + 단계 변경 · [닫기]면 귀가 대기 안 됨 → 열린 채 남는 경우 없음(케이스 표 · 동기화 쪽에 한 줄). DAY 버튼 조건(`home_block`)은 「방 배정」을 세지 않으므로 그대로.
4. **귀가 대기 방문은 「배정됨」(방 옮기기 목록 · U-15)에서도 세지 않는다** — `ROOM_TAKEN_STEPS` 에서 `procedure_done` 을 뺌(개정 ㉛ OQ-51 의 「귀가 대기 포함」을 뒤집음 · 근거 = KOS 가 귀가 대기 때 방을 푸는 것과 맞춤).
5. **DAY 점유 판단은 DAY 상태(방문 단계 · 카드 방)로만** — 「방 배정」이 있으니 점유 같은 판정을 새로 넣지 않는다. 임시 「방 배정」 쓰기는 규칙 41 자리(KOS 쓰기)에 둔다 → KOS 연결이 빠지면 저절로 안 돈다(사용자: 다음 달 KOS 빠짐).
6. KOS 화면에 「시술 완료 + 방 배정 준비중」이 같이 보이는 것은 의도(규칙 41 이 처음 막으려던 「시술 진행중 + 방 배정 준비중」과 다른 상황) — 규칙 41 머리의 이유 문장과 충돌하지 않게 한 줄.

**B. 배포 — 브랜치 prod · stg · dev**

1. stg = **브랜치만**(서버 · DB · env 없음). 평소 dev → stg(머지 PR · 스쿼시 금지) → prod(fast-forward · 같은 이미지). 핫픽스 · 급한 기능 = stg 에서 브랜치 → stg → prod + stg → dev 머지. dev 엔 끝난 작업만 머지.
2. **전체 검사 = stg push 관문 한 번**: stg push → `check.sh` 통과해야 이미지 빌드(배포 없음 · ACR 태그 = SHA). prod push → 검사 다시 안 함 · stg 가 만든 그 SHA 이미지 = 증거 · `check-promotion` = 「stg 에 있는 커밋」 · `migrate-prod` 관문도 stg. dev push → 지금처럼 빌드 + dev 배포. 로컬 `check.sh` · PR 검사 = 선택(`skip-ci` 라벨을 stg PR 에도). **긴급 우회** = `deploy-stg`(이름은 코드가 정함) 손 실행 입력 「검사 건너뛰기」(Actions 이력에 남음).
3. 핫픽스 migration 은 stg → dev 머지 때 alembic merge revision(지금은 prod · dev 둘 다 0040 이라 갈림 없음).
4. 이번 작업부터 적용: stg = prod `03262824` 에서 만들고 이 작업 PR 은 stg 로. 다음 주부터 dev → stg.
5. **rollback** 워크플로의 환경 선택지는 그대로(stg 는 서버 없음) — 바꿀 게 있으면 문서에만 적고 정책은 발명하지 마라.

## 3. 계약

- spec-002(그리고 닿는 다른 스펙) 에 **개정 항목 한 줄씩**(날짜 2026-12-05 · 근거 = 사용자 피드백 + `_RESUME.md` §2 · HAR 이름) + 본문 규칙 갱신. 옛 문장은 그 스펙의 관례(취소선)대로.
- deployment.md 「브랜치 → 배포 흐름」 · 「결정 요약」 갱신(그림 포함). 운영 값(IP · Azure ID · 리소스 이름 · 비밀) 넣지 마라.
- 화면 문구 새로 짓지 마라(이번 건은 화면 변화 없음 — 있으면 「없음」으로 확인만).
- WORK: `30-work.md` 관례(Delivery Issue 가 신규 SoT)를 읽고 **이 작업에 맞는 실행 단위 정리를 어디에 둘지 보고만** 해라(Issue 생성 · 새 work 파일 생성 금지 — 코디가 정한다).

## 4. 먼저 읽을 곳

- 위 §1 스펙 절 · 코드 파일 · deployment.md 83 ~ 131줄.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. A · B 의 바뀌는 사실이 스펙 · 아키텍처 문서 어디에 적혀 있는지 **전부 grep** 해서 표(파일 · 규칙 번호 · 줄)로 — 「방 배정」 자동 완료 · 규칙 41 · `procedure_done` 점유 · 「배정됨」 · OQ-51 · OQ-111 · 규칙 17 · `check-promotion` · 「dev 에서 확인한 commit」 · `deploy-prod` · `migrate-prod` · fast-forward · skip-ci · 「checks」. 목록 밖에 낡은 문장이 남지 않게.
2. 스펙 · deployment.md 갱신 + 개정 항목.
3. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 7. 범위 제약 — 하지 말 것

- products/day/ 밖 · 코드 레포 수정 금지. 커밋 · push · PR 금지.
- A · B 밖의 정책을 고치거나 다른 OQ 를 닫지 마라. 결정에 없는 빈칸은 OQ(기본값 표시)로 남기고 보고.
- KOS 가 「시술 전부 완료 = 단계 자동 귀가 대기」로 바꾸는지는 **미확인**(e2e 에서 봄) — 스펙에 단정하지 말고 OQ 로.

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
  --to term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: 규칙 41 방 점유 유지 + 배포 브랜치 stg" \
  --body "변경 파일 목록 / grep 표 / 구현 요약 / 검증 결과(수치) / 계약 준수 / WORK 자리 제안 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
