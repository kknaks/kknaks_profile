# spec-re1 결과 보고 (planner) — 확정본 중복 제거 스펙 + Delivery CENTURION_DAY#370 재결속 v5

## 상태: done (승인 receipt 만들지 않음 · PR 머지 안 함 · 코드 레포 손대지 않음)

## 1. 스펙 고침 (mediness#993 브랜치 · 커밋 `08e3a6e7` push)
| SPEC | 개정 | 내용 |
|---|---|---|
| DAY-SPEC-013 | 고침 7 | D1 확정본 = 근무표 하나(확정 버전 없앰 · 근무표 구조 그대로) · 달 확정 = 근무표 행 있음(Lifecycle · 서버 검사 · OQ-SC-5) · D2 조회 칩 · `#V1` · 화면 구조 그림 = `확정` + 마지막 저장 시각(번호 없음) · D3 조회 [저장] = 바꾼 칸만 · 몸통 `{token, cells}` · 토큰 = 그 달 근무표 `max(created_at)` · 409 `schedule_stale`(§3 「확정 → staff_work_day」 2 · 3 · 경로 표) · D4 「12월 변환」 절 지움(제목 한 줄 남김) · 배포 메모 변환 줄 지움 · D5 구분 8 → 6(용어 · 근무 설정 · 잔디 칸 표 · category 표 · 서버 검사 · 시안과 다른 곳 · 셈 규칙) · D6 새 절 「근무표 이관 — migration 0052」(확정 버전 지움 · 「직접 입력」 → 「종일」 시각 그대로 · 빈 칸 → 「휴무」 `import` 행 · 구분 줄이기 · 멱등 · 경로 둘 · dev 실측 537 · 화면 안전망) · D7 빈 달 = 안내 문구 자리(OQ-SC-6) · 케이스 7줄 · 규칙 3 · 5 · 13 · DB 줄 · OQ-SC-23 |
| DAY-SPEC-000 | 개정 ㉙ | `schedule_version` = 팀 제출본만(`kind = confirm` 없음 · check · confirm 부분 유일 지움 · enum 값은 둠) · `schedule_month.status` 읽기 = 근무표 행 · `staff_work_day` = 확정본 그 자체 · 쓰기 = [확정] 행 없는 달 전체 / 조회 [저장] 바꾼 칸만 · `work_shift_group` 4값 · 기본 행 표 복지 반차 두 줄 뺌(기존 병원 행 = half_am/pm) · 12월 변환 말 걷어냄 |

- 개정 기록 = 블록 인용 맨 위 · 바뀐 줄 ~~옛~~ → 새 · frontmatter `sources` 첫 줄(contract-re1 · schema-min-1-report).
- lint `--strict` = **0 error**(경고 263 · 이번 변경 새 ERROR 없음).

## 2. 빈 달 안내 문구 (D7)
- **시안(`STAFF-SCHEDULE.md` · `pages/manage/schedule/*`) · 기존 스펙 · 지금 코드(js · 템플릿) 어디에도 문구 없음** → 지어 넣지 않음. SPEC-013 OQ-SC-6 = 「빈 회색 판 대신 안내 문구 자리 · 안내 문구 = 시안 · 이 SPEC 에 없음 → 비움(사용자 · 기획)」 · 케이스 줄 · Delivery review_surface 「시안에 없는 글자」에 넣음. **사용자가 문구를 정해야 함.**

## 3. 코디 확인 거리 (계약에 없던 것 — 스펙에 기본값으로 적음)
- **OQ-SC-23 뒤집힘**: 12월 변환이 하던 「대상 밖 직원(팀 없음 · 비활성) `import` 행 지움」이 없어짐 → 0052 는 빈 칸만 채우고 지우지 않음 · 조회 [저장]도 바꾼 칸만 → 그 행은 **남아 원내 현황 출근에 계속 보임**(조회 잔디에는 없음). 스펙 기본값 = 그대로 남김 · 사용자 확인으로 둠. 지워야 하면 0052 에 한 단계 더(계약 D6 에 없음).
- D6(b) 휴무 행 `source = import` — 계약 그대로 적음(`schedule` 아님).
- `schedule_version.kind` 칸 · enum `confirm` 값 = 남기고 check 로 막음(설계 보고 추천) · Delivery open_questions 에 「남김 vs 지움」 한 줄.

