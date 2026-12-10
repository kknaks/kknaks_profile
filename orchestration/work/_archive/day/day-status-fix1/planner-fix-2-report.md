# planner-fix-2 결과 보고 — 개정 2 검수 고침(review-doc-2 W1 ~ W4) · Delivery #355 v2

## 상태: done

| 항목 | 값 |
|---|---|
| SPEC PR | mediness#987(draft · 미머지) · head `f27f4372` |
| 고침 커밋 | `742fcc31` — W1 ~ W4(SPEC-000 개정 ⑳ 고침 1 · 20-spec · erd · log) |
| Delivery 갱신 커밋 | `f27f4372` — 30-work 000 · 011 행 #355 contract v2 · log |
| lint `--strict` | 0 error(products/day 0) · pre-commit 통과 |
| Issue | CENTURION_DAY#355 — **contract v2**(같은 key · Scope Delta 기록 `scope-delta-recorded`) → 새 digest `sha256:62b86c424dfba7490f6094b167c7976f8583a57227357af334bb41fae561b29e` → receipt(reviewer kknaksss · 사용자 위임) 적용 → `plan-approved` · 라벨 `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:pending` · next `prepare-spec-baseline` |
| json | `delivery/c-staff-roster-{request,plan,apply}-v2.json` · `-approval-v2.json` · `-apply-v2-approved.json` · `.err` 빈 파일 · 생성기 `gen_c.py`(VER=v2 → contract_version 2 + scope_delta) |

## 고친 곳

| # | 자리 |
|---|---|
| W1 | SPEC-000 `work_shift_type` 칸 표 += `aliases`(text[] · ✓ · 기본 `'{}'` · 같은 병원 이름 · 표기 겹침 금지 = 다음 화면 쓰기 규칙 · 이번엔 기본 행만) · `is_default`(bool · ✓ · 기본 false) · 기본 행 표에 처음 표기 열(오전 반차 「오전반차 · 오전반」 · 오후 반차 「오후반차 · 오후반」 · 오전 복지 반차 「오전복반」 · 오후 복지 반차 「오후복반」 · 대체 휴무 「대휴」 · 나머지 빈 목록) · is_default 전부 false · 머리 문장(`:1241`)과 OQ-00-11을 사실대로 고침 · **note 변환 = 그 병원 유형의 이름 또는 표기와 글자가 같은 유형**(앞뒤 빈칸만 뗌 · 변환 표 결과와 같음 · `off` 묶음 표기(예 「대휴」) = 확인 필요 — 파일에 있는 사람은 work 만) · 개정 ⑳ 머리 줄에 「고침 1」 |
| W2 | `20-spec.md` 원내 현황 줄 「출근 = ~~전원~~ 그날 근무표 · 없으면 전원(011 고침 6)」 |
| W3 | 변환 밖 note = 종료 2 · `manual` 칸 건너뜀 = 받아들임(표 줄에 「검수 2 W3 코디 받아들임」) · 시각 꼴 = 「H시[M분]~H시[M분]」(분 있어도 없어도 · 예 두 개) |
| W4 | `40-architecture/erd.md` 관계 셋(staff → staff_work_day · work_shift_type → staff_work_day · hospital → work_shift_type) · 04 표 목록 두 행 |
| Issue 덤 | 리뷰 권고대로 A3에 「내일 근무표만 있음 = 오늘 전원(병원 현지 `work_date`)」 갈래 추가 · A1 · A2에 표기 · is_default · 시각 꼴 확인 추가 |

## 알아 둘 것

- 같은 key로 계약을 바꾸려면 CLI가 Scope Delta를 요구한다(`contract_version` 정확히 +1). request에 `scope_delta` 문장을 넣어 v2로 갱신했다. 이전 v1 승인은 stale이고, 새 digest에 새 receipt를 적용했다.
- 참고 R1(`group` = PG 예약어 · 날 SQL INSERT 때 따옴표)은 SPEC에 넣지 않았다 — 구현 주의라서 코디가 코드 브리프에 전하면 된다.
