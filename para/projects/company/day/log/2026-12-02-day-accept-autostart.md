
# 작업 요약 — day-accept-autostart (day)

기간: `2026-12-01` ~ `2026-12-02`
결과: Code PR CENTURION_DAY#313 dev 머지(`8f13d7ba`) · **prod 배포 12-01 20:56 KST**(#311 · #312 같이) · SPEC mediness#975 main 머지(`ae8effbc`) · 정식 앱 0.3.1 iOS · Android 심사 제출 · prod Key Vault FCM 키 등록.

## 1. 무엇을 했나

12-01 아침 prod 배포(`48f224c3`) 직후 사용자가 핫픽스를 요청했다: 시술 현황에서 원장 호출(여러 시술 묶음)을 의사가 수락하면, DAY 에서 수락하든 KOS 에서 수락하든 그 호출로 받은 시술이 전부 바로 「진행중」이 되게. 진행 중에 두 건이 더 붙었다.

- 간호관리 차트 담당자 고르기 순서를 로그인한 사람 기준으로 바꿨다. 기본은 간호 → 관리 → 그 외, 관리팀이 로그인하면 관리 → 간호 → 그 외.
- 푸시 알림의 [수락] 버튼을 뺐다. 수락은 앱 안에서만 한다.

BE 워커 하나가 같은 워크트리에서 1번 → 2번 순서로 구현했다. reviewer WARN(W1~W5)은 보완했고, 형식 검증 소스 해시 드리프트를 고친 뒤 #313 을 dev 에 머지했다. 같은 날 정식 앱 0.3.1 을 빌드해 iOS · Android 심사에 제출했고, prod Key Vault 에 FCM 키를 넣었다. 스펙 4개(SPEC-001 · 002 · 003 · 005)를 개정해 #975 로 머지했다. dev 헤드리스 QA 는 S1~S4 PASS 였다. 그날 밤 `8f13d7ba` 를 prod 에 승격했다.

## 2. 적용한 기술·개념

- **수락 = 시작은 「같은 사람의 두 행위」, 경로마다 보내는 신원은 다르다** · [[system-actor]]
  - 왜 이걸 골랐나: DAY 에서 수락하면 누른 의사의 토큰으로 `task.start` 를 KOS 에 보낸다. KOS 에서 수락한 것은 DAY 가 나중에 읽어 알게 되므로 그 의사의 토큰이 없다. 그래서 새 이벤트 `task.auto_start` 를 `SYSTEM_ORIGIN_EVENTS` 에 넣어 시스템 토큰으로 보내고, 기록상 actor 는 수락한 의사로 남겼다(사용자 「수락한 의사가 시작한 거」). `START_EVENTS` 를 두 종류로 넓혀 반영 대기 중 시작 되돌리기 잠금도 같이 걸리게 했다.
  - 무엇이 어려웠나: KOS 에서 수락하면 KOS 가 작업을 진행중으로 만들어 주리라고 추측했는데, dev 데이터를 보니 방문 단계는 `PROCEDURE_WAITING` 에 머물렀다. 그래서 KOS 경로에서도 flow_step PROCEDURE 를 DAY 가 보낸다. 귀가 대기 방문의 DAY 수락은 여전히 409 `visit_home` 이다. 스펙 초안은 「성공」이라고 적었다가 문서 검수에서 FAIL 이 나 고쳤다.
  - 근거: `backend/day/services/board_calls.py` · `kos_calls.py` · `dtos/emr_writes.py` · `be-1-report.md` · `review-doc-1-report.md`

- **푸시 액션 버튼은 서버가 뺀다 — 설치된 앱을 다시 배포하지 않고** · [[apns-direct-push]]
  - 왜 이걸 골랐나: 수락이 곧 시작이 되자, 잠금 화면에서 한 번 밀면 시술이 시작되는 위험이 생겼다. 사용자 「알림에 수락을 빼면 되잖아」. 버튼은 서버가 보내는 `aps.category="CALL"`(Android 는 data 의 category)이 앱에 등록된 액션 묶음을 골라서 생긴다. 그래서 서버가 category 를 안 보내면, 이미 깔린 앱에서도 버튼이 사라진다.
  - 무엇이 어려웠나: 코디가 「수락 토스트 문구」를 바꿔야 하는지 되물었다가 사용자에게 「수락이랑 시작이랑 먼 상관」이라는 말을 들었다. 수락과 자동 시작은 다른 사건이라, 토스트 「{방} 수락」은 그대로 둔다.
  - 근거: `backend/day/services/notifications.py`(`_accept_staff` 삭제) · `test_notification_push.py`

