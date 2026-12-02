# [planner] DAY ↔ KOS 쓰기 원칙(계정 · 큐 하나 · 2xx 판정 · 쓰기 트랜잭션) + 펜차트 — SPEC 개정 · 새 SPEC

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` (base `origin/main` `ae8effbc` · 너 혼자 쓴다)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 아래 파일이 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/_RESUME.md` **§2 결정 표 전부** ← 사용자 2026-12-01 결정(원칙 5줄 · research §9 기본값 · E 펜차트 시드 = 백필 · 예약 취소 · 펜차트 삭제 · 상담 메모 · 공개 API 남김 · 고객 방문 이력). **계약의 SoT. 다시 열지 마라.** 여기 없는 정책은 발명하지 마라.
- 근거 리포트(같은 폴더): `research-1-kos-calls.md` — 호출 전수표(§1 행 번호 A- · R- · W- · P- · D-) · 원칙 대조(§2) · 쓰기별 다시 읽을 API(§3) · 10초 지연 13곳(§4 L-1 ~ L-13) · 트랜잭션 모양(§5) · 계정(§6) · ext 예약 제거 영향(§7) · 펜차트(§8) · 정할 것(§9 — _RESUME §2 가 기본값으로 닫음). **코드 사실 · 파일:줄은 이 리포트 그대로.**
- KOS 실물(HAR — 경로 · 칸 이름 · 모양만 옮겨라. 서명 값 · 토큰 · 고객 이름 금지): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-01-pen-chart/` — `README.md` · `demo/catalog.json` · `펜차트 저장(업로드).har`(presigned → S3 PUT → `register-visitor-images` `source=AGREEMENT`) · `펜차트삭제.har`(`delete-visitor-images {ids}`) · `예약취소.har`(내부 `schedule/reservation/v1/commands/cancel-reservation {scheduleId, reason}` → `{eventId}`) · `상담저장.har`(`create-consultation`) · `상담수정새로추가.har`(`change-consultation-information` · 한 예약에 상담 여럿) · `펜차트 실작성2.har`(`get-schedule-summaries {visitorId, sort}` = 고객 방문 이력 내부 경로 · 작성 화면 URL `selectedAgreementFileNames`)
- 기존 SPEC(이 워크트리): `products/day/20-spec/spec-000 ~ 008` · `20-spec.md` · `10-decision.md` · `log.md` · `40-architecture/`(있으면)
- 코드(읽기만 · checkout 금지): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` = `8f13d7ba` — `git -C /Users/kknaks/git/CENTURION_DAY show 8f13d7ba:<path>`. `AGENTS.md` · `docs/development/backend-reliability.md` 먼저.

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY ↔ KOS 호출이 원칙 없이 경로마다 따로 지어져 계정 둘 · 쓰기 길 셋 · 확인 방식 셋이 섞였다(증상: 현황판 방 이동 뒤 [복귀하기]가 10초 뒤에 켜짐 · KOS 가 거절해도 DAY 값은 바뀐 채 · ext 가 시스템 계정으로 예약을 만듦). 사용자가 12-01 원칙 5줄을 정했고, 펜차트(KOS 동의서 템플릿 · 고객 서명본)를 새로 넣는다. 이번 작업은 SPEC → 검수 → Delivery 이슈 → 코드까지 간다. 너는 **SPEC 개정 · 새 SPEC** 까지.

**원칙 5줄(_RESUME §2 · 고치지 마라)**: ① 동기화(읽기) = 시스템 계정 · 작성(쓰기) = 그 직원 계정(ext 는 `X-Ext-Staff-Id` = DAY 직원 uuid 필수) · 자동 조작만 시스템 · 직원 토큰 없으면 바로 실패(「직원 로그인 필요」) ② DAY → KOS 쓰기는 `external_outbox` 하나(큐 밖 직접 호출 · `partner_outbox` 없앰) ③ 2xx = 성공 · 4xx = 실패 · 2xx 면 바로 그 API 를 다시 읽어 확인 · DAY 사본 맞춤(1초 × 6초 상한 통일) ④ 쓰기 한 건 = DAY + KOS · KOS 실패면 DAY 도 실패(값 반영 안 함) · 5xx · 시간 초과만 `unknown` → 동기화가 마무리 · 재전송 없음 ⑤ ext `POST /reservations` 제거.

뒤집는 앞 결정(이력 남기고 뒤집어라 — 리포트 근거 줄): DAY-SPEC-002 규칙 21(「외부를 기다리지 않는다」) · 규칙 4 예외 묶음(개정 ⑭ · ⑰ — 자동 조작 시스템은 **유지**, 문장만 원칙 ①로 다시 씀) · SPEC-001 「다시 로그인할 때까지 반영 중」(`spec-001:248`) · SPEC-007 D52 · D53(즉시 확인 → 모든 쓰기 공통으로 일반화) · [다시 시도] 계약(`write_id` · `kos_failed` 재전송) · SPEC-008 RQ6(「바로 예약 그대로」) · 공지 R58 ~ R61(KOS 먼저 직접 → 큐) · 여권 SPEC-007 고침 6(KOS 먼저 직접 → 큐) · 시술전후사진 규칙 39(큐 안 씀 · [다시 시도] → 큐) · ext 동의서 캐시(`partner_agreement_catalog` · `partner_visit_agreements` → 새 테이블).

## 3. 계약

