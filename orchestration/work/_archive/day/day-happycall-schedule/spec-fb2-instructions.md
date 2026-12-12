# [planner] 스펙 고침 — 사용자 피드백 2 (F1 ~ F6)

원천 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/user-feedback-2.md` · 계약 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/contract-fb2.md`(이미 사용자 확정 · 코드는 backend · frontend 가 동시에 짓는다). 같은 문서 워크트리.

- SPEC-013: 근무 설정 근무 유형 = CRUD(모달 없음 · 행 안 입력 · 구분 8 → group/kind · 뱃지 색 = group · 문구 `short_label` · 시각 combobox 30분 · 삭제 없음 · 비활성 = 등록 물감에서만 빠짐) · OQ-SC-9 닫힘(사용자 12-12) · 근무 설정 표 순서 · 모양(F5) · API 셋.
- SPEC-000(ERD): `work_shift_type.is_active` · `short_label` 칸 · 개정 번호 이어서.
- SPEC-011(원내 현황): 직원 사이드 = 팀 다섯 묶음 + 직급 뱃지(F2) · 탭 글자 「직원 현황 | 고객 현황」(F4) · 「고객」→「직원」 전환(F1 은 버그라 스펙 변경 없으면 생략).
- 예약 현황 스펙(사이드 탭이 적힌 SPEC — grep `원내 현황` 탭): 「공지 / 예약 | 고객 현황 | 직원 현황」(F4) · 직원 현황 = 원내 현황 부품 재사용.
- F3(토스트 맨 위)는 공통 UI 규칙 줄이 있으면 한 줄.
- 다른 기능 줄 건드리지 않음 · 개정 기록 · lint --strict 0 error · 이 브랜치 커밋 · push(PR 머지 금지).
- 끝나면 바로 이어서 **Delivery #370 scope delta**(Delivery 2 와 같은 절차 · contract_version 3 · 승인 receipt 는 만들지 마라 — 코디가 적용) · `delivery-3-report.md`.
- 완료 = §9 두 명령(subject 「planner 완료: 피드백 2 스펙 + Delivery 3」).