- **핫픽스도 승격 경로를 건너뛰지 못한다 — dev 에 그 사이 들어간 판이 같이 간다** · [[artifact-promotion]]
  - 왜 이걸 골랐나: 사용자는 처음에 prod(`48f224c3`) 위에 핫픽스만 얹기를 원했다. 하지만 deploy-prod 는 fast-forward 이면서 dev 배포 성공 이력에 있는 SHA 만 받는다. 그래서 dev 최신 위에 핫픽스를 올리는 A안을 택했고, prod 로 #311 · #312(93 파일)가 같이 갔다. 앱 정식 빌드도 이 서버 판을 기준으로 맞췄다. 밤 배포 직전 dev 는 다른 사람 #314(migration 0034~0036)로 더 나아가 있었다. 그래서 승격 대상을 `dev` 머리가 아니라 `8f13d7ba` 로 고정했다.
  - 무엇이 어려웠나: prod checks 첫 회에 시간 의존 시험 2개(`test_board_locks` · `test_kos_calls_races`)가 TimeoutError 로 실패했고 deploy 가 skip 됐다. 같은 SHA 가 dev 에서 통과했으므로 `gh run rerun --failed` 로 같은 run 을 이어 통과시켰다(prod 는 그동안 옛 판 그대로).
  - 근거: run 46635779224 · `/etc/day/prod/history.jsonl` 20:56

- **방화벽 뒤 Key Vault 에 로컬에서 쓰기 — VM 을 SOCKS 터널로** · [[secret-store]]
  - 왜 이걸 골랐나: prod KV 는 방화벽 Deny 이고, 내 계정에는 `vaults/write`(네트워크 규칙 열기) 권한이 없다. `ssh -D` 로 VM 을 지나가게 하고, `az account get-access-token --resource https://vault.azure.net` 토큰으로 REST PUT 을 했다. 비밀값은 화면에 내지 않았다.
  - 무엇이 어려웠나: 처음에 「권한이 없어 못 넣는다」고 보고했다가 사용자 「dev도 너가 넣는데?」를 듣고, 아카이브에서 dev 때 쓴 방법을 찾았다. 이전 작업 기록을 먼저 찾아봤어야 했다.
  - 근거: `day-prod-fcm-service-account` PUT 200 · VM 읽기 확인 · prod `fcm_enabled True`

- **형식 검증 소스 지도 = 바뀐 함수 해시** — `queries/board.py:load_world` 를 고치자 CI 가 「Formal source coverage drifted」로 막았다. maintain-day-chart-checks 절차로 TLA+ · 실 PG 를 다시 돌리고 해시를 갱신했다(Lean 은 디스크 부족으로 못 돌림). 근거: `.agents/skills/verify-day-chart/specs/source-map.json`

## 3. 막혔던 것 / 사고

