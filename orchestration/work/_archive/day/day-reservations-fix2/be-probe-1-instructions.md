# [backend · 실물 확인 1] KOS 데모 지점 — 피드백 18건 중 KOS 답이 필요한 13건

너는 **day `backend` 워커**다. **너는 앞 맥락이 하나도 없다.** 이 파일만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/backend/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` (base `origin/dev` `7ed17b67`) — 레포 루트 `AGENTS.md` 먼저
- 왜 하는지 · 각 건의 맥락 = 같은 폴더 `research-1-report.md` §4 「실물 확인 필요」 표와 각 건 본문(§2 의 3 · 4 · 5 · 6 · 8 · 10 · 15)
- 앞 실물 확인(방식 · 본문 모양 · 금지 — 이번에도 그대로): `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/_archive/day/day-reservation2/be-probe-1-instructions.md` ~ `be-probe-4-report.md`

**이번 일은 구현이 아니다. 레포 파일을 고치거나 커밋하지 마라.** 시험 스크립트는 레포 밖 `/private/tmp/day-probe-fix2/` 에만. 결과는 리포트 하나.

## 1. 쓸 것

- KOS 호출 = DAY 클라이언트 `backend/day/emr/kos/client.py` `KosClient`(`internal()` · `open()`) 그대로. 새 HTTP 코드를 짓지 마라.
- 데모 지점 값 = `/Users/kknaks/git/CENTURION_DAY/deploy/` 의 로컬 env(`local.env` · `kos-demo.env` 중 데모 지점 키가 있는 것). **값을 화면 · 로그 · 리포트에 출력하지 마라.**
- **데모 지점 확인 먼저**: `backend/day/emr/kos/demo/board_data.py` `check_open_key_is_demo` 와 같은 확인을 통과해야 쓴다. 실패하면 아무 쓰기도 하지 말고 멈춰서 보고.
- sign-in 이 「기기 5대 한도」로 막히면 다른 세션을 끊지 말고 멈춰서 `[질문]` 으로 물어라.
- 본문 모양 = DAY `backend/day/emr/kos/writes.py` 가 지금 보내는 것 · dev outbox 와 같은 모양. 칸을 지어내지 마라.

## 2. 시험 데이터

- 고객: 이번에 새로 만든 시험 고객만(한국어 이름 + 「(시험)」 꼬리표 · 가짜 번호). 외국인 시험이 필요하면 국적만 바꾼 시험 고객 하나 더.
- 예약: 오늘 흐름(접수 · 단계)이 필요한 건 **오늘** · 그 밖은 앞날. 이미 있는 데모 고객 · 예약(특히 「YIM KIM LING SILVIA」 · 「윤승현」)은 **건드리지 마라.**
- 시술권이 필요하면 앞 판 `be-probe-3-instructions.md` §3 처럼 시험 고객에게 회차 2회 이상 시술권 하나를 수납까지 만든다.

## 3. 확인할 것 (각 = 경로 · 본문 키 모양 · 응답 코드 · 응답 키 모양 · 다시 읽은 결과 O / X · 걸린 초)

| # | 확인 | 방법 |
|---|---|---|
| 3-R1 | 같은 고객 · 같은 시각 · 같은 그룹 `reserve` 두 번째의 400 **본문 모양** | `message` · `errorProperties` 등 키와 글자 모양 · **본문에 개인정보(이름 · 번호)가 실리는지 O / X** |
| 3-R2 | 같은 고객 · **다른 그룹** 같은 시각 / **부분 겹침**(15:00~15:30 vs 15:15~15:45 등) `reserve` | KOS 가 받나 / 거절하나 |
| 4-R1 | 문진 제출 `submit-visitor-questionnaire`(DAY `questionnaire` 쓰기 경로)에 `countryCode` = `"82"` · `"+82"` · `""`(번호 있음) | 2xx / 4xx / 5xx · 저장된 값 |
| 5-R1 | 데모 지점 문진 양식에서 쪽 · 질문 제목의 `>>` 실제 글자 · 번역 칸(`translsMap`) | 읽기만 |
| 5-R2 | `isSubText=false` 인 메신저 선택지(왓츠앱 · 카카오톡)에 `subText` 실어 제출 | 저장 / 400 · 다시 읽은 값 |
| 5-R3 | 「없음」 선택지가 있는 복수 선택 질문 전체 목록 | 읽기만 · 질문 id · 제목 |
| 6-R1 | 질문 id 체계가 양식마다 다른지 — 데모 지점에 양식이 여럿이면 비교 · 하나뿐이면 「하나뿐」 | 읽기만 |
| 8-R1 | 같은 일정에 [시술 대기] 묶음(작업 추가 · 방 지정 · 단계 변경 · 오더 메모)을 **앞 확인 기다리지 않고 동시에** 보냄 | 전부 2xx 인지 · 순서가 뒤바뀌면 거절하는 쌍이 있는지 · 다시 읽은 최종 상태 |
| 8-R2 | `PROCEDURE_WAITING` 2xx **직후** 방 배정 작업 `change-tasks-assignees` + `change-tasks-complete` | 2xx 인지 · 바로 뒤 상세에 반영되는지 |
| 8-R3 | `cancel-flow-tasks` 2xx 직후 `get-schedule-detail` | 작업 상태가 바로 CANCELED 로 보이나 · 몇 초 |
| 10-R1 | 시술권 작업이 있는 일정에서 시술 중 귀가(작업 취소 → `COMPLETED`) 뒤 `get-ticket-bundles` | 시술권 상태 · 회차가 되돌아가나 · 몇 초 |
| 10-R2 | 10-R1 의 시술권으로 같은 날 새 예약 → 시술 작업 | **같은 시술권 id** 를 다시 쓰나 · 회차 값 |
| 15-R1 | 일정 상세 작업에 `productTitle`(또는 비슷한 상품 이름 칸)이 있나 · 경로 | DAY `emr/kos/mapper.py:347 · 361` 이 읽는 경로와 대조 |

## 4. 하지 말 것

- 레포 파일 수정 · 커밋 · push 금지. 로컬 스택 · docker · 포트 · dev 서버 · dev DB 금지.
- `~/.config/day/` 아래(특히 `prod-*`) **절대 열지 마라.** 데모 지점 말고 다른 병원 키 금지.
- 이미 있는 데모 고객 · 예약 수정 · 취소 금지(이번에 만든 것만). 시험 예약은 끝에 귀가 완료 또는 취소로 닫는다. 산 시술권은 그대로 둔다.
- 비밀값 · 토큰 · 개인정보 원문 출력 · 기록 금지 — 키 이름과 모양, O / X, id 앞 8자만.

## 5. 리포트

`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/be-probe-1-report.md` — 맨 위 표(13건 × 경로 · 응답 · O / X · 비고) → 건별 결론 → 「SPEC · 코드에 넣을 때 필요한 것」(후보 · 결정 아님) → 만든 시험 데이터 목록(KOS id 앞 8자 · 닫은 상태).

## 6. 완료 보고

브리프 §9 의 두 명령 그대로(subject 「backend 완료: KOS 데모 실물 확인 1」). 막히면 `[질문] backend:` 로 코디 터미널에.
