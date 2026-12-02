
# 재개 노트 — day-write-transaction (day)

**지금**: **마감 — 아카이브 중**. #318 dev `03262824` · #977 `a41bcaec` · #978 `0486be1d` · Delivery #315 ~ #317 CLOSED(#316 · #317 conformant · #315 A6 · A9 undetermined) · SUMMARY 작성 → archive-work.sh → 개념 보강 → profile PR. **prod = 사용자 12-02 저녁**(배포 뒤 명동점 `--stage pen_chart`)
**다음**: backend 고침 1 완료 → 고침 2(`code-fix-2-be-instructions.md`) 발주 → 코드 검수 2 → check.sh → Code PR → (다음 작업) **DAY 원장 쓰기 — 예약 상세 15개 · 데스크 수납을 「DAY 가 값을 쓰고 → KOS → 실패면 되돌림」으로 · DAY 단독 운영** SPEC 부터

세팅: `scripts/new-work.sh day day-write-transaction` · 설정 SSOT `config/projects/day.json`
코디handle: `term_6213a04f-9d8a-432c-ba62-afbae70755eb`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서` (브랜치 `kknaksss/day-동의서` — 작업 slug 와 이름이 다르다. 처음엔 펜차트 작업으로 열렸다가 범위가 쓰기 원칙 전체로 넓어짐)
- 조사 기준: CENTURION_DAY `origin/dev` = `8f13d7ba` · mediness `origin/main` = `ae8effbc`

## 1. 지금

- [~] backend 고침 1(미결 · 데모) → 고침 2(검수 1 FAIL 7 · WARN 17)
- [ ] 코드 검수 2 → check.sh → Code PR(CENTURION_DAY → dev) → spec-sync(§2.2.0 A6 · W13 범위 밖 한 줄)
- [ ] **다음 작업(별도 slug)**: 예약 상세 15개 · 데스크 수납 = DAY 가 visit · customer 행을 직접 쓰고(id · 중복 검사 · 점유 판정 DAY) → KOS → 실패면 되돌림 · 동기화가 그 행을 덮지 않게 · KOS 없는 병원 = KOS 단계만 뺌(사용자 12-01 「우리 db 에 쓰고 그 값을 kos 에 넣는다」 · 「다음 작업으로」)
- [!] 레퍼런스: 이미지(`*/images/`) · HAR 은 커밋 안 함(12-01 사용자 · `.gitignore`). 올라가는 것 = README · fetch_pen.py · catalog.json 2개. 시드 이미지 = **환경별 Azure 블롭에 미리 올림**(12-01 사용자) · DB 는 URL 아니라 블롭 키(`visit_photo.file_key` 선례) · prod 순서 = 블롭 업로드 → 확인 → migrate-prod. 스펙에서 정할 것: 블롭 경로 규칙 · 마이그레이션이 dev/prod 행을 가르는 방법 · 업로드는 코디 스크립트(prod 는 실행 전 확인)
- [!] **KOS HAR 은 이제 메인 로컬 `reference/2026-12-02-kos-har/` 한 곳**(107개 · INDEX.md 「KOS 경로 → HAR」 · build_index.py · 12-02 사용자) — 원본(Downloads · 날짜 폴더 · 워크트리)은 아직 안 지움
- [!] HAR 원본 `/Users/kknaks/Downloads/펜차트 실작성2.har` → 레퍼런스에 `펜차트 저장(업로드).har` 로 복사함. `펜차트 실작성2.har` · `실작성3.har`(레퍼런스 안)은 같은 파일(md5 같음) · 업로드 요청 없음

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-01 | **원칙 1 계정** — 동기화(읽기) = 시스템 · 작성(쓰기) = 그 직원. ext 작성은 `X-Ext-Staff-Id`(DAY 직원 id · 필수 — 외부 시스템이 ext 직원 목록으로 매핑해 둠). 자동 조작만 시스템. 직원 토큰 없으면 「직원 로그인 필요」 실패 · 시스템 대신 보내기 없음(대신 로그인 = 비밀번호 보관이라 안 함 · 토큰 12시간이라 드문 예외) | 사용자 |
| 2026-12-01 | **원칙 2 경로** — DAY → KOS 쓰기는 쓰기 큐 하나(`external_outbox`). 큐 밖 직접 호출(사진 · 여권 · 공지) · `partner_outbox` 없앰. 큐를 파일 업로드형 · 병원 단위 쓰기로 넓힘 | 사용자 「지금 안 잡으면 계속 어긋날 것」 |
| 2026-12-01 | **원칙 3 판정** — KOS 2xx = 성공 · 4xx = 실패. 2xx 면 바로 그 API 를 다시 불러 확인 · DAY 사본 맞춤(10초 동기화 안 기다림). 이미지는 다시 읽기로 id 찾기 | 사용자 「200 을 믿고 다시 api 요청해서 확인」 |
| 2026-12-01 | **원칙 4 트랜잭션** — 쓰기 한 건 = DAY + KOS. KOS 실패면 우리도 실패. 시간 초과 · 5xx 만 `unknown` → 동기화 마무리 | 사용자 |
| 2026-12-01 | **원칙 5 ext** — ext `POST /reservations` 제거. 외부 예약은 예약 요청 스레드로만 | 사용자 「ext 에서 예약을 하는게 웃긴데」 |
| 2026-12-01 | 이관 범위 = 펜차트(새로) + 비포애프터 + 여권 + 공지 + ext 3종 + 현황판 쓰기 즉시 확인(복귀 10초 문제) 한 작업으로 | 사용자 |
| 2026-12-01 | 펜차트 = KOS 동의서 템플릿. 테이블 셋: 카테고리 · 템플릿(`fileName` 필수 — KOS 작성 화면이 fileName 으로 고름) · 서명본(외부 테이블이 바라봄). 시드 마이그레이션 dev = 데모(카테고리 5 · 템플릿 7) · prod = 명동점(5 · 64) + 이미지 | 사용자 |
| 2026-12-01 | research-1 §9 — 사용자 「나머지는 추천으로」: **A** 화면 요청은 KOS 결과를 최대 6초 기다림 · 넘으면 `unknown` → SSE 마무리 · ext 는 202 + 상태 폴링 / **C** `X-Ext-Staff-Id` = DAY 직원 uuid 필수 — 연동처에 먼저 알림 → 값 확인 → 배포 / **D** ext `POST /reservations` 제거 전 prod `event_log` `ext_reservation` 행 수 읽기 1회 / ② 토큰 없으면 바로 실패 / ⑤ 4xx = failed · 5xx·시간 초과 = `unknown` · 재전송 없음 / ⑥ [다시 시도] 없앰 / ⑦ 여러 장 = 한 건(하나 실패면 전부) / ⑧ 큐에 새 순서 키 칸 · 한 행 여러 호출 / ④ 문진 제출 공개 키 예외 · ⑩ 데모 시드·백필·로그인 범위 밖 / ⑭ 다시 읽기 1초×6초로 통일 / ⑯ 서명본 파일 이름 32 hex / ⑱ ext 동의서 캐시 2테이블 → 새 테이블 / ⑲ 블롭 용도 `agreement` 신설 / ⑳ 시스템 계정 이미지 읽기 권한은 데모에서 확인 뒤 | 사용자 |
| 2026-12-01 | **E 펜차트 시드 = 백필(`runtime.backfill`)에 펜차트 단계 추가** — KOS 템플릿 · 카테고리 읽기 → 이미지 블롭 → upsert. 마이그레이션은 테이블만. dev = 데모 · prod = 명동점에 같은 명령. (앞의 「블롭 미리 올림 · 마이그레이션 포함」을 대체) | 사용자 「시술 상품 · 고객정보 다 스크립트 있었는데」 |
| 2026-12-01 | **예약 취소 = 내부 `schedule/reservation/v1/commands/cancel-reservation` `{scheduleId, reason: "CANCELED"}`**(응답 `{eventId}`) · 부도(`NO_SHOW`)는 안 씀 · 공개 경로 대체 | 사용자 · HAR `예약취소.har` |
| 2026-12-01 | **고객 펜차트(서명본) 삭제 = `image/visitor-image/v1/commands/delete-visitor-images` `{ids: [KOS 이미지 id]}`**(응답 `{}`) — 사진 삭제와 같은 경로. 양식(템플릿) 삭제는 범위 밖(KOS 관리) | HAR `펜차트삭제.har` |
| 2026-12-01 | **ext 상담 메모 = KOS 상담 카드의 「상담 메모」**(공개 `update-schedule-consultation-info` 로 넣은 값이 그 칸에 보임 — 사용자 스크린샷). 내부 경로: 고치기 `consultation/v1/commands/change-consultation-information {consultationId, consultationStartedDateTimeUtc, content{text}, counselorIds, doctorIds}`(칸 전체를 보냄 · 응답 `{}`) · 새로 `create-consultation`. 한 예약에 상담이 여럿일 수 있음([상담 추가하기]). 기본값(추천): 그 예약의 **가장 최근 상담**을 읽어 나머지 칸은 그대로 · `content.text` 만 바꿔 고침 · 상담이 없으면 새로 만듦 | 사용자 · HAR `상담저장.har` · `상담수정새로추가.har` |
| 2026-12-01 | **공개 API 남김 = 문진 3개만**(`visitor/open/v1/queries/get-visitor-questionnaire` · `…/get-questionnaire-agreements` · `…/commands/submit-visitor-questionnaire` — 고객 쓰기 예외 · 11-26 SPEC-007 고침 6 그대로). 고객 방문 이력 `schedule/open/v1/queries/get-schedules-by-visitor`(ext_sync)는 내부(시스템) **`schedule/v1/queries/get-schedule-summaries {visitorId, sort{by: startDateTimeUtc, order: DESC}}`** 로 — 근거 HAR `펜차트 실작성2.har`(이미 있음). 응답에 예약 그룹 · 구역 · 점유 자원 칸이 안 보임 → 스펙에서 `_history_rows` 가 쓰는 칸과 대조, 모자라면 `get-schedule-detail` 보충. ext 예약 대조 쪽 사용은 `POST /reservations` 제거로 없어짐 | 사용자 「나로 가자」 |
| 2026-12-01 | **KOS 없는 DAY 단독 운영 대비** — 연결 없는 병원 = 쓰기 DAY 만 · 큐 없음 · 바로 confirmed · 같은 응답 모양. 펜차트 원장 = DAY 테이블 · 블롭(KOS 는 덧붙임). 업체 칸 금지 · KOS id 는 external_ref 만. ext 는 KOS 존재를 모름. planner 에 추가 지시 보냄 | 사용자 「나중에 kos 는 제거하고 독자 day 로 운영」 |
| 2026-12-01 | **코드 착수 직전 CENTURION_DAY `origin/dev` 최신 fetch → 그 sha 위에서 코드 워크트리 · alembic head 확인** | 사용자 |
| 2026-12-01 | 검수 1 FAIL → 코디 기본값(사용자 「추천으로」): **F1 ⓐ 반영 대기(pending·sent·unknown) 중 같은 대상 KOS 쓰기 = 409**(D52 일반화 · 규칙 22 고침) · F2 `signed_agreement.status` 뺌 · 행은 confirmed 때 · id 미리 정해 202 · F3 옛 글 긋기 · W2 여러 호출 중간 4xx = 보상 없음 · failed(기본값) · W3 상태 값 네 개 통일 · W4 6초 안 실패 = 응답만 · W-9 빈 상담 메모 = 비우기 · P2 정기 동기화 없음 · P1 범위 밖 | `review-doc-1-report.md` · `planner-fix-1-instructions.md` |
| 2026-12-01 | **ext 상담 메모 대상 = 그 예약의 첫 상담**(가장 최근 아님) — 코디 데모 실물: 일정 `consultation.consultationMemo` = 첫 상담 `content.text` · 최근 상담 고쳐도 안 바뀜 · 첫 상담 고치면 바뀜. (데모 테스트 고객 상담 2건에 시험 글자 남음) | 코디 실물 12-01 |
| 2026-12-01 | config `day.json` data_rules 쓰기 줄을 새 원칙으로 고침(검수 1 주의) | 코디 |
| 2026-12-01 | code 1 웹 계약 확정(`code-1-contract-web.md` — write_status · 6초 안 실패 = 도메인 예외 · SSE write_settled = 6초 뒤만 · kos_failed 유지 · retry 경로 제거 · 사진 KOS 미반영 없앰) · 앱 해석 확인(pending = 성공 토스트 없음 · 차트 pending 쓴 줄 유지 · 새 오류 코드 글자 = OQ-W-5 비움) | frontend 제안 · mobile 보고 · 코디 |
| 2026-12-01 | 차트 정형 검증(verify-day-chart · TLA+ · Lean · source-map hash) drift — A 가 `_world` · `_finish` · `external_outbox` 를 바꿔 test_verification_formal 4건 실패 → **backend 에 스킬 폴더 갱신 허락**(maintain-day-chart-checks 절차 전부 · 모델 검토 → hash → 정상 · 고의 오류 · 실제 DB · 상태도 재생성 · 약화 금지 · 못 돌리면 blocked 로 hash 안 고침) · reviewer 가 따로 검수 | backend 질문 · 코디 |
| 2026-12-01 | **A6 = (a)**: KOS 연결 없는 병원의 예약 상세 쓰기 15개는 지금처럼 503 `kos_unavailable` 유지 — DAY 단독 예약 상세(새 고객 · 중복 검사 · 점유 자원)는 **별도 SPEC 필요**(이번 범위 밖). 연결 없는 갈래는 DAY 가 원장인 쓰기(현황판 · 사진 · 공지 · 펜차트)만. SPEC 000 §2.2.0 에 이 범위를 적는 spec-sync 필요(Code PR 뒤) | backend 질문 · 코디(사용자 「KOS 제거 생각해」 = 대비 · 이번에 짓기 아님) |
| 2026-12-01 | **원칙의 뜻(사용자 확인)**: 「우리 DB 에 쓰고 그 값을 KOS 에 넣는다」 — 현황판 · 사진 · 여권 · 공지 · 메모 · 펜차트는 이번에 이 꼴(DAY 값 준비 → KOS → 확정/버림). **예약 상세 15개 · 데스크 수납은 지금 KOS 가 만들고 동기화로 들어오는 구조라 다음 작업으로**(DAY 가 행 직접 · 중복 검사 · 점유 판정 · 동기화가 안 덮게). 동기화는 KOS → DAY 한 방향(사본 덮음)임을 확인 | 사용자 「다음 작업으로 가자」 |
| 2026-12-02 | 레드팀 1 처리 기본값(코디): H5 민감 칸(여권번호 등) 큐에도 암호화 · 마무리 뒤 비움 · M3 빈 상담 메모 = 데모로 KOS 가 비우는지 확인 뒤 결정 · M5 범위 밖 유지(토스트만) · M13 웹 새 예약 멱등 키 + unknown 은 get-schedule-summaries 로 찾아 묶기 · M14 Skipped 있으면 409 reservation_not_linked · L6 429 · 408 = unknown · L2 데모로 개인정보 쓰기 다른 칸 지워짐 확인 | `redteam-1-report.md` · `code-fix-4-be-instructions.md` |
| 2026-12-02 | 앱 반영 대기 마무리 = 앱 /api `GET /api/writes/{writeId}`(ext 와 같은 네 값 · 같은 서비스) + 앱 쓰기 응답에 writeId → 앱이 1초 간격 조회(mobile 질문 · 코디) · 503 kos_unavailable 웹 토스트 = 기존 KOS_FAILED_MESSAGE 재사용(frontend 질문 · 코디) | 코디 |
| 2026-12-02 | **밤새 진행 순서(사용자 「내일 아침까지」)**: backend 고침 4 → mobile 고침 2(앱 /api/writes 1초 조회) → **최종 fable 점검**(opus 코드 검수 3 생략 · 최소 정보 = 코드 · `~/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/`(API.md · openapi.json · HAR) · SPEC · 레드팀 1 높음/중간 재확인) → 고침 → check.sh 전체 → Code PR(머지 안 함). 워커 질문 = 코디 기본값 · 사용자 몫(시스템 기기 · 머지 · 배포 · 앱 업로드)은 pending | 사용자 |
| 2026-12-02 | verify-day-chart DB 대조가 M14(외부 id 없음 = 409) 때문에 못 돎 → 고침 4 = blocked 표기(TLC 모델 · Lean · staged TLC · PG 회귀) · **고침 5 에 하니스 (1)**(시나리오 외부 id + 가짜 worker · DB 대조 = ChartSaveStaged 기준 · 이 PR 안) · 차트만 M14 예외(3)는 금지 | backend 질문 · 코디 |
| 2026-12-02 | 레드팀 2 처리: W1 · W2 · W3 · 하니스 · 낮음 기계적 = 고침 5 / W4(연결 없는 병원 예약 503) = 범위 밖(다음 작업) · spec-sync / W5 ~ W7(개인정보 · 새 고객 · 여권 사진 본문 ≠ KOS 명세) = dev 부터 운영 꼴 · 이번엔 안 바꿈 · dev 확인 필요로 남김 / W8 get-consultation = 데모 확인됨 | `redteam-2-report.md` · 코디 |
| 2026-12-02 | 문서 검수 1 FAIL → **code 고침 6**(P3 Idempotency-Key 를 병원 + 키로 · 다른 예약 같은 키 = 409 idempotency_conflict · 500 결함) PR #318 에 얹음 · 문서 고침(F1 ~ F3 · W) · **ext 폴링 간격 = 1초 · 최대 180초**(앱과 같게 · 코디) · 명동점 KOS 웹 예약 화면 정상(VM 프록시 · imkrmin · 재시도 · 오류 0) · prod DAY 로그 WARNING/ERROR 0 · 쓰기 큐 24h 재시도 · 실패 0 | 코디 |
| 2026-12-02 | qa 로컬 웹: **M1 상담 만들기 PASS**(create-consultation confirmed) · **[복귀하기] · 현황판 409 미검증**(데모 오늘 예약에 시술 대기 · 시술권 없음 · 새 구매 금지 · 시드 스크립트는 공유 시스템 계정 필요) → **dev 배포 뒤 사용자 e2e 첫 항목** | qa · 코디 |
| 2026-12-02 | prod 원장 호출 거짓 실패(KOS 9초 안 수락) = **PR #318 에 고침 10 C**(KOS 가 이미 넘어감 · ready 이후 + doctors = confirmed · 별도 prod 핫픽스 안 함) | 사용자 「그렇게 가자」 |
| 2026-12-02 | 배포 = **dev 만** · 토스트 글자 = 코디 표(conflict · staff_login_required · blocked · unknown_timeout · unsupported · 500) · 문서 2개 = profile 레포 · 연동처 전달 = 사용자 슬랙 완료 · W1(미리 붙은 원장 선수락) = 그대로(운영 데이터 문제 없음 · DAY 180초 반영 중만) | 사용자 |
| 2026-12-02 | 확정 스레드에 외부 새 글 → 「예약 요청」 목록에 다시 띄움(상태 확정 그대로 · 읽으면 빠짐 · 빨간 점 조건) = (가)만 · #318 에 | 사용자 「가만 해도 되지 않아」 |
| 2026-12-01 | ext 펜차트 흐름: 목록 → 외부 작성(새 탭) → 저장(블롭 + 큐) → 확인 → 서명본 기록 → 외부는 상태 URL 폴링 | 사용자 |

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| reviewer(코드 검수 1) | `term_3b248fa1-5213-4a2f-b07d-109cfc0c7aa8` | `task_2e06689cee6a` | `ctx_5ada1fba12a9` | `review-code-1-instructions.md` | 완료 → FAIL 7 · WARN 17 → `code-fix-2-be-instructions.md`(고침 1 끝나면 발주 · W13 = 범위 밖 · W16 = 코드로) |
| frontend(code 고침 1 · 레드팀 H4 · M6) | `term_7c6917f3-28e7-4470-adca-686ebb67eb29` | `task_5888e7499571` | `ctx_ab131d846c90` | `code-fix-1-fe-instructions.md` | 완료 → pytest 117 · node 25 |
| mobile(code 고침 1 · 레드팀 H3 · L10) | `term_b6ba4929-349a-4ad0-adfe-8010594603da` | `task_9aac60815c35` | `ctx_5c5777a942df` | `code-fix-1-app-instructions.md` | 완료 → analyze 0 · 41 통과 · build ios · 미결 = 반영 대기 화면 자동 마무리 → backend 고침 4 에 앱 GET /api/writes/{writeId} + 응답 writeId 추가(코디) → 그 뒤 mobile 고침 2(폴링 1초) |
| reviewer · 레드팀(fable) | `term_04d1c8d6-ce90-4ab3-9da4-1a29d5ce06f6` | `task_91cd495ea3ba` | `ctx_8ac85afcd914` | `redteam-1-instructions.md` | 완료 → `redteam-1-report.md` FAIL(높음 6 재현 · 중간 14 · 낮음 12 · API 190 · KOS 72 · HAR 9) |
| backend(code 고침 11 · 확정 스레드 새 글 목록) | `term_6bf08eae-14c8-45b1-b461-f0a63e242425` | `task_b747630522ee` | `ctx_bc9fe5fdf25c` | `code-fix-11-be-instructions.md` | 완료 → #318 `28f5a10e` · check 3650 |
| planner(SPEC-008 U-1 개정 ③) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_1e17b7d38154` | `ctx_35c5f745726f` | `planner-fix-8-instructions.md` | 완료 → #977 `508fdc75` · lint 0 |
| frontend(고침 3 · 목록 확정 배지) | `term_e64394dd-c81e-4f95-bfcc-faf755cf96aa` | `task_7a11f9bd2c64` | `ctx_07163c98dde5` | `code-fix-3-fe-instructions.md` | 완료 → #318 `3e773f94` |
| frontend(토스트 글자) | `term_e64394dd-c81e-4f95-bfcc-faf755cf96aa` | `task_ab2686cfa044` | `ctx_f005a9746cd4` | `toast-1-instructions.md` | 진행 |
| mobile(토스트 글자) | `term_34cc8576-0abe-43eb-a842-70bf302cf485` | `task_14cc3c8ea86f` | `ctx_67db7a56c7f1` | `toast-1-instructions.md` | 진행 |
| backend(code 고침 10 · 호출 C) | `term_6bf08eae-14c8-45b1-b461-f0a63e242425` | `task_a1a2e51d0902` | `ctx_3e053d6f9fbe` | `code-fix-10-be-instructions.md` | 완료 → #318 `f3c69c13` · check.sh 3646 |
| researcher(prod 원장 호출 조사 · opus) | `term_cecff700-060f-441e-a184-5fae1ac96773` | `task_3b0dc4b9c0ed` | `ctx_316c081b70ca` | `prod-call-1-instructions.md` | 완료 → `prod-call-1-report.md` |
| backend(code 고침 9 · 시스템 sign-in 연쇄) | 〃 | `task_f8b9e6481fff` | `ctx_b1496cde0f84` | `code-fix-9-be-instructions.md` | 완료 → #318 `ff479d55` · sign-in 5 → 0 |
| qa(실물 2 · 복귀하기) | `term_bde06de4-c171-43b0-9433-fd6b7256fd20` | `task_74e9ada18c18` | `ctx_596914087ed8` | `qa-2-instructions.md` | 완료 → 복귀하기 2.06 ~ 2.20초 · F1 |
| reviewer(코드 검수 3 · 다시) | `term_166876c7-4c14-4f4a-aa12-8a042bf9d63c` | `task_a7a5b38af36d` | `ctx_5ca7e391834c` | `review-code-3-instructions.md`(범위 1561f183..f3c69c13) | 완료 → **PASS** · W1 · W2 |
| backend(code 고침 6 · 7 · 8) | 〃 | `task_7d33c24dbbaa` · `task_ccb68b23acd4` · `task_bb76dc874db9` | | `code-fix-6/7/8-be-instructions.md` | 완료 → #318 `9eb5e5a0` · `94adccfd` · `cf2eba05` |
| frontend(code 고침 2) | `term_7c6917f3-28e7-4470-adca-686ebb67eb29` | `task_e02d19c2c9fd` | `ctx_e8141ba6980f` | `code-fix-2-fe-instructions.md` | 완료 |
| researcher(문서 2개) | `term_b1334f95-8f94-4af3-918b-c3e305d7f8e2` | `task_902b1294d837` · `task_d35c9e6039bb` | | `docs-1/2-instructions.md` | 완료 → `reference/2026-12-02-day-write-principles/` 공지 · 안내 · 문서 검수 1 F1 ~ F3 · W1 ~ W9 · NOTE N2 ~ N6 반영 · 미커밋 |
| frontend(code 고침 2 · O2) | `term_7c6917f3-28e7-4470-adca-686ebb67eb29` | `task_e02d19c2c9fd` | `ctx_e8141ba6980f` | `code-fix-2-fe-instructions.md` | 완료 → `code-fix-2-fe-report.md` · node 50 · 409/외부 대기 상세 다시 읽기(`resWaitElsewhere`) · 반영 대기 고르기 잠금 · `#modal-root` 확인 창 실패 뒤 상세 다시 읽기 · 미커밋 → backend 고침 6 커밋에 함께(12-02 지시) · **500 토스트 = 틀 없음 · 글자 안 지음 → OQ(사용자)** |
| qa(로컬 웹 실물) | `term_bde06de4-c171-43b0-9433-fd6b7256fd20` | `task_302b4fc9ca0f` | `ctx_e65348d21267` | `qa-1-instructions.md` | 완료 → `qa-1-report.md` · 스크린샷 55 · M1 PASS · B1 · B2 · O1 · O2 · 복귀하기 · 사진 미검증 · (local) 해제 |
| planner(spec-sync 1 · 2) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_f84f17865bca` · `task_b9e0a4dad671` | | `planner-spec-sync-1/2-instructions.md` | 완료 → `f68e5ce8` · `07da522a` → #977 · 검수 6 FAIL Y1 · Y2 → 고침 확인(코디) |
| backend(code 고침 5) | `term_6bf08eae-14c8-45b1-b461-f0a63e242425` | `task_3d8d34efbfc3` | `ctx_82724dba0084` | `code-fix-5-be-instructions.md` | 완료 → check.sh 3620/0 · 하니스 blocked 해소 |
| reviewer · 최종 레드팀 2(fable) | `term_04d1c8d6-ce90-4ab3-9da4-1a29d5ce06f6` | `task_904610d83502` | `ctx_ef64728b2eca` | `redteam-2-instructions.md` | 완료 → WARN(PR 가능) · KOS 쓰기 26/31 · 읽기 38/41 명세 · 파서 매핑 실패 0 |
| mobile(code 고침 2 · 1초 조회) | `term_b6ba4929-349a-4ad0-adfe-8010594603da` | `task_30992ccf9f2e` | `ctx_8a4b6bceb36a` | `code-fix-2-app-instructions.md` | 완료 → analyze 0 · 73 통과 · iOS 빌드 |
| backend(code 고침 4 · 레드팀 + Taut) | `term_6bf08eae-14c8-45b1-b461-f0a63e242425` | `task_4f5e05f3ab78` | `ctx_fc7b0879025f` | `code-fix-4-be-instructions.md` | 완료 → `code-fix-4-be-report.md` · check.sh 전체 통과 · 3607/0 · 데모 M3(KOS 가 빈 글로 비움 → SPEC 대로 보냄) · L2(다른 칸 안 지워짐) · M1 데모 못 함(상담 없는 예약 없음 · 단위 테스트로 HAR 대조) |
| backend(code 고침 3) | 〃 | `task_717d4a9c5ea2` | `ctx_2caf3fc3bac1` | `code-fix-3-be-instructions.md` | 완료 → 3560/0 · Taut 16 남음 |
| reviewer(코드 검수 2) | `term_3b248fa1-5213-4a2f-b07d-109cfc0c7aa8` | `task_619c7f47b1c2` | `ctx_af09f8aeb86f` | `review-code-2-instructions.md` | 완료 → FAIL 4 · WARN 11 · 검수 1 지적은 다 고쳐짐 · OpenAPI 일치 · pure 2601 통과 |
| backend(code 고침 2) | `term_6bf08eae-14c8-45b1-b461-f0a63e242425` | `task_a685dba4b71d` | `ctx_52f13de55204` | `code-fix-2-be-instructions.md` | 완료 → `code-fix-2-be-report.md` · 3544/0 |
| backend(code 고침 1) | 〃 | `task_86cd3f7fa808` | `ctx_3b9b5ba27e45` | `code-fix-1-be-instructions.md` | 완료 → `code-fix-1-be-report.md` · 3530/0 · 데모 표 |
| backend(code 1) | 〃 | `task_e33d4805de1d` | `ctx_43afcc581cdc` | `code-1-instructions.md` + be-brief | 완료 → `code-1-be-report.md` · 3520 통과 · migration 0037 ~ 0039 · verify-day-chart updated · 실결함 7 고침 |
| frontend(code 1) | `term_7c6917f3-28e7-4470-adca-686ebb67eb29` | `task_92c4ebc78815` | `ctx_e66edacd69b6` | `code-1-instructions.md` + fe-brief | 완료 → `code-1-fe-report.md` · pytest 85 · node 28(깨끗한 사본) · backend 몫 4건 전달(web_errors · PHOTO_MESSAGES · 옛 kos-retry 테스트 2 · 공지 write_status) |
| mobile(code 1) | `term_b6ba4929-349a-4ad0-adfe-8010594603da` | `task_88680570e197` | `ctx_96c284dd50f3` | `code-1-instructions.md` + app-brief | 완료 → `code-1-app-report.md` · analyze 0 · 128 통과 · build ios 통과 · 코디 확인: pending = 성공 토스트 없음 · 차트 pending 쓴 줄 유지 = 맞음 |
| planner(Delivery 1) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_636176d0be2d` | `ctx_d7b73baa8809` | `planner-delivery-1-instructions.md` | 완료 → `delivery-1-report.md` · #977 · #315 ~ #317 |
| reviewer_doc(검수 5) | `term_7612fdd4-5c66-4145-980a-ed88d025dbd4` | `task_1897f9962bb9` | `ctx_4f14c411d53b` | `review-doc-5-instructions.md` | 완료 → **PASS** · L1 L2 L5 = Delivery 0 · L3 L4 L6 = WP |
| planner(고침 4 · dev 동기화) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_ed56a4036ccd` | `ctx_ea8708828e6a` | `planner-fix-4-instructions.md` | 완료 · 새 KOS 호출 7행 N-1 ~ N-7 → 000 §2.2.9 · 옛 계약 0 |
| reviewer_doc(검수 4) | `term_7612fdd4-5c66-4145-980a-ed88d025dbd4` | `task_b42864d8e6a5` | `ctx_5b4a19b1c879` | `review-doc-4-instructions.md` | 완료 → FAIL(X1 ~ X4 옛 줄 · 새 결정 없음) |
| planner(고침 3) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_08d84a75f0e1` | `ctx_396db3e62151` | `planner-fix-3-instructions.md` | 완료 |
| planner(고침 2) | 〃 | `task_9c649a003bd0` | `ctx_3088c0bc3162` | `planner-fix-2-instructions.md` | 완료 · 검수 3 = R/N 확인 · grep 옛 계약 0 |
| reviewer_doc(검수 2) | `term_7612fdd4-5c66-4145-980a-ed88d025dbd4` | `task_6d2e534abed7` | `ctx_cf6212bfdff5` | `review-doc-2-instructions.md` | 완료 → FAIL(F3 잔존) · N2 새 코드 `reservation_not_linked` · N1 순서 = conflict → staff_login_required |
| planner(고침 1) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_8b436401a2b2` | `ctx_7d8ce3ee80a0` | `planner-fix-1-instructions.md` | 완료 |
| reviewer_doc(검수 1) | `term_7612fdd4-5c66-4145-980a-ed88d025dbd4` | `task_8e96eceb63d0` | `ctx_47e9e50a649c` | `day-write-transaction-review-doc-brief.md` | 완료 → FAIL · release |
| planner(SPEC 1) | `term_0e6a4a0c-8e45-432e-8596-3bc431a45452` | `task_d2253b1b5612` | `ctx_07dfd9b3c890` | `day-write-transaction-spec-brief.md` | 완료 → `planner-1-report.md` · 고침 때 재사용 · spec 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(`ae8effbc`) |
| researcher(fable) | `term_a1af4c60-8787-4be6-ab8f-76f2cad2fbf2` | `task_579eb8803db6` | `ctx_ac862598de2d` | `day-write-transaction-research-brief.md` | 완료 → `research-1-kos-calls.md` · release 함 |

run: `run_87ee1888919b`

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- Code PR: MediSolveAIDev/CENTURION_DAY#318(`1561f183` · → dev · 머지 안 함 · 코디 check.sh 통과)
- SPEC PR: MediSolveAIDev/mediness#977(draft · `40ccb38e` + `09747d1e` · 머지 안 함)
- Delivery: MediSolveAIDev/CENTURION_DAY #315 · #316 · #317(승인)
- 리포트: `research-1-kos-calls.md` · `review-doc-1 ~ 5-report.md` · `delivery-1-report.md`
- 레퍼런스: `reference/2026-12-01-pen-chart/` — `demo/` · `myeongdong/`(catalog.json + images) · `fetch_pen.py` · `README.md` · HAR 4개(미커밋)

## 5. 이력 (최신이 위)

- `2026-12-01` 사용자 「스펙 → 이슈(머지 없이 승인) → 코드 · 이슈 크게 · 각 과정 검수 · ext 스웨거도」 → planner SPEC 1 발주
- `2026-12-01` researcher(fable) 발주 — DAY ↔ KOS 호출 전수조사
- `2026-12-01` 원칙 5줄 확정 · 펜차트 흐름 · 범위 확정
- `2026-12-01` KOS 펜차트 원본 받음(imkrmin · 데모 7 · 명동점 64 · 읽기만 · `(local-ref)` 로그인 해제) · 작성→저장 HAR 분석(presigned → S3 PUT → register-visitor-images `source=AGREEMENT`)

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
