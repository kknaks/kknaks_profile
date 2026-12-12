# day-happycall-schedule — frontend 고침 6(종일 찾기 기준) 결과 보고

## 상태: done(커밋 없음)

- `backend/day/js/schedule.js` `fresh()` — `FULL` = `D.types.find((t) => t.isDefault && t.category === "work") || null`(서버 `policies/work_shifts.is_full_day` 와 같은 기준 · be-fix-12 D1). 앞의 이름 「종일」 찾기와 `group === "work"` 대신 줄(서버에 없는 대체 기준 — 서버는 기본 종일 없으면 `schedule_no_full_day`)은 뺐다.
- grep 전수(`"종일"` · `"휴무"` · `"휴가"` · `"대체 휴무"` · `.name ===`) — 근무 유형을 이름으로 찾는 곳은 위 한 곳뿐(나머지 `name ===` 는 폼 칸 이름 · room-settings/mount/res/request). 휴무를 찾는 JS 없음.
- 생성물 `static/day.js` 다시 빌드(608.0KB).

## 검증(직렬)
| 명령 | 결과 |
|---|---|
| `npm --prefix scripts/frontend run check` | 통과 · node 285/285 |
| `scripts/test.sh --pure test_schedule_screen + test_web_rules + test_screen_copy` | 46 passed |
