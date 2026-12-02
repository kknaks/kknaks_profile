
# [qa] dev 실물 — 원장 호출 수락 = 바로 시작 · 간호관리 담당자 순서(헤드리스 웹)

너는 **day `qa` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/qa/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

코드 워크트리는 읽기만 한다(다른 워커 없음).

## 1. SSOT — 먼저 읽을 것

- 계약 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/_RESUME.md` §2 결정 + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/be-1-report.md` + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/review-1-report.md`(「직원이 실물에서 만날 자리」 1~8).
- 대상 = **dev 서버 실물** `https://day-dev.medisolveai.com`(CENTURION_DAY `8f13d7ba` 배포됨 · 12-01 13:42). 로그인 = `~/.config/day/dev-login.local.json`(값 출력 금지). KOS = 데모 테넌트(dev 서버가 붙은 그대로).

**기대는 개념** — 해당 없음.

## 2. 배경

원장 호출 수락 = 바로 시작(묶음 호출이면 받은 시술 전부 진행중) · 간호관리 차트 담당자 순서가 dev 에 배포됐다. **헤드리스 브라우저로 dev 웹을 실제로 눌러** 자동 시작이 되는지 확인한다.

## 3. 계약(확인할 것)

| # | 시나리오 | 기대 |
|---|---|---|
| S1 | 데모 방문 하나에 시술 2개 이상을 한 호출로 원장 호출 → 웹에서 [수락](대리 수락 가능 — 지정 호출도 누구나 수락) | 그 호출의 시술 **전부 진행중**(줄 상태 · 시작 시각) · 방문 단계 「시술」 · 줄 원장 = 수락한 원장 |
| S2 | S1 직후 KOS 반영 | 몇 초 안에 KOS 고객 단계 PROCEDURE(dev 서버 판/동기화 뒤 화면으로 확인) · 다음 동기화 뒤에도 진행중 · 「시술」 유지(되돌아가지 않음) |
| S3 | 첫 줄 [시작 취소] | 반영 중엔 막힘(task_start_reflecting) → 반영 뒤 취소하면 「수락」 상태 · 다시 [시작] 가능 |
| S4 | 이미 진행중 시술이 있는 방문에서 호출 → 수락 | 새로 받은 줄만 진행중 · 방문 단계 그대로 |
| S5 | 간호관리 차트 담당자 목록 | 간호사 로그인 = 간호 → 관리 → 그 외 · 관리팀 로그인 = 관리 → 간호 → 그 외(로그인 계정이 하나뿐이면 그 계정 경우만 · 나머지는 「계정 없음 · 미확인」) |
| S6 | KOS 에서 원장이 수락하는 경로(`task.auto_start`) | KOS 웹 데모 계정이 `~/.config/day/` 에 **있을 때만** 시도. 없으면 「미확인 — 사용자 수동 확인 필요」로 두고 DAY 쪽에서 볼 지표(줄 진행중 · 방문 시술)를 적어 둔다 |
| S7 | 원장 호출 푸시 [수락] 버튼 없음 | 실기기 불가 → dev push_log 최근 원장 호출 행 category = NULL 인지 **읽기 전용**으로 확인 가능하면 확인(dev api 컨테이너 · SELECT 만) · 아니면 미확인 |

## 4. 먼저 읽을 곳

- 레포 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-accept-autostart` 의 `backend/tests/frontend/` · `scripts/` 에 있는 기존 헤드리스(Playwright 등) 쓰는 법 · README 의 e2e 절. 없으면 Playwright 를 이 워크트리 밖 임시 폴더에서 쓴다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 레포 파일 수정 금지 · 브리프가 e2e 테스트 파일을 맡기면 그것만) · 리포트 1개 · 스크린샷 폴더`

## 6. 단계

1. dev 데모 데이터에서 시술 2개 이상 · 대기 중인 방문을 고른다. 없으면 기존 데모 시드 규칙(「방 배정」 기타 작업 · 한국어 이름 · 시술 4개 이상)으로 만든 방문을 쓰되, **새 고객 · 예약을 KOS 에 만들기 전에 [질문]**.
2. S1 ~ S7 을 브라우저로(헤드리스 · 화면 크기 1440x900) — 단계마다 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-accept-autostart/qa-shots/`.
3. 끝나면 테스트로 바꾼 상태를 되돌릴 수 있는 만큼 되돌리고(시작 취소 등) 되돌린 것 · 못 되돌린 것을 표로.

## 7. 범위 제약

- dev 만. **prod 접속 금지.** 코드 · 레포 파일 수정 금지(e2e 스크립트는 워크트리 밖 임시 폴더). 사용자 포트 · 실행 중 프로세스 · 기기 무접촉.
- DB 는 읽기만. 값 · 토큰 · 비밀번호 · 실명(데모 이름 제외) 출력 금지.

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
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "qa 완료: dev 실물 S1~S7 판정" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
