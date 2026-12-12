# QA 준비 — 코디 메모 (2026-12-11)

- 로컬 스택: `http://127.0.0.1:11440` · 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule`(미커밋 · check.sh 전체 통과) · `./start.sh --kos-demo --scheduler`(API · worker · scheduler) · 프로젝트 `day-local-aed8d8a23a`
- 데모 병원 id 앞 8자 `db347709` · 직원 동기화 85(팀 있음 38)
- 로그: 코드 워크트리 `.run/api.log` · `.run/worker.log` · `.run/scheduler.log`(JSON 줄 · 소켓 미래 한 건 결과 = worker.log 에서 `future` · `happycall` grep)
- 로컬 DB SELECT: 포트 11442 · 스키마 `day_dev` · URL = `deploy/local.env` 의 `DATABASE_URL`(출력 금지)

## 12월 변환 (코디가 실행)
1. 데모 근무표 `scripts/seed_demo_roster.py --month 2026-12 --apply` → import 537 행
2. `runtime.schedule_convert --month 2026-12 --dry-run` → 종료 0
3. 실행 결과:
   - 대상 직원 A 25 · 날 D 31 · 확정 칸 775(= 25 × 31)
   - 출근 W 457 · 휴무로 채움 318 · 직접 입력 → 종일 1
   - 대상 밖 행 X 80(다섯 팀 밖 직원 — 확정된 달 원내 현황에서 빠짐 · OQ-SC-23)
   - 못 찾은 유형 0 · 실행 전 살아 있던 행 537(= W + X)
4. DB: 12월 `staff_work_day` = source schedule · work 457 · day_off 318

## 소켓 리스너 (22:29 · 코디가 따로 띄움)
- 로컬 실행기(start.sh)는 리스너를 띄우지 않는다 → `.run/start_listener.py`(kos-demo 환경 + `KOS_SCHEDULE_SOCKET_BASE`)로 띄움 · 로그 `.run/listener.log` · pid `.run/listener.pid` · attached 확인
- **마감 때 kill + `.run/start_listener.py` 지움**