다른 워커와 합의된 계약 없음(문서 단계). 칸 · 키 · 경로 이름은 「이름 제안」. 웹 · 앱 · ext 응답이 바뀌는 곳은 셋 다 같은 이름으로 적는다. **ext OpenAPI(Swagger) 설명 글도 SPEC 에 바뀔 내용으로 적는다** — `routers/api/ext.py` 의 OpenAPI 설명(`:270 ~ 279` 「202 = DAY 저장 완료」 등) · 각 ext 경로의 헤더 · 응답 · 오류 코드 · 펜차트 새 경로. 사용자 지시 「Ext 쪽 스웨거도 업데이트」.

## 4. 먼저 읽을 핵심 파일

- research-1 요약 10줄 · §2 표 · §3 · §4 · §5 · §8 · §9(→ _RESUME §2 기본값 행과 짝지어 읽어라)
- SPEC: 001 규칙 4 · 8 · 248 줄 근처 / 002 규칙 21 · 22 · 24 · 25 · 39 · 40 · 41 · 개정 ⑭ ⑰ / 000 `external_outbox` · `partner_outbox` · `partner_agreement_*` · `visit_photo` · `id_photo` · `notice` / 006 R58 ~ R62 / 007 D52 · D53 · W2 ~ W18 · 고침 6 · 고침 10 / 008 RQ6 · ext 표

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. `10-decision.md` 에 원칙 5줄 결정 항목(날짜 · 근거 = 사용자 12-01 · research-1) — 뒤집는 앞 결정 목록과 함께.
2. **DAY ↔ KOS 쓰기 원칙을 한 곳에 정본으로** — 새 절(또는 `40-architecture/` 문서 — 기존 구조를 보고 정하라)에 원칙 ① ~ ⑤ · 쓰기 상태(`pending` → `confirmed` / `failed` / `unknown` · 각 전이 조건) · 큐 한 행의 모양(순서 키 새 칸 · 한 행 여러 KOS 호출 · 파일 = DAY 저장소 키) · 2xx 뒤 다시 읽기 표(쓰기 동작별 다시 부를 KOS API · 맞춰 볼 칸 — research §3) · 화면 요청 = 최대 6초 기다림 · 넘으면 `unknown` → SSE · ext = 202 + 상태 조회 · 직원 토큰 없음 = 바로 실패 · 공개 API 남김 = 문진 3개만 · 범위 밖(데모 시드 · 백필 · 로그인). 다른 SPEC 은 이 절을 가리키게.
3. 각 SPEC 개정 — 001(계정 · 토큰 없음) · 002(현황판 쓰기 전부: 규칙 21 · 22 · 확인 · §4 L-1 ~ L-6 · L-10 · L-12 가 어떻게 풀리나 · 사진 규칙 39 · 시스템 계정 자동 조작 목록) · 000(`external_outbox` 칸 · 상태 · 순서 키 · `partner_outbox` 제거 · 캐시 2테이블 제거 · 새 테이블 3개 · 저장소 용도 `agreement`) · 006(공지 → 큐) · 007(예약 상세 · D52 · D53 일반화 · 취소 내부 경로 · [다시 시도] 없앰 · 여권 → 큐) · 003(앱이 받는 응답 · 사진 · 여권 · `reflecting`) · 008(ext: `POST /reservations` 제거 · `X-Ext-Staff-Id` 필수 · 언어 · 오더 메모 · 상담 메모 → 직원 계정 · 큐 · 상담 메모 = 그 예약의 가장 최근 상담 `change-consultation-information`(없으면 `create-consultation`) · 고객 방문 이력 = 내부 `get-schedule-summaries`(칸이 모자라면 `get-schedule-detail` 보충 — 코드 `_history_rows` 와 대조해 적어라) · 결과 응답 · OpenAPI 글).
4. **새 SPEC `spec-009-pen-chart.md`**(번호 · 이름은 `20-spec.md` 규칙을 보고) — 테이블 셋(카테고리 · 템플릿(`fileName` 필수 · 우리 블롭 키) · 고객 서명본(고객 · 방문 · 템플릿 · 블롭 키 · KOS 이미지 id · 상태)) · ext 흐름(목록 → 외부 작성 → 저장 = 블롭 + 큐 → 1초 확인 → 서명본 기록 → 외부는 상태 조회) · 여러 장 = 한 건 · 서명본 삭제(`delete-visitor-images`) · 파일 이름 32 hex · 백필 「펜차트 템플릿」 단계(KOS 템플릿 · 카테고리 읽기 → 이미지 블롭 → upsert · dev = 데모 · prod = 명동점 · 마이그레이션은 테이블만) · ext OpenAPI 경로 · 외부 테이블이 우리 서명본을 바라봄.
5. 케이스 매트릭스(쓰기 동작 × {2xx 맞음 · 2xx 다시 읽기 안 맞음 · 4xx · 5xx · 시간 초과 · 토큰 없음}) · OQ(남은 것만 — 리포트 「확인 안 됨」 중 이번 원칙으로 닫히지 않는 것) · `20-spec.md` · `log.md`.
6. §8 검증.

## 7. 범위 제약 — 하지 말 것

- 원칙 5줄 · _RESUME §2 결정 다시 열기 · 정책 발명 · 화면 문구 짓기(시안 · SPEC 에 없으면 비워 두고 OQ).
- KOS 경로 · 칸 지어내기 — HAR · research-1 에 있는 것만. 공개(open) KOS 경로 새로 두기 금지(문진 3개만 남김).
- 30-work(WORK) · Delivery 이슈 — 이번엔 쓰지 않는다(SPEC 검수 통과 뒤 따로 발주).
- 커밋 · push · PR.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_6213a04f-9d8a-432c-ba62-afbae70755eb --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