## 4. Delivery #370 재결속 v5
- Issue **CENTURION_DAY#370** OPEN · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- 같은 key `day/day-happycall-schedule` · **contract_version 4 → 5**(scope delta) · status `scope-delta-recorded` · `partial: true`(task projection 승인 전 막힘 — Issue 본체 정상)
- baseline = origin/main **`83d031838cc040ce78e445ad1a34f608d61070c6`**(실행 직전 fetch · 그대로)
- contract_digest `sha256:71fa3d84191ae7dd170ee88be0230fe1cbb1cd5366422b2091f064bb1e561972`
- **plan_digest `sha256:688e92ba963cae1ac8d97e27078d798ca01f61563ebbfed44784195ffd979d5c`** ← 새 승인 receipt 에 이 값(v4 승인 stale)
- next_action = `review-delivery-plan`(human_gate)
- json: `delivery/request-v5.json` · `plan-v5.json` · `apply-v5.json`(+ .err)

### 바꾼 줄 (request-v4 → v5)
| 자리 | 바꿈 |
|---|---|
| title | 「12월 변환」 → 「확정본 = 근무표」 |
| scope_delta | v5 — contract-re1 ①~⑦ |
| Target Delta [계약 원천] · Review Surface 첫 줄 | 08e3a6e7 · 013 고침 7 · 글자 맞춤 7170ce31 · 000 ㉙ · contract-re1 · schema-min-1-report · 코드 브랜치 re1 = origin/dev 50d6f0f1 · 다음 재결속 = contract_version 6 |
| P1 | group 4값(0052 옮김) · 기본 6 · 확정 버전 지움 · 0052 근무표 이관 |
| P2 | 조회 = 근무표 · `{at, token}` · 칩 번호 없음 · 안전망 · 저장 = 바꾼 칸만 · 확정 버전 없음 · 달 확정 = 근무표 행 |
| P3 | 「변환」 빠짐 · category 6 · 12월 변환 지움 · 데모 복반 note |
| P4 | 구분 6 · 칩 · token · 빈 달 안내 자리 |
| P10 | 제안 글자 → 최종 「~습니다」 글자 · 코드 이름(v4 보고 때 v5 로 미룬 것) |
| A1 · A2 · A4 · A7 · A9 | 0052 시험(경로 둘 · 멱등 · 537 수) · 바꾼 칸만 · 토큰 409 · 근무표만 있는 달 · category 6 · e2e 변환 → 0052 · 최종 글자 |
| non_goals · predeploy · rollback | 12월 변환 실행 → migration 0052 적용(사용자) · downgrade 가 되살리지 않는 것 |
| Review Surface 착수 기본값 · 시안에 없는 글자 | SC-23(남김) · SC-6(빈 달 문구) |
| execution | code_surface(0052 · C1 ~ C10 · 변환 지움) · phases S1 ~ S4 · dependencies[0] = contract_version 6 · verification · open_questions |

## 5. 문서 커밋 (mediness · PR #993 · push)
- `08e3a6e7` 스펙 고침 + log spec-change 행 · `92a5ed48` log wp-change 행(v5) → **PR #993 head = `92a5ed48164bc1c94408aa0a4567c2c049277e42`**

## 6. 재승인 명령 (코디 — receipt 는 planner 가 만들지 않음)
```sh
W=/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery
# plan-approval-receipt-v5.json — v4 receipt 와 같은 꼴, plan_digest 만 바꿈:
#   "plan_digest":"sha256:688e92ba963cae1ac8d97e27078d798ca01f61563ebbfed44784195ffd979d5c"
cd /Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec
uv run --project tools/harness mediness start-delivery --request $W/request-v5.json \
  --mediness-repo "$PWD" --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule \
  --github-repo MediSolveAIDev/CENTURION_DAY --apply --json \
  --plan-approval-receipt $W/plan-approval-receipt-v5.json > $W/apply-approved-v5.json
```

## 7. 다음
- 사용자 위임 재승인(위) → backend · frontend 구현(contract-re1) → mediness#993 머지 → 같은 key · **contract_version 6** · 새 main SHA 로 재결속(spec-baseline:ready).
- 사용자 확인 남음: 빈 달 안내 문구(OQ-SC-6) · OQ-SC-23(대상 밖 행 남김) · 기본 유형 다섯 범위 · SC-31 · OQ-HB-17 · OQ-R59.
