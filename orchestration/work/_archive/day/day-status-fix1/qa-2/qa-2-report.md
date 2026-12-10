# QA 2 리포트 — day-status-fix1 #355 C 근무표 · 원내 현황 출근 (+ A · B 회귀)

| # | 시나리오 | 결과 | 근거 수치 | 스크린샷 |
|---|---|---|---|---|
| 1 | migration 0046 | **PASS** | alembic `0046_staff_work_day` · `work_shift_type` 9행(이름 · 묶음 · aliases = SPEC-000 표 그대로 · 시각 NULL · is_default 전부 f) · `staff_work_day` 0행 · enum 3(`work_shift_group` work,half,welfare_half,off · `staff_work_kind` work,day_off,leave,substitute_off · `staff_work_source` import,manual) · live_unique(hospital, staff, work_date) WHERE deleted_at IS NULL · FK 3 | — |
| 2 | 데모 근무표 만들기 | **PASS** | `seed_demo_roster.py` 종료 0 · 「날 31 · 칸 537 · note 16 · 매핑 34 · 후보 60」(출력에 이름 · id 없음) · 출력 = scratchpad(레포 밖) · **오늘 12-09 = 19명**(원장 5 · 간호 4 · 관리 3 · 코디 2 · 상담 5) | — |
| 3 | dry-run | **PASS** | 종료 0 · 「칸 537 · 넣음 537 · 지움 0 · 건너뜀 0 · 못 찾은 직원 0 · 확인 필요 0 · 안 씀」 · DB 행 0 → 0 · 출력에 이름 · id 패턴 0 | — |
| 4 | 실행 → 원내 현황 | **PASS** | 종료 0 · 살아 있는 import/work 537행(31일 · 직원 34) · 오늘 19행. 직원 탭 **60 → 19** = DB(목록 대상 ∧ 오늘 work) 19 · 화면 명단 = 근무자 명단 양쪽 포함 일치. 직원 방 3칸 10 → 5명(상담데스크 2→2 · 코디데스크 5→2 · 의국 3→1) 모두 근무자 ⊆ · 넣기 전 ⊆. 붙은 직원 3 = 3 그대로 · 자리 비움 0 = 0 · 방 배치(방 칸 · 구역 5) 그대로 · 아래 「짝 계정」 참고 | `0-넣기전-*` vs `1-넣은뒤-*` |
| 5 | 다시 돌리기 · manual | **PASS** | 같은 파일 재실행 = 「넣음 537 · 지움 537」 · 살아 있는 행 해시(직원 · 날 · 종류 · 유형 · 시각 · note · source) 실행 전후 같음(537). manual 1행(시험 직원 `0ddfa290` · 12-10 · 행 `94e3db4d`) 만든 뒤 재실행 → manual 행 해시(updated_at 포함) 그대로 · import 해시 그대로 · 끝나고 그 행 삭제(manual 0) | — |
| 6 | 못 찾은 직원 · 변환 밖 note | **PASS** | ⓐ 매핑에 없는 계정 id 1명 더한 사본: 종료 2 · 「못 찾은 직원 1 · 안 씀」 · stderr 「근무표 확인 필요 — …」 ⓑ note 「이상한값」 사본: 종료 2 · 「확인 필요 note 1 · 안 씀」. 두 번 모두 표 전체 해시(지운 행 포함 1611행) 전후 같음 · 출력에 넣은 이름 · id · note 글자 0 | — |
| 7 | 근무표 없는 날 | **PASS** | 오늘 행 19 soft delete → 직원 탭 **60** · 직원 방 10명 — 넣기 전 화면과 그룹 · 이름 · 방 · 붙은 직원 전부 같음(`==`). 같은 파일로 다시 넣기(지움 518 · 넣음 537) → 직원 탭 19 · 직원 방 5 = 시나리오 4 와 같음 · 살아 있는 행 해시 = 처음 실행과 같음 | `2-근무표없는날-*` · `3-다시넣음-*` |
| 8 | A · B 회귀 | **PASS** | A: 예약 카드 2개(내국인 · 외국인) [고객 정보 수정] 4줄 왼 348 · 오 495.5 · 폭 144/144 · 국적 한 칸 291(QA 1 과 같음). B: 방 칸 배지 8/8 = DB 직무(관리자 · 상담총괄실장 · 상담실장 · 코디 · 원장). 도면 1분 관찰: plan 교체 0 · 방 칸 교체 0 · 같은 노드 | `8-예약모달-고객정보수정-0/1.png` · `8-원내현황-배지.png` · `8-원내현황-1분뒤.png` |
| 9 | 콘솔 · 4xx/5xx | **PASS (메모 1)** | 원내 현황 4회 실행(직원 탭 + 구역 5) · 4xx/5xx 0 · 콘솔 오류 0. 회귀 실행에서 콘솔 오류 1건 「Event」 — 아래 메모(C 무관) | — |

