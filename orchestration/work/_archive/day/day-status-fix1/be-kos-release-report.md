# KOS 데모 시스템 계정 — 표시 `local` 로그인 해제

- 시각: 2026-12-09 16:59 KST · env = 코디 지정 경로(읽기만 · 값 안 적음) · `check_demo_tenant` 통과 뒤
- 방법: DAY 코드 `list_active_sign_ins` · `revoke_active_sign_in`(이메일·비밀번호 목록 — 새 로그인 안 함) · UA = 표시 `local` 인 행만
- 스크립트: `/private/tmp/day-status-fix1-be/release_local.py`

| | 전체 | local | 다른 표시 |
|---|---|---|---|
| 전 | 4 | 2 | 2 |
| 후 | 2 | 0 | 2 |

- 해제 2 · 실패 0 · 다른 표시(dev 서버 등) 2 그대로 → 남은 자리 5 − 2 = 3
