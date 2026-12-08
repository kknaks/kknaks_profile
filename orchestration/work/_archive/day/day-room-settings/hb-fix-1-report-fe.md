# 원내 현황 실물 피드백 6건 — frontend 결과 보고

## 상태: done (스택 안 건드림 · backend 파일 안 고침 · 커밋 없음 — 코디) · 라우터 · 템플릿이 바뀌어 11240 반영엔 재시작 필요

## 수행
| # | 화면 | 파일 |
|---|---|---|
| 1 · 2 | 직원 방 칸 줄 = **`[직무] 이름`**(직무 = 서버 `HospitalBoardData.staff_job_names` · 공용 직무 배지) | `partials/hospital_board_plan.html` · `styles/app.css`(`.day-hb-names > p` 가로 배치) |
| 3 | **방 칸 어디를 눌러도 상세 탭** — 요청 속성을 이름 단추에서 칸(`day-card`)으로 옮김 · 이름 단추는 그 안(키보드 · 누름이 칸으로 올라감 · 요청 한 번) · 열 수 있는 방만(혼합 · 타입 없음 ∧ 고객 있음) · 빈 관리실 · 점유만 있는 방은 지금처럼 안 열림 · 커서 pointer | `hospital_board_plan.html` · `app.css` |
| 4 | **확인**: 원내 현황 방 칸 · 상세에 호출 표시 없음(템플릿에 호출 글자 0) · 직원 탭 「호출 중」은 서버 배지(지정 호출만 · 전체 호출 = 아무에게도 안 붙음 — backend) 그대로 → 전체 호출은 어디에도 안 보임 | — |
| 5 | **직원 탭 카드 = 늘 2줄** — 1줄 = 이름 볼드 + `· {서버 location}`(응대 방 → 직무 배치 직원 방 → 없으면 비움 · 자리 비움 = 비움) · 2줄 = 상태 배지 + 「{n}분」 나란히(상담 중 · 시술 중 · 호출 중 · 자리 비움) · 없으면 빈 줄(최소 높이 20 유지) · **「근무 중」 배지 없음** · [자리 비움] · [복귀] 오른쪽 그대로 · 옛 둘째 줄 방 이름(`room_title`) 줄은 1줄 위치로 바뀜 | `partials/hospital_board_side.html` · `app.css`(`day-hb-srow__loc` · `day-hb-srow__st`) |
| 6 | **방 칸 고객 블록 순서** = 이름(볼드) \| 국적(회색) / 영문 성명 / **[수납 필요](있을 때 · 한 줄)** / [상태 크게] n분 / [직무] 직원 — 수납 필요 = 서버 `CustomerBlockData.payment_due`(앞 판에서 라우터가 고객 탭 값으로 맞추던 것 걷어 냄) · **방 상세 고객 카드는 안 바꿈**(고객 탭 카드 그대로) | `hospital_board_plan.html` · `routers/hospital_board.py`(맞춤 값 한 줄 지움) |

## 검증
| 명령 | 결과 |
|---|---|
| pytest `test_hospital_board_screen`(7 · 1 · 3 · 5 · 6 단언 갱신 — [직무] 이름 · 칸 하나에만 요청 · 빈 관리실 · 점유 안 열림 · 블록 순서 · 2줄 · 「근무 중」 없음 · 위치 · 자리 비움 = 위치 없음) + web_rules + screen_copy + role_structure | 45 passed |
| node 전부 | 200 pass |
| stylelint · prettier · css build --check · ruff · mypy(만진 파일 — `opencc` 스텁 경고만 · 기존) | 통과 |
| 렌더 확인(가짜 데이터 · 헤드리스 · 서버 없음) | `qa-shots/fe-hbfix1-render.png` — 위 1 · 5 · 6 모양 확인 |

## 시안 · 지시와 다른 곳
- 없음. 시험 가짜 데이터의 `StaffBadgeData("working")` 는 정책이 더는 안 내므로 빈 배지로 바꿈(backend 안내대로) · 템플릿은 혹시 와도 「근무 중」을 그리지 않게 거름.
