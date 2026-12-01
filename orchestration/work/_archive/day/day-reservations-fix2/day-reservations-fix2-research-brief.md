# [researcher] 예약 현황 · 예약 상세 · 문진 dev 실사용 피드백 17건 — 고칠 자리 전수조사

너는 **day `researcher` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약` (코디 워크트리 — 리포트 파일 1개만 만든다)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 코디가 같은 워크트리에서 `_RESUME.md` 를 고친다. 리포트 파일 말고는 아무것도 쓰지 마라.

## 1. SSOT — 먼저 읽을 것

- **이 작업의 피드백 목록 · 결정 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/_RESUME.md` §2** ← 무엇을 고칠지의 SoT. 여기 없는 고칠 거리를 만들지 마라.
- 스펙(mediness `origin/main` `b24430dd`) — 읽기는 `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:<경로>` (canonical 체크아웃은 사용자 것 — checkout · pull 금지)
  - `products/day/20-spec/spec-006-reservation-board.md` (예약 현황판 — 1 · 2)
  - `products/day/20-spec/spec-007-reservation-detail.md` (예약 상세 · 등록 창 · 문진 /q · 여권 스캔 — 3 ~ 18 대부분)
  - `products/day/20-spec/spec-000-data-model.md` (`visit_task` · `ticket` · `identity_check` · `external_outbox`)
  - `products/day/20-spec/spec-002-procedure-board.md` (시술 현황 — 8 · 17 이 닿으면)
  - `products/day/20-spec/spec-008-reservation-request.md` (/agency 시간 표 — 1)
- 코드(CENTURION_DAY `origin/dev` `7ed17b67`) — 읽기는 `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:<경로>` · `git -C … grep -n <패턴> origin/dev -- <경로>`. canonical 체크아웃은 옛 dev 라 **파일을 직접 열지 마라.** 먼저 `git -C /Users/kknaks/git/CENTURION_DAY fetch origin dev` 하고 `origin/dev` 가 `7ed17b67` 이상인지 적어라.
- 레포 규약: `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:AGENTS.md`
- 앞 작업 결정(읽기만):
  - `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-24-reservation-detail/reservation-detail-decisions.md` (D1 ~ · 예약 상세)
  - `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-23-reservation/reservation-board-decisions.md` (R1 ~ · 예약 현황판)
  - `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/_archive/day/day-reservations-fix/_RESUME.md` (R41 ~ R48 1시간 행 · OQ-D49 ~ D53)

**기대는 개념**: 해당 없음(조사).

## 2. 배경

사용자가 11-30 dev(`https://day-dev.medisolveai.com`)에서 예약 현황 → 예약 등록 → 접수 → 문진 → 상담/시술 대기 → 귀가를 실제처럼 돌리며 피드백 17건을 냈다(번호 1 ~ 18, **12 는 제외**). 코디가 로그 · DB 로 원인 일부를 이미 봤다 — `_RESUME.md` §2 「코디가 확인한 사실」. 이번 조사는 **각 건마다 고칠 자리를 빠짐없이 세고**, 스펙의 어느 줄이 바뀌는지, 사용자가 정할 것이 무엇인지를 모으는 것이다. SPEC 개정 · 코드 발주의 원료다.

## 3. 계약

해당 없음(조사).

## 4. 먼저 볼 자리 (코디가 찾은 것 — 출발점일 뿐, 전부가 아니다)

- `backend/day/policies/reservation_detail.py:20` NATIONS · `:32` DIALS · `:85~130` `editable()`(스캔 버튼 · `revisit_within_year`)
- `backend/day/services/reservation_detail.py:159~185` 이전 방문 · `revisit` 판정
- `backend/day/queries/reservation_treatments.py:53` `identity_confirmed`(그날 창)
- `backend/day/services/reservation_care_writes.py:331` 상담 대기 · `:433` 시술 대기 · `:568` `discharge`
- `backend/day/services/customer_chart_context.py:16` `RISK_LABELS` · `:96` `risk_answers`(평평한 키 — 실제 문진 답은 `answers.answers[]` 질문 목록 구조)
- `backend/day/templates/partials/reservations_detail.html:105~125` 고객 줄 · `reservations_display.html` 버튼 · `reservations_book.html:55~90` 새 고객 칸
- `backend/day/static/day.js:2752` `phoneFormat` · `:4165` `resMissing` · `:9058~` 문진 /q 화면
- `backend/day/emr/kos/writes.py` 쓰기 목록 · `backend/day/services/emr_sync.py`(판매 동기화 「바뀐 고객」 판정)
- dev DB 읽기(SELECT 만): `psql service=day-dev`(터널 `ssh -fN day-db` 이 없으면 띄워라 · 비밀번호는 `~/.pgpass`). 테이블 `visit` · `visit_task` · `ticket` · `ticket_set` · `external_outbox` · `identity_check` · `questionnaire_history` · `customer`

