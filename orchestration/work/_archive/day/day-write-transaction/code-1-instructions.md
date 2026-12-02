# [code 1루프] Delivery #315 A · #316 B · #317 C 구현 — backend · frontend(웹) · mobile(앱) 공통 지시

너는 이 지시서를 받은 **한 층의 워커**다(브리프 제목의 `[backend]` · `[frontend]` · `[mobile]`). **앞 맥락이 없다.** 이 파일 + 네 브리프 §5 · §8 · §9 만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/<네 역할>/role.md`(+ 같은 폴더)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` — branch `kknaksss/day-write-transaction` = `origin/dev` **`dbd930fb`**(최신 · 코디가 착수 직전 fetch 확인 · migration head 0036). `AGENTS.md` 먼저. **세 워커가 같은 워크트리를 나눠 쓴다** — 네 allowed_paths 밖은 절대 건드리지 마라(backend = `backend/` 중 `backend/day/routers/`(api 제외) · `templates/` · `static/` · `styles/` 밖 + `backend/migrations/` · `docs/development/` · `AGENTS.md` / frontend = 그 화면 자리 + 화면 테스트 · `scripts/frontend/tests/` / mobile = `app/`). 남의 파일이 바뀌어 보여도 되돌리지 마라.
- **커밋 · push · PR 금지**(코디 몫). **migration 은 backend 만** — 0036 뒤로 이어 붙이고 downgrade 를 같이 쓴다.

## 1. 계약 · 범위 SoT

