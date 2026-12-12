# delivery-1 결과 보고 (planner) — Delivery CENTURION_DAY#370

## 상태: done (승인 receipt 적용 안 함 · PR 머지 안 함 · 코드 수정 0)

## Issue
- **CENTURION_DAY#370** https://github.com/MediSolveAIDev/CENTURION_DAY/issues/370 · OPEN
- 라벨: `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:pending`
- idempotency_key `day/day-happycall-schedule` · contract_version 1 · **risk L3**(migration 새 표 13 · enum 바꿈 · 동기화 쓰기 경로 판정 삽입 · 소켓 → 새 worker 태스크 · prod 메뉴 분기 제거 · 넣기 명령 은퇴)
- baseline = origin/main `fa294cd765d1bb9f8caacdd4eb12cab567bc7f6f`(실행 직전 fetch 값과 같음) · `spec-baseline:pending` · missing_target_specs = 013 · 014 · 011 · 010(main 에 없거나 draft)
- review_surface 첫 줄 = 계약 원천 mediness#993 `3bbba519`(+ 발행 커밋)
- contract_digest `sha256:90c45b78d627a84a53cae7bf59c05a004776d21e1670273643847d19a2d30d1d`
- **plan_digest `sha256:dae268012afe8bb867676e88f0ae050b3555eacc6fbe0c9c055c97182a324d3a`**(승인 receipt 에 이 값)
- next_action = `review-delivery-plan`(human_gate) · task_projection = blocked(delivery-plan-review-required) · 응답 `partial: true`(task projection 차단 때문 — Issue 본체는 created · core healthy)
- json: `delivery/request-v1.json` · `plan-v1.json` · `apply-v1.json`(+ .err 빈 파일)
- CLI = `uv run --project tools/harness mediness start-delivery …`(`mediness` 바이너리가 PATH 에 없음)

## WP 표 (한 Delivery · 한 Code PR · 순서 = 스케줄 먼저 → 해피콜)

| WP | 범위 | 계약 | 완료 조건 | migration | 의존 |
|---|---|---|---|---|---|
| S1 스케줄 데이터 | staff team · rank(+ 처음 값 · 새 행 · 동기화 안 덮음) · work_shift_type group 6값 · kind · 직접 입력 지움 · source schedule · schedule_* 8표 · schedule 키 · 기본 행 상수 옮김 | 000 ㉕ · 013 §2 · 002 ㊺ | A1 | 0050~ (번호 = 구현) · downgrade | — |
| S2 스케줄 서버 | 조회 · 등록 · 저장 · 제출 · 초안 · 병합 · 확정 · 조회 저장 → staff_work_day · 판정 · 409 · 잠금 | 013 §3 · 011 고침 7 | A2 | — | S1 |
| S3 메뉴 · 은퇴 · 변환 · 설정 | 레일 관리 · 탭 · prod 분기 제거 · staff_roster 은퇴(seed 남김) · schedule_convert · 근무 설정 · 직원 팀/직급 쓰기 | 013 §2 · §3 · 010 ⑦ | A4 일부 · A6 | — | S1 |
| S4 스케줄 화면 | 조회 · 등록 · 근무 설정 · 직원 상세(#369) | 013 §2 | A4 | — | S2 · S3 |
| H1 해피콜 데이터 · 설정 | happycall 5표 · 종류 CRUD · 진료항목 검색 · 끔/삭제 | 000 ㉖ · 014 §2 · §3 | A1 · A5 일부 | 새 migration · downgrade | S3 |
| H2 해피콜 생성 | 입구 셋 · 되돌림 · 멱등 | 014 §3 · 002 ㊻ | A3 | — | H1 |
| H3 리마인드 + 소켓 미래 한 건 | apply_schedules 앞뒤 비교 · worker 한 건 다시 읽기(가드 · 404 · 한 번 더) | 014 §3 · 012 고침 8 · 007 고침 26 | A3 | — | H1 |
| H4 고객관리 서버 · 탭 | 목록 · 체크 · 방문 상세 · 고객 레일 탭 | 014 §2 · 006 ㉓ | A5 일부 | — | H1 |
| H5 해피콜 화면 | 설정 모달 · 목록 · 사이드(#369) | 014 §2 | A5 | — | H1 · H4 |
| E 로컬 스택 e2e | A4 · A5 · 시안 캡처 대조 · scripts/check.sh 전체 | — | A4 · A5 · A6 | — | 전부 |

- 프론트 WP(S4 · H5) = 새 JS 모듈 + `names.js` 끝 한 줄 · 새 CSS + `app.css` @import 끝 한 줄 · 생성물 `scripts/build-js.sh` · `build-css.sh` · PR 전 `scripts/check.sh` 전체(A6).
- 되돌리기 = Code PR revert + alembic downgrade · 12월 변환을 돌렸으면 schedule 행 지움 · import 행 되돌림(절차 = 구현 PR).
- **배포 · dev e2e · dev / prod 12월 변환 실행 = 범위 밖(사용자가 직접)** — non_goals · A7 · predeploy 에 적음.

## 문서 커밋
- mediness `80ff9401` push → PR #993 head = `80ff94017f2368e99340983b598e0469bc7652fa`(30-work Spec Coverage 013 · 014 = #370 · proposed · log 한 줄) · lint --strict 0 error · products/day WARN 0.
- 30-work 맨 아래 「Delivery Issues (derived)」 표(marker 관리)는 손대지 않음 — spec-sync / dashboard 몫.

## 막힌 것 · 다음
- 막힌 것 없음.
- 다음(코디 · 사용자): ① 사용자 plan 승인(plan_digest 위 값 · receipt 적용 = 코디) ② mediness#993 머지 → 같은 key · contract_version 2 · 새 main SHA 로 재결속(spec-baseline:ready) ③ 구현.
- 주의: 재결속 때 review_surface 첫 줄의 「미머지」 문장을 머지 SHA 로 바꿔야 함 · 결과 계약 의미가 같으면 재승인 불필요(스킬 규칙).
