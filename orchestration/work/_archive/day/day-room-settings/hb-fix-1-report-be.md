# hb-fix-1 backend — 원내 현황 실물 피드백(⑤ 직원 위치 값 + 화면이 쓸 값 둘)

- 워크트리 `day-room-settings` · HEAD `6db3e4c8` 위 미커밋 · 스택 안 건드림 · 화면 파일 안 만짐

## 상태: done

## 1. 수행 — `day/policies/hospital_board.py` · `day/dtos/hospital_board.py`
- **⑤ 위치** `StaffRowData.location: str | None`(새 칸) = 「한 사람 한 곳」 결과: 자리 비움 = None · 응대 중(상담 · 시술) = 그 방 이름 · 아니면 그 직무가 배치된 **직원 방**(활성 · 구역 순서 → 방 순서 첫 방) · 없으면 None(간호 · 피부관리 등). 호출 받은 원장 = 직원 방.
- **⑤ 「근무 중」 배지 없앰** — 상태가 없으면 `badges = ()`(빈 줄 · 높이는 화면이 유지). 기존 `room_title` 칸은 그대로 둠(화면이 `location` 으로 바꾸면 안 씀).
- **직원 방 칸 = 호출 받은 원장도 남음**(⑤ 「호출 받은 원장은 아직 방에 없으니 직원 방 위치」와 맞춤) — 전엔 호출 중이면 직원 방에서 뺐음. 자리 비움 · 상담 중 · 시술 중은 지금처럼 뺌.
- **① 직원 방 줄 `[직무] 이름`** 재료: `HospitalBoardData.staff_job_names: Mapping[StaffId, str]`(직원 → KOS 직무 이름).
- **⑥ 고객 블록 「수납 필요」** 재료: `CustomerBlockData.payment_due: bool`(판 카드와 같은 판정 `payment_required`).
- **④ 확인** — 「호출 중」 = `target_staff_id` 있는 열린 호출(수락 없음)만 · 전체 호출(대상 없음)은 직원 탭 · 방 칸 · 상세 어디에도 안 붙음(지금 그대로 · 붙은 직원은 호출을 안 봄).
- ③ · ⑥ 순서 · ① 화면 글자는 frontend 몫(서버 값은 위로 충분).

## 2. 검증
- `test_hospital_board_rules.py` 10 passed(고침 2 — 직원 방에 호출 받은 원장 남음 · 「근무 중」 없음 / 새 1 — 위치 = 응대 방 · 직원 방 · 없음 · 자리 비움 없음 · `staff_job_names` · `payment_due`) · `test_hospital_board_db.py` 통과 · mypy(`backend/day`) · ruff · format 통과.
- `web/test_hospital_board_screen.py` 2 실패 — 이 시험은 서비스를 가짜로 바꿔 정책을 안 거친다. 실패 단언(`day-hb-names` 이름만 · `room_title` 줄)은 frontend 가 지금 고치는 중인 템플릿 · 시험(미커밋 · 이번 피드백 ① ⑤)의 옛 기대값 — frontend 가 맞출 것. 그 시험의 가짜 데이터에도 `StaffBadgeData("working", …)` 가 남아 있어 새 정책 값(배지 없음)으로 바꿔야 함.

## 3. frontend 계약(바뀐 것만)
- `StaffRowData.location`(1줄 「이름 · 위치」 · None = 위치 비움) · `badges`(빈 tuple = 빈 2줄 · 「근무 중」 없음).
- `HospitalBoardData.staff_job_names[sid]` → 직원 방 줄 `[직무] 이름`.
- `CustomerBlockData.payment_due` → 블록 「수납 필요」.