## 5. allowed_paths — 이 밖은 건드리지 마라

- 생성: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/research-1-report.md` **1개만**
- 나머지 전부 read-only. 코드 · 스펙 · DB 를 고치지 않는다. **dev DB 는 SELECT 만.** **KOS 를 부르지 않는다**(읽기 포함) — 실물 확인이 필요한 건 「실물 확인 필요」 목록으로.

## 6. 할 일

`_RESUME.md` §2 의 1 ~ 18(12 제외) **건마다** 아래를 쓴다.

1. **지금 동작** — 어느 파일:줄이 그렇게 만드나. 코디 짐작(「…로 보임」)은 맞는지 틀린지 판정.
2. **닿는 표면 전수** — `git grep` 으로 같은 값 · 함수 · 템플릿을 쓰는 곳을 **전부** 센다(웹 · 앱 Flutter `app/` · /agency · ext · 테스트). 「고칠 곳 N개」로 끝내지 말고 grep 명령과 결과 줄 수를 같이 적어라. 목록 밖에서 FAIL 이 난다.
3. **스펙 영향** — 바뀌는 SPEC 절 · 결정 번호(R · D · OQ). 앞 결정을 뒤집는 것이면 그 번호.
4. **정할 것** — 코디 기본값이 있으면 그것을 적고, 기본값이 코드 · 스펙과 부딪히면 그 이유. 결정하지 마라.
5. **실물 확인 필요** — KOS 데모 지점에서 확인해야 답이 나오는 것(예: 3 중복 예약 400 의 KOS 사유 본문 · 8-1 KOS 쓰기를 동시에 보내도 되는지 · 10 귀가 뒤 KOS 시술권 회차 복원).

건별로 특히 볼 것:

- **1** 30분 행: R41 · R45 ~ R48 · 앱 예약현황 탭(태블릿 시간×열) · /agency `row_starts` / `gray_spans` 를 같은 함수로 쓰는지.
- **6** `risk_answers` 를 쓰는 곳 전부 · `questionnaire_history.answers` 실제 구조(dev DB 표본 2 건 이상 · 개인정보는 리포트에 옮기지 말고 키 · 구조만) · 「없음 / 아니오」 답 값의 실제 글자 · 건강 항목을 질문 id 로 가를지 제목으로 가를지의 근거.
- **7** `identity_confirmed` 를 부르는 곳 전부(웹 상세 · 앱 · 상담/시술 대기 막기 · 고객 화면) · `IdentityCheck` 쓰는 곳.
- **8** 접수 · 상담 대기 · 시술 대기 · 귀가 체인이 어디서 「앞 단계 확인 뒤 다음」을 거는지(outbox `follow` · `chain`) · 화면이 무엇을 기다렸다 다시 그리는지 · dev outbox 시각으로 단계별 걸린 시간 표(코디 실측: 시술 대기 클릭 → 화면 약 5초 · 방 배정 자동 완료 확인 약 30초 · 상담 대기 약 3초).
- **10 · 15 · 16** 예약 상세 시술 목록이 어디서 시술권 · 작업을 읽는지 · `visit_task` 스냅샷 칸(`ticket_round_current` · `ticket_round_total` · `product_title` · `title` …) 이 지금 무엇으로 채워지는지(`product_title` 은 dev 에서 비어 있음) · 판매 동기화가 어떤 고객을 다시 읽는지.
- **14** 바닥 줄 [시술만 진행] · 오더 메모 · `resMissing` · 시술권 0 일 때 · 시안(`reference/2026-11-23-reservation/` 시안 html)에 표 아래 자리가 있는지.
- **17** 원장 이름을 보여 주는 곳 전부 · 시스템 계정을 가려내는 기존 규칙(시스템 계정 · 직무 「시스템」)이 있는지.

## 7. 범위 제약 — 하지 말 것

- 고치지 마라. 결정하지 마라. 시안 · 문구를 지어 넣지 마라.
- **12(여권 스캔 국적 덮어쓰기)는 조사하지 마라** — 사용자가 정책을 따로 알아본다.
- KOS 호출 · dev DB 쓰기 · 배포 금지. 사용자 브라우저 · 포트 · 프로세스 건드리지 마라.
- 리포트에 고객 이름 · 연락처 · 문진 답 본문을 옮기지 마라(id 앞 8자리 · 구조만).

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 리포트 머리에: 읽은 ref(`origin/dev` sha · mediness `origin/main` sha) · 건별 한 줄 요약 표 · 맨 끝에 「정할 것」 전체 모음 · 「실물 확인 필요」 전체 모음.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3449d8b5-d098-4bc3-9004-d939faef4448 --from term_a0514a9e-30fd-49ea-a98d-9812b147fa74 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
