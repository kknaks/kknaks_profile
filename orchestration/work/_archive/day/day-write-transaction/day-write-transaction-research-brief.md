
# [researcher] DAY ↔ KOS 호출 전수조사 — 새 원칙 5줄에 대어 어긋나는 곳 · 바꿀 지점

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서` (코디 워크트리 — 코디와 공유. 리포트 파일 1개 말고는 아무것도 만들거나 고치지 마라)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**읽기 전용 조사다.** 코드 · 문서 · 설정을 고치지 않는다. 결정하지 않는다 — 판단이 필요한 것은 「정할 것」으로 모은다.

## 1. SSOT — 먼저 읽을 것

조사 대상 기준 ref (이 값으로 읽어라 — canonical 체크아웃은 사용자 것이라 checkout/pull 금지, `git show <ref>:<path>` · `git grep <ref>` 로만):

- 코드: `/Users/kknaks/git/CENTURION_DAY` **`origin/dev` = `8f13d7ba`**
- 스펙: `/Users/kknaks/git/harness_works/mediness-mediness` **`origin/main` = `ae8effbc`** — `products/day/20-spec/spec-000 ~ 008` · `products/day/10-decision.md`
- 펜차트 원본: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-01-pen-chart/` — `README.md` · `demo/catalog.json` · `myeongdong/catalog.json` · `펜차트 저장(업로드).har`(작성 → 저장 실물 — presigned → S3 PUT → register-visitor-images) · `펜차트 다운로드 .har`
  - ⚠ HAR 에는 서명 URL · 토큰이 있다. 리포트에 서명 값 · 토큰 · 고객 이름을 옮기지 마라(경로 · 필드 이름 · 모양만).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

펜차트(KOS 동의서 템플릿 · 서명본)를 DAY 에 넣으려다, DAY ↔ KOS 호출이 원칙 없이 경로마다 따로 지어진 것이 드러났다 — 계정 둘(시스템 · 직원)이 섞이고, 쓰기 경로가 셋(`external_outbox` · `partner_outbox` · 큐 없는 직접 호출)이고, 확인 방식이 셋(10초 동기화 · 보낸 즉시 1초 다시 읽기 D53 · partner 회차 안 확인)이다. 증상 예: 현황판에서 방 이동 뒤 [복귀하기]가 10초 뒤에 뜬다(`policies/board_room_rules.py` `room_return_block` — 반영 대기 쓰기가 있으면 끔 · 방 이동 쓰기는 10초 일정 동기화가 확인).

사용자가 2026-12-01 정한 **새 원칙**(이것이 조사의 잣대다 — 바꾸거나 재논의하지 마라):

1. **계정** — 동기화(읽기) = 시스템 계정 · 작성(쓰기) = 그 직원 계정. ext 작성은 `X-Ext-Staff-Id`(DAY 직원 id · 필수)로 그 직원. 사람이 누르지 않은 자동 조작(동기화가 일으킨 쓰기)만 시스템. 직원 토큰이 없으면 「직원 로그인 필요」 실패 — 시스템으로 대신 보내지 않는다.
2. **경로** — DAY → KOS 쓰기는 **쓰기 큐 하나**(`external_outbox`). 큐 밖 직접 호출 · `partner_outbox` 를 없앤다. 큐는 파일 업로드형 · 방문 없는 병원 단위 쓰기를 받게 넓힌다.
3. **판정 · 확인** — KOS 응답 **2xx = 성공 · 4xx = 실패**로 그 자리에서 판정. 2xx 면 **바로 해당 KOS API 를 다시 불러 확인하고 DAY 사본을 맞춘다**(10초 동기화를 기다리지 않는다). 이미지는 응답에 id 가 없으니 다시 읽기로 id 를 찾는다.
4. **트랜잭션** — 쓰기 한 건 = DAY + KOS. **KOS 실패면 우리도 실패**(DAY 값 반영 안 함). 시간 초과 · 5xx 만 `unknown` → 동기화가 마무리. DB transaction 을 KOS 호출 동안 열어 두지 않는다(기존 규칙 39 ⑧) — `pending` 짧게 커밋 → KOS → `confirmed` 반영 / `failed`.
5. **ext** — ext `POST /reservations`(예약 쓰기)는 제거. 외부 예약은 예약 요청 스레드(`/reservation-requests`)로만.

이 원칙으로 바꿀 대상(코디가 아는 것 — **이 목록은 출발점일 뿐 전수가 아니다. 쓰는 곳을 전부 grep 으로 세라**): 펜차트(새로) · 시술전후사진 올리기/삭제 · 사진 가져오기(직원 토큰 → 시스템) · 여권 스캔(KOS 고객 수정 + 사진) · 예약 현황 공지 · ext 언어 / 오더 메모 / 상담 메모 · 현황판 쓰기 전부 · 예약 상세 쓰기 · ext 예약 쓰기 제거.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

