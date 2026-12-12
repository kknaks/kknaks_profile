# delivery-4 결과 보고 (planner) — 사용자 결정 3 스펙 + Delivery CENTURION_DAY#370 재결속 v4

## 상태: done (승인 receipt 만들지 않음 · PR 머지 안 함 · 코드 수정 0)

## 1. 스펙 고침 (mediness#993 브랜치 · 커밋 `6ac28367` push)
| SPEC | 개정 | 내용 |
|---|---|---|
| DAY-SPEC-013 | 고침 6 | 용어 「기본 유형」 · 근무 설정 기본 유형 행(`is_default` — 종일 · 오전 반차 · 오후 반차 · 휴가 · 휴무) [수정] = 이름 · 구분 글자 그대로 · 시각 · 문구만 입력 · 사용 여부 스위치 켜진 채 disabled · 시작 < 끝(야간 없음) · 빈 칸 → 「종일」 = 기본 ∧ 구분 출근 · 12월 변환 「휴무」 · 「종일」 = 기본 + 구분 · 새 규칙 13 · **OQ-SC-11 닫힘** · 서버 검사 표(이름 빔 422 · 같은 이름 409 `schedule_shift_type_name_taken` · 시작 ≥ 끝 422 · 기본 유형 잠금 422 새 코드 · 비활성 새 칸 422 `schedule_shift_type_inactive`) · 토스트 글자 표(코드별) · 규칙 12 를 지금 코드에 맞춤(이미 칠한 칸 통과 · 새 칸만 422) · 케이스 6줄 · OQ-SC-9 · 17 보강 · DB 줄 |
| DAY-SPEC-014 | 고침 4 | 해피콜/리마인드 같은 이름 = 409(같은 병원 살아 있는 종류 · 앞뒤 공백 뗌 · 구분 무관 · 자기 자신 · 지운 종류 이름 = 됨 · 새 코드) · 모달 안 닫힘 · 토스트 · 케이스 2줄 · **OQ-HC-11 같은 이름 부분 닫힘** · OQ-HC-22 같은 이름 글자 |
| DAY-SPEC-000 | 개정 ㉘ | `is_default` 뜻 = 기본 근무 유형(이름 · group · kind · is_active 잠금 · 종일/휴무 찾기) · 처음 값 다섯 true(0050 에 더함) · `happycall_type.name` 같은 이름 없음(쓰기가 지킴 — 유일 인덱스 여부 WORK) |
| DAY-SPEC-002 | 개정 ㊽ | §3 「오류 · 실패 토스트 글자」 표 끝 한 줄 — 스케줄 · 근무 설정 · 해피콜 설정 코드도 코드마다 한 줄(공용 `invalid_request` 아님) · 글자 정본 = 013 · 014 |

- D2(야간 없음) = 할 일 없음 · 013 에 「시작 < 끝」 한 줄만 적음(be-fix-9 가 이미 시작 ≥ 끝 422).
- **토스트 글자 = 계약 제안 글자 그대로**(「같은 이름의 근무 유형이 있어요」 · 「사용하지 않는 근무 유형이에요」 · 「기본 근무 유형은 바꿀 수 없어요」 · 「같은 이름의 해피콜/리마인드가 있어요」) — 스펙에 「최종 = backend 고침 12 리포트」로 표시. `be-fix-12-report.md` 가 아직 없음. **말투 주의**: 기존 `board_messages.MESSAGES` 는 전부 「~습니다」체(예 「요청이 올바르지 않습니다」 · 「원장을 변경할 수 없습니다.」) — 「~어요」 제안과 다름. backend 가 기존 쪽(「~습니다」)으로 맞추면 스펙 글자 4줄(013 §3 표 · 케이스 · 014 모달 · 케이스 · OQ-HC-22)을 그 글자로 고쳐야 함(코디가 지시하면 한 커밋 — 또는 spec-sync 때).
- 새 오류 코드 이름 2개(기본 유형 잠금 · 해피콜 같은 이름) = 스펙에 「이름 = backend 고침 12」로 둠(짓지 않음).
- **규칙 12 정합**: 고침 5 의 「검사가 `is_active` 를 안 봄」은 be-fix-9 코드(새로 칠한 칸만 422)와 달랐음 — 계약 D3 가 그 토스트를 전제해 코드 쪽으로 맞춤(이미 칠한 칸 · 병합 · 확정은 그대로).
- 기본 유형 다섯 범위 = 코디 해석(계약 D1) — 사용자 확인 남음.

