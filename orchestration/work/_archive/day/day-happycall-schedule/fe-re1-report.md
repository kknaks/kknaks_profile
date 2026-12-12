# fe-re1 결과 보고 — 화면: 조회 칩 · 행 없는 칸 · 빈 달 안내 · 구분 6

## 상태: done(커밋 없음 · 파이썬 업무 파일 0 · 스택 안 건드림) · 브랜치 `kknaksss/day-happycall-schedule-re1`

## API 꼴(코디 확정 · ask 답)
- 조회 JSON `confirmed` = `null | {at, token}`(번호 없음).
- 지운 유형을 가리키는 칸 = `types[]` 에 그 유형 포함(`id · name · label · group · kind · start · end` + `deleted: true` · `isActive: false`) · 칸 배열은 유형 id 그대로.
- 근무표 행 없는 칸 = `null`(화면이 기본 ∧ 휴무로 표시 · DB 안 씀).
- **지금 트리의 backend 는 아직 옛 꼴**(`confirmed = {number, team, at}`) — backend re1 이 같은 꼴로 바꿔야 맞물림(코디가 backend 에도 보냄).

## 바꾼 것
| # | 내용 | 파일 |
|---|---|---|
| 1 칩 | 조회 패널 칩 「확정」 + `vN` 칩 → 「확정」 + 마지막 저장 시각(`confirmed.at`) · 머리 「확정 vN」 → 「확정」(옆 시각 그대로) | `js/schedule.js` |
| 1 저장 | [저장] 몸통 `number` → `token`(`confirmed.token`) · 바꾼 칸만(원래 `S.base` 와 다른 칸만 — 지금도 그랬음 · 확인) | `js/schedule.js` |
| 1 행 없는 칸 | `OFF` = `isDefault ∧ category day_off`(서버 `is_day_off` 기준) · 조회의 `null` 칸 = 「휴무」 칸 · 셈(출근 인원 · 출근일 · 상세)에서 빠짐. 등록 화면의 빈 칸은 그대로(확정 때 종일 → 출근으로 셈) | `js/schedule.js` |
| 1 지운 유형 | `types[]` 의 deleted 유형으로 이름 · 뱃지 문구 그대로 보임 · 물감 · 칸 팝오버 목록에서 뺌(`!t.deleted`) | `js/schedule.js` |
| 1 빈 달 | 조회 `confirmed == null` = 회색 판(패널) 대신 `div.day-empty[data-sc-empty] > p.day-empty__title` 안내 자리. **문구 = 비워 둠**: 스펙 워크트리 `mediness-mediness/day-happycall-schedule-spec`(PR #993) SPEC-013 에 아직 빈 달 문구 없음 → `SC_EMPTY = ""` 한 줄만 채우면 됨 | `js/schedule.js` |
| 2 구분 6 | 색 표에서 `welfare_half_am` · `welfare_half_pm` 뺌 · 템플릿 `tone` · `categories` 두 값 뺌(6 = 출근 · 오전 반차 · 오후 반차 · 휴무 · 휴가 · 대체 휴무) | `js/schedule.js` · `js/schedule-settings.js` · `templates/work_settings.html` |
| 시험 | 구분 선택 목록 단언 8 → 6(두 줄만 · backend 몫 시험 파일과 겹침 주의) | `backend/tests/day/web/test_schedule_screen.py` |
| 생성물 | build-js(609.0KB) · build-css(변화 없음) | `static/day.js` |

## grep 0 확인(js · 템플릿)
- `welfare` · `복지` = 0.
- `number` 남은 곳 = 팀 **제출본** 번호뿐(`v${lv.number}` 제출 칩 · 알림 · 충돌 · 버전 목록 · `D.merge.number`) — 계약상 그대로. 조회 쪽 `confirmed.number` = 0.

## 검증(직렬)
| 명령 | 결과 |
|---|---|
| `npm --prefix scripts/frontend run check`(= check.sh frontend 단계) | 통과 · node 286/286 |
| `scripts/test.sh --pure test_schedule_screen + test_web_rules + test_screen_copy` | 46 passed(backend 작업 중 트리 기준) |
| 정적 렌더(시험 가짜 데이터 · 조회 JSON 을 계약 꼴로 바꿔 주는 scratch 서버 · 커밋 안 함) | 머리 「확정 2026.12.05 10:40 [수정]」 · 패널 칩 「확정 2026.12.05 10:40」 · null 칸 = 휴무 · 지운 「직접 입력」 칸 이름 그대로 · 물감 7개(지운 유형 없음) · 칸 하나 바꿔 [저장] → `{"token":"tok-1","cells":[바꾼 1칸]}` · 빈 달 = `[data-sc-empty]` 1 · 칸 0 · 근무 설정 구분 6개 |

스크린샷 `qa-shots/`: `re1-view-confirmed.png` · `re1-view-edit.png` · `re1-view-empty-month.png` · `re1-work-settings-categories.png`

## 미결 · 주의
1. **빈 달 문구 없음** — planner 가 SPEC-013 에 넣으면 `js/schedule.js` `SC_EMPTY` 와 `tests/architecture/schedule_copy.py` 에 그 글자를 더하면 끝.
2. backend re1 이 조회 JSON 을 위 꼴로 바꾸기 전에는 실물 조회가 깨짐(`confirmed.token` 없음 → [저장] 409) — 합친 뒤 QA.
3. `test_schedule_screen.py` 는 backend re1 도 고치는 파일 — 내가 바꾼 건 구분 목록 두 줄뿐.
