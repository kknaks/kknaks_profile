# delivery-1 결과 보고 — SPEC 커밋 · draft PR · 큰 묶음 4개 Delivery Issue 발행

## 상태: done (사람 gate 대기 — 승인 receipt 미적용)

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#974**(draft · → main · 미머지) https://github.com/MediSolveAIDev/mediness/pull/974 |
| SPEC 커밋 | `0ed4866593dae2f47dcc7e13c70a242910c58e46` — SPEC 1 + 고침 1 ~ 4 |
| Delivery 발행 커밋 | `c3f971f4addd92b290ca4d306cda839f033c1e44` — 30-work Spec Coverage · log · 같은 PR |
| pre-commit | 두 커밋 모두 통과(`--no-verify` 안 씀) |
| request baseline | `b24430dd8e33d71bb679c70bec5b34fe22384615`(origin/main) — 아래 「막힌 것」 1 · 코디 답 a) |
| Delivery Issue | **CENTURION_DAY#306**(A 현황판) · **#307**(B 쓰기 흐름) · **#308**(C 상세 표시) · **#309**(D 문진 /q) |
| CLI 결과 | 넷 다 `status: created` · `spec_baseline_state: ready` · `execution_state: ready` · `next_action = review-delivery-plan`(human_gate) |
| Issue 라벨 | `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready` |
| lint | `--strict` 0 error · products/day 줄 0(두 커밋 다) |

**digest(v1 · L2)**

| Issue | digest |
|---|---|
| #306 | `sha256:b9c962f5a9176977498e81ab6c5f16f7aff9ef446ad0a6591d0e810a82bc0a80` |
| #307 | `sha256:5a8c48e6eb2d58867d3f896c5e72be50811f428e31e29c21c1fbf793466e3e23` |
| #308 | `sha256:216b389641775397dba978020eff00476f81d0d4b1231680104505455b395e98` |
| #309 | `sha256:f8be5b70b32fec8cf874f57e4a1967d1f059de82704fb6cd440b1709a0873039` |

json · 생성기 = `delivery/` 폴더
- 요청 · 결과: `{a-board,b-writes,c-detail,d-questionnaire}-{request,plan,apply}-v1.json` · `.err`
- 거절 기록: `a-board-plan-v1-specsha.json`(아래 「막힌 것」 1)
- 생성기: `gen.py`

## 막힌 것 · 처리

