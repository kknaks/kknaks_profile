
# [reviewer] 에이전시 예약 요청 페이지 — BE WP-0 ~ 2 · FE WP-3 코드 검수(Delivery #304)

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**read-only.** 이 워크트리의 미커밋 변경(43 파일 · BE + FE)이 검수 대상 — 파일 수정 · stash · checkout · reset 금지. BE · FE 터미널이 같은 워크트리에 살아 있지만 쉬고 있다. **너는 앞 맥락이 없다.** 로컬 테스트는 돌려도 된다(로컬 compose DB · 사용자 포트 · 프로세스 금지 · 공유 STG/PROD 금지).

## 1. SSOT — 대조 기준

- **Delivery Issue #304** — `gh issue view 304 --repo MediSolveAIDev/CENTURION_DAY`(Target Delta · Acceptance · Non-Goals · Review Surface)
- SPEC-008 개정 ① `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md`(정본 · mediness#973 `881fb905`) · `spec-000-data-model.md` ⑤
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/delivery-1-report.md`(WP 표 · BE ↔ FE 계약) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/contract-note-1.md`(`sender`)
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-28-agency-request/agency-request-decisions.md` + `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/_RESUME.md` §2 2026-11-28
- 워커 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/be-1-report.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/be-probe-1-report.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/frontend-wp3-report.md`
- 시안 v6 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/design/20261127_에이전시요청_v6.html` · `agency-v6-*.png`
- 코드 레포 `AGENTS.md` · base `origin/dev` `7af15621`(`git diff` · `git status`)

**기대는 개념** — 해당 없음.

## 2. 배경

에이전시 웹(`/agency`)과 ext 「키 또는 토큰」 인증 · A1 ~ A7 · 한도 10000/500 · migration 0033. BE · FE 가 병렬로 같은 워크트리에서 만들었다. 다음 단계 = 코디 실물 e2e(KOS 데모 지점) → 사용자 화면 → code PR(dev).

## 3. 계약

해당 없음(검수).

## 4. 볼 것 (판정 축)

1. **링키 회귀 0**: 키 호출 E1 ~ E8 · 기존 ext 경로 응답 · 상태 · 오류가 그대로인가(바뀐 것 = 한도 10000 · 에이전시 스레드 안 봄 · 스웨거만). BE 보고 ③ 스웨거 `funnelId` 필수 → 선택 — **키 호출의 런타임 검사가 그대로 필수인지** 확인(문서만 바뀐 건지)
2. **에이전시 범위 구멍**: 토큰으로 남의 스레드 · 다른 병원 · 고객 정보 경로(`/customers/lookup` · `/reservations/board` 등) 접근 = 401/404 · Idempotency 재생 호출자 범위 · 토큰 폐기 · 만료 · 실패 잠금(비교 전 검사) · 비밀번호 해시
3. **정보 노출**: A3 판정(고객 정보 0) · A5 목록(Rule 10 ~ 12 · 결제 수단 · 할인 · 환불 줄 없음 · `coalesce(adjusted, price)` · 취소선 · 선불카드 충전 뺌) · A7(이메일 · 실명 · KOS id · 비활성 0) · E4/E5 `customerId` null · 로그 · 오류 메시지에 비밀번호 · 토큰
4. **SPEC 과 다른 곳**(워커 보고 미결): BE ① `beforeVisit` = reserved 로 좁힘 ② 기타 상품 넣음(SPEC Rule 12 vs 브리프) ④ allowed 밖 `day/public.py` · `test_alembic` ⑤ `ruff format` 이 FE 파일을 건드렸나 ⑥ `last_used_at` 미기록 · FE ① 화면 글자를 `routers/agency.py` TEXT 에 둠(screen_copy 검사 밖) ② 현황 주기 30초 ③ 오류 글 비움 — 각각 SPEC 근거로 판정 · 고칠지 제안
5. **BE ↔ FE 맞물림**: FE 가 부르는 경로 · 칸 이름 · 오류 코드가 BE 와 일치(`sender` 포함) · 401 처리 · 엑셀 받기
6. **migration 0033**: up/down · 유일키 · FK · 인덱스 · alembic head 이어짐(0032 → 0033)
7. **A4 집계 떼기**: 병원 예약 요청 창 숫자가 바뀌지 않았나(`queries/reservation_hours` 공용화 회귀)
8. **조용히 통과하는 자리**: 시험이 초록인데 실물에서 틀릴 곳(목 · 흉내 응답으로만 본 FE · 실제 KOS 수납 값 · 시간대) — **사용자가 실물에서 만날 자리** 목록
9. 테스트: `cd backend && uv run pytest -q` 관련 파일 + 회귀(ext 계약 · 예약 요청 · 화면) 1회

## 5. allowed_paths

- (read-only — 리포 파일 수정 · 생성 금지. 산출물은 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-code-1-report.md`)

## 6. 리포트

맨 위 판정(PASS / WARN / FAIL) · FAIL · WARN 표(번호 · 파일:줄 · 무엇이 · 근거 SPEC 절 · 고칠 방향 · BE/FE 누구 몫) · 워커 미결 처분 제안 표 · 「실물에서 만날 자리」 목록 · 돌린 테스트 수치.

## 7. 하지 말 것

- 파일 수정 · 커밋 · stash 금지 · 결정을 새로 만들지 마라(제안만) · 비밀값 · 실제 고객 정보를 리포트에 쓰지 마라.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · AQ#). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_b3798193-c9b6-477a-8f73-0afc0801d191 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: 에이전시 코드 검수 1" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer 완료 — 에이전시 코드 검수 1. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
