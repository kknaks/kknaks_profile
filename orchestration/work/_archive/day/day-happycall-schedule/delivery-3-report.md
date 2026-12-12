# delivery-3 결과 보고 (planner) — 사용자 피드백 2 스펙 + Delivery CENTURION_DAY#370 재결속 v3

## 상태: done (승인 receipt 만들지 않음 · PR 머지 안 함 · 코드 수정 0)

## 1. 스펙 고침 (mediness#993 브랜치 · 커밋 `b393d49d` push)
| SPEC | 개정 | 내용 |
|---|---|---|
| DAY-SPEC-013 | 고침 5 | 근무 설정 근무 유형 등록 · 수정 · 사용 여부(행 안 입력 · 모달 없음 · 한 번에 한 행 · [취소] [저장]) · 구분 8 → (group, kind) 표 · 뱃지 색 = 구분(고칠 수 없음) · 문구 `short_label` · 시각 = DAY combobox 30분 24시 · 쉼 3종 = 시각 NULL · 이름 빔 · 같은 이름 [저장] 꺼짐 · 사용 여부 = 바로 저장 · 비활성 = 물감에서만 빠짐(규칙 12 — 칸 저장 검사는 `is_active` 안 봄) · 삭제 없음 · 표 모양 F5(시각 글자 · 머리 옅은 회색 · 줄 48 · 같이 볼 팀 머리 왼쪽 · 처음 순서 휴무 · 대체 휴무 · 휴가) · 화면 경로 API 셋 · 서버 검사 · 케이스 7줄 · OQ-SC-9 · 10 · 24 닫힘 · SC-11 다시 열림(「종일」 이름 고치기 가능해짐) · 새 SC-31(팝오버도 사용 중만 — 기본값) · 1차 범위 · 용어 · 시안과 다른 곳 |
| DAY-SPEC-000 | 개정 ㉗ | `work_shift_type.is_active`(기본 true) · `short_label`(NULL = 이름) — 0050 에 더함 · 기본 행 표에 `short_label` 처음 값 열 · 처음 `sort_order` 대체 휴무 8 · 휴가 9 |
| DAY-SPEC-011 | 고침 8 | 사이드 탭 「직원 현황 · 고객 현황」 · 직원 현황 묶음 = 팀 다섯 원장 · 상담실장 · 코디 · 간호 · 관리 · 묶음 안 직급 → 이름 · 1줄 이름 옆 직급 뱃지(013 상세 규칙 · `day-badge --solid --gray`) · 직원 탭 절 = 두 화면 정본 · OQ-HB-3 닫음 · 새 OQ-HB-17(팀 없는 직원 — 계약대로 맨 끝 묶음 없이 · backend 리포트) · 시안과 다른 곳 · 케이스 |
| DAY-SPEC-006 | 개정 ㉔ | 오른쪽 탭 「공지 / 예약 · 고객 현황 · 직원 현황」(기본 공지 / 예약) · 직원 현황 = 011 직원 탭 같은 부품 · 오늘 기준 · 새 OQ-R59(자리 비움 버튼 · 갱신 — 기본값 그대로 쓰고 사용자 확인) · 케이스 |
| DAY-SPEC-008 | 그 줄 | 예약 요청 칸 숨김 탭 이름 |
| DAY-SPEC-002 | 개정 ㊼ | U-14 「토스트 층」 아래 웹 공통 한 줄 — 토스트는 늘 모든 모달 · 덮개 위(F3) |

- F1(탭 전환 안 열림) = 버그라 스펙 변경 없음(지시대로 생략) · Delivery A8 · WP-F 에만 시험으로 넣음.
- 계약에 없는 것: 이름 빔 상태 코드(계약 숫자 없음 → 「backend 기존 꼴」로 둠) · 저장 결과 · 409 글자(와이어도 없음 → 비움 OQ-SC-17).
- 글자 차이 주의: 스케줄 팀 글자 = 「실장」(013) · 원내 현황 묶음 글자 = 「상담실장」(계약 F2 「이것 그대로」) — 둘 다 계약대로 둠.
- 색 주의: 사용자 F6 「오후 반차 주황」 · 013 잔디 칸 표 = `--ms-yellow`(노랑) — 색 정의는 바꾸지 않고 「색 = 잔디 칸 표의 묶음 색」만 적음(frontend 확인).