해당 없음. 산출물 = 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/research-1-kos-calls.md`

## 4. 먼저 읽을 핵심 파일 (전부 `origin/dev` 기준)

- `backend/day/emr/kos/client.py` — 시스템 계정 `KosClient` · 토큰 공유 · sign-in 제한
- `backend/day/emr/kos/staff_client.py` — 직원 로그인 · `KosStaffWriter`
- `backend/day/emr/kos/__init__.py` — 어댑터 `send` · `system_write_token`
- `backend/day/emr/kos/writes.py` — 쓰기 동작별 표(경로 · 값 · 확인 조건 `expect`)
- `backend/day/emr/outbox*.py` (`outbox_delivery` · `outbox_persistence` · `outbox_rules` · `outbox_confirmation`) · `backend/day/models/task.py` `ExternalOutbox`
- `backend/day/services/outbox_kick.py` · `services/emr_sync.py`(발송 회차 · `_chain_room_assign` · `reservation_confirm.confirm_sent`) · `services/reservation_confirm.py`(D53 보낸 즉시 확인)
- `backend/day/services/ext_delivery.py` · `models/ext.py` `PartnerOutbox` · `emr/ext_commands.py` · `services/ext_writes.py` · `routers/api/ext.py`
- `backend/day/services/visit_photos.py` · `visit_photo_kos.py` · `visit_photo_import.py` · `emr/kos/photos.py`
- `backend/day/services/passport_scan.py` · `services/reservation_notice.py`
- `backend/day/emr/kos/agreements.py` · `services/ext_agreements.py` · `models/ext.py` `PartnerAgreementCatalog` · `PartnerVisitAgreements`
- `backend/day/policies/board_room_rules.py` · `services/board_transactions.py` · `emr/sync_schedules.py`(반영 대기 칸 보호)
- `backend/day/tasks/emr.py` · `common/config.py`(주기 · 상한 설정값)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 브리프가 지정한 리포트 파일 1개만 생성)` — `orchestration/work/day-write-transaction/research-1-kos-calls.md` 하나

## 6. 구현 단계 (조사 항목 — 리포트 절 순서도 이대로)

**§1 호출 전수표.** DAY → KOS 호출을 **전부** 센다(`git grep` 으로 KOS 경로 상수 · `.internal(` · `.open(` · `writer.call` · `send(` · `staff_token` · `system_write_token` · `internal_token` 등 — 쓴 grep 명령을 리포트에 남겨라). 행마다:
읽기/쓰기 · KOS 경로 · 부르는 DAY 코드(파일:줄) · 들어오는 입구(화면 / 앱 / ext / 주기 작업) · 계정(시스템 / 직원 / 공개 키) · 경로(`external_outbox` / `partner_outbox` / 직접) · 저장 순서(DAY 먼저 / KOS 먼저) · 확인 방식(없음 / 10초 동기화 / 보낸 즉시 다시 읽기 / 회차 안) · 실패 시 DAY 상태.

**§2 원칙 대조.** §1 의 행마다 원칙 1 ~ 5 중 어느 것에 어긋나는지 · 바꿀 지점(파일 · 함수) · 바꾸면 화면/앱/ext 에서 사용자가 보는 동작이 무엇이 달라지는지(예: 공지 409 즉시 → 상태 · [다시 시도] 사라짐).

**§3 쓰기별 「2xx 뒤 다시 부를 API」.** 쓰기 동작마다(`writes.py` 표 전체 + 사진 · 여권 · 공지 · ext 3종 · 펜차트):
2xx 응답 본문 모양(코드 · HAR 로 확인된 것만 — 새 id 를 주나) · 확인용으로 다시 부를 KOS 읽기 API(경로 · 몸통 · 무엇을 맞춰 보나) · 그 읽기가 이미 DAY 에 있나(함수) · 없으면 HAR 근거가 있나 · 다시 읽은 값으로 DAY 사본을 맞추는 함수가 이미 있나.

**§4 즉시 확인으로 풀리는 10초 지연 전수.** [복귀하기]처럼 「반영 대기(`pending`·`sent`) 쓰기가 있으면」 막히거나 숨는 버튼 · 규칙 · 화면 잠금을 전부(`reflecting` · `canUndoStart` · `pending_write_id` · D52 잠금 등 — grep 으로) — 각각 지금 풀리기까지 걸리는 경로(10초 / 1초×6초 상한 등).

