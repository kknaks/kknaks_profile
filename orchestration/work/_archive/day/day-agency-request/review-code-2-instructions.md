# [reviewer] 코드 검수 2 — 고침 6 ~ 8 (에이전시 시간 표 = 예약 현황 · 폼 셀렉터 day-combo)

코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-agency-request`(미커밋). 읽기 전용 · 수정 · 커밋 금지 · 사용자 포트(11040) · 스택 건드리지 마라.

사용자(11-29 화면 확인): 「왜 시간테이블이 우리 예약현황이랑 달라?」 → 「예약현황이랑 동일 해야지」 · 「시간대에 - 이거는 머야?」 · 성별 select 「이 셀렉터가 맞아?」 → 「응 수정해」.

정본: SPEC-008 개정 ① 고침 6 ~ 8(`/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec` `ef2233fd` · AG-F2 · AG-T2 · U-A7 · A4 · 케이스) · 코디 지시 `be-fix-4-instructions.md` · `be-fix-4-addendum.md` · `fix6-addendum-2.md` · `fe-fix-4-instructions.md` · BE 보고 `be-fix-4-report.md` (모두 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/`).

볼 것:
1. A4 가 예약 현황 함수(`row_starts` · `_seat_visits` · `gray_spans` · `opening_hours` · `slots`)를 **다시 짓지 않고** 불러 쓰는가 · 예약 현황 화면과 같은 날 · 같은 병원이면 줄 경계 · 회색이 같은가(시험으로 증명되는가) · 병원 2열 U-6 · 예약 현황 동작 회귀 0(`queries.reservations` 에서 뗀 함수 포함)
2. SPEC 고침 8 글 ↔ BE 동작 일치(times · 줄 늘림 · 구간)
3. 에이전시 폼: select 0개(grep) · day-combo 가 병원 예약 등록과 같은 부품 · 시각 = 그룹 times · 그룹 바꾸면 비움 · closed 칸 = 예약 현황 회색 클래스 · 못 누름 · `T.past`/`isPast` 잔재 · 새 화면 글자 0 · 손 CSS · 인라인 0
4. FE ↔ BE 계약(`startMin` · `closed` · `times`) 이름 · 모양 일치(FE 시험은 픽스처 — 실제 BE 응답 모양과 대조)
5. 전체 `scripts/check.sh` 는 코디가 돌린다 — 너는 관련 시험만.

리포트 = 같은 폴더 `review-code-2-report.md`(PASS/WARN/FAIL · 근거 줄).

완료 보고 — preamble 의 `worker_done` + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer 완료 — 코드 검수 2. 상세는 인박스." --enter
```
