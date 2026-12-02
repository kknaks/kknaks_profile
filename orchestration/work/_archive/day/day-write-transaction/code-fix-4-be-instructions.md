# [backend] code 고침 4 — 레드팀 1(fable) 높음 6 · 중간 · 낮음

같은 워크트리 · 같은 규칙. 고침 3 위에서. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-1-report.md`(재현 테스트 = `/private/tmp/day-redteam/` — **그 재현 테스트를 레포 테스트로 옮겨 회귀로 남겨라**).

## 높음 (전부)
- **H1** `sent` 로 남은 행도 마무리가 다시 읽는다(`unknown` 과 같게) — 거짓 `unknown_timeout` 금지.
- **H2** 확인 비교는 KOS 가 돌려주는 꼴로 정규화(앞뒤 공백 · 끝 줄바꿈 · 줄바꿈 종류) — 상담 메모 외 글 칸(오더 · 예약 · 차트 · 공지)도 전수.
- **H3** 여권 스캔: 반영 대기면 `identity.status` · `photo.id` 를 확정처럼 주지 마라(writeStatus 그대로 · 확정 값은 confirmed 때만). 앱 몫은 mobile 에 따로.
- **H4** 웹 차트 저장: 반영 대기면 서비스가 「저장된 글」로 돌려주지 않는다(라우터 · 화면은 frontend 몫 — 서비스 결과에 `write_status` 와 「확정 전」을 구분해 실어라).
- **H5** 여권번호 · 생년월일 · 성명 등 `customer` 에서 암호화 칸인 값은 `external_outbox.body` · `confirm` 에도 평문으로 두지 않는다 — 기존 암호화(`EncryptedText` 와 같은 키)로 저장하고 보낼 때 풀기 · 마무리(confirmed · failed) 뒤 민감 칸 비움. 다른 민감 칸(전화 · 이메일 등)도 전수 grep.
- **H6** 확인 반영이 다른 방문 잠금을 더 잡지 않게(또는 전부 한 번에 정렬 순서로) — 고침 3 의 잠금 순서 표에 이 경로를 넣고 교착 테스트.

## 중간
- **M1** `create-consultation` 본문을 HAR(`상담저장.har`)과 같게: 키 7개 · 상담사 · 의사 · 시각 형식(`…SSZ` — `.000` 없이) — 두 코드 경로를 하나로. **데모에서 직원 테스트 계정으로 실물 1회**(상담 없는 예약 · 상담사 지정).
- **M2** 상담 기록 메모가 상담사 · 의사를 지우지 않게(읽은 값이 없으면 보내지 말고 실패).
- **M3 빈 상담 메모** — 데모에서 직원 테스트 계정으로 `change-consultation-information` 에 빈 글을 보내 KOS 가 비우는지 확인 → 비우면 SPEC 대로 보냄(400 없앰) · 안 비우면 지금 400 유지하고 report 에 「SPEC OQ-W-9 바꿔야 함」.
- **M4** 고객 차트 예약 메모 · 상담 메모도 보내기 전 버전 검사(SPEC §2.2.9 N-4 · dev 의 `request_digest` 꼴).
- **M5** 범위 밖(A6) 유지 — 다만 HTMX 요청의 503 `kos_unavailable` 이 토스트 조각으로 가게 `web_errors.py` 에 등록.
- **M7 ~ M12 · M14** 리포트 방향대로. **M14** = `Skipped` 가 하나라도 있으면 409 `reservation_not_linked`(원칙 ④ · DAY 만 반영 금지).
- **M13** 새 예약 · 새 고객 `unknown` — `POST /reservations`(웹) 에 서버 쪽 멱등 키(같은 클릭 = 같은 순서 키) · `unknown` 마무리는 `get-schedule-summaries`(고객 · 시각)로 찾아 묶기 · 못 찾으면 `failed`.

## 낮음
- L1 · L4 · L5 · L6(429 · 408 = `unknown`) · L7 ~ L9 · L11 · L12 리포트 방향대로. **L2** 는 데모에서 개인정보 쓰기 앞뒤 `get-visitor` 전체를 비교해 다른 칸이 지워지는지 확인(직원 테스트 계정 · 「테스트」 고객 · 끝나면 원래 값으로) — 지워지면 보내는 키를 넓혀라. L10 은 mobile 몫. L3 은 이번 변경 밖 — report 만.

검증: 바꾼 테스트 + 레드팀 재현 테스트 전부 레포로 옮겨 통과 + 마지막 전체 한 번(실패 0) · verify-day-chart 묶음이 바뀌면 같은 절차. 보고 `work/day-write-transaction/code-fix-4-be-report.md`(발견별 고친 곳 · 회귀 테스트 이름 · 데모 결과). 완료 보고 두 채널(subject 「backend 완료: code 고침 4」).

## + Taut enforced 16(고침 3 미결 1) — **이번에 전부 고친다**(CI 가 막는다 · 범위 안 · 코디 결정)
- **EXC001** 「한 오류 코드 = 한 예외」: 새 예외를 만들지 말고 같은 코드의 기존 예외를 쓴다(`WritePending` → 기존 `conflict` 예외 · `WriteFailed` → 기존 `kos_rejected` 예외 · `StaffHeaderInvalid` → 기존 `invalid_request` 예외 — 따로 실을 값이 필요하면 기존 예외에 칸을 더함) · `ExtWriteError` 를 등록 예외 계층 안으로. 웹 · 앱 · ext 응답 코드 · 글자는 바뀌지 않게(계약 그대로).
- **SCHEMA003** 응답 매핑 8곳: 기존 꼴대로 `from_internal` 등 등록 매핑으로.
- **LOG001** `get_signed_bytes`: **`taut.toml` wrappers 등록을 이번만 허락**(또는 기존 등록된 외부 호출 경로로 옮김 — 더 작은 쪽).
- 끝에 **`scripts/check.sh` 전체(--pure 아님) 한 번**: ruff · format · mypy · contracts · Taut · 테스트 전부 통과해야 완료. 이후 고침에서도 **보고 전 `scripts/check.sh` 필수**(이번에 mypy 27 · Taut 26 을 늦게 찾았다).
