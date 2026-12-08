
# [reviewer] code 1 검수 — Delivery #340 · #341 · #342 (예약 등록 · 통역 / 현황판 / 예약 상세)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

read-only 검수. backend · frontend · mobile 세 층의 미커밋 변경(`git status` · `git diff`)이 대상이다. 너는 앞 맥락이 없다.

## 1. SSOT — 대조 기준

- 공통 지시서 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/code-1-instructions.md`(계약 이름 §2 · 순서 · 검증 · 하지 말 것) · 보기 값 이름 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/code-1-contract-view.md`
- Delivery Issue 본문 `gh issue view 340|341|342 --repo MediSolveAIDev/CENTURION_DAY`(target_delta · acceptance · non_goals)
- SPEC(계약 원천 mediness draft #981): `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec/products/day/20-spec/` spec-007 고침 19(+ 보충 · 고침 1 · 2) · 006 ㉑ · 000 ⑬ · 003 ㉖ · 008 ⑤
- 승인 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/*-after.html` · `shots/*-after.png` · `design-1-report.md`
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/_RESUME.md` §2 · 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/research-1-report.md`(닿는 표면 **전수** — 목록 밖 누락을 본다)
- 워커 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/code-1-be-report.md` · `code-1-fe-report.md` · `code-1-app-report.md`

## 2. 무엇을 보나

1. Issue acceptance · SPEC 문장마다 구현 자리(파일:줄) — 빠진 것 · 다르게 한 것. 특히 W2(연결 없음 = DAY 바로 저장) · W3(값 있을 때만 덮음) · W4(큐 트랜잭션 · 400/409 = 저장 안 함) · D1(예약 단계 바닥) · B1(오늘만 · 지난 날짜 그대로 막힘 · 에이전시 회색 그대로) · `BANNED_TOP`(reserve 만 풂) · 통역 ≠ `customer.language`
2. 표면 전수: 「지정원장」 · 「통역필요」 추정 · 「제출됨 · HH:MM」 · `gray_spans` 를 쓰는 곳 전부(웹 · 앱 · /agency · 테스트 · verify-day-web) — 남은 옛 꼴
3. migration 0045 — upgrade · downgrade · 시드 · FK · head 이어짐(`0044` 다음)
4. 웹 ↔ backend ↔ 앱 이름 일치(계약 §2 · contract-view)
5. 「조용히 통과하는 자리」 — 예외를 안 잡는 라우터(ProfileRejected 같은) · null 처리 · 동기화가 새 칸을 덮는지(`emr/sync_schedule_customers.py` 등) · attach 2일 창 · 008 복사 visit 사본 없을 때
6. 화면 글자 발명(SPEC · 시안에 없는 글자)
7. 테스트: 바꾼 · 새 테스트 파일만 직접 1회(테스트 DB = 로컬 compose 만 · 공유 STG · PROD 금지 · 사용자 포트 · 프로세스 금지 — 못 띄우면 「미실행」으로) · `flutter analyze` 1회
8. 「사용자가 실물에서 만날 자리」(1루프 끝 → 사용자 E2E 전에 볼 것)

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/review-code-1-report.md` — 판정 · 지적(파일:줄 + 근거 + 고칠 층) · 실행한 명령과 수치.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`

## 6. ~ 7. 단계 · 제약

- §2 순서대로. 파일 수정 · 커밋 금지. 결정 · SPEC 을 다시 열지 마라(다르면 「구현이 SPEC 과 다름」).

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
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
  --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
