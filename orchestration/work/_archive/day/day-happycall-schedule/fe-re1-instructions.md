# fe-re1 — 화면: 조회 칩 · 행 없는 칸 · 빈 달 안내 · 구분 6

읽을 것: `contract-re1.md` → `schema-min-1-report.md` §0-2 · §2-5 · §6-1 · §6-3.
코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` · 브랜치 `kknaksss/day-happycall-schedule-re1`. 소스는 `backend/day/js/` · `static/day.js` 는 생성물(다시 빌드).

## 범위
1. `schedule.js` 조회: 칩 「확정 vN」 → 「확정」 + 마지막 저장 시각(`confirmed.at`) · [저장] 몸통 `number` → `token`(`confirmed.token`) · **바꾼 칸만** 보냄 · 행 없는 칸 = 「휴무」 표시 · 지운 유형 칸 = 행 스냅샷 이름 · 근무표 없는 달 = 빈 회색 판 대신 안내 문구(SPEC-013 문구 그대로 — planner 가 스펙에 넣음. 스펙 PR #993 브랜치에서 grep, 없으면 비워 두고 보고).
2. 구분 8 → 6: `schedule.js:17-22` · `schedule-settings.js:13-18` 색 표 · `templates/work_settings.html:12-13` tone · categories(복지 반차 두 값 뺌).
3. **`welfare` · `복지` · `number` 를 js · 템플릿에서 다시 grep** 해 빠진 곳 0.
4. `static/day.js` 빌드 · 프론트 검사(`scripts/check.sh` 의 frontend 부분만).
5. 렌더 확인: 정적 렌더 또는 시험 렌더로 조회(확정 달 · 빈 달) · 근무 설정 구분 목록 스크린샷 → `qa-shots/re1-*.png`.

## 규칙
- 백엔드 파이썬 · migration 은 backend 워커 몫(손대지 않음). API 꼴은 계약대로 — 다르면 보고.
- 로컬 스택(11440) 건드리지 않음. 시험은 직렬. commit/push/PR 금지. 한국어 보고 `fe-re1-report.md`.
