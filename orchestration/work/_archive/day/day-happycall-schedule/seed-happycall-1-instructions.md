# seed-happycall-1 — KOS 데모 지점에 「오늘 접수 → 시술 완료 → 귀가」 10명 (필러 해피콜 내일 확인용)

## 목표 (사용자 12-12)
dev 에 「필러 해피콜」(구분 해피콜 · 선택 진료항목 22개 · 주기 1일 · 적용 시작 2026-12-12 19:28 KST)을 넣었다.
내일(12-13) dev 해피콜 화면에서 줄이 보이게, **오늘(12-12 KST) KOS DEMO 지점**에 10명을 만든다.

- 한 명당 시술 2개: **필러 1개(아래 목록 중) + 필러 아닌 시술 1개.**
- KOS 에서 예약 → 접수 → 시술 작업 **완료** → **귀가**(DAY flow `completed`)까지.
- 이름 · 데이터는 기존 시드 기준(한국어 이름 · 상담 양식 오더 메모 · 「방 배정」 기타 작업) 그대로. 시술 수만 2개.

필러 진료항목(dev `happycall_type_item` · code):
26-NGGFL-JVD-1CC · 26-NSSFL-JVD-1CC · 26-NGGFL-VLTR-1CC · 26-NSSFL-VLTR-1CC · 26-MJRFL-VLTR-1CC ·
26-PPSFL-IMPT-1CC · 26-NMFL-JVD-1CC · 26-MGJFL-JVD-1CC · 26-GSPR-JVD-1CC · 26-PPSFL-JVD-1CC ·
26-NMFL-VLTR-1CC · 26-MGJFL-VLTR-1CC · 26-SGFL-ETPQ-6CC · 26-GSPR-VLTR-1CC · 26-GGFL-ETPQ-18CC ·
26-PPSFL-RSTL-1CC · 26-PPSFL-VLTR-1CC · 26-PPSFL-SLST-1CC · 26-BDFLU-SLST · 26-BDFLADD-ETPQ-3CC ·
26-HFL-ETPQ-120CC · 26-PRJGJ-HRJ

## 해피콜 줄이 생기는 조건 (코드 `backend/day/emr/sync_happycall.py` — 읽고 맞춰라)
- DAY 방문이 귀가(`FlowStep.COMPLETED`)로 **처음** 들어올 때(`on_flow` · 단계 시각 있음 · 적용 시작 ≤ 귀가 시각).
- 그 방문에 `kind=procedure ∧ status=done ∧ treatment_item_id` 가 위 목록인 작업이 있어야 한다.
  → KOS 에서 필러 시술 작업이 **완료** 상태여야 하고, DAY 진료항목과 이어져야 한다.
- 연락 날짜 = 방문일 + 1 = 12-13.

## 할 일
1. 기존 시드 `scripts/seed_demo_board.py` → `backend/day/emr/kos/demo/`(board.py · kos_board.py · board_data.py)를 읽는다.
   지금은 시술 무작위 · 끝 단계 `LAST_STEP` 까지만 간다.
2. 고칠 최소: 시술 고르기(필러 1 + 비필러 1) · 시술 작업 완료 · 귀가 단계까지. KOS 경로 · 바디는 HAR
   (메인 로컬 `reference/2026-12-02-kos-har` INDEX「KOS 경로 → HAR」)와 `backend/day/emr/kos/writes.py` 에서 찾는다.
   지어내지 않는다. 없으면 멈추고 ask.
3. `--dry-run` 먼저 → 결과 보고 실제 실행(10명, 날짜 오늘).
4. 확인(dev DB **SELECT 만** · `ssh -f -N day-db` · `PGOPTIONS='-c default_transaction_read_only=on' psql service=day-dev` · 끝나면 터널 정리):
   - dev DAY 에 10개 방문이 귀가(`completed`)로 들어왔나 · 필러 작업 `done` + treatment_item 이어짐
   - `happycall_line` 10줄(due 2026-12-13) 생겼나. 안 생겼으면 어느 조건에서 빠졌는지 원인을 적는다(DB 에 손대지 않음).

## 산출
`orchestration/work/day-happycall-schedule/seed-happycall-1-report.md`(코디 워크트리
`/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/`) — 10명 표(번호 · 예약 id 끝 4자리 · 시술 2개 · KOS 단계 · DAY 단계 · 해피콜 줄 due) + 바꾼 파일 목록. 끝나면 worker_done.

## 규칙
- KOS 쓰기는 **DEMO 테넌트만**(기존 `check_demo_tenant` 가드 유지). 다른 지점 · prod 금지.
- dev/prod DB 쓰기 금지(dev SELECT 만). commit · push · PR 금지.
- 로컬 스택 · 리스너는 코디가 내려 두었다 — 켜지 않는다(로컬 워커가 dev 조작을 되돌린다). 사용자 포트 · 프로세스 금지.
- 시험은 바꾼 파일 관련만, 직렬로.
- 비밀값 · `DAY_SEED_KOS_*` 값 출력 금지.
- 보고는 한국어.