1. **baseline**: 지시대로 baseline = SPEC 커밋 `0ed48665` 로 `--plan` 했더니 CLI 가 거절했다.
   - 출력: exit 2 `{"error": "requested SPEC baseline is not the fetched latest origin/main revision", "status": "conflict"}`
   - 우회하지 않고 코디에게 ask 했다.
   - 코디 답 a): baseline = origin/main `b24430dd` + target_delta · review_surface 첫 줄에 계약 원천(PR #974 `0ed48665` · main 판 근거 아님 · 머지 뒤 v2 재결속). #300 ~ 302 와 같은 방식이다.
2. **pending 표시 아님**: CLI 가 `spec_baseline_state` 를 **ready** 로 정한다(main 판 target SPEC 이 stable 이라서).
   - request 에 pending 을 지정하는 칸이 없어 그대로 뒀다.
   - 계약 원천 줄로 「main 판은 근거 아님 · 머지 뒤 v2 재결속」을 밝혔다(앞 작업과 같음).
3. **승인 receipt 적용 안 함**(L2 · 사용자 몫) · Task projection 안 함.
4. `30-work.md` 의 「Delivery Issues (derived)」 표(도구 블록)는 손대지 않았다. Spec Coverage 행만 고쳤다.
5. log.md 「PR 전 · 코디가 PR」 → 「mediness #974」 바꾸기를 처음에 파일 전체에 돌려 옛 행 60개를 건드렸다.
   - 커밋 전에 `git checkout` 으로 되돌렸다.
   - 다시 할 때는 **이번 작업 2026-11-30 행 4개만** 바꿨다. 커밋된 diff = 5 줄.

## WP 표 (큰 묶음 4개 · 한 Issue 안에 BE · 웹 · 앱)

| WP | Issue | 피드백 # | SPEC 절 | 의존(실제 순서만) |
|---|---|---|---|---|
| A 현황판 | #306 | 1 · 2 | 006 개정 ⑰ · Rule 15 ⓐ ⓑ ⓒ ⓓ ⓔ ⓕ ⓗ ⓘ ⓙ · U-1 · U-3 ② · 003 2026-11-30 ① · 008 2026-11-30 보충 | 계약 겹침 없음 · `day.js` 같은 파일 = rebase |
| B 쓰기 흐름 | #307 | 3 · 8 · 10 · 11 · 18 | 007 고침 10 ③ ⑧ ⑩ ⑪ ⑱ · Rule 1 · 13 · U-1 · U-10 · 002 ㉝ · 「재전송 · 실패」 · 규칙 41 · 000 ⑥ ③ | **C 와 겹침**: ⑧ 일부 성공 화면이 C ⑮ 스냅샷(Rule 14)을 씀 → 그 화면 e2e 는 C 머지 뒤가 정확 · `reservation_care_writes.py:516` 함께 읽음 |
| C 상세 표시 | #308 | 6 · 7 · 9 · 13 · 14 · 15 · 16 · 17 | 007 고침 10 ⑥ ⑦ ⑨ ⑬ ⑭ ⑮ ⑯ ⑰ · U-3 · U-5 ~ U-7 · Rule 14 ~ 16 · 앱 JSON 짝 · 000 ⑥ ① ② · 003 | B 와 위 겹침 · D 와 같은 `answers` 꼴(계약 겹침 없음) |
| D 문진 /q | #309 | 4 · 5 · 19 | 007 고침 10 ④ ⑤ ⑲ · 「KOS 문진 읽기」 · 000 ⑥ ④ · 002 ㉝ ⑤ | 병렬 |

각 Issue 에 든 것: 범위(target_delta — 피드백 # · SPEC 절 인용) · BE ↔ 웹 · 앱 계약 · 완료 조건(acceptance) · non_goals · execution(code surface 파일:줄 — research-1 · phases · verification · rollback).

- 완료 조건: 로컬 KOS DEMO 실물 e2e 1회 · 건드린 테스트만 · 전체 스위트 반복 금지
- non_goals 공통: 12 없음 · 공개 KOS 호출 없음 · 문구 짓기 없음 · 배포 · 머지는 사람 gate

## BE ↔ 웹 · 앱 계약 (이름 고정)

- **A**:
  - 배치 값 `rows[] {start_min, end_min, lines}` · `cards[] {lane, line, start_min, end_min}`(앱 camelCase) · `time_gray_spans` · `open_min` — 이름 그대로 · 단위만 30분 · 기본 높이 70
  - 미리보기(새 예약 · 옮기기)만 화면이 Rule 15 ⓑ ⓒ ⓔ 로 셈
  - /agency A4 `rows[].startMin` · `[startMin, 다음 줄 startMin)`
- **B**:
  - 409 `reservation_overlap`(`POST /reservations` · `PUT /reservations/visits/{visit_id}/schedule`)
  - `last_error` = `HTTP 400 InvalidRequestException startDateTime:NotAvailable` 꼴
  - op 출처 `room_assign.auto_complete` · 동시 op = 오더 메모 · 방 배정 추가 · `보내는 중…`
- **C**:
  - `round{used, total, current}`(살아 있는 작업 행 `used` = null)
  - `previousVisits[]`.`receptionAt` · `procedureDoctors[]` · `skipped[]` · `paid` · `dischargeReason`
  - `health` = 시술 주의 뱃지 글자(값만) · `actions.passportScan` = 고객 단위
- **D**:
  - `GET /api/public/questionnaire` → `dialOptions[{code, label}]`
  - 400 `invalid_request` `field = phone.countryCode`
  - 메신저 답 `subText`

## migration

- 넷 다 없음(DAY-SPEC-000 개정 ⑥ = 칸 뜻만).
- 칸 · 인덱스가 필요해지면 멈추고 Issue 에 적어 사람이 확인한다(review_surface).

## 되돌리기

- A · B · D: Code PR revert — 칸 · 테이블 없음 · 새 JSON 칸은 하위 호환
- C: 앱이 새 `round` · `previousVisits[]` 칸을 읽으므로 서버 먼저 배포하거나, 앱이 두 꼴을 읽게 한다(rollback 줄에 적음)

## 남은 사람 gate

- L2 결과 계약 승인 4건 #306 ~ #309 — 사용자 · receipt 는 코디/사용자가 적용
- SPEC PR #974 머지(구현 끝난 뒤) → 같은 key · contract_version 2 · 새 main SHA 로 재결속
- 남은 OQ(확인 안 됨 · 구현 안 막음): OQ-D50 · D54 · D64