**§5 트랜잭션 모양.** 원칙 4(DAY + KOS 한 건 · KOS 실패면 우리도 실패)로 갈 때:
지금 「DAY 먼저 반영」하는 쓰기(현황판 등)가 DAY 값을 언제 바꾸는지(커밋 시점) · 실패 시 되돌리는 코드가 있나 · `external_outbox` 상태값(`OutboxStatus` 전체)과 전이 · `unknown` 에 해당하는 지금 처리(시간 초과 · 5xx 가 지금 어떻게 되나 · `fail_stale` · `MISS_LIMIT` · `MAX_ATTEMPTS`) · 방문 순번(`visit_id` · `seq` · advisory lock)이 병원 단위 쓰기(공지)와 어떻게 부딪히나.

**§6 계정.** 직원 KOS 토큰의 실제 수명(설정값 · KOS 응답 `tokenExpiredDateTimeUtc` 처리) · DAY 로그인 세션 수명 · 토큰이 없어지는 경로 전부(만료 · 로그아웃 · 5기기 밀림 · 401 시 세션 끝내기) · ext `X-Ext-Staff-Id` 가 지금 쓰이는 곳(필수/선택 · 검사 · 저장 칸) · ext 직원 목록(`GET /clinics/{clinicId}/staff`)이 주는 id 가 큐의 `sender_staff_id` 로 바로 쓰일 수 있나 · 시스템 계정 쓰기(`SYSTEM_ORIGIN_EVENTS`) 목록.

**§7 ext 예약 쓰기 제거 영향.** `POST /reservations` 관련 코드 전부(라우터 · `ext_writes.book` · `PartnerBooking` · `partner_outbox` `reservation` 종류 · 스키마 · 테스트 · 문서 · OpenAPI) · 다른 ext 3종(언어 · 오더 메모 · 상담 메모)을 `external_outbox` 로 옮길 때 걸리는 것 · `partner_outbox` 를 없애면 지워지는 것 · 스펙(mediness)에 근거로 적힌 절. **호출하는 연동처가 있는지**는 코드 · 문서에서 보이는 만큼만(ext 키 · 감사 로그 테이블 `ext_audit` 이 있으면 그 구조) — 운영 DB 는 보지 마라.

**§8 펜차트.** 레퍼런스 HAR · catalog 와 기존 코드 대조:
`emr/kos/photos.py` 의 presigned → PUT → register → 목록 경로를 `source = "AGREEMENT"` 로 그대로 쓸 수 있나(다른 점 — `equipment` · 카테고리 코드 · 메모 · 파일 이름 규칙) · 작성 화면 URL 파라미터(`selectedAgreementFileNames` = 템플릿 `fileName`) · 지금 `PartnerAgreementCatalog` / `PartnerVisitAgreements`(KOS 캐시 payload) · `agreements.py` · `ext_agreements.py` 가 하는 일과 새 테이블(카테고리 · 템플릿 · 서명본)로 갈 때 바뀌는 곳 · 블롭 저장(시술전후사진 `beforeAfter/` 처럼 지금 저장소 규칙) · 마이그레이션에 시드(dev = 데모 7건 · prod = 명동점 64건 + 이미지)를 넣는 선례가 있나(`backend/migrations/versions/` 에서 데이터 넣는 리비전 · 환경별로 다른 데이터를 넣은 선례).

**§9 정할 것.** 조사하면서 나온 판단 거리를 한 줄씩(추천이 있으면 추천 + 근거). 원칙 1 ~ 5 자체는 다시 묻지 마라.

## 7. 범위 제약 — 하지 말 것

- 코드 · 스펙 · 설정 · 레퍼런스를 고치지 마라. canonical 레포에서 checkout · pull · 브랜치 생성 금지(`git fetch` 만 허용).
- KOS 실서버 · DAY dev/prod 서버 · DB 에 접속하지 마라. 시스템 계정 · 테스트 계정으로 로그인하지 마라(5기기 한도 공유 — 서버 동기화가 멈춘다).
- 원칙 1 ~ 5 를 재논의하거나 대안을 설계하지 마라. 「이 원칙이면 여기가 이렇게 바뀐다」까지만.
- 추정은 추정이라고 적어라. 「확인 안 됨」을 지어내 채우지 마라.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- §1 전수표는 grep 명령과 그 결과 수(파일 · 줄)를 같이 적어 빠진 곳이 없음을 보인다.
- 리포트 첫머리에 요약 10줄 이내(가장 큰 어긋남 · 가장 큰 작업 · 막히는 것).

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
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
