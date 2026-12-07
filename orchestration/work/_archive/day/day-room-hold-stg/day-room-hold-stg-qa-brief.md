# [qa] 로컬 e2e — 시술 다 끝난 방문의 KOS 방 점유 유지(규칙 41 ⑦) · 귀가 대기

너는 **day `qa` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/roles/day/qa/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

코드 워크트리는 **읽기만**(미커밋 변경 = 이번 구현). 로컬 스택은 코디가 이 워크트리에서 띄워 둠 — **켜고 끄지 마라**(`start.sh` · `stop.sh` · docker 금지).

## 1. SSOT — 먼저 읽을 것

- 스펙: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec/products/day/20-spec/spec-002-procedure-board.md` 개정 ㊱ · 규칙 17 · 41(ⓑ · ⑦) · U-15 · 케이스 표 [귀가 대기] 행 · X27 ~ X37 · OQ-122 · `spec-007-reservation-detail.md` 고침 12
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/_RESUME.md` §2 · 검수 「직원이 실물에서 만날 자리」: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-1-report.md` 끝 절 · `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-doc-1-report.md` 끝 절
- 구현: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg/backend/day/services/board_room_hold.py` · `board_room_assign.py`(출처 `room_assign.auto_hold`)

**기대는 개념** — 해당 없음.

## 2. 배경

사용자 피드백: 시술이 다 끝나면 KOS 가 그 방을 빈 방으로 보여 코디가 빈 방으로 착각(고객은 아직 방에 있음). 이번 구현 = 시술 대기 · 진행 방문의 카드 시술이 전부 완료되면 DAY 가 다음 10초 회차에 KOS 에 카드 방 「방 배정」을 만들어 방을 사용 중으로 유지 · [귀가 대기] 때 풀림.

**환경(코디가 준비함)**
- DAY 로컬 = `http://127.0.0.1:11040`(이 워크트리 코드 · `--kos-demo` · scheduler 켬 · 10초 일정 동기화). 로그 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-hold-stg/.run/worker.log`(읽기만).
- 로컬 DB = `deploy/local.env` 의 `DATABASE_URL`(127.0.0.1:11042) — **SELECT 만**(visit · visit_task · external_outbox · event_log). 값 · 비밀 출력 금지.
- KOS = **데모 테넌트**(`deploy/kos-demo.env` 의 `KOS_WEB_BASE` · 테넌트 id). **dev 서버 worker · scheduler 는 코디가 멈춰 둠**(같은 데모 지점을 옛 코드가 건드리지 않게).
- 로그인 = `~/.config/day/dev-login.local.json`(KOS 데모 직원 계정 · 값 출력 금지) — DAY 로컬 로그인과 **KOS 웹(데모 테넌트) 로그인 둘 다** 이 계정으로 써도 된다. 실 명동점 테넌트 · prod · dev 서버 금지.

## 3. 시나리오(계약)

| # | 할 것 | 기대 |
|---|---|---|
| E1 | 데모 방문 하나(카드 방 있음 · 시술 대기/진행)의 시술을 DAY 판에서 전부 [종료] | 10 ~ 20초 안에 KOS 그 일정에 열린 「방 배정」 하나(방 = 카드 방) — KOS 웹 시술 현황/고객 화면 + 로컬 DB `visit_task`(is_room_assign · 열림) + `external_outbox`(`room_assign.auto_hold` 쓰기 2개 confirmed). **KOS 웹에서 그 방이 사용 중으로 보이는지**(사용자 핵심 증상) 스크린샷 |
| E2 | E1 뒤 40초 이상(3 회차) 기다림 | 그 「방 배정」 계속 열림 · 새로 하나 더 생기지 않음 |
| E3 | E1 방문을 DAY [귀가 대기] | 남은 「방 배정」 완료 → KOS 방 풀림(KOS 웹 · DB) · 다시 생기지 않음 |
| E4 | 다른 방문: 마지막 시술 [종료] 직후 바로 [귀가 대기] | 몇 초 ~ 10여 초 409 `conflict`(X29)인지 · 막힌 시간 · 화면 토스트 · 결국 귀가 대기 되는지 |
| E5 | KOS 웹에서 시술을 전부 완료(DAY 가 아니라 KOS 에서) | DAY 동기화 뒤 ⑦ 이 「방 배정」 만듦. **OQ-122**: KOS 가 단계를 스스로 귀가 대기로 바꾸는지 기록 |
| E6 | KOS 웹 [귀가 대기] → 모달 「아직 완료되지 않은 시술이 있습니다 · 방 배정/」 → [취소 후 단계 변경] | KOS 방 풀림 · DAY 귀가 대기 반영 · 틈에 「방 배정」이 한 번 더 생겼다가 완료됐는지(W4 · `auto_hold` op 수) |
| E7 | ⑦ 방배정이 있는 방문에서 KOS 웹으로 「방 배정」만 취소(귀가 대기 아님) | 다음 회차가 다시 만드는지 · 몇 번(W4 — 기록만) |
| E8 | ⑦ 방배정이 있는 방문에 시술 하나 추가(KOS 웹) | ⑦ 「방 배정」 완료 + 새 시술에 방 넣기(규칙 41 ⓐ) |
| E9 | 귀가 대기 방문의 방 | DAY 방 옮기기 목록 「배정됨」 · 예약 상세 관리실 「사용 중」에서 그 방이 빈 방으로 보임 |

방문이 모자라면 기존 데모 방문을 DAY/KOS 화면 조작으로 상태를 옮겨 쓴다(시술 대기로 넘기기 · 방 옮기기). **새 고객 · 예약을 KOS 에 만들기 전에 [질문].** 데모 데이터 규칙 = 「방 배정」 기타 작업 · 한국어 이름.

## 4. 먼저 읽을 곳

- 레포 `backend/tests/frontend/` · `.agents/skills/verify-day-web/features/procedure-board.md`(화면 조작 · 셀렉터) · 헤드리스 Playwright 는 워크트리 밖 scratchpad 에서.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 레포 파일 수정 금지 · 브리프가 e2e 테스트 파일을 맡기면 그것만) · 리포트 1개 · 스크린샷 폴더`

## 6. 구현 단계

1. 현재 데모 오늘 방문 상태 표(DB SELECT) → 시나리오별 쓸 방문 정하기.
2. E1 ~ E9 — 헤드리스(1440x900 · ko-KR) · 단계마다 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/qa-shots/` · DB 근거(쿼리 결과 요약).
3. 끝: 바꾼 상태 되돌릴 수 있는 만큼 · **KOS 웹 로그아웃 · DAY 로그아웃**(KOS 계정 동시 로그인 5대 한도).
4. 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/qa-1-report.md`: 판정표(PASS/FAIL/미확인) · 실측 · 스크린샷 · 되돌림 표 · 사용자에게 보여 줄 「KOS 방 사용 중」 장면.


## 7. 범위 제약 — 하지 말 것

- 레포 파일 수정 · 커밋 금지. 로컬 스택 · docker · 사용자 포트 프로세스 켜고 끄기 금지. DB 쓰기 금지.
- dev · prod 서버 · 실 명동점 테넌트 접속 금지. 값 · 토큰 · 비밀번호 · 실명(데모 이름 제외) 출력 금지.

## 8. 검증

```
시나리오별 PASS/FAIL 표 · 브라우저 실물 스크린샷 · FAIL 재현 절차 · 키/토큰/실명 0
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
  --subject "qa 완료: 로컬 e2e <판정>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_b54c6419-568c-4dd0-978d-7ba0c4ec0262 --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
