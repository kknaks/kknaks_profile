# kos-release-1 보고 — KOS 시스템 계정 `(local)` 로그인 해제

## 결과
- 해제 전에는 활성 로그인이 5개로, 기기 한도(5)가 다 찬 상태였다.
- 해제 대상인 `(local)` 표시 2개만 해제했다. 둘 다 2026-12-11 00:00 KST 이후에 열렸다.
- 해제 뒤에는 `(local)` 0개, 전체 3개다. 2자리가 비었다.
- `(dev)` · `(prod)` 로그인은 건드리지 않았다. 표시 없는 로그인은 처음부터 없었다.

## 표시별 개수
| 표시 | 해제 전 | 해제 후 |
|---|---|---|
| local | 2 (12-12 19:38 · 19:40 KST) | 0 |
| dev | 2 (12-12 10:46 · 18:14 KST) | 2 |
| prod | 1 (12-12 14:11 KST) | 1 |
| 없음 | 0 | 0 |
| **전체** | **5** | **3** |

- `(local)` 2개는 시각으로 보아 seed-happycall-1 실행(19:3x ~ 19:4x)이 연 것이다.

## 방법
- 기존 `KosClient.revoke_own_sign_ins(since)`(`backend/day/emr/kos/client.py`)를 표시 `local`, since = 2026-12-11 00:00 KST로 불렀다.
  - 이 함수는 UA가 글자까지 `web_user_agent("local")`과 같은 로그인만 해제한다.
- 표시 판정은 UA를 `web_user_agent(local|dev|prod)`와 그대로 맞춰 본다. 웹 UA 그대로이거나 그 밖의 UA면 「없음」으로 센다.
- 자격과 주소는 `deploy/kos-demo.env`(시드가 쓰던 같은 값)에서 읽었다. 스크립트는 표시가 `local`이 아니면 멈춘다. 값과 UA 원문은 출력하지 않았다.
- 순서: 목록만 읽기 → 해제(같은 실행 안에서 해제 전 목록 · 해제 · 해제 후 목록).
- 일회용 스크립트와 로그는 scratchpad에만 있고 레포에는 넣지 않았다.
  - `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-CENTURION-DAY-day-happycall-schedule/2981b7de-05e9-4ec7-bf7d-2fde0c27884c/scratchpad/release/`
- 레포 파일은 바꾸지 않았다. 커밋하지 않았다.

## 참고
- 로컬 스택과 리스너는 켜지 않았다. 다시 시드를 돌리면 `(local)` 로그인이 또 하나 생기니, 마감 전에는 같은 방법으로 해제해야 한다.