## 2. Delivery #370 재결속 v3
- Issue **CENTURION_DAY#370** OPEN · 라벨 `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`(v2 승인 뒤 approved → 다시 review)
- 같은 key `day/day-happycall-schedule` · **contract_version 2 → 3**(scope delta) · status `scope-delta-recorded` · `partial: true`(task projection 승인 전 막힘 — Issue 본체 정상)
- baseline = origin/main **`83d031838cc040ce78e445ad1a34f608d61070c6`**(실행 직전 fetch · 그대로)
- contract_digest `sha256:0060742bf81712e88a79fba94f973eba857192225f046568ef510b5e37fce16d`
- **plan_digest `sha256:bc69e6b8e617200b6d2111153491ca6b98f32081ab94f8d8139d2791d988e3c3`** ← 새 승인 receipt 에 이 값(v2 승인 stale)
- next_action = `review-delivery-plan`(human_gate)
- json: `delivery/request-v3.json` · `plan-v3.json` · `apply-v3.json`(+ .err)

### 바꾼 줄 (request-v2 → v3)
| 자리 | 바꿈 |
|---|---|
| scope_delta | v3 — 피드백 2 ①~⑤ |
| target_specs | + DAY-SPEC-008 |
| Target Delta [계약 원천] · Review Surface 첫 줄 | b393d49d · 013 고침 5 · 000 ㉗ · 011 고침 8 · 006 ㉔ · 008 · 002 ㊼ · 다음 재결속 = contract_version 4 · 결정 원천 + user-feedback-2 · contract-fb2 |
| P1 | + is_active · short_label(0050) · 처음 순서 |
| P3 | + 근무 유형 API 셋 · 검사 · 템플릿 short/grp 표 지움 |
| P4 | + 물감 사용 중만 · 칸 글자 short_label · 근무 설정 행 안 CRUD · 표 모양 |
| 새 P9 | 원내 현황 · 예약 현황 사이드 탭 · 직원 현황 팀 묶음 + 뱃지 · 부품 재사용 · F1 · 토스트 |
| A1 · A2 · A4 | + 칸 처음 값 · 근무 유형 API 시험 · 근무 설정 e2e · F5 시안 대조 |
| 새 A8 | 탭 글자 · 탭 전환(두 화면) · 묶음 · 뱃지 · 토스트 덮개 위 |
| non_goals | 「근무 유형 이름 · 묶음 · 추가 · 삭제」 → 「삭제(비활성만)」 |
| Review Surface 착수 기본값 | SC-9 닫힘 · SC-11 · SC-31 · OQ-HB-17 · OQ-R59 더함 |
| execution | code_surface(근무 설정 · 사이드 · z-index) · WP-S3 · S4 · 새 WP-F · dependencies[0] = contract_version 4 · open_questions |

## 3. 문서 커밋 (mediness · PR #993 · push)
- `b393d49d` 스펙 고침 + log spec-change 행 · `4afcffc5` log wp-change 행(v3) · `94e878dc` log 표 칸 안 `|` 고침 → **PR #993 head = `94e878dc955db0b7a1f4fd9669dc1390c0f088d2`**
- lint --strict = 0 error(경고 263 · 이번 변경 새 ERROR 없음)

## 4. 재승인 명령 (코디 — receipt 는 planner 가 만들지 않음)
```sh
W=/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/delivery
# plan-approval-receipt-v3.json — v2 receipt 와 같은 꼴, plan_digest 만 바꿈:
#   "plan_digest":"sha256:bc69e6b8e617200b6d2111153491ca6b98f32081ab94f8d8139d2791d988e3c3"
cd /Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec
uv run --project tools/harness mediness start-delivery --request $W/request-v3.json \
  --mediness-repo "$PWD" --code-repo /Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule \
  --github-repo MediSolveAIDev/CENTURION_DAY --apply --json \
  --plan-approval-receipt $W/plan-approval-receipt-v3.json > $W/apply-approved-v3.json
```

## 5. 다음
- 사용자 위임 재승인(위) → backend · frontend 구현(계약 contract-fb2) → mediness#993 머지 → 같은 key · **contract_version 4** · 새 main SHA 로 재결속(spec-baseline:ready).
- 사용자 확인 남음: OQ-SC-11(「종일」 찾기 기준) · SC-31 · OQ-HB-17(backend 리포트) · OQ-R59.
