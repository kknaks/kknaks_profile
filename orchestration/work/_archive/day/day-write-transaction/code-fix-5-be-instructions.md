# [backend] code 고침 5 — 최종 레드팀 2(WARN) 마무리 + 차트 검증 하니스 → PR 직전

같은 워크트리 · 같은 규칙. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-2-report.md`(재현 테스트 `/private/tmp/day-redteam2/` — **고친 것은 그 재현을 레포 회귀로 옮겨라**). 끝나면 PR 이 올라간다.

## 고친다
- **W1(가장 먼저)** 확인 읽기 · 마무리에서 예상 밖 예외가 나도 그 행만 격리(로그 · 그 행 `unknown` 유지 또는 다음 회차) — `run_outbox` 회차 전체 · 다른 방문 발송 · `fail_stale` 은 계속 돈다. 회귀 = 예외 주입 재현 그대로.
- **W2** NUL 글자 → 400(웹 · 앱 · ext · 검색 전수 — 공통 입력 검사 한 곳에서 · 기존 `invalid_request` 코드 · 새 글자 없음).
- **W3** P3 같은 `Idempotency-Key` 동시 요청 = 한 벌(키 잠금을 저장까지 쥐거나 키 유일 제약).
- **하니스 (1)** — `tests/verification` · `scripts/devtools/verification_*.py` 변경 허락: 시나리오 병원에 외부 id + 가짜 worker 를 넣고 ChartSave DB 대조를 ChartSaveStaged 기준으로 돌려 `blocked` 를 없앤다(약화 금지 · 정상 · 고의 오류 · 실제 DB 증거).
- **낮음 17** 중 기계적인 것(주석 · 설명 · 단언 · 작은 경계)은 고치고, 동작 · 계약이 바뀌는 것은 report 에 「남김 + 이유」.

## 고치지 않고 report 에 남긴다(코디 결정)
- **W4** 연결 없는 병원 예약 쓰기 503 = 범위 밖(A6 · 다음 작업 「DAY 원장 쓰기」) — SPEC 모순은 코디가 spec-sync 로 고친다.
- **W5 · W6 · W7** 개인정보 고치기 · 새 고객 · 여권 사진 등록 본문 = 이번 변경 전(dev)부터 운영에서 쓰던 꼴이다(L2 데모: 다른 칸 안 지워짐). 이번에 바꾸지 않는다 — 「KOS 명세와 다름 · dev 확인 필요」로 남김.
- **W8** `get-consultation` = 고침 1 데모에서 2xx · 확인 맞음(직원 계정) — 「명세엔 없음 · 데모 확인됨」으로 남김.

## 끝
`scripts/check.sh` 전체 통과(필수) · verify-day-chart 결과 분류. 보고 `work/day-write-transaction/code-fix-5-be-report.md`. 완료 보고 두 채널(subject 「backend 완료: code 고침 5」).
