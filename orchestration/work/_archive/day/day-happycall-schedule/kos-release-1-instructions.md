# kos-release-1 — 로컬이 남긴 KOS 시스템 계정 `(local)` 로그인 해제 (마감 전 필수)

KOS 시스템 계정 하나를 prod · dev · 로컬이 같이 쓴다(5기기 한도). 로컬 스택 · 시드가 남긴 `(local)` 표시 로그인이 자리를 먹으면 dev/prod 동기화가 401 이 난다(11-30 사고).
- 이미 있는 `KosClient.revoke_own_sign_ins(since)`(`backend/day/emr/kos/client.py` · 표시 = `KOS_CLIENT_TAG`)를 **로컬 표시(`local`)** 로 불러 **2026-12-11 00:00 KST 이후** 연 `(local)` 로그인만 해제한다. `(dev)` · `(prod)` · 표시 없는 사람 로그인은 건드리지 않는다.
- 자격은 로컬 kos_demo env(`deploy/kos-demo.env` · `deploy/local.env` — 시드가 쓰던 같은 값)에서. 값 출력 금지.
- 일회용 스크립트는 scratchpad 에(레포에 넣지 않음). 먼저 목록만 읽어 표시별 개수(local · dev · prod · 없음)를 보고, 그다음 local 만 해제, 다시 목록으로 확인.
- 산출: `kos-release-1-report.md`(코디 워크트리) — 해제 전/후 표시별 개수. worker_done. 커밋 금지. 한국어.
