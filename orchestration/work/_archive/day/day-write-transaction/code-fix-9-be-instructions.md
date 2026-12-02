# [backend] code 고침 9 — 시스템 계정 새 로그인 연쇄(qa-2 F1 · 배포 전 필수)

같은 워크트리 · 같은 규칙. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/qa-2-report.md` F1(38 ~ 45줄 · `.run/worker.log` 근거).

증상: 사진 탭을 열 때마다 `day.import_visit_photos` 가 **KOS 시스템 sign-in 을 새로 만든다** → 5기기 한도 → 「revoked 1 oldest same-tag sign-in」 → 다른 시스템 클라이언트 401 → 그쪽이 다시 sign-in → 연쇄. prod 는 시스템 계정 하나를 prod · dev 서버가 같이 쓴다(메모: 11-30 dev 30분 멈춤과 같은 꼴) — **배포하면 사진 탭이 서버 동기화를 끊는다.**

1. **전수** — 이번 변경(`git diff dbd930fb HEAD`)에서 시스템 계정을 쓰는 새 경로 전부(사진 가져오기 · 확인 다시 읽기 · ext 읽기 · 펜차트 백필 · 앱 `/api/writes` · 수납 · 그 밖)를 grep 하고, 각 경로가 **기존 공유 토큰(Redis · `KosClient.internal_token` 공유 · C35)** 을 쓰는지 / 작업마다 새 `KosClient` 를 만들어 sign-in 하는지 표로.
2. **고친다** — 시스템 계정 경로는 전부 공유 토큰만(새 sign-in 은 공유 토큰이 없거나 401 때 · 잠금 잡은 한 프로세스만 — 기존 규칙 9 ⓑ 그대로). 연쇄 해제(`revoke oldest`)는 「자기 표시 · 자기 프로세스가 만든 것」 밖을 건드리지 않게 기존 규칙 확인.
3. 회귀 — 사진 가져오기를 연달아 N번 돌려도 sign-in 1회(가짜 KOS 로 sign-in 호출 수 단언) · 다른 작업과 겹쳐도 같음.
4. 데모 실물 — qa-2 방식(시스템 자리 = 직원 테스트 계정 · 로컬 · 끝나면 해제)으로 사진 탭을 여러 번 열어 **KOS 활성 로그인 수가 늘지 않는 것** 확인.

`scripts/check.sh` 전체 통과 → 커밋 · push(PR #318 · 머지 금지 · `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). 보고 `work/day-write-transaction/code-fix-9-be-report.md`(전수 표 · 전후 sign-in 수). 완료 보고 두 채널(subject 「backend 완료: code 고침 9」).