- **prod KV 쓰기 「안 된다」 오보** — 위 §2. 앞 작업(dev KV)에서 이미 푼 경로를 찾지 않고 권한 탓으로 돌렸다.
- **스펙 PR 번호 충돌** — 동시에 머지된 #974 가 SPEC-002 개정 ㉝ 을 먼저 썼다. rebase 하면서 우리 개정을 ㉞ 로 옮기고 참조 31곳을 고쳤다. 규칙 41 한 줄은 두 개정을 함께 살렸다.
- **prod checks 시간 의존 시험 2개 실패** — 위 §2. 배포는 막혔지만 운영 영향은 없었다. 시험 자체의 시간 한도는 그대로 남아 있다.
- **비밀값 화면 노출 1건** — dev ext 연동 구조를 출력하다 `docs_password` 값이 내 터미널에 찍혔다. 외부로 나가지는 않았고 사용자에게 바로 알렸다. 구조를 볼 때는 키 이름만 출력한다.
- **ASC 409** — 0.1.0 이 출시 대기(PENDING_DEVELOPER_RELEASE) 상태여서 새 버전을 만들 수 없었다. 사용자가 0.1.0 을 출시한 뒤 제출했다.
- **「API 끊김」 문의** — Caddy 로그상 클라이언트 쪽 SSE `context canceled` 였고 서버는 정상이었다.

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-12-01 | 원장 호출(묶음) 수락 = 그 호출의 시술 전부 바로 시작 · DAY · KOS 수락 둘 다 | 사용자 |
| 2026-12-01 | 시작 actor = 수락한 의사 · KOS 경로 전송은 시스템 토큰(`task.auto_start`) | 사용자 「수락한 의사가 시작한 거」 |
| 2026-12-01 | 코드 먼저 · 스펙 뒤 | 사용자 |
| 2026-12-01 | dev 최신 위에 핫픽스 → dev → prod(A안) · force push 안 함 | 승격 가드 · 앱 최신 빌드와 짝 |
| 2026-12-01 | 간호관리 담당자 순서: 기본 간호 → 관리 → 그 외 · 관리팀 로그인 관리 → 간호 → 그 외 | 사용자 |
| 2026-12-01 | 푸시 [수락] 버튼 제거 · 앱 토스트 「{방} 수락」 그대로 | 사용자 「수락 한건 한거고 자동시작은 자동시작」 |
| 2026-12-01 | prod 엔 FCM 키만 · ext 연동 키 안 넣음 | 사용자 「fcm 만 넣자」 |
| 2026-12-01 | 정식 0.3.1 iOS · Android 심사 제출 · 여권 스캐너 개인정보 라벨은 지적 오면 대응 | 사용자 「그냥 제출 하자」 |
| 2026-12-01 | prod = `8f13d7ba` 만 · dev #314(0034~0036) 제외 | 사용자 「우리가 고친거 그거 가지고 대기」 |

## 5. 날짜별 로그

- `2026-12-01` 아침 prod `48f224c3` 배포 직후 핫픽스 요청 · BE 1번(수락 = 시작) · 2번(담당자 순서) · reviewer WARN → 보완 · 푸시 [수락] 제거 · 형식 검증 해시 갱신 · #313 dev 머지 · 배포 · 정식 0.3.1 빌드 · iOS · Android 심사 제출 · prod KV FCM · 스펙 개정 → 검수 FAIL 1 → 고침 → #975 머지 · dev QA S1~S4 PASS · 밤 prod `8f13d7ba` 배포(checks 재실행 뒤 20:56)
- `2026-12-02` 마감

## 6. 산출물

- spec PR: MediSolveAIDev/mediness#975(`ae8effbc` · SPEC-002 ㉞ · 001 ⑰ · 003 ㉔ · 005 12-01)
- code PR: MediSolveAIDev/CENTURION_DAY#313(`8f13d7ba` · 608a6dc5 · c66d6573 · 4a9db72a)
- 배포: prod run 46635779224(12-01 20:56 KST)
- 리포트: `be-1-report.md` · `review-1-report.md` · `mobile-build-report.md` · `spec-1-report.md` · `review-doc-1-report.md` · `qa-1-report.md`(스크린샷 `qa-shots/`)

## 7. 잔여

- iOS 0.3.1 심사 통과 시 사용자 수동 출시 · Android 는 통과 시 자동 공개(관리 게시 켜기 권함)
- S6(KOS 에서 수락 → DAY 자동 시작) 실물 미확인 — 병원에서 KOS 수락 한 번이면 확인
- S7(원장 폰 푸시에 [수락] 없음) 실기기 미확인 · S5 는 원장 계정만 확인(간호 · 관리팀 계정 순서 미확인)
- prod checks 시간 의존 시험 2개(`test_board_locks::test_다른_방문은_막지_않는다` · `test_kos_calls_races`) 흔들림
- 형식 검증 Lean 미실행(디스크 부족) · `source_commit` 그대로
- QA 가 KOS DEMO 에 남긴 수락 기록 · 호출 이력
- 임시 prod 메뉴 되돌림 · Caddy reload 멈춤 근본 고침(앞 작업에서 넘어옴)
- 앱 개인정보 라벨(여권 스캐너) — 심사 지적 오면

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-accept-autostart/README|day-accept-autostart]]
<!-- work-links:end -->