- **Delivery Issue 3개 본문** — `gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`: **#315 A 쓰기 원칙 · 쓰기 큐** · **#316 B ext** · **#317 C 펜차트**. 각 본문의 target_delta · acceptance · non_goals · review_surface · execution(code surface · phases · verification · rollback · open_questions)이 범위다.
- SPEC(계약 원천 = mediness draft PR #977 `40ccb38e` + 발행 커밋 `09747d1e`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/` — **정본 = spec-000 §2.2**(원칙 ① ~ ⑤ · 2.2.0 연결 있는 / 없는 병원 · 상태 · 큐 행 · 409 · 검사 순서 · 2xx 뒤 다시 읽기 표 · 케이스 매트릭스 2.2.8 · dev 동기화 2.2.9 N-1 ~ N-7) · 001 ⑱ · 002 ㉟ · 003 ㉕ · 006 ⑱ · 007 고침 11 · 008 개정 ② · **009 펜차트**. **SPEC 에 없는 동작 · 화면 글자를 짓지 마라**(글자 OQ-W-5 · P6 는 비워 둠 · 기존 글자 재사용만).
- 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/` — `research-1-kos-calls.md`(호출 전수 · 코드 자리 — `8f13d7ba` 기준이라 줄 번호는 `dbd930fb` 에서 다시 찾아라 · **목록 밖에서 FAIL 이 난다 — 쓰는 곳을 전부 grep**) · `delivery-1-report.md`(계약 이름 고정 표) · `_RESUME.md` §2(결정 표)
- KOS 실물(경로 · 칸만 · 서명 값 · 토큰 · 고객 이름 옮기지 마라): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-01-pen-chart/` — HAR 들 · `demo/catalog.json` · `README.md`

## 2. 계약 이름(고정 — delivery-1-report 「BE ↔ 웹 · 앱 · ext 계약」 그대로)

- 쓰기 결과 네 값 `pending` · `unknown` · `confirmed` · `failed` — 화면 `writeStatus` · 앱 `writeStatus` · ext `status` · `GET /api/ext/writes/{writeId}` 같은 뜻.
- 오류 코드: `kos_rejected` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · 409 `conflict`(반영 대기) · 409 `reservation_not_linked` · 400 `staff_not_found` · 404 `write_not_found` · `signed_agreement_not_found` · `template_not_found`.
- ext: 202 `{writeId, status}` · P3 202 `{writeId, status, signedAgreementIds}` · `X-Ext-Staff-Id` = DAY 직원 uuid · 검사 순서 = 000 §2.2.5 ① ~ ⑨.
- SSE 마무리 `write_settled`(이름 제안 그대로 씀).
- `external_outbox` 새 칸 `order_key` · `kind` · `confirm` · `error_kind` · enum `unknown`.

backend 가 계약을 바꿔야 하면 멈추고 `[질문]`(웹 · 앱이 같은 이름으로 짓고 있다).

## 3. 순서 · 층별 몫

**A → B → C**(B · C 는 A 의 큐 확장 위). 한 묶음을 끝내면 `work/day-write-transaction/code-1-<층>-progress.md` 에 한 줄씩(묶음 · 바꾼 파일 · 테스트 수치) 적고 다음으로 — 터미널이 죽어도 이어 가게.

- **backend**: A(큐 · 상태 · 확인 · 409 · 계정 · 연결 없는 병원 갈래 · 현황판 · 예약 상세 · 공지 · 여권 · 사진 · 사진 가져오기 시스템 계정 · 고객 차트 메모 N-4 · 상담 기록 메모 N-6 · 수납 N-2 · `AGENTS.md:110` · `docs/development/backend-reliability.md:28` 갱신 · migration) → B(ext 전부 · `POST /reservations` 제거 · `partner_outbox` 제거 · 차티 상담 시작 N-1 · 방문 이력 내부 · `GET /writes/{writeId}` · **OpenAPI(Swagger) 글 · 헤더 · 응답 · 오류 코드 전부** — `routers/api/ext.py` 등 api 라우터는 backend 몫) → C(표 셋 · 저장소 용도 `agreement` · ext P1 ~ P7 · KOS 등록 · 삭제 · 백필 「펜차트 템플릿」 단계 `runtime.backfill` · 캐시 표 둘 제거).
- **frontend(웹)**: A 의 화면(현황판 · 예약 상세 · 예약 현황 · 공지 · 사진 탭 · 고객 차트 — 409 `conflict` · `writeStatus` · 6초 결과 · `write_settled` · [다시 시도] · 「KOS 미반영」 없앰 · 반영 대기 버튼 막기) → C 에 웹 화면이 있으면 그것(009 확인). backend 의 응답 이름이 정해지기 전이면 §2 이름으로 짓고 backend 와 `[질문]` 으로 맞춰라.
- **mobile(앱)**: 003 개정 ㉕(앱 `writeStatus` · 409 · 사진 [다시 시도] · 「KOS 미반영」 · 여권 [사진 다시 올리기] 없앰 · 반영 대기 표시). 앱 빌드 · 서명 · TestFlight 는 하지 않는다.

## 4. 검증 — **건드린 부분만**(사용자)

- 네 브리프 §8 verify 그대로, 단 **네가 만들거나 고친 테스트 파일만** 각 1회. 전체 스위트 반복 금지 — 전체 `scripts/check.sh` 는 PR 전에 코디가 한 번.
- backend: 쓰기가 바뀐 묶음은 **KOS 데모 지점 실물 1회**(A = 쓰기 종류별 1회 · B = ext 상담 메모 → KOS 상담 카드 「상담 메모」 칸 · C = 펜차트 업로드 · 삭제). 데모 테스트 고객만(`visitorId 6b0e6ad57d1d849ac16e9f52` 「테스트」 · `6b083e1b7d1d849ac15516cd` E2E 시험 고객) — 다른 고객 · 예약 금지. 시스템 계정은 로컬 표시(`KOS_CLIENT_TAG=local`)로 · **끝나면 그 로그인 해제**(5기기 공유 — prod · dev 서버가 막힌다). 직원 계정이 필요하면 `~/.config/day/kos-test-account.env`(값을 출력 · 로그 · 리포트에 옮기지 마라). 스크립트는 `/private/tmp/day-write-tx-be/`. 사용자 포트 · 프로세스 금지.
- 구현 전 데모 확인 OQ(OQ-W-11 시스템 계정 이미지 읽기 권한 · OQ-W-15 `update-reservation` 메모만 본문 · P8)는 backend 가 해당 묶음 착수 때 데모에서 확인하고 결과를 report 에 — 안 되면 멈추고 `[질문]`.
- 테스트에 새 화면 글자를 지어 넣지 마라.

## 5. 하지 말 것

공개(open) KOS 경로 새로(남는 공개 = 문진 3개뿐) · 문구 짓기 · 커밋 · push · PR · 배포 · 다른 층 파일 · prod · dev 서버 · DB 접속.

## 6. 보고

`work/day-write-transaction/code-1-<층>-report.md`(`<층>` = be · fe · app) — 묶음별 바꾼 파일 · 계약 준수 · 테스트 수치 · 실물(backend) · 데모 확인 OQ 결과 · 「사용자가 실물에서 만날 자리」 · 미결. 완료 보고 = 브리프 §9 두 명령(subject 「<층> 완료: code 1」).