- 대상: 로컬 `http://127.0.0.1:11440` · 워크트리 `day-status-fix1` 미커밋 C 코드 · KOS DEMO 지점(병원 `3c35e5a1`) · 2026-12-09.
- 도구: Playwright 1.56(headless Chromium · scratchpad) · psql(로컬 DB `day_dev`) · 명령 = 워크트리 `.venv` + `deploy/local.env` · `PYTHONPATH=backend`.
- 레포 파일 변경 0(`git status` 시작과 같음) · 커밋 0 · 스택 조작 0 · KOS 쓰기 동작 0 · DB 쓰기 = `staff_work_day` 만(넣기 명령 · manual 1행 넣고 지움 · 오늘 행 soft delete 후 다시 넣기).
- **끝 상태**: 로컬 DB 에 데모 12월 근무표 import 537행 살아 있음(처음 실행과 같은 내용) · soft delete 된 옛 행 1611 · manual 0. 원내 현황 = 오늘 근무자 19명만. 되돌리려면 코디 판단.
- 스크린샷의 고객 · 직원 이름은 KOS DEMO 합성 데이터(QA 1 과 같음). 리포트 글에는 id 앞 8자만.

## 짝 계정 — 의국 칸 (PASS 근거)

의국 칸에서 「넣기 전 ∩ 근무자 이름」이 넣은 뒤와 하나 달랐다. 같은 이름 직원이 둘 — `1d62969d`(직무 관리자 · 오늘 근무표 있음)와 `87aab690`(직무 원장 · 오늘 근무표 없음). 의국(원장 방)은 원장 `87aab690` 을 보여 주다가 넣은 뒤 뺐다. 이름 비교가 겹친 것일 뿐 동작은 규칙 6 「짝 계정 = 고른 행만」대로다. `1d62969d` 는 직원 탭 관리자 묶음에 남아 있다.

## 메모 (FAIL 아님)

1. **콘솔 「Event」**: `/reservations` 에서 다른 화면으로 넘어갈 때 SSE 두 줄(`/reservations/stream` · `/api/notifications/stream`)이 `ERR_ABORTED` 로 끊기며 `htmx.min.js`(sse) 가 `console.error(Event)` 를 찍는다. 다시 만들어 보니 페이지를 옮길 때만 나고, 원내 현황 안에서는 0건이다. C 변경과 무관하고 이전부터 있던 동작으로 보인다(QA 1 은 화면마다 새 페이지로 열어 안 잡혔을 수 있음).
2. **「안 씀」 출력의 「넣음 N」**: dry-run · 확인 필요(종료 2) 때도 「넣음 537」처럼 찍힌다. 실제로는 넣을 예정인 수다. 사람이 「넣었다」로 잘못 읽을 수 있는 표현(머리 줄 「안 씀」이 있어 막히긴 함).
3. **자리 비움 · 방 상세 변화**: 자리 비움인 직원이 0명이라 근무표 밖 직원의 자리 비움은 보지 못했다. 버튼을 누르면 근무표 밖 DB 쓰기가 되어 누르지 않았다.
4. **로그인**: 데모 계정의 기기 5대 제한 화면이 떠서 가장 오래된 기기(455분 전)를 로그아웃시키고 들어갔다. 세션은 저장해 다시 썼다(로그인 1회).

## 재현 명령 (값은 env · 파일에서)

```sh
set -a; . deploy/local.env; set +a; export PYTHONPATH=$PWD/backend
.venv/bin/python scripts/seed_demo_roster.py --hospital <병원 id> --month 2026-12 --out <레포 밖>/2026-12.json
.venv/bin/python -m runtime.staff_roster --hospital <병원 id> --file <레포 밖>/2026-12.json --dry-run
.venv/bin/python -m runtime.staff_roster --hospital <병원 id> --file <레포 밖>/2026-12.json
```