## 2. Delivery #370 재결속 v4
- Issue **CENTURION_DAY#370** OPEN · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- 같은 key `day/day-happycall-schedule` · **contract_version 3 → 4**(scope delta) · status `scope-delta-recorded` · `partial: true`(task projection 승인 전 막힘 — Issue 본체 정상)
- baseline = origin/main **`83d031838cc040ce78e445ad1a34f608d61070c6`**(실행 직전 fetch · 그대로)
- contract_digest `sha256:ee4e995a68156b57453dbf27efd95025da9d58e7b9ae276f86b9d736a4515a87`
- **plan_digest `sha256:c70faa4ba9beb06a3314fa3a90102500cf7bc2df3bcdbea5d460252be180ae3b`** ← 새 승인 receipt 에 이 값(v3 승인 stale)
- next_action = `review-delivery-plan`(human_gate)
- json: `delivery/request-v4.json` · `plan-v4.json` · `apply-v4.json`(+ .err)

### 바꾼 줄 (request-v3 → v4)
| 자리 | 바꿈 |
|---|---|
| scope_delta | v4 — 결정 3 ①~⑤ |
| Target Delta [계약 원천] · Review Surface 첫 줄 | 6ac28367 · 013 고침 6 · 014 고침 4 · 000 ㉘ · 002 ㊽ · contract-fb3 · 다음 재결속 = contract_version 5 |
| P1 | + is_default 처음 값 다섯 |
| P2 | + 종일 찾기 = is_default ∧ group work · 비활성 새 칸 422 |
| P3 | + 같은 이름 코드 · 이름 빔 · 시작 ≥ 끝 422 · 기본 유형 잠금 422 · 변환 휴무/종일 = 기본 + 구분 |
| P4 | + 기본 유형 행 잠금 화면 · 서버 토스트 조각 |
| P5 | + 해피콜 같은 이름 409 · 모달 유지 |
| 새 P10 | 오류 코드별 토스트 글자 · error_codes 영수증 |
| A1 · A2 · A4 · A5 | + is_default 다섯 · 잠금 422 · 종일 찾기 · 비활성 새 칸 422 · grep 목록 · 화면 잠금 · 해피콜 409 |
| 새 A9 | 코드별 토스트 · 해피콜 같은 이름 · 영수증 in sync |
| non_goals | + 기본 유형 고치기 · 야간 근무 |
| Review Surface 착수 기본값 · 시안에 없는 글자 | SC-11 닫힘 · 기본 다섯 범위(사용자 확인) · 실패 토스트 = 코드별 |
| execution | code_surface 결정 3 줄 · WP-S3 · S4 · H1 · 새 WP-D3 · dependencies[0] = contract_version 5 · open_questions |

## 3. 문서 커밋 (mediness · PR #993 · push)
- `6ac28367` 스펙 고침 + log spec-change 행 · `b3830951` log wp-change 행(v4) → **PR #993 head = `b383095193e11e1a153ab9c0486705c711872750`**
- lint --strict = 0 error(경고 263 · 이번 변경 새 ERROR 없음)

## 4. 재승인 명령 (코디 — receipt 는 planner 가 만들지 않음)
```sh
W=/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery
# plan-approval-receipt-v4.json — v3 receipt 와 같은 꼴, plan_digest 만 바꿈:
#   "plan_digest":"sha256:c70faa4ba9beb06a3314fa3a90102500cf7bc2df3bcdbea5d460252be180ae3b"
cd /Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec
uv run --project tools/harness mediness start-delivery --request $W/request-v4.json \
  --mediness-repo "$PWD" --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule \
  --github-repo MediSolveAIDev/CENTURION_DAY --apply --json \
  --plan-approval-receipt $W/plan-approval-receipt-v4.json > $W/apply-approved-v4.json
```

## 5. 다음
- be-fix-12 리포트 → 최종 토스트 글자 · 새 코드 이름이 스펙과 다르면 맞춤(planner 한 커밋 또는 spec-sync).
- 사용자 위임 재승인(위) → mediness#993 머지 → 같은 key · **contract_version 5** · 새 main SHA 로 재결속(spec-baseline:ready).
- 사용자 확인 남음: 기본 유형 다섯 범위(D1 코디 해석) · SC-31 · OQ-HB-17 · OQ-R59.
