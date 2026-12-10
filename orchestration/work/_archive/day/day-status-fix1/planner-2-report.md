# planner-2 결과 보고 — SPEC 개정 2(C 근무표 · 원내 현황 출근) · Delivery C

## 상태: done

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#987**(draft · → main · 미머지) · head `40a7087e` |
| SPEC 개정 커밋 | `32b51755` — DAY-SPEC-000 개정 ⑳ · DAY-SPEC-011 고침 6 · 20-spec · log |
| Delivery 발행 커밋 | `40a7087e` — 30-work Spec Coverage 000 · 011 행에 #355 · log 한 줄 |
| pre-commit · lint `--strict` | 통과 · 0 error(263 warning = 타 제품 기존 · products/day 0) |
| Delivery Issue | **CENTURION_DAY#355**(C) · L3 · `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:pending` · next = `prepare-spec-baseline` |
| request baseline | origin/main `667bc49525fb85f9900e09c9f36c2effc243b5ce` · 계약 원천 = #987 `32b51755`(미머지 · 머지 뒤 같은 key · v2 재결속) |
| digest(v1) · receipt | `sha256:7082a5bdf91119dbff0199c31f1226a9ab26f83b97def8f51cc10d1ffcb68e8a` · `{"decision":"approved","reviewer_type":"human","reviewer":"kknaksss","plan_digest":…}`(사용자 위임) |
| json | `delivery/gen_c.py`(인자 main SHA · SPEC SHA · 버전) · `c-staff-roster-{request,plan,apply}-v1.json` · `-approval-v1.json` · `-apply-v1-approved.json` · `.err` 전부 빈 파일 |
| 코드 | 수정 없음 · 실명 · 계정 id 0(diff 24자 hex 0) |

## 대조표 (범위 표 C ↔ SPEC 자리)

| # | SPEC 자리 |
|---|---|
| C1 `work_shift_type` | 000 §3 04 새 절 — 칸 · `group` PG enum(`work` · `half` · `welfare_half` · `off`) · 시각 NULL(병원 현지 시계) · `sort_order` · live_unique(hospital, name) · 기본 행 9 표(종일 · 직접 입력 · 오전/오후 반차 · 오전/오후 복지 반차 · 휴무 · 휴가 · 대체 휴무) |
| C2 `staff_work_day` | 000 §3 04 새 절 — 칸 · `kind` PG enum 4 · `shift_type_id` FK NULL · 이름 · 시각 스냅샷 · `original_work_date` · `note` · `source` PG enum(`import` · `manual`) · live_unique(hospital, staff, date) · kind ↔ 묶음 대응 · migration **0046**(down 0045 · 드롭) |
| C3 넣기 명령 | 000 §3 04 「근무표 넣기 명령」 — 명령 꼴 · 파일 꼴(두 원천 최상위 키 합침 · 키 이름 그대로) · 계정 연결 = `external_ref` staff 역방향(`account.id` = get-accounts `data[].id` · `userId` 아님) · note 변환 표 · `memo` 버림 · 파일 하나 = transaction · 그 달 import 만 교체 · manual 그대로 · 못 찾은 직원 / 표 밖 note → 안 씀 · 종료 2 · dry-run 수만 · 종료 0/1/2 · §2.2.0 DAY 전용 쓰기 · §2.2.7 범위 밖 한 줄 |
| C4 규칙 6 | 011 Rule 6(취소선 + 새 문장) · Rule 5 · 1차 범위 표 · 직원 방 칸 · 직원 탭 줄 · 시안과 다른 곳 · 데이터 · DB · 케이스 7줄(근무표 있음 · 없음 · 반차 · 짝 계정 D2 · 근무표 밖 직원이 붙음 D11 · 근무표 밖 자리 비움 · 내일만 있음) |
| C5 데모 근무표 | 000 「데모 근무표」 절(`scripts/seed_demo_roster.py` · 가짜 표기 이름 · 실 12월 비율 · 씨앗 고정 · 출력 커밋 안 함) · 011 배포 메모 |
| 개정 ⑩ 뒤집음 | 000 머리 개정 ⑩ 줄 취소선 + 근거 · §1 표 4행 |
| D1 · D10 | 000 OQ-00-12(매핑 30행 정본) · OQ-00-11 · 011 OQ-HB-16(월 확정) |

## 새 OQ (모두 기본값 있음 · 비차단)

- OQ-00-9 기본 행 시각 · migration 뒤 새 병원 — 기본값: 넣기 명령 · 다음 화면이 없으면 먼저 넣음
- OQ-00-10 교체 범위 — 그 달 전체(D6)
- OQ-00-11 월 확정 — 이번엔 없음
- OQ-00-12 명동점 매핑 30행 정본 · prod dry-run 못 찾은 직원 수로 확인
- OQ-HB-16 원내 현황이 확정한 달만 읽을지 — 이번엔 넣으면 바로 읽음

## 알아 둘 것

1. 파일 꼴은 내가 정했다(이름 제안): `--file` 하나라서 근무표 JSON과 매핑 JSON의 최상위 키를 합친 한 파일로 정했다. 키가 겹치지 않고(`branch` · `month` 만 같은 값) 원천 키 이름을 그대로 쓴다.
2. 변환 표 밖 note가 있으면 「확인 필요」로 보고 종료 2로 끝난다(11월 꼴이 이 경우다). 같은 칸에 `manual` 행이 있으면 건너뛴다. 둘 다 D6과 「manual 그대로」에서 바로 나오는 규칙이다.
3. 위험도 L3은 내 판단이다(repo 규칙상 migration · prod 데이터 쓰기 명령). baseline은 SPEC-011이 main에서 draft라 CLI가 pending으로 판정했다.
4. C는 B(#353)와 `policies/hospital_board.py` · `test_hospital_board_rules.py` 같은 파일을 건드린다(다른 함수). B를 먼저 머지한 뒤 rebase하길 권한다(Issue dependencies에 적음).
5. 완료 조건(Issue A4): 로컬 migration up/down · 데모 JSON 생성 → dry-run → 실행 → 다시 돌리기 같은 결과 · 가짜 이름 한 줄 사본 → 종료 2 · DB 변화 0 · 원내 현황 날짜별 명단 캡처.
